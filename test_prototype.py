import copy, unittest
from datetime import date, datetime, timezone, timedelta
from decimal import Decimal
from prototype import normalize, prefilter, validate_ai, build_report, source_is_fresh, safe_csv_cell, economics
from fetch_chicago import contractor_businesses

ROW={"id":"123","permit_":"P123","permit_type":"PERMIT - RENOVATION/ALTERATION","issue_date":"2026-11-25T00:00:00.000",
"work_description":"INTERIOR RENOVATION OF RETAIL SPACE. NO COMPLETION DATE STATED.","reported_cost":"250000",
"street_number":"1","street_direction":"W","street_name":"TEST ST",
"contact_1_type":"OWNER","contact_1_name":"PRIVATE OWNER",
"contact_2_type":"CONTRACTOR-GENERAL CONTRACTOR","contact_2_name":"EXAMPLE CONTRACTOR LLC"}
REVIEW={"source_id":"123","label":"candidate","evidence":"INTERIOR RENOVATION OF RETAIL SPACE",
"analysis":"Potential cleaning scope; not verified buying intent.","timing":"unknown","buying_intent":"unknown"}
ASOF=date(2026,11,28)

class PrototypeTests(unittest.TestCase):
    def test_null_address_is_held(self):
        row={**ROW,"street_number":None,"street_direction":None,"street_name":None}
        self.assertEqual(normalize(row)["address"],"")
        self.assertEqual(build_report([row],[REVIEW],ASOF)["counts"],{"hold_missing_address":1})
    def test_incomplete_address_is_held(self):
        row={**ROW,"street_number":" "}
        self.assertEqual(prefilter(normalize(row),ASOF),"hold_missing_address")
    def test_cancelled_status_is_suppressed_and_changes_hash(self):
        row={**ROW,"permit_status":"CANCELLED"}
        self.assertEqual(prefilter(normalize(row),ASOF),"exclude_inactive_status")
        self.assertNotEqual(normalize(ROW)["version_hash"],normalize(row)["version_hash"])
    def test_absent_status_remains_unknown(self):
        self.assertEqual(normalize(ROW)["permit_status"],"UNKNOWN")
    def test_duplicate_permit_does_not_duplicate_output(self):
        out=build_report([ROW,ROW],[REVIEW],ASOF)
        self.assertEqual(out["unique_permit_records"],1)
        self.assertEqual(out["counts"],{"candidate":1})
    def test_conflicting_duplicate_versions_are_held(self):
        other={**ROW,"reported_cost":"350000"}
        self.assertEqual(build_report([ROW,other],[REVIEW],ASOF)["counts"],{"hold_conflicting_source_versions":1})
    def test_duplicate_ai_reviews_are_held(self):
        self.assertEqual(build_report([ROW],[REVIEW,REVIEW],ASOF)["counts"],{"hold_duplicate_ai_reviews":1})
    def test_missing_identity_quarantines(self):
        self.assertEqual(len(build_report([{"work_description":"x"}],[],ASOF)["quarantined"]),1)
    def test_future_date_not_published(self):
        row={**ROW,"issue_date":"2026-11-29"}
        self.assertEqual(prefilter(normalize(row),ASOF),"hold_future_date")
    def test_stale_record_not_published(self):
        row={**ROW,"issue_date":"2026-09-01"}
        self.assertEqual(prefilter(normalize(row),ASOF),"exclude_outside_window")
    def test_sign_permit_excluded(self):
        row={**ROW,"permit_type":"PERMIT - SIGNS"}
        self.assertEqual(prefilter(normalize(row),ASOF),"exclude_permit_type")
    def test_absent_model_output_holds(self):
        self.assertEqual(build_report([ROW],[],ASOF)["counts"],{"hold_no_ai_review":1})
    def test_fabricated_source_quote_rejected(self):
        with self.assertRaises(ValueError):
            validate_ai(normalize(ROW),{**REVIEW,"evidence":"Cleaning bid currently open"})
    def test_ai_cannot_assert_ready_date(self):
        with self.assertRaises(ValueError):
            validate_ai(normalize(ROW),{**REVIEW,"timing":"Tomorrow"})
    def test_ai_cannot_assert_buying_intent(self):
        with self.assertRaises(ValueError):
            validate_ai(normalize(ROW),{**REVIEW,"buying_intent":"Hiring now"})
    def test_ai_cannot_insert_contact_or_tool_instruction(self):
        with self.assertRaises(ValueError):
            validate_ai(normalize(ROW),{**REVIEW,"send_email":"person@example.com"})
    def test_ai_cannot_switch_source_identity(self):
        with self.assertRaises(ValueError):
            validate_ai(normalize(ROW),{**REVIEW,"source_id":"999"})
    def test_owner_fields_not_exported(self):
        self.assertNotIn("PRIVATE OWNER",str(normalize(ROW)))
        self.assertEqual(normalize(ROW)["general_contractor_businesses"],["EXAMPLE CONTRACTOR LLC"])
    def test_no_invented_contractor(self):
        row={k:v for k,v in ROW.items() if not k.startswith("contact_")}
        self.assertEqual(normalize(row)["general_contractor_businesses"],[])
    def test_bad_cost_stays_unknown(self):
        for value in ("NaN","Infinity","unknown",-1,None):
            self.assertIsNone(normalize({**ROW,"reported_cost":value})["reported_construction_cost_usd"])
    def test_stable_hash_and_changed_hash(self):
        self.assertEqual(normalize(ROW)["version_hash"],normalize(dict(reversed(list(ROW.items()))))["version_hash"])
        self.assertNotEqual(normalize(ROW)["version_hash"],normalize({**ROW,"reported_cost":"1"})["version_hash"])
    def test_same_address_different_permits_not_silently_merged(self):
        second={**ROW,"id":"124","permit_":"P124"}
        self.assertEqual(build_report([ROW,second],[],ASOF)["unique_permit_records"],2)
    def test_csv_injection(self):
        for value in ("=1+1"," +CMD","-2+3","@formula","\t1","\nformula"):
            self.assertTrue(safe_csv_cell(value).startswith("'"))
        self.assertEqual(safe_csv_cell("Normal business"),"Normal business")
    def test_freshness_uses_success_timestamp_not_new_permits(self):
        now=datetime(2026,11,28,8,tzinfo=timezone.utc)
        self.assertTrue(source_is_fresh(now-timedelta(hours=24),now))
        self.assertFalse(source_is_fresh(now-timedelta(hours=37),now))
        self.assertFalse(source_is_fresh(now+timedelta(hours=1),now))
    def test_naive_freshness_rejected(self):
        with self.assertRaises(ValueError):
            source_is_fresh(datetime.now(),datetime.now())
    def test_economic_target_both_sides(self):
        self.assertLess(Decimal(economics(568)["pretax_operating_profit"]),100000)
        self.assertGreaterEqual(Decimal(economics(569)["pretax_operating_profit"]),100000)
        self.assertEqual(economics(570)["pretax_operating_profit"],"100350.82")
    def test_zero_customers_still_costs_money(self):
        self.assertEqual(economics(0)["pretax_operating_profit"],"-5000.00")
    def test_negative_customers_rejected(self):
        with self.assertRaises(ValueError): economics(-1)
    def test_lowercase_general_contractor_role_is_kept(self):
        raw={"contact_1_type":"contractor-general contractor","contact_1_name":"Example LLC"}
        self.assertEqual(contractor_businesses(raw),[{"name":"Example LLC","role":"contractor-general contractor"}])
        row={k:v for k,v in ROW.items() if not k.startswith("contact_")}
        row["contractor_businesses"]=[{"name":"Example LLC","role":"contractor-general contractor"}]
        self.assertEqual(normalize(row)["general_contractor_businesses"],["Example LLC"])
    def test_unknown_status_enum_is_held(self):
        row={**ROW,"permit_status":"Reinstated Pending"}
        self.assertEqual(prefilter(normalize(row),ASOF),"hold_unknown_status")
    def test_known_active_status_reaches_review(self):
        row={**ROW,"permit_status":"active","permit_milestone":"PERMIT ISSUED (FEE DUE)"}
        record=normalize(row)
        self.assertEqual(record["permit_status"],"ACTIVE")
        self.assertEqual(prefilter(record,ASOF),"requires_ai_review")
    def test_cancelled_milestone_is_suppressed(self):
        row={**ROW,"permit_status":"ACTIVE","permit_milestone":"Cancelled"}
        self.assertEqual(prefilter(normalize(row),ASOF),"exclude_inactive_status")
    def test_idf_and_ups_rooms_are_excluded_even_if_review_says_candidate(self):
        row={**ROW,"work_description":"INTERIOR ALTERATIONS TO EXISTING OFFICE SPACES FOR NEW IDF & UPS ROOMS."}
        self.assertEqual(build_report([row],[REVIEW],ASOF)["counts"],{"exclude_scope_technical_room":1})
    def test_solar_without_fitout_is_excluded(self):
        row={**ROW,"work_description":"INSTALLATION OF SOLAR PV MODULES ON A SCHOOL ROOF."}
        self.assertEqual(prefilter(normalize(row),ASOF),"exclude_scope_solar")
    def test_no_work_to_retail_space_is_held(self):
        row={**ROW,"work_description":"NEW PRIVATE GARAGE. NO WORK TO RETAIL SPACE OR ANY OF THE OTHER TENANT SPACES."}
        self.assertEqual(prefilter(normalize(row),ASOF),"hold_scope_conflict")
    def test_tenant_finish_work_is_not_screened_out(self):
        row={**ROW,"work_description":"PARTIAL DEMOLITION OF EXISTING TENANT BUILD OUT WITH NEW PARTITIONS, MILLWORK, LIGHTING, AND FINISH WORK."}
        self.assertEqual(prefilter(normalize(row),ASOF),"requires_ai_review")
    def test_portal_link_uses_the_permit_number(self):
        record=normalize(ROW)
        self.assertIn("permit_%60%20%3D%20%27P123%27", record["source_url"])
        self.assertNotIn(".json", record["source_url"])
        self.assertIn("ydr8-5enu.json?id=123", record["source_api_url"])
    def test_reviewed_sample_keeps_suite_and_drops_idf_rooms(self):
        import json
        from pathlib import Path
        rows=json.loads(Path("fixtures/chicago_sample.json").read_text())
        reviews=json.loads(Path("fixtures/ai_seed_reviews.json").read_text())
        out=build_report(rows, reviews, ASOF)
        by_id={item["record"]["source_id"]: item["status"] for item in out["records"]}
        self.assertEqual(by_id["3461315"], "exclude_scope_technical_room")
        self.assertEqual(by_id["3466143"], "candidate")
        self.assertEqual(by_id["3459739"], "hold_scope_conflict")
        self.assertEqual(out["counts"]["candidate"], 13)
    def test_scenario_file_matches_steady_state(self):
        import economics as scenario
        from pathlib import Path
        import json
        config=json.loads(Path("economics.json").read_text())
        self.assertEqual(scenario.calculate(config)["profit_at_570"], economics(570)["pretax_operating_profit"])
if __name__=="__main__": unittest.main()
