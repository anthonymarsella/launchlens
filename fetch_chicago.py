#!/usr/bin/env python3
"""Read-only public-data fetcher. Dates use Chicago's source-local calendar.
Writes sanitized records to stdout ONLY after every page succeeds.
No email, model calls, paid APIs or credentials required. Uses installed curl for verified HTTPS.
Optional SOCRATA_APP_TOKEN is passed via stdin, not command-line arguments.
"""
import argparse, json, os, shutil, subprocess, sys, time
from datetime import date
from urllib.parse import urlencode

HOST="https://data.cityofchicago.org/resource/ydr8-5enu.json"
FIELDS=[":id","id","permit_","permit_type","permit_status","permit_milestone","issue_date","work_description","reported_cost",
        "street_number","street_direction","street_name"]
for i in range(1,16): FIELDS += [f"contact_{i}_type", f"contact_{i}_name"]

def contractor_businesses(row):
    found=[]
    for i in range(1,16):
        name=row.get(f"contact_{i}_name")
        role=str(row.get(f"contact_{i}_type") or "")
        if name and "GENERAL CONTRACTOR" in role.upper():
            found.append({"name":name,"role":role})
    return found

def fetch_json(url):
    # System curl uses this machine's maintained trust configuration. Never pass -k.
    binary=shutil.which("curl")
    if not binary: raise RuntimeError("curl is required for HTTPS transport")
    token=os.getenv("SOCRATA_APP_TOKEN","")
    if "\r" in token or "\n" in token: raise ValueError("Invalid app token")
    headers="Accept: application/json\nUser-Agent: LaunchLens-Feasibility/0.1\n"
    if token: headers+="X-App-Token: "+token+"\n"
    for attempt in range(4):
        result=subprocess.run([binary,"--fail","--silent","--show-error","--proto","=https",
            "--max-time","30","--header","@-","--write-out","\nHTTP_STATUS:%{http_code}",
            "--",url],input=headers,capture_output=True,text=True,timeout=35)
        body,sep,status=result.stdout.rpartition("\nHTTP_STATUS:")
        if result.returncode==0 and sep and status=="200":
            data=json.loads(body)
            if not isinstance(data,list): raise ValueError("Unexpected source response")
            return data
        retryable=status in ("429","500","502","503","504","000")
        if not retryable or attempt==3:
            raise RuntimeError(f"Source fetch failed: curl={result.returncode}, HTTP={status or 'unknown'}")
        time.sleep(min(2**attempt,8))
    raise RuntimeError("Source unavailable")

def fetch_window(start,end,page_size=1000):
    start=date.fromisoformat(start);end=date.fromisoformat(end)
    if start>=end or (end-start).days>31: raise ValueError("Use a positive window of at most 31 days")
    records=[]; seen=set(); offset=0; pages=0
    while True:
        params={"$select":",".join(FIELDS),"$where":f"issue_date >= '{start}T00:00:00' AND issue_date < '{end}T00:00:00'",
                "$order":"issue_date ASC,id ASC","$limit":str(page_size),"$offset":str(offset)}
        page=fetch_json(HOST+"?"+urlencode(params));pages+=1
        if pages>100: raise ValueError("Unexpected volume; abort instead of silently truncating")
        for row in page:
            identity=row.get("id")
            if not identity or identity in seen: raise ValueError("Missing/repeated source ID; source may have changed during pagination. Retry entire window.")
            seen.add(identity)
            clean={k:v for k,v in row.items() if not k.startswith("contact_") and k!=":id"}
            if row.get(":id"): clean["socrata_row_id"]=row[":id"]
            clean["contractor_businesses"]=contractor_businesses(row)
            records.append(clean)
        if len(page)<page_size: break
        offset+=page_size
    return records

if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--from-date",required=True);parser.add_argument("--to-date",required=True)
    args=parser.parse_args()
    try:
        rows=fetch_window(args.from_date,args.to_date)
        print(json.dumps(rows,ensure_ascii=False))
    except Exception as exc:
        print(f"FETCH FAILED: {type(exc).__name__}: {exc}",file=sys.stderr)
        sys.exit(1)
