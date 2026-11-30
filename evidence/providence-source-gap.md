# Providence source gap — launch stopped
Checked November 29, 2026.

The first Rhode Island market is the City of Providence. The current permitting system is the public OpenGov portal at https://providenceri.portal.opengov.com/. A read-only check of that portal found the Building Permit record type (id 6378) in a public record-type list. It did not return recent issued permits.

## What responded
- `GET https://api-east.viewpointcloud.com/v2/providenceri/record_types` returned HTTP 200 without credentials. The list includes an enabled public record type named Building Permit.
- `GET https://api-east.viewpointcloud.com/v2/providenceri/records` returned HTTP 403 `{"errors":["forbidden"]}`.
- `GET https://api-east.viewpointcloud.com/v2/providenceri/search_results?criteria=record&key=building` returned HTTP 403 `{"errors":["forbidden"]}`.
- `POST https://search.viewpointcloud.com/graphql` returned HTTP 403 `authentication_failed`.

The portal script describes `/search_results` and the records index as protected by a Cloudflare Turnstile token specifically to defend against scraping. No token was requested or supplied. No account login was attempted.

## What was not used
The 2009–2018 Providence open-data file was not loaded into the digest. It is not a current feed. The city GIS layer named Permit Information is street excavation and utility work, not building permits, and was not used.

## What this means
The local digest is still the Chicago sample. Providence is not launched. A paid or public Providence product needs a current source that includes the work description, contractor business name, issue date, address, and a link to the city record, obtained without bypassing the portal’s block. An owner-authorized read-only API credential, or a city-published current export, is the next input.
