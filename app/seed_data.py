"""
Seed data transcribed from docs/rhtp-seed-data.md (verified 2026-09-02),
plus derived fields (subawards figures, deadlines, analysis) added afterward.
This is the source of truth for the initial database load — see seed.py.
"""

SOURCES = [
    {"state": "West Virginia", "official_url": "https://health.wv.gov/rural-health-transformation-program", "lead_agency": "WV Department of Health"},
    {"state": "Kentucky", "official_url": "https://ruralhealthplan.ky.gov/Pages/index.aspx", "lead_agency": "Dept for Public Health (\"A3 Team\")"},
    {"state": "Ohio", "official_url": "https://odh.ohio.gov/know-our-programs/rural-health-transformation-program/rural-health-transformation-program", "lead_agency": "Ohio Department of Health"},
    {"state": "Tennessee", "official_url": "https://www.tn.gov/health/rural.html", "lead_agency": "Tennessee Department of Health"},
    {"state": "Virginia", "official_url": "https://www.ruralhealthtransformationva.virginia.gov/", "lead_agency": "HHR / DMAS"},
    {"state": "North Carolina", "official_url": "https://www.ncdhhs.gov/divisions/office-rural-health/rural-health-transformation-program", "lead_agency": "NCDHHS Office of Rural Health"},
    {"state": "Pennsylvania", "official_url": "https://www.pa.gov/agencies/dhs/programs-services/healthcare/rural-health", "lead_agency": "PA Dept of Human Services"},
    {"state": "Georgia", "official_url": "https://greathealth.georgia.gov/faqs", "lead_agency": "Dept of Community Health"},
    {"state": "Alabama", "official_url": "https://adeca.alabama.gov/alruralhealth/", "lead_agency": "ADECA"},
    {"state": "Mississippi", "official_url": "https://mississippirhtp.com/", "lead_agency": "Governor's Office (RHTP Office)"},
]

# subawards_amount / subawards_label are populated only when a source states a
# concrete disbursed-to-date figure distinct from the total award. Left null
# otherwise per state — never estimated.
AWARDS = [
    {"state": "West Virginia", "fiscal_year": "FY26", "amount": 199476099, "status": "funds obligated", "source_url": "https://governor.wv.gov/article/governor-morrisey-announces-202-million-new-rural-health-funding-bringing-two-year-total", "verified_at": "2026-11-10", "subawards_amount": 34149403, "subawards_label": "cumulative across 5 tranches through Sept 22 2026. Named awards announced since (Sept 30 >$3.2M, Oct 19 >$3.4M, Oct 30 $3.93M, Nov 10 $16.98M) are itemized in the timeline but not added here, because the earlier tranche figures may already include some of them", "usaspending_url": "https://www.usaspending.gov/award/ASST_NON_RHTCMS332054_075"},
    {"state": "Kentucky", "fiscal_year": "FY26", "amount": 212905591, "status": "RFA issued", "source_url": "https://www.kentuckytoday.com/news/kentuckys-rural-health-transformation-plan-secures-212-9m-in-federal-funding/article_2adc2281-3461-4430-995d-07f6a6973df4.html", "verified_at": "2026-09-02", "subawards_amount": None, "subawards_label": None, "usaspending_url": "https://www.usaspending.gov/award/ASST_NON_RHTCMS332079_075"},
    {"state": "Ohio", "fiscal_year": "FY26", "amount": 202030262, "status": "subawards announced", "source_url": "https://www2cdn.web.health.state.mn.us/facilities/ruralhealth/ruraltrans/grants.html", "verified_at": "2026-11-10", "subawards_amount": 105150000, "subawards_label": "$10M Ohio University + $3.15M pharmacy connectivity + $92M CMS-announced (Oct 16: care networks, maternal care, hospital upgrades); further \"over $55M\" announced Nov 2 not included", "usaspending_url": "https://www.usaspending.gov/award/ASST_NON_RHTCMS332087_075"},
    {"state": "Tennessee", "fiscal_year": "FY26", "amount": 206888882, "status": "subawards announced", "source_url": "https://www.tn.gov/health/news/2026/9/3/tennessee-department-of-health-announces-1st-recipients-of-rural-health-transformation-program-grants.html", "verified_at": "2026-09-07", "subawards_amount": None, "subawards_label": None, "usaspending_url": "https://www.usaspending.gov/award/ASST_NON_RHTCMS332057_075"},
    {"state": "Virginia", "fiscal_year": "FY26", "amount": 189544888, "status": "subawards announced", "source_url": "https://www.cms.gov/newsroom/press-releases/trump-administration-announces-122-million-expand-healthcare-access-workforce-innovation-across", "verified_at": "2026-09-07", "subawards_amount": 122000000, "subawards_label": "first disbursement wave, Aug 28 2026", "usaspending_url": "https://www.usaspending.gov/award/ASST_NON_RHTCMS332088_075"},
    {"state": "North Carolina", "fiscal_year": "FY26", "amount": 213008356, "status": "funds obligated", "source_url": "https://www.ncdhhs.gov/news/press-releases/2026/11/02/state-launches-new-rural-health-transformation-program-dashboard", "verified_at": "2026-11-10", "subawards_amount": 134700000, "subawards_label": "ROOTS hub leads $123.5M (6 regions) + EMS Mobile Integrated Health $11.2M (40 agencies), per NCDHHS progress page (undated; Year 1 only)", "usaspending_url": "https://www.usaspending.gov/award/ASST_NON_RHTCMS332042_075"},
    {"state": "Pennsylvania", "fiscal_year": "FY26", "amount": 193294054, "status": "subawards announced", "source_url": "https://oklahoma.gov/content/dam/ok/en/rhtp/documents/legislative-reports/10-16-26%20RHTP%20Legislative%20Quarterly%20Report_Q3.pdf", "verified_at": "2026-11-10", "subawards_amount": 120106761, "subawards_label": "179 authorized projects across rapid-response, EHR/HIO, FQHC and non-solicitation tracks (sum of PA DHS list; page header still says $43M)", "usaspending_url": "https://www.usaspending.gov/award/ASST_NON_RHTCMS332052_075"},
    {"state": "Georgia", "fiscal_year": "FY26", "amount": 218862169, "status": "subawards announced", "source_url": "https://www.cms.gov/newsroom/press-releases/trump-administration-announces-nearly-219-million-expand-rural-healthcare-workforce-advance", "verified_at": "2026-11-10", "subawards_amount": 218862169, "subawards_label": "Year 1 fully committed across 4 phases", "usaspending_url": "https://www.usaspending.gov/award/ASST_NON_RHTCMS332046_075"},
    {"state": "Alabama", "fiscal_year": "FY26", "amount": 203404327, "status": "subawards announced", "source_url": "https://health.alaska.gov/media/osjhhdvl/alaska-department-of-health-announces-completion-of-rural-health-transformation-program-year-1-funding-cycle.pdf", "verified_at": "2026-11-10", "subawards_amount": 198000000, "subawards_label": "172 grants (138 + 34); local reporting says \"more than $198M\" — no official combined total; governor puts round 2 at nearly $55M", "usaspending_url": "https://www.usaspending.gov/award/ASST_NON_RHTCMS332060_075"},
    {"state": "Mississippi", "fiscal_year": "FY26", "amount": 205907220, "status": "subawards announced", "source_url": "https://governor.alabama.gov/newsroom/2026/10/governor-ivey-announces-additional-alabama-rural-health-transformation-program-grants-totaling-nearly-55-million/", "verified_at": "2026-11-10", "subawards_amount": 136721642, "subawards_label": "227 grants: 167 (Sept 14) + 60 (Oct 21, sum of itemized awards $32.6M)", "usaspending_url": "https://www.usaspending.gov/award/ASST_NON_RHTCMS332063_075"},
]

# `confidence` is 'confirmed' (default) or 'unverified'. Unverified entries are
# kept — not discarded — but rendered with a caution flag in the UI, per a
# secondary source or a direct-fetch failure on the official page. Corrections
# are appended as NEW dated rows rather than edited in place: nothing here is
# ever rewritten once published, so a state's history reads as a thread, not
# a value that silently changed underneath a prior reader.
STATUS_EVENTS = [
    {"state": "West Virginia", "status": "subawards announced", "source_url": "https://governor.wv.gov/article/governor-morrisey-announces-first-2856-million-rural-health-transformation-funding", "event_date": "2026-04-28", "notes": "First $28.56M tranche opened for MSCF, HealthTech Appalachia, Connected Care Grid. FLAG: WV Dept of Health page cites $199M award; a hospital-association source cited $233.5M — needs reconciliation, do not treat as resolved.", "confidence": "confirmed"},
    {"state": "West Virginia", "status": "subawards announced", "source_url": "https://governor.wv.gov/article/governor-morrisey-announces-first-2856-million-rural-health-transformation-funding", "event_date": "2026-09-02", "notes": "Re-check on the $199M/$233.5M discrepancy above: an extensive search found no current source citing $233.5M. All live official sources (governor.wv.gov, health.wv.gov) and the WV Hospital Association consistently cite $199M (one figure specifies $199,476,098.72). Origin of the $233.5M figure could not be traced — the discrepancy is not resolved, but the weight of current evidence favors $199M.", "confidence": "confirmed"},
    {"state": "West Virginia", "status": "subawards announced", "source_url": "https://wvpublic.org/story/government/2-4-million-awarded-to-help-w-va-residents-stay-healthy-working/", "event_date": "2026-09-04", "notes": "Second subaward round: ~$2.4M in first implementation awards under the worksite-clinic/employer-based-health initiative (announced as an open solicitation June 24, 2026) — Spotted Owl Healthcare Organization ($1,174,000), CAMC/Vandalia Health ($612,000), Cabell Huntington Foundation ($612,000). Governor's office says more announcements are planned over the next 60 days to distribute the remaining balance of the ~$199M award.", "confidence": "confirmed"},
    {"state": "West Virginia", "status": "subawards announced", "source_url": "https://governor.wv.gov/article/governor-morrisey-announces-855400-award-strengthen-statewide-health-data-infrastructure", "event_date": "2026-09-17", "notes": "Gov. Morrisey announced an $855,400 award to the West Virginia Health Information Network (WVHIN) under the Connected Care Grid initiative, to expand participation in the statewide health information exchange and increase the number of healthcare organizations able to fully exchange information across systems. Connected Care Grid is one of the three programs already in the first $28.56M tranche opened in April 2026, so this names a recipient within that tranche and is NOT added to the cumulative subaward total above (which would double-count it). The governor's page says additional RHTP awards will be announced as implementation continues.", "confidence": "confirmed"},
    {"state": "West Virginia", "status": "subawards announced", "source_url": "https://governor.wv.gov/article/governor-morrisey-announces-24-million-award-ascend-wv-strengthen-healthcare-workforce", "event_date": "2026-09-09", "notes": "BACKFILL (predates the Sept 17 entry above but was not previously captured): $2.4M awarded to Ascend WV (via WVU) for statewide healthcare-worker recruitment and relocation support.", "confidence": "confirmed"},
    {"state": "West Virginia", "status": "subawards announced", "source_url": "https://governor.wv.gov/article/governor-morrisey-announces-award-expand-nursing-education-and-strengthen-west-virginias", "event_date": "2026-09-21", "notes": "$291,403 awarded to the WVU Medicine Center for Nursing Education (Mountain State Care Force initiative) to expand nursing-program capacity by roughly 100 additional students per year, prioritizing rural and Health Professional Shortage Area students.", "confidence": "confirmed"},
    {"state": "West Virginia", "status": "subawards announced", "source_url": "https://governor.wv.gov/article/governor-morrisey-announces-first-provider-productivity-support-fund-award-through-rural", "event_date": "2026-09-22", "notes": "$500,000 awarded to CHANGE, Inc. -- first award under the Provider Productivity Support Fund (one of seven statewide RHTP initiatives), for provider-productivity/care-management/AI tools to reduce administrative burden.", "confidence": "confirmed"},
    {"state": "Kentucky", "status": "RFA issued", "source_url": "https://www.kentuckytoday.com/news/kentuckys-rural-health-transformation-plan-secures-212-9m-in-federal-funding/article_2adc2281-3461-4430-995d-07f6a6973df4.html", "event_date": "2025-12-29", "notes": "5 branded initiatives (PoWERing, Rooted in Health, Crisis to Care, Rapid Response to Recovery, Rural Community Hubs) via \"A3 Team\".", "confidence": "confirmed"},
    {"state": "Kentucky", "status": "RFA issued", "source_url": "https://healthy-ky.org/rch", "event_date": "2026-09-14", "notes": "The Foundation for a Healthy Kentucky (the designated convening partner for KY RHTP) opened a Request for Applications for Rural Community Hub Lead organizations under the Rural Community Hubs for Chronic Care Innovation initiative, covering the first phased-rollout Area Development Districts (Big Sandy, Lake Cumberland, Purchase); total pool $3.5M. No specific Hub Lead has been named or selected yet -- this is subaward-adjacent (an RFA for future subawards), not a subaward itself, so status is not advanced. Reported by Lexington Times (2026-09-14) quoting the Foundation news release. Kentucky first dated development since Dec 29, 2025.", "confidence": "confirmed"},
    {"state": "Ohio", "status": "subawards announced", "source_url": "https://governor.ohio.gov/media/news-and-media/governor-dewine-announces-first-rural-health-transformation-program-award-to-ohio-university-for-10-million", "event_date": "2026-07-01", "notes": "First award: $10M to Ohio University for workforce (\"Health Workforce Ohio\").", "confidence": "confirmed"},
    {"state": "Ohio", "status": "subawards announced", "source_url": "http://www.athensmessenger.com/news/opa-awarded-2m-to-expand-pharmacy-connectivity-improve-rural-health-in-ohio/article_02dd0042-94dc-555d-8438-48c8ab1de1de.html", "event_date": "2026-08-26", "notes": "Second named Ohio RHTP subaward round: $2M to the Ohio Pharmacists Association and $1.15M to the State of Ohio Board of Pharmacy ($3.15M combined) to connect independent/retail pharmacies, FQHCs, and outpatient hospital pharmacies across 73 rural Ohio counties to a health information exchange (OARRS integration). Announced by the DeWine administration; the CMS.gov press release on the same program describes the $2M/$1.15M split by purpose but does not itself name the two organizations -- corroborated here via Athens Messenger and multiple other Ohio outlets (Highland County Press, Xenia Gazette, Fairborn Daily Herald) all naming OPA and the Board of Pharmacy consistently.", "confidence": "confirmed"},
    {"state": "Ohio", "status": "subawards announced", "source_url": "https://www.ohio.edu/news/2026/09/health-workforce-ohio-takes-next-step-strengthen-states-rural-health-care-workforce", "event_date": "2026-09-22", "notes": "Health Workforce Ohio (the existing $10M Ohio University award) opened a sub-solicitation/RFP inviting local organizations to apply for workforce-development subgrants via healthworkforceohio.org. A new detail under the existing award, not a new subaward with its own named recipient/dollar figure -- not counted in the cumulative subaward total.", "confidence": "confirmed"},
    {"state": "Tennessee", "status": "RFA issued", "source_url": "https://www.tn.gov/health/news/2026/5/15/tennessee-to-release-1st-grant-funding-opportunity-of-rural-health-transformation-program.html", "event_date": "2026-05-15", "notes": "Rolling RFAs released weekly through July 10, 2026; 30-day application windows.", "confidence": "confirmed"},
    {"state": "Tennessee", "status": "subawards announced", "source_url": "https://www.tn.gov/health/news/2026/9/3/tennessee-department-of-health-announces-1st-recipients-of-rural-health-transformation-program-grants.html", "event_date": "2026-09-03", "notes": "TDH announced its first round of RHTP awards: 53 projects across 44 rural counties under the Healthy Active Rural Tennessee (HART) initiative (nutrition/fitness/community-support focus, not clinical infrastructure) — 31 awards (58%) to county/municipal governments, 22 (42%) to nonprofits. Full award list published as a downloadable spreadsheet on the TDH site.", "confidence": "confirmed"},
    {"state": "Virginia", "status": "admin structure named", "source_url": "https://dmas.virginia.gov/data-reporting/programs-services/rural-health-transformation/", "event_date": "2026-01-13", "notes": "DMAS hiring core team in early 2026; program branded \"VA Rural Vitality.\" Sparsest official documentation of the 10 — verify further before treating as current.", "confidence": "confirmed"},
    {"state": "Virginia", "status": "subawards announced", "source_url": "https://www.cms.gov/newsroom/press-releases/trump-administration-announces-122-million-expand-healthcare-access-workforce-innovation-across", "event_date": "2026-08-28", "notes": "CMS announced $122M of Virginia's $189.5M RHTP award disbursed, funding remote patient monitoring/virtual care, mobile clinics, maternal care, community paramedicine, allied-health career pathways, and early-stage health-tech scaling. Secondary reporting (Virginia Mercury) names initial grantees: Virginia Hospital and Healthcare Association Foundation, Virginia Foundation for Community College Education, and the Virginia Dept. for Aging and Rehabilitative Services. Next disbursement wave expected by end of October 2026. Skips directly from 'admin structure named' — no RFA-issued milestone was found in current sources.", "confidence": "confirmed"},
    {"state": "North Carolina", "status": "subawards announced", "source_url": "https://www.ncdhhs.gov/divisions/office-rural-health/rural-health-transformation-program", "event_date": "2026-04-01", "notes": "NC ROOTS hubs and Rural Health Infrastructure Fund (RHIF) launched. RHTP Director named (Maggie Woods).", "confidence": "confirmed"},
    {"state": "North Carolina", "status": "subawards announced", "source_url": "https://www.ncdhhs.gov/news/press-releases/2026/06/08/ncdhhs-announces-10-million-ems-workforce-through-nc-rural-health-transformation-program", "event_date": "2026-06-08", "notes": "$10M distributed to 39 local EMS agencies through the NC Office of EMS for Mobile Integrated Health — supports overdose follow-up care, opioid-use-disorder medication delivery in the field, and EMS workforce strengthening.", "confidence": "confirmed"},
    {"state": "North Carolina", "status": "subawards announced", "source_url": "https://www.ncdhhs.gov/news/press-releases/2026/06/24/ncdhhs-ncdit-announce-three-programs-improve-health-care-part-north-carolinas-rural-health", "event_date": "2026-06-24", "notes": "NCDHHS + NC DIT announced 3 digital-health programs under NCRHTP Initiative Six: (1) Rural Health Innovation Fund — $20M/year for 5 years, competitive applications expected to open 'in September 2026' (no specific date given); (2) NC HealthConnex (state HIE) expansion support for rural orgs; (3) Digital Health Literacy Program via NC 211 Digital Navigators, live since July 1, 2026. No new dollar figure beyond the $10M EMS grant above has been disbursed yet under these three programs.", "confidence": "confirmed"},
    {"state": "North Carolina", "status": "subawards announced", "source_url": "https://www.ncdhhs.gov/divisions/office-rural-health/rural-health-transformation-program", "event_date": "2026-09-23", "notes": "The official NCDHHS RHTP page now advertises a Sept. 23 webinar on a $20 million kickstart investment to launch the Rural Health Innovation Fund (RHIF) -- narrows the earlier note that it was expected in September with no specific date, but NCDHHS still has not published an actual application-opening or RFA-release date; funds remain described only as available through a competitive application process. Not a status change.", "confidence": "confirmed"},
    {"state": "Pennsylvania", "status": "subawards announced", "source_url": "https://www.pa.gov/agencies/dhs/programs-services/healthcare/rural-health/rhtp-funding-opportunities", "event_date": "2026-07-27", "notes": "EHR/HIO onboarding payment round opened July 27–Aug 14, 2026; $1.8M across 6 awards.", "confidence": "confirmed"},
    {"state": "Pennsylvania", "status": "subawards announced", "source_url": "https://www.pa.gov/agencies/dhs/programs-services/healthcare/rural-health/rhtp-funding-opportunities", "event_date": "2026-09-02", "notes": "Correction to the entry above: the $1.8M/6-award figure was misattributed to the EHR/HIO round. It actually belongs to a separate FQHC onboarding round (deadline Aug 7, 2026). The EHR/HIO round is a distinct $25M track whose award outcome is not yet confirmed on the official page. A further Rapid Response Stabilization Round 2 ($35M, Aug 17–24) has also opened since the original entry.", "confidence": "confirmed"},
    {"state": "Pennsylvania", "status": "subawards announced", "source_url": "https://www.wellspan.org/articles/2026/07/24/12/49/web---federal-grant---rural-health", "event_date": "2026-07-24", "notes": "UNVERIFIED LEAD: WellSpan Health's own announcement states it received $2.8M from PA DHS's RHTP EHR/HIO round for upgrades at its Chambersburg, Waynesboro, and Evangelical (Lewisburg) hospitals. This would be the first named recipient for the $25M EHR/HIO track, but PA's own DHS page still lists that track's outcome as unconfirmed — this is a recipient-side claim only, not yet corroborated by the state.", "confidence": "unverified"},
    {"state": "Georgia", "status": "subawards announced", "source_url": "https://dch.georgia.gov/announcement/2026-07-16/georgia-issues-30-million-phase-2-great-health-awards-advance-rural", "event_date": "2026-07-16", "notes": "GREAT Health program; Phase 1 ($12.73M, June 8) + Phase 2 ($30.6M, July 16) = $43.3M committed to date.", "confidence": "confirmed"},
    {"state": "Georgia", "status": "subawards announced", "source_url": "https://allongeorgia.com/", "event_date": "2026-08-28", "notes": "UNVERIFIED LEAD: secondary coverage reports a Phase 4 award (~Aug 28, 2026) bringing cumulative commitment to roughly $218M — near-full Year-1 obligation. Could not confirm on dch.georgia.gov directly; status left unchanged pending official confirmation.", "confidence": "unverified"},
    {"state": "Georgia", "status": "subawards announced", "source_url": "https://allongeorgia.com/chattooga-local-news/georgia-reaches-major-milestone-with-all-year-1-great-health-awards-fully-committed", "event_date": "2026-08-27", "notes": "CONFIRMS the entry above: a Georgia DCH press release (relayed with direct quotes by AllOnGeorgia) states all Year 1 GREAT Health awards are now fully committed, totaling $218,862,169.63 — essentially the state's full FY26 award. Phase 4 breakdown: Initiative 1 (Hospital Transformation) $15.635M, Initiative 2 (Continuum of Care) $6.21M, Initiative 3 (Healthcare Access) $10.38M, Initiative 4 (Workforce) $23.6M, Initiative 5 (Technology) $37.5M. Named recipients include Georgia Health Care Association, Emory University, Georgia Hospital Association, Georgia DPH, Georgia DBHDD, Georgia EMS Association, Georgia Board of Healthcare Workforce, and Equifax. Could not locate the underlying dch.georgia.gov press release directly, so this cites the journalism relaying it.", "confidence": "confirmed"},
    {"state": "Alabama", "status": "subawards announced", "source_url": "https://governor.alabama.gov/newsroom/2026/08/governor-ivey-announces-first-grants-in-major-new-rural-healthcare-program-totaling-more-than-144-million/", "event_date": "2026-08-24", "notes": "ARHTP; 138 grants totaling $144M across 5 of 11 planned initiatives, administered by ADECA.", "confidence": "confirmed"},
    {"state": "Alabama", "status": "subawards announced", "source_url": "https://adeca.alabama.gov/alruralhealth/", "event_date": "2026-09-02", "notes": "Correction to the entry above: ADECA's own program page lists 10 total planned initiatives, not 11 — the '5 of 11' figure came from the governor's newsroom post rather than the program's own page. A second set of 5 initiatives is approved but has no announced timeline yet.", "confidence": "confirmed"},
    {"state": "Mississippi", "status": "RFA issued", "source_url": "https://mississippirhtp.com/", "event_date": "2026-04-29", "notes": "RHTP Office established under Governor's Office (director: Richard Grimes); first round drew ~700 applications for ~$82M available.", "confidence": "confirmed"},
    {"state": "Mississippi", "status": "RFA issued", "source_url": "https://www.wlbt.com/2026/08/06/mississippi-rural-health-transformation-program-begins-awarding-grants/", "event_date": "2026-08-06", "notes": "Selection completed for 3 grant programs (Rural Capital Care Gap Closure, Rural Technology Grant, Telehealth Hub Connectivity/Equipment/Education); selected applicants were being contacted to begin sub-award execution. Director Richard Grimes said awards were 'expected by the end of the month' (Aug 2026) with a goal of having all funds obligated by the October federal deadline. As of Sep 7, 2026 no formal named-recipient/dollar announcement has been found, so status is left at RFA issued pending that.", "confidence": "confirmed"},
    {"state": "Mississippi", "status": "subawards announced", "source_url": "https://governorreeves.ms.gov/governor-reeves-announces-167-rural-health-transformation-program-awards-totaling-more-than-104-million/", "event_date": "2026-09-14", "notes": "Gov. Reeves announced 167 awards totaling $104,115,146 — Mississippi's first named subawards, on the governor's own official page: Rural Provider Technology Grant Program (97 awards), Rural Capital Project Care Gap Closure Grant Program (43 awards), and Telehealth Hub Connectivity, Equipment & Education Grant Program (27 awards). Named recipients include Memorial Health System (e.g. $2,980,874 for an electronic oncology workflow), Hattiesburg Clinic ($537,094, ambient AI documentation), and Delta Health Center ($3,000,000, a 24/7 urgent and critical response center in Rosedale). These are only the first three of five Year One grant opportunities; workforce and psychiatric emergency services applications are still under review. Advances Mississippi from 'RFA issued' to 'subawards announced'.", "confidence": "confirmed"},
    {"state": "North Carolina", "status": "funds obligated", "source_url": "https://www.ncdhhs.gov/news/press-releases/2026/11/02/state-launches-new-rural-health-transformation-program-dashboard", "event_date": "2026-11-02", "notes": "NCDHHS release (Nov 2, 2026): \"The state obligated all funds allocated to North Carolina within the first year\" of the program, and launched a public dashboard of Year 1 projects. CMS gave NC an initial $100M for Year 2 \"with additional funding to follow.\" NCDHHS's undated progress page lists ROOTS Hub Leads at $123.5M across six regions and EMS Mobile Integrated Health at $11.2M for 40 agencies (Year 1 only).", "confidence": "confirmed"},
    {"state": "West Virginia", "status": "funds obligated", "source_url": "https://governor.wv.gov/article/governor-morrisey-announces-202-million-new-rural-health-funding-bringing-two-year-total", "event_date": "2026-11-09", "notes": "Governor's release (Nov 9, 2026): WV \"enters the second year having obligated 100 percent of its initial award through 145 signed awards\" before the Oct 30 deadline; Year 2 award $202,081,355 (two-year total $401,557,453.35). Named implementation awards continued through October–November 2026 (e.g., WVU Health, WVU Eye Institute, CAMC, WV Primary Care Association) and are not yet aggregated here.", "confidence": "confirmed"},
    {"state": "West Virginia", "status": "subawards announced", "source_url": "https://governor.wv.gov/article/governor-morrisey-announces-more-32-million-rural-health-transformation-investments", "event_date": "2026-09-30", "notes": "Governor's release (Sept 30, 2026): more than $3.2M in awards through the SmartCare Catalyst Provider Productivity Support Fund and Mountain State Care Force: AI ambient clinical listening at five rural hospitals (Stonewall Jackson Memorial, Mon Health Marion Neighborhood, Preston Memorial, Plateau Medical Center, Webster Memorial), the Mansfield Place TeleHub pilot at Broaddus Hospital, and an additional Vandalia Health staffing award (100+ placements). FLAG: the release prints no per-award amounts, so the $3.2M cannot be itemized.", "confidence": "confirmed"},
    {"state": "West Virginia", "status": "subawards announced", "source_url": "https://governor.wv.gov/article/governor-morrisey-announces-more-34-million-rural-health-transformation-awards-wvu-health", "event_date": "2026-10-19", "notes": "Governor's release (Oct 19, 2026): more than $3.4M to WVU Health System: \"more than $2.5 million\" through Connected Care Grid (a WV-based nurse team supporting patients with diabetes and high blood pressure at home, about 1,200 patients in year one across all 55 counties, with post-discharge enrollment) and $900,000 through Mountain State Care Force (a deployable staff pool for rural and critical access hospitals). FLAG: the Connected Care Grid figure is printed as \"more than $2.5 million,\" not an exact amount.", "confidence": "confirmed"},
    {"state": "West Virginia", "status": "subawards announced", "source_url": "https://governor.wv.gov/article/governor-morrisey-announces-39-million-expand-rural-healthcare-training-and-workforce", "event_date": "2026-10-30", "notes": "Governor's release (Oct 30, 2026): more than $3.9M to Charleston Area Medical Center (itemized $3,930,266): $500,000 and $1,693,946 under Mountain State Care Force (clinical education, simulation and virtual mentorship; Kanawha County advanced-practice fellows, rural telehealth stations, housing and onboarding support) and $1,736,320 under Health to Prosperity (\"Pathways to Success\" return-to-work for chronic conditions). FLAG: the body does not explicitly name the recipient of the $1,693,946 (the header says CAMC), and \"Health to Prosperity\" is not one of the four initiatives named in the Nov 10 release, so initiative names are inconsistent across releases.", "confidence": "confirmed"},
    {"state": "West Virginia", "status": "funds obligated", "source_url": "https://governor.wv.gov/article/governor-morrisey-announces-nearly-17-million-rural-health-transformation-awards-strengthen", "event_date": "2026-11-10", "notes": "Governor's release (Nov 10, 2026): nearly $17M across seven awards (itemized $16,976,480): Marshall University Research Corporation $5,043,333 (nutrition and lifestyle diabetes programs), $4,640,188 (remote patient monitoring for diabetes and hypertension) and $1,753,646 (rural emergency medicine, PA and pharmacy training); West Virginia Primary Care Association $2,795,000 (diabetes management in community health centers, including CGM and remote monitoring); Cabell Huntington Hospital $1,544,313 (care coordination); ROAM West Virginia $700,000 (LPN apprentices for remote monitoring) and $500,000 (in-home foot scanning in Barbour, Braxton and Doddridge counties). FLAG: the release does not assign each award to one initiative.", "confidence": "confirmed"},
    {"state": "Georgia", "status": "subawards announced", "source_url": "https://www.cms.gov/newsroom/press-releases/trump-administration-announces-nearly-219-million-expand-rural-healthcare-workforce-advance", "event_date": "2026-10-23", "notes": "CMS (Oct 23, 2026): \"Georgia has committed its full $219 million in funding\" across the state's 126 rural and partially rural counties. Confirms the Year 1 figure already recorded; no new subaward amount.", "confidence": "confirmed"},
    {"state": "Alabama", "status": "subawards announced", "source_url": "https://governor.alabama.gov/newsroom/2026/10/governor-ivey-announces-additional-alabama-rural-health-transformation-program-grants-totaling-nearly-55-million/", "event_date": "2026-10-01", "notes": "Gov. Ivey (Oct 1, 2026): 34 more grants totaling nearly $55M that \"round out year one\" (largest: Alabama Community College System $20.6M, Alabama School of Healthcare Sciences $7.27M, UAB $3.44M). CMS says the round completes Alabama's initial Year 1 award cycle. The first round was 138 grants (>$144M). No official combined total is stated; local reporting and a congressman cite \"more than $198 million\" across 172 grants.", "confidence": "confirmed"},
    {"state": "Mississippi", "status": "subawards announced", "source_url": "https://www.cms.gov/newsroom/press-releases/trump-administration-announces-32-million-recruit-rural-doctors-train-healthcare-workers-expand", "event_date": "2026-10-21", "notes": "Gov. Reeves/CMS (Oct 21, 2026): 60 more awards — workforce recruitment (20), secondary-ed career outreach (4), preceptor expansion (12), earn-while-you-learn (21), psychiatric emergency services (3) — described as \"$32 million\" (state/congressional figure $32.6M). Summing the itemized WLOX list gives $32,606,496.32; the cumulative $136,721,642 recorded here is that sum added to the Sept 14 round ($104,115,146), not a figure any source states.", "confidence": "confirmed"},
    {"state": "Ohio", "status": "subawards announced", "source_url": "https://www.cms.gov/newsroom/press-releases/trump-administration-announces-92-million-coordinate-rural-hospital-networks-improve-maternal-care", "event_date": "2026-10-16", "notes": "CMS (Oct 16, 2026): $92M for Ohio — $31.4M for coordinated rural care networks/innovation hubs, $30.3M for maternal care, and $30.3M in one-time equipment/facility upgrades at 22 rural hospitals; CMS describes it as one part of Ohio's FY2026 funding. The recorded total adds this to the earlier $13.15M named awards.", "confidence": "confirmed"},
    {"state": "Ohio", "status": "subawards announced", "source_url": "https://spectrumnews1.com/oh/dayton/news/2026/11/03/dewine-announces-over--55-million-for-expanding-healthcare-access-in-rural-ohio", "event_date": "2026-11-03", "notes": "Spectrum News (Nov 3, 2026) reports DeWine announced \"over $55 million\" in RHTP awards: over $18M for OhioSEE, over $17M for OhioDENTAL initiatives, over $20M for 17 new school-based health centers (plus 49 existing centers). \"Over\" amounts are floors and the article does not state the sum, so it is not added to the recorded total.", "confidence": "confirmed"},
    {"state": "Pennsylvania", "status": "subawards announced", "source_url": "https://www.pa.gov/agencies/dhs/programs-services/healthcare/rural-health/rural-health-selected-projects", "event_date": "2026-11-04", "notes": "PA DHS's authorized-projects list (page last modified Nov 4, 2026) names 179 projects; summing its table gives $120,106,760.67 — Rapid Response Round 1 $42.2M (66), Round 2 $25.9M (71), EHR/HIO $1.7M (22), FQHC $1.2M (4), Year One Non-Solicitation $49.1M (16; Indiana University of Pennsylvania $30.2M, University of Pittsburgh $9.4M, Temple $3.3M). The total is our arithmetic on the page's table: the page's own \"Total Awarded to Date\" header still reads $43,000,000, so the two disagree.", "confidence": "confirmed"},
]

# `confidence` is 'confirmed' (direct-fetched from an official .gov page) or
# 'unverified' (secondary source only, or the official page could not be
# fetched directly — kept visible with a caution flag rather than dropped).
DEADLINES = [
    {
        "state": "Tennessee", "title": "Rolling RFA cycle (weekly releases, 30-day windows)",
        "start_date": "2026-05-15", "end_date": "2026-07-10",
        "source_url": "https://www.tn.gov/health/news/2026/5/15/tennessee-to-release-1st-grant-funding-opportunity-of-rural-health-transformation-program.html",
        "notes": "New RFAs release weekly; each carries its own 30-day application window through this closing date.",
        "confidence": "confirmed",
    },
    {
        "state": "Pennsylvania", "title": "EHR/HIO onboarding round ($25M track)",
        "start_date": "2026-07-27", "end_date": "2026-08-14",
        "source_url": "https://www.pa.gov/agencies/dhs/programs-services/healthcare/rural-health/rhtp-funding-opportunities",
        "notes": "Corrected from the original seed note: this window is the separate $25M EHR/HIO track, distinct from the FQHC round below. Award outcome for this track not yet confirmed on the official page.",
        "confidence": "confirmed",
    },
    {
        "state": "Pennsylvania", "title": "FQHC onboarding round",
        "start_date": "2026-08-07", "end_date": None,
        "source_url": "https://www.pa.gov/agencies/dhs/programs-services/healthcare/rural-health/rhtp-funding-opportunities",
        "notes": "$1.8M across 6 awards — this is the round the original seed data's subawards figure actually describes.",
        "confidence": "confirmed",
    },
    {
        "state": "Pennsylvania", "title": "Rapid Response Stabilization, Round 2",
        "start_date": "2026-08-17", "end_date": "2026-08-24",
        "source_url": "https://www.pa.gov/agencies/dhs/programs-services/healthcare/rural-health/rhtp-funding-opportunities",
        "notes": "$35M available, approximately $1M per location.",
        "confidence": "confirmed",
    },
    {
        "state": "Kentucky", "title": "Rural Community Hubs — Chronic Care Innovation RFA",
        "start_date": "2026-06-01", "end_date": None,
        "source_url": "https://ruralhealthplan.ky.gov/Pages/Request_For_Applications.aspx",
        "notes": None, "confidence": "confirmed",
    },
    {
        "state": "Kentucky", "title": "Rooted in Health — Definitive Mobile Dental RFA",
        "start_date": "2026-06-12", "end_date": None,
        "source_url": "https://ruralhealthplan.ky.gov/Pages/Request_For_Applications.aspx",
        "notes": None, "confidence": "confirmed",
    },
    {
        "state": "Kentucky", "title": "Rapid Response to Recovery — CMHC Support / Telebehavioral Health RFA",
        "start_date": "2026-07-06", "end_date": None,
        "source_url": "https://ruralhealthplan.ky.gov/Pages/Request_For_Applications.aspx",
        "notes": None, "confidence": "confirmed",
    },
    {
        "state": "Kentucky", "title": "Community Health Worker Specialized Certificate RFA",
        "start_date": "2026-08-05", "end_date": None,
        "source_url": "https://ruralhealthplan.ky.gov/Pages/Request_For_Applications.aspx",
        "notes": None, "confidence": "confirmed",
    },
    {
        "state": "Virginia", "title": "Digital Productivity Tools grant",
        "start_date": "2026-09-14", "end_date": None,
        "source_url": "https://www.vhcf.org/rural-health/",
        "notes": "Applications due 5:00 PM ET. Anticipated awards $7M–$9M.",
        "confidence": "confirmed",
    },
    {
        "state": "North Carolina", "title": "Mobile Integrated Health Grant",
        "start_date": "2026-05-20", "end_date": None,
        "source_url": "https://www.ncdhhs.gov/divisions/office-rural-health/rural-health-transformation-program",
        "notes": None, "confidence": "confirmed",
    },
    {
        "state": "North Carolina", "title": "NC Minority Diabetes Prevention Program",
        "start_date": "2026-07-17", "end_date": None,
        "source_url": "https://www.ncdhhs.gov/divisions/office-rural-health/rural-health-transformation-program",
        "notes": None, "confidence": "confirmed",
    },
    {
        "state": "North Carolina", "title": "Expanding School Health Centers to Rural Areas",
        "start_date": "2026-07-29", "end_date": "2026-08-12",
        "source_url": "https://www.ncdhhs.gov/divisions/office-rural-health/rural-health-transformation-program",
        "notes": None, "confidence": "confirmed",
    },
    {
        "state": "Alabama", "title": "First 5 initiatives — application deadline",
        "start_date": "2026-08-07", "end_date": None,
        "source_url": "https://adeca.alabama.gov/alruralhealth/",
        "notes": "5:00 PM CT. This round led to the 138 grants / $144M announced August 24, 2026.",
        "confidence": "confirmed",
    },
    {
        "state": "West Virginia", "title": "Rural Health Transformation Program — first application window",
        "start_date": "2026-05-11", "end_date": None,
        "source_url": "https://westvirginiawatch.com/briefs/wv-opens-application-period-for-some-rural-health-transformation-funds/",
        "notes": "Deadline 11:59 PM. Reported by West Virginia Watch; the official page returned an error on direct fetch, so this date could not be confirmed on a primary source. Verify with WV DHHR before relying on it.",
        "confidence": "unverified",
    },
    {
        "state": "Pennsylvania", "title": "Quality Investment Program (QIP)",
        "start_date": "2026-09-01", "end_date": "2026-10-01",
        "source_url": "https://www.pa.gov/agencies/dhs/programs-services/healthcare/rural-health/rhtp-funding-opportunities",
        "notes": "New RHTP round, not previously tracked: ~$2.75M total, awards up to $250,000 per facility ($2,500/licensed bed), 48-100 facilities expected to be funded. Eligible: skilled nursing facilities, personal care homes, assisted living facilities, intermediate care facilities. Deadline 7:00 AM. A secondary, non-.gov source cited a conflicting ~$12M figure for what may be the same or a related long-term-care program; that figure could not be corroborated on an official PA page and should be treated as unresolved.",
        "confidence": "confirmed",
    },
    {
        "state": "Ohio", "title": "Workforce RFP window",
        "start_date": "2026-03-10", "end_date": None,
        "source_url": "https://odh.ohio.gov/know-our-programs/rural-health-transformation-program/rural-health-transformation-program",
        "notes": "Surfaced only via secondary aggregation; the official ODH page did not load on direct fetch (404), so this date is unconfirmed and already in the past regardless.",
        "confidence": "unverified",
    },
    {
        "state": "Mississippi", "title": "EMS Capacity Assessment RFA",
        "start_date": "2026-07-24", "end_date": None,
        "source_url": "https://magnoliatribune.com/",
        "notes": "Reported by Magnolia Tribune (secondary source); not confirmed directly on mississippirhtp.com.",
        "confidence": "unverified",
    },
    {
        "state": "Mississippi", "title": "Psychiatric Emergency Services / Workforce Expansion RFA",
        "start_date": "2026-08-17", "end_date": None,
        "source_url": "https://magnoliatribune.com/",
        "notes": "Reported by Magnolia Tribune (secondary source); not confirmed directly on mississippirhtp.com.",
        "confidence": "unverified",
    },
    {
        "state": "West Virginia", "title": "Deadline to obligate FY26 award",
        "start_date": "2026-10-31", "end_date": None,
        "source_url": "https://wvpress.org/breaking-news/lawmakers-question-progress-of-rural-health-transformation-program/",
        "notes": "Reported consistently across WV Press Association, News and Sentinel, and The Intermountain: state officials are working to obligate the full ~$199M FY26 award by this federal deadline. This is a program-mechanics deadline, not an applicant-facing one.",
        "confidence": "confirmed",
    },
    {"state": "North Carolina", "title": "Rural Health Innovation Fund applications (~$20M/yr for up to 5 yrs; primary care, FQHCs, safety-net providers)", "start_date": "2026-09-30", "end_date": "2026-11-16", "source_url": "https://www.ncdhhs.gov/news/press-releases/2026/09/30/governor-stein-launches-20-million-fund-increase-access-care-rural-north-carolina", "notes": "Due 11:59 p.m. via the NCDIT grant portal. Awards anticipated January 2027; reimbursement-based, projects must be complete by July 30, 2027.", "confidence": "confirmed"},
]

# Third-party commentary — opinion, analysis, and investigative coverage of
# the program from outside the state agencies themselves. Kept on a separate
# page from the sourced facts above: these are outside viewpoints, not
# verified data points, and are labeled by angle so a reader can weigh them
# accordingly.
COMMENTARY = [
    {
        "title": "The rural health transformation program isn't so transformational",
        "source_name": "Bloomberg Opinion", "url": "https://www.bloomberg.com/opinion/articles/2026-04-05/rural-health-transformation-program-isn-t-so-transformational",
        "published_date": "2026-04-05", "state": None, "angle": "opinion",
        "summary": "Argues the program's design — only 15% of funds may directly pay providers — leaves it unable to solve the reimbursement problem driving rural hospital closures.",
    },
    {
        "title": "The Rural Health Transformation Program could fail patients like mine",
        "source_name": "STAT News", "url": "https://www.statnews.com/2026/02/25/rural-health-transformation-program-hospitals-innovation/",
        "published_date": "2026-02-25", "state": None, "angle": "opinion",
        "summary": "A physician's first-person case that the program's emphasis on innovation funding over direct hospital support risks leaving acute-care gaps unaddressed.",
    },
    {
        "title": "$50B Rural Health Transformation Program Needs More Transparency, Groups Say",
        "source_name": "KFF Health News", "url": "https://kffhealthnews.org/rural-health/rural-health-transformation-program-transparency-50-billion-dollars-state-tracking/",
        "published_date": None, "state": None, "angle": "investigative",
        "summary": "Reports that CMS and several states aren't proactively publishing where funds are going, complicating fraud oversight and independent tracking of results — the same gap this tracker is trying to help close.",
    },
    {
        "title": "Marketplace Pulse: Rural Health Transformation Program Will Not Meet the Moment for Rural Healthcare Systems",
        "source_name": "Robert Wood Johnson Foundation", "url": "https://www.rwjf.org/en/insights/our-research/2026/03/marketplace-pulse-rural-health-transformation-program-will-not-meet-the-moment-for-rural-healthcare-systems.html",
        "published_date": "2026-03", "state": None, "angle": "analysis",
        "summary": "A foundation research note arguing the program's total funding and structure fall short of the scale of rural hospital financial distress it aims to address.",
    },
    {
        "title": "Council Post: Why Transformation, Not Funding, Is The Path Forward For Rural Health",
        "source_name": "Forbes Business Council", "url": "https://www.forbes.com/councils/forbesbusinesscouncil/2026/07/10/why-transformation-not-funding-is-the-path-forward-for-rural-health/",
        "published_date": "2026-07-10", "state": None, "angle": "opinion",
        "summary": "An industry-council perspective arguing operational and care-model transformation matters more than the dollar amount of the award itself.",
    },
    {
        "title": "Questions remain on rural health transformation funds' effects on rural hospitals",
        "source_name": "North Carolina Health News", "url": "https://www.northcarolinahealthnews.org/2026/07/26/questions-remain-on-rural-health-transformation-funds-effects-on-rural-hospitals/",
        "published_date": "2026-07-26", "state": "North Carolina", "angle": "analysis",
        "summary": "State-focused reporting on whether NC's ROOTS hubs and RHIF disbursements are reaching hospitals under the most acute financial strain.",
    },
    {
        "title": "Lawmakers question progress of Rural Health Transformation Program",
        "source_name": "WV Press Association", "url": "https://wvpress.org/breaking-news/lawmakers-question-progress-of-rural-health-transformation-program/",
        "published_date": "2026-08", "state": "West Virginia", "angle": "news",
        "summary": "Covers WV legislative interim-committee questions on contract transparency, vendor selection (including a KPMG contract amendment), and the pace of implementation ahead of the Oct 31 obligation deadline.",
    },
    {
        "title": "2026 Rural Health State of the State",
        "source_name": "Chartis", "url": "https://www.chartis.com/insights/2026-rural-health-state-state",
        "published_date": "2026-02-10", "state": None, "angle": "analysis",
        "summary": "Finds more than 40% of rural hospitals operating at a loss and 417 vulnerable to closure, arguing RHTP funding — while unprecedented — won't offset the nearly $140B in expected Medicaid-related losses from the same reconciliation law that created it.",
    },
    {
        "title": "The Rural Health Transformation Program — An Avenue for Promoting Administrative Policies",
        "source_name": "New England Journal of Medicine", "url": "https://www.nejm.org/doi/full/10.1056/NEJMp2515454",
        "published_date": "2026-02-12", "state": None, "angle": "opinion",
        "summary": "A Perspective piece by two health-policy academics (Howard & Shachar) arguing, per its title, that the program's design functions partly as a vehicle for the administration's broader health-policy priorities rather than solely as targeted rural-hospital relief.",
    },
    {
        "title": "Can Rural Health Be Transformed Through a New Federal Program?",
        "source_name": "Commonwealth Fund", "url": "https://www.commonwealthfund.org/blog/2026/can-rural-health-be-transformed-through-new-federal-program",
        "published_date": "2026-03-12", "state": None, "angle": "analysis",
        "summary": "Notes the program's annual-renewal structure and use-of-funds guardrails may discourage states from pursuing longer-term structural changes, since CMS ties continued funding to demonstrated short-term progress.",
    },
    {
        "title": "The Rural Health Transformation Program: trends in projected scores and actual awards",
        "source_name": "Health Affairs Scholar", "url": "https://academic.oup.com/healthaffairsscholar/article/4/6/qxag055/8539632",
        "published_date": "2026-03-24", "state": None, "angle": "investigative",
        "summary": "An academic analysis finding that, after accounting for projected Medicaid-related losses, Republican-leaning states received significantly higher RHTP scores and larger actual FY26 awards than Democratic-leaning states — attributing part of the gap to state-policy factors CMS built into the scoring rubric.",
    },
    {
        "title": "Op-ed: It's the right time for the Rural Health Transformation Program",
        "source_name": "Rep. Dan Newhouse (R-WA), via Washington Times", "url": "https://newhouse.house.gov/media-center/press-releases/op-ed-its-right-time-rural-health-transformation-program",
        "published_date": "2026-06-25", "state": None, "angle": "opinion",
        "summary": "A sitting member of Congress argues the program is a necessary, well-timed federal investment in rural healthcare modernization, citing funding directed to his own district as evidence of practical impact.",
    },
    {
        "title": "Federal Policy Priorities To Strengthen Rural Health and Maximize Rural Health Transformation Program Investments",
        "source_name": "Bipartisan Policy Center", "url": "https://bipartisanpolicy.org/report/federal-policy-priorities-to-strengthen-rural-health-and-maximize-rural-health-transformation-program-investments/",
        "published_date": "2026-08-03", "state": None, "angle": "analysis",
        "summary": "Recommends CMS publish RHTP implementation data via public dashboards, alongside complementary federal action on telehealth flexibility, workforce incentives, and permanent rural hospital payment programs, to help the funding achieve lasting impact.",
    },
    {
        "title": "Critics say Rural Health Transformation Program funds are a Band-Aid that comes with high stakes",
        "source_name": "Kentucky Health News (via Lexington Times)", "url": "https://lexingtonky.news/2026/08/31/critics-say-rural-health-transformation-program-funds-are-a-band-aid-that-comes/",
        "published_date": "2026-08-31", "state": "Kentucky", "angle": "investigative",
        "summary": "Reports that Kentucky's $212.9M award comes with aggressive spending deadlines and clawback risk if benchmarks aren't met, with critics arguing temporary innovation funding can't offset structural damage from Medicaid cuts to rural hospitals.",
    },
    {
        "title": "Rural health is ailing. Is $50 billion enough to heal it?",
        "source_name": "Managed Healthcare Executive", "url": "https://www.managedhealthcareexecutive.com/view/rural-health-is-ailing-is-50-billion-enough-to-heal-it-",
        "published_date": "2026-09-01", "state": None, "angle": "analysis",
        "summary": "Weighs whether $50B is enough given nearly half of rural hospitals are financially distressed, featuring the National Rural Health Association's view that the program funds long-term innovation and was never designed to replace lost Medicaid revenue.",
    },
    {"title": "Trump Administration Delays Awards Slated To Improve Rural America's Health", "source_name": "KFF Health News", "url": "https://kffhealthnews.org/rural-health/rural-health-transformation-program-funding-delays-states-cms/", "published_date": "2026-11-05", "state": None, "angle": "news", "summary": "Reports that CMS missed its Oct. 31 deadline to tell states their second-year allocations, citing an unanticipated administrative requirement, adding to state complaints about tight timelines and heavy reporting demands, and noting that six states reported consultant contracts totaling over $60 million."},
    {"title": "States get another $10B for rural health as far bigger Medicaid cuts loom", "source_name": "Politico (via Yahoo News)", "url": "https://www.yahoo.com/news/politics/articles/states-another-10b-rural-health-215231488.html", "published_date": "2026-11-09", "state": None, "angle": "news", "summary": "Covers the second-year $10B distribution, noting allocations closely mirror Year 1 and still favor small-population states, with experts warning the money is dwarfed by about $137B in projected rural Medicaid cuts."},
    {"title": "Louisiana got $200M to shore up rural health care. Hospitals question how it's being spent.", "source_name": "The Advocate (Baton Rouge)", "url": "https://www.theadvocate.com/baton_rouge/news/louisiana-rural-health-transformation-program/article_12a5789c-ca5d-54b9-ab0b-60bb3489d64b.html", "published_date": "2026-11-06", "state": "Louisiana", "angle": "investigative", "summary": "Reports that Louisiana rural hospitals object to how the state allocated its first-year money, with a hospital coalition estimating only about 15% of awards reached rural hospitals providing frontline care."},
    {"title": "One year into federal funding, rural healthcare transformation is taking shape", "source_name": "Chartis", "url": "https://www.chartis.com/insights/one-year-federal-funding-rural-healthcare-transformation-taking-shape", "published_date": "2026-10-30", "state": None, "angle": "analysis", "summary": "Argues states are starting to deploy first-year funds (under half obligated as of July 31 per the CMS report) and that regional partnerships and hub-and-spoke models look promising, but the program will not offset the 2027 Medicaid cuts and it is too early to judge lasting results."},
    {"title": "Federal Government is Propping up Rural Health with Grants, Knocking it Down with Medicaid Cuts", "source_name": "Georgetown University Center for Children and Families", "url": "https://ccf.georgetown.edu/2026/10/16/federal-government-is-propping-up-rural-health-with-grants-knocking-it-down-with-medicaid-cuts/", "published_date": "2026-10-16", "state": None, "angle": "opinion", "summary": "Argues that although program grants are helping some rural hospitals restart services such as maternity care, roughly $1 trillion in planned Medicaid cuts threatens the steady revenue those services depend on."},
    {"title": "Rural Health Transformation Program: Early Implementation Actions and Monitoring Plans (GAO-27-108853)", "source_name": "U.S. Government Accountability Office", "url": "https://www.gao.gov/products/gao-27-108853", "published_date": "2026-10-06", "state": None, "angle": "analysis", "summary": "An independent oversight review of CMS's early implementation steps and monitoring plans, including audits, site visits and the agency's ability to withhold, reduce or recover state funding for noncompliance."},
    {"title": "Rural Hospital Administrators: The Rural Health Transformation Program Isn't Helping, Yet", "source_name": "The Daily Yonder", "url": "https://dailyyonder.com/rural-hospital-administrators-the-rural-health-transformation-program-isnt-helping-yet/2026/09/29/", "published_date": "2026-09-29", "state": None, "angle": "news", "summary": "Reports rural hospital administrators saying the program has not yet helped their facilities (date taken from the article's URL; the page itself could not be opened for this entry)."},
    {"title": "Feds award $10B to states in second year of rural health grants", "source_name": "Stateline", "url": "https://stateline.org/2026/11/09/feds-award-10b-to-states-in-second-year-of-rural-health-grants/", "published_date": "2026-11-09", "state": None, "angle": "news", "summary": "Reports the second-year $10B in program awards to all 50 states (date taken from the article's URL; the page itself could not be opened for this entry)."},
]

# Editorial, not sourced fact — see ANALYSIS_DISCLAIMER in main.py / the UI.
# Derived from the notes above for comparison purposes; review before relying
# on it for a real application decision.
ANALYSIS = {
    "West Virginia": {
        "pros": [
            "Subawards are already open across three named initiatives (MSCF, HealthTech Appalachia, Connected Care Grid) — a concrete path to funding now, not a future promise.",
            "Multiple parallel tracks mean more than one way in, depending on what an applicant does.",
        ],
        "cons": [
            "The total award figure is disputed ($199M official vs. $233.5M reported elsewhere) — confirm the number before relying on it for planning.",
            "Documentation is split across three initiative-specific pages rather than one central RFA.",
        ],
    },
    "Kentucky": {
        "pros": [
            "Five clearly branded initiatives make it easier to identify which track fits a given applicant.",
            "One of the larger total awards among the 10 states, suggesting room for multiple funded projects.",
        ],
        "cons": [
            "Still pre-award — RFA issued but no subawards announced yet, so expect a longer runway before funds are disbursed.",
        ],
    },
    "Ohio": {
        "pros": [
            "A first award is already made and public — proof the pipeline is moving and a working example to reference in an application.",
        ],
        "cons": [
            "Only $10M of the $202M total has been publicized so far — criteria and scope for future rounds are still thin.",
        ],
    },
    "Tennessee": {
        "pros": [
            "Rolling weekly RFA releases with defined 30-day windows give a predictable application calendar.",
        ],
        "cons": [
            "Because RFAs roll out over months, applicants need to actively monitor for the specific opportunity relevant to them.",
            "No subawards announced yet.",
        ],
    },
    "Virginia": {
        "pros": [
            "Program branding (\"VA Rural Vitality\") and DMAS ownership are established, giving applicants a clear point of contact as the program matures.",
        ],
        "cons": [
            "Sparsest official documentation of the 10 states — no RFA or subaward details published yet.",
            "Smallest total award among the 10 states tracked here.",
        ],
    },
    "North Carolina": {
        "pros": [
            "A named program director and two launched structures (NC ROOTS hubs, RHIF) suggest real operating capacity, not just a funding announcement.",
        ],
        "cons": [
            "No specific subaward dollar figure has been published yet, making it hard to gauge how much of the $213M has actually moved.",
        ],
    },
    "Pennsylvania": {
        "pros": [
            "Multiple concrete rounds have run in quick succession (FQHC, EHR/HIO, and a second Rapid Response Stabilization round) — the program is actively disbursing across several tracks, not just planning.",
        ],
        "cons": [
            "Confirmed disbursement to date ($1.8M FQHC) is small relative to the $193M total, and outcomes for the larger EHR/HIO ($25M) and Rapid Response ($35M) rounds aren't yet confirmed on the official page — most of the program is still unallocated or unconfirmed.",
        ],
    },
    "Georgia": {
        "pros": [
            "Largest total award of the 10 states, plus two funded phases already committed — sustained disbursement, not a one-off.",
        ],
        "cons": [
            "$43.3M committed is still a small fraction of the $218.9M total — most capacity remains undecided.",
        ],
    },
    "Alabama": {
        "pros": [
            "By far the most subaward activity of the 10 states — 138 grants already made, the strongest evidence that money is reaching recipients.",
            "5 of 10 planned initiatives are already open, with a second set of 5 already approved.",
        ],
        "cons": [
            "The second set of 5 initiatives has no announced timeline yet, so applicants outside the first 5 tracks have no visibility.",
        ],
    },
    "Mississippi": {
        "pros": [
            "High first-round application volume (~700 applications) signals strong demand and an active applicant community to learn from.",
        ],
        "cons": [
            "That same demand (~700 applications for ~$82M) means steep competition — worth sizing expectations accordingly.",
            "No subawards announced yet.",
        ],
    },
}

# Program overview per state — emphasis/applicant_profile are a brief summary
# derived from the sourced notes/timeline above (not a direct quote from the
# state), so treat them like the ANALYSIS section: informative, not official.
# Pillars are the actual named initiative/track titles as they appear in the
# sources — those are facts, not summary. contact_email is left null and
# contact_note explains why whenever a state hasn't published one; never
# guessed or constructed from a name/agency.
STATE_OVERVIEW = {
    "West Virginia": {
        "emphasis": "Funds are moving through a series of separate, initiative-specific rounds rather than one central RFA — three more named awards landed in September (workforce recruitment, nursing education, and the first Provider Productivity Support Fund grant).",
        "applicant_profile": "Not detailed beyond the initiative names in current sources.",
        "contact_name": None,
        "contact_email": None,
        "contact_note": "No public contact email found in sourced materials.",
        "updated_at": "2026-11-10",
    },
    "Kentucky": {
        "emphasis": "Five branded initiatives are administered together under a single coordinating body (\"A3 Team\"), with RFAs released per initiative; the Foundation for a Healthy Kentucky opened its first Hub Lead RFA in September, Kentucky's first dated development since December 2025.",
        "applicant_profile": "Tracks published so far span chronic care innovation, mobile dental services, telebehavioral health/CMHC support, and community health worker certification — suggesting eligibility spans clinical, community, and workforce-training organizations.",
        "contact_name": None,
        "contact_email": None,
        "contact_note": "No public contact email found in sourced materials.",
        "updated_at": "2026-09-29",
    },
    "Ohio": {
        "emphasis": "Workforce development was the first priority funded, ahead of other possible tracks; a second named round (rural pharmacy connectivity, $3.15M) has since been confirmed.",
        "applicant_profile": "Awards so far have gone to a university (workforce programming) and pharmacy-sector organizations (health information exchange connectivity), suggesting eligibility spans higher education, workforce training, and pharmacy/HIE infrastructure.",
        "contact_name": None,
        "contact_email": None,
        "contact_note": "No public contact email found in sourced materials.",
        "updated_at": "2026-11-10",
    },
    "Tennessee": {
        "emphasis": "Uses a rolling, recurring RFA cycle rather than a single funding round; its first subaward round has now been announced (53 projects, 44 counties) under the branded Healthy Active Rural Tennessee initiative.",
        "applicant_profile": "First round funded county/municipal governments (58%) and nonprofits (42%) for community nutrition, fitness, and support programs — not clinical infrastructure.",
        "contact_name": None,
        "contact_email": None,
        "contact_note": "No public contact email found in sourced materials.",
        "updated_at": "2026-09-08",
    },
    "Virginia": {
        "emphasis": "Program branded \"VA Rural Vitality\"; a first disbursement wave ($122M of the $189.5M award) has now been confirmed by CMS, with a second wave expected by end of October 2026.",
        "applicant_profile": "Named initial grantees include the Virginia Hospital and Healthcare Association Foundation (remote patient monitoring, rural residencies), the Virginia Foundation for Community College Education (workforce growth), and the Virginia Dept. for Aging and Rehabilitative Services.",
        "contact_name": None,
        "contact_email": None,
        "contact_note": "No public contact email found in sourced materials.",
        "updated_at": "2026-09-08",
    },
    "North Carolina": {
        "emphasis": "Combines standing regional infrastructure (hubs, an infrastructure fund) with targeted, topic-specific grant rounds; a confirmed $10M EMS grant plus three new digital-health programs have since launched.",
        "applicant_profile": "Published rounds span EMS/mobile integrated health providers, diabetes-prevention programs, school-based health centers, and (newly) digital-health/HIE and health-literacy initiatives — a broad, multi-track eligibility pool.",
        "contact_name": "Maggie Woods (RHTP Director)",
        "contact_email": None,
        "contact_note": "A director is named publicly; no direct email address has been published in sourced materials.",
        "updated_at": "2026-11-10",
    },
    "Pennsylvania": {
        "emphasis": "Runs multiple narrow, sequential funding rounds, each scoped to a specific technology or service track rather than one broad RFA — a new Quality Investment Program round (long-term-care facilities, ~$2.75M) opened Sept 1, 2026.",
        "applicant_profile": "Tracks published so far target FQHCs, health information organizations (HIOs), facilities eligible for stabilization funding, and — newly — skilled nursing/personal care/assisted living/intermediate care facilities under the Quality Investment Program.",
        "contact_name": None,
        "contact_email": None,
        "contact_note": "No public contact email found in sourced materials.",
        "updated_at": "2026-11-10",
    },
    "Georgia": {
        "emphasis": "Disburses under a single branded program (GREAT Health) in sequential phases; as of Phase 4, all Year 1 funds ($218.9M) are now fully committed.",
        "applicant_profile": "Named recipients across the 4 phases include Georgia Health Care Association, Emory University, Georgia Hospital Association, Georgia DPH, Georgia DBHDD, Georgia EMS Association, Georgia Board of Healthcare Workforce, and Equifax.",
        "contact_name": None,
        "contact_email": None,
        "contact_note": "No public contact email found in sourced materials.",
        "updated_at": "2026-11-10",
    },
    "Alabama": {
        "emphasis": "Runs the broadest initiative slate of the 10 states tracked here — 10 planned initiatives total, with the first 5 already open and a second set of 5 approved.",
        "applicant_profile": "Not detailed in current sources beyond the initiative count.",
        "contact_name": None,
        "contact_email": None,
        "contact_note": "No public contact email found in sourced materials.",
        "updated_at": "2026-11-10",
    },
    "Mississippi": {
        "emphasis": "Centralized under a dedicated RHTP Office reporting to the Governor's Office, rather than an existing health-agency division; its first 167 awards ($104.1M) were announced Sept 14, 2026 across the first three of five Year One grant programs.",
        "applicant_profile": "First awards went to hospitals, health systems, and clinics for technology upgrades, capital projects, and telehealth hubs; workforce and psychiatric emergency services applications are still under review, suggesting broad eligibility across rural EMS and behavioral health providers.",
        "contact_name": "Richard Grimes (RHTP Office Director)",
        "contact_email": None,
        "contact_note": "A director is named publicly; no direct email address has been published in sourced materials.",
        "updated_at": "2026-11-10",
    },
}

# Each pillar is (name, description) — description is None where current
# sources name the pillar but don't explain what it specifically funds; a
# bare name is displayed rather than a guessed description.
STATE_PILLARS = {
    "West Virginia": [
        ("MSCF", "Part of WV's first $28.56M funding tranche (April 2026); specific scope not detailed in current sources."),
        ("HealthTech Appalachia", "Part of WV's first $28.56M funding tranche (April 2026); specific scope not detailed in current sources."),
        ("Connected Care Grid", "Part of WV's first $28.56M funding tranche (April 2026); specific scope not detailed in current sources."),
        ("Health to Prosperity (worksite clinics)", "WV's worksite-clinic / employer-based-health initiative — its second subaward round, which made first awards in September 2026 (Spotted Owl Healthcare Organization, CAMC/Vandalia Health, Cabell Huntington Foundation)."),
    ],
    "Kentucky": [
        ("PoWERing", None), ("Rooted in Health", None), ("Crisis to Care", None),
        ("Rapid Response to Recovery", None), ("Rural Community Hubs", None),
    ],
    "Ohio": [("Health Workforce Ohio", "Ohio's first RHTP award ($10M, July 2026) went to Ohio University to fund this workforce program.")],
    "Tennessee": [],
    "Virginia": [("Digital Productivity Tools", None)],
    "North Carolina": [
        ("NC ROOTS hubs", "Regional hub infrastructure launched April 2026; specific hub-level activity not yet itemized in current sources."),
        ("Rural Health Infrastructure Fund (RHIF)", "Launched alongside NC ROOTS hubs in April 2026; RHIF-specific disbursements not yet itemized in current sources."),
        ("Mobile Integrated Health", "Funded by NC's first subaward: $10M to 39 local EMS agencies (June 2026) for overdose follow-up care, opioid-use-disorder medication delivery, and EMS workforce support."),
        ("NC Minority Diabetes Prevention", None),
        ("School Health Centers expansion", None),
    ],
    "Pennsylvania": [
        ("FQHC onboarding", "A separate onboarding round for Federally Qualified Health Centers: $1.8M across 6 awards (deadline Aug 7, 2026) — initially misattributed to the EHR/HIO round below in an earlier entry, corrected September 2026."),
        ("EHR/HIO onboarding", "A distinct $25M track for electronic health record / health information organization onboarding (window closed Aug 14, 2026); WellSpan Health claims $2.8M received for three hospitals, but PA's own DHS page still lists this track's outcome as unconfirmed."),
        ("Rapid Response Stabilization", "A facility-stabilization funding track; a second round ($35M) opened Aug 17–24, 2026."),
    ],
    "Georgia": [
        ("GREAT Health — Phase 1", "$12.73M committed June 8, 2026 — the first phase of Georgia's sequential GREAT Health disbursement program."),
        ("GREAT Health — Phase 2", "$30.6M committed July 16, 2026, bringing GREAT Health's cumulative total to $43.3M at that point (later phases brought Year 1 to full commitment)."),
    ],
    "Alabama": [("ARHTP (5 of 10 initiatives open)", "Alabama's umbrella RHTP program: 138 grants totaling $144M have been made across the first 5 of 10 planned initiatives, administered by ADECA. A second set of 5 initiatives is approved but has no announced timeline yet.")],
    "Mississippi": [
        ("EMS Capacity Assessment (unverified lead)", None),
        ("Psychiatric Emergency Services / Workforce Expansion (unverified lead)", None),
    ],
}

# One entry per MATERIAL change made to a state's overview/pillars/analysis/
# award figures after initial publication (a number correction, a contact
# appearing, a pillar list changing) — not for copy-editing. Empty at launch
# since there's no prior version to have changed from yet; add an entry here
# (and bump that state's "updated_at" in STATE_OVERVIEW) whenever a real
# future edit qualifies. See README for the full policy.
STATE_CHANGELOG = [
    {"state": "Hawaii", "changed_at": "2026-09-07", "summary": "Status advanced from 'admin structure named' to 'subawards announced': $58M announced Sep 1, 2026 ($45M UH medical-school workforce program + $13M ambulances/emergency comms), ending an 8-month stall."},
    {"state": "Delaware", "changed_at": "2026-09-07", "summary": "Status advanced from 'RFA issued' to 'subawards announced': Thomas Jefferson University selected to establish Delaware's first medical school."},
    {"state": "West Virginia", "changed_at": "2026-09-07", "summary": "Second subaward round announced: ~$2.4M in first implementation awards for worksite clinics, to 3 named organizations. Cumulative subawards now ~$31.0M."},
    {"state": "Tennessee", "changed_at": "2026-09-08", "summary": "Status advanced from 'RFA issued' to 'subawards announced': first round of HART awards announced, 53 projects across 44 rural counties."},
    {"state": "Virginia", "changed_at": "2026-09-08", "summary": "Status advanced from 'admin structure named' to 'subawards announced': CMS confirmed $122M disbursed of the $189.5M award."},
    {"state": "Georgia", "changed_at": "2026-09-08", "summary": "Subaward total corrected/updated from ~$43.3M to $218.86M: all Year 1 GREAT Health awards now fully committed across 4 phases."},
    {"state": "North Carolina", "changed_at": "2026-09-08", "summary": "First subaward dollar figure recorded: $10M to 39 EMS agencies for Mobile Integrated Health, plus three new digital-health programs launched."},
    {"state": "Indiana", "changed_at": "2026-09-08", "summary": "Status advanced from 'RFA issued' to 'subawards announced': $13.1M GROW Regional Grant to South Central Indiana (Region 7), reportedly completing all 8 regions."},
    {"state": "Louisiana", "changed_at": "2026-09-08", "summary": "Status advanced from 'RFA issued' to 'subawards announced': first named recipient, University of Louisiana Monroe, $2.1M."},
    {"state": "Nevada", "changed_at": "2026-09-08", "summary": "Subaward total updated from $36M to $86M: a second $50M workforce round (residencies, apprenticeships, provider recruitment) confirmed."},
    {"state": "New Hampshire", "changed_at": "2026-09-08", "summary": "Subaward total updated from $132.6M to $154.2M: the 5th and final GO-NORTH hub grant (mental health, $21.6M) confirmed approved."},
    {"state": "New York", "changed_at": "2026-09-08", "summary": "Status advanced from 'RFA issued' to 'subawards announced': $76.2M announced across 90 RCHI awards to 56 organizations."},
    {"state": "Oklahoma", "changed_at": "2026-09-08", "summary": "First subaward dollar figure recorded: ~$3.85M across 75+ named Community-Led Wellness Hub microgrant recipients."},
    {"state": "Connecticut", "changed_at": "2026-09-08", "summary": "Status corrected from 'admin structure named' to 'RFA issued': an earlier May 2026 NOFO (Rural Health Transformation IT Program) was found predating the previously-recorded event."},
    {"state": "Vermont", "changed_at": "2026-09-13", "summary": "Status advanced from 'RFA issued' to 'subawards announced': first subaward round, $11.7M ($9M tuition benefits + $2.7M nursing homes/LNA training)."},
    {"state": "Rhode Island", "changed_at": "2026-09-13", "summary": "Status advanced from 'RFA issued' to 'subawards announced': first subaward, $5.48M for healthcare CTE pathways at 14 schools."},
    {"state": "Idaho", "changed_at": "2026-09-13", "summary": "Status advanced from 'RFA issued' to 'subawards announced': first named recipient, Comagine Health (dollar amount undisclosed)."},
    {"state": "Alaska", "changed_at": "2026-09-13", "summary": "Subaward total updated from ~$160M to ~$207M: a 5th rolling round ($25.8M/32 projects) confirmed."},
    {"state": "Indiana", "changed_at": "2026-09-13", "summary": "Subaward total updated from $13.1M to $112.4M: all 8 GROW regional coalitions now itemized."},
    {"state": "Louisiana", "changed_at": "2026-09-13", "summary": "Subaward total updated from $2.1M to $4.2M: a second named recipient, University of Louisiana Lafayette, confirmed."},
    {"state": "Pennsylvania", "changed_at": "2026-09-13", "summary": "New funding round added: the Quality Investment Program (~$2.75M for long-term-care facilities), open Sept 1 - Oct 1, 2026."},
    {"state": "South Carolina", "changed_at": "2026-09-21", "summary": "Status advanced from 'RFA issued' to 'subawards announced': 228 grants totaling $167.3M announced Sept 15 across 4 of 5 initiatives."},
    {"state": "Mississippi", "changed_at": "2026-09-21", "summary": "Status advanced from 'RFA issued' to 'subawards announced': 167 awards totaling $104.1M announced Sept 14 across the first 3 of 5 Year One programs."},
    {"state": "Connecticut", "changed_at": "2026-09-21", "summary": "Status advanced from 'RFA issued' to 'subawards announced': $46M awarded to four rural hospitals on Sept 16."},
    {"state": "Kansas", "changed_at": "2026-09-21", "summary": "Subaward total updated from $79.1M to ~$96.1M: a $16M Emerging Technology round (14 providers) announced Sept 14, plus the $1.0M Aug round now included in the cumulative figure."},
    {"state": "Colorado", "changed_at": "2026-09-29", "summary": "Status advanced from 'RFA issued' to 'subawards announced': $169.6M announced Sept 28 to 91 applicants across 52 rural/frontier counties."},
    {"state": "Missouri", "changed_at": "2026-09-29", "summary": "Status advanced from 'admin structure named' to 'subawards announced': $45.6M in named awards confirmed Sept 22, ending the months-long gap with no dollar figures."},
    {"state": "Montana", "changed_at": "2026-09-29", "summary": "Status advanced from 'RFA issued' to 'subawards announced': first subaward, $8.7M to 78 EMS agencies statewide."},
    {"state": "Texas", "changed_at": "2026-09-29", "summary": "Status advanced from 'RFA issued' to 'subawards announced': first named subaward round, $51M to 68 rural hospital districts."},
    {"state": "Delaware", "changed_at": "2026-09-29", "summary": "First subaward dollar figure recorded: nearly $23M to 3 FQHCs, announced Sept 24."},
    {"state": "Arkansas", "changed_at": "2026-09-29", "summary": "Subaward total updated from $149.3M to ~$203.9M: a second round, $54.6M across 54 projects, announced Sept 24."},
    {"state": "Alaska", "changed_at": "2026-09-29", "summary": "Subaward total updated from ~$207M to ~$242.6M across 250 projects; ~$29.4M of the award remains."},
    {"state": "Michigan", "changed_at": "2026-09-29", "summary": "An additional $25M in tech/telehealth funding confirmed via CMS (Sept 4); no single aggregate total is stated by the state."},
    {"state": "West Virginia", "changed_at": "2026-09-29", "summary": "Subaward total updated from ~$31.0M to ~$34.1M across 3 new named awards (Ascend WV, WVU nursing education, CHANGE Inc.)."},
    {"state": "Ohio", "changed_at": "2026-09-29", "summary": "Subaward total updated from $10M to $13.15M: a second named round, $3.15M for rural pharmacy connectivity."},
    {"state": "Nevada", "changed_at": "2026-09-29", "summary": "Subaward total updated from $86M to $112.9M: a third round ($26.9M) confirmed via the state's own press release, which also surfaces (but does not reconcile) a larger ~$150M aggregate claim."},
    {"state": "Kentucky", "changed_at": "2026-09-29", "summary": "First dated development since Dec 2025: an RFA opened for Rural Community Hub Lead organizations ($3.5M pool). Status remains 'RFA issued' — this is not yet a subaward."},
    {"state": "Minnesota", "changed_at": "2026-10-01", "summary": "Status advanced from 'RFA issued' to 'subawards announced': an official MDH document (Sept 17) names Stratis Health, $883,371, for an HIT technical-assistance contract."},
    {"state": "Iowa", "changed_at": "2026-11-10", "summary": "Status advanced to 'funds obligated': Iowa HHS reports its full $209.04M first-year award is obligated (Oct 9)."},
    {"state": "North Carolina", "changed_at": "2026-11-10", "summary": "Status advanced to 'funds obligated' (Nov 2). Subaward total updated from $10M to $134.7M: ROOTS hub leads ($123.5M) plus EMS Mobile Integrated Health ($11.2M), per NCDHHS."},
    {"state": "North Dakota", "changed_at": "2026-11-10", "summary": "Status advanced to 'funds obligated': HHS reports all ~$199M of Year 1 obligated; Year 2 award announced at $206.4M."},
    {"state": "Vermont", "changed_at": "2026-11-10", "summary": "Status advanced to 'funds obligated' (Oct 30). Subaward total updated from $11.7M to $182.2M of executed agreements (state list, Nov 6)."},
    {"state": "West Virginia", "changed_at": "2026-11-10", "summary": "Status advanced to 'funds obligated': 100% of $199.5M obligated through 145 signed awards (governor, Nov 9); new named awards continued through Nov 10."},
    {"state": "West Virginia", "changed_at": "2026-11-10", "summary": "Named awards since Sept 30 added to the timeline from the governor's releases (Oct 19 WVU Health >$3.4M; Oct 30 CAMC $3.93M; Nov 10 seven awards, $16.98M, incl. Marshall University Research Corp. $4.64M RPM). Not added to the subaward total: possible overlap with earlier tranches."},
    {"state": "Washington", "changed_at": "2026-11-10", "summary": "Status advanced from 'RFA issued' to 'funds obligated': HCA reports 100% of the ~$181M Year 1 award obligated across 144 contracts; the Rural Collaborative's $5.43M share is now confirmed."},
    {"state": "Pennsylvania", "changed_at": "2026-11-10", "summary": "Subaward total updated from $1.8M to $120.1M: PA DHS's authorized-projects list now names 179 projects (page header still shows an outdated $43M)."},
    {"state": "New Mexico", "changed_at": "2026-11-10", "summary": "Status advanced from 'RFA issued' to 'subawards announced': six Healthy Horizons regional hub allocations totaling up to $74.06M (Sept 18)."},
    {"state": "Massachusetts", "changed_at": "2026-11-10", "summary": "Status advanced from 'admin structure named' to 'RFA issued': EOHHS opened an RFA for rural hospital capital (up to $2.5M each for six named hospitals); applications closed Oct 26."},
    {"state": "Ohio", "changed_at": "2026-11-10", "summary": "Subaward total updated from $13.15M to $105.15M after CMS announced $92M (networks, maternal care, hospital upgrades); a further 'over $55M' was announced Nov 2."},
    {"state": "Texas", "changed_at": "2026-11-10", "summary": "Subaward total updated from $51M to ~$224M across three more Rural Texas Strong rounds ($78M, $8M, $87M) announced by CMS in October."},
    {"state": "South Dakota", "changed_at": "2026-11-10", "summary": "Subaward total updated from $121.5M to ~$141.7M: $13M behavioral health (Sept 24) and $7.2M EMS (Oct 2) rounds added."},
    {"state": "Maryland", "changed_at": "2026-11-10", "summary": "Subaward total updated from $80M to $96.4M: $16.4M in MD Labor workforce awards announced Oct 14 (the state's own award tables list $13.97M)."},
    {"state": "Mississippi", "changed_at": "2026-11-10", "summary": "Subaward total updated from $104.1M to ~$136.7M: 60 more awards announced Oct 21 (sum of itemized awards)."},
    {"state": "Missouri", "changed_at": "2026-11-10", "summary": "Subaward total updated from $45.6M to $85.3M: CMS announced $39.7M for 26 rural providers on Oct 30."},
    {"state": "Montana", "changed_at": "2026-11-10", "summary": "Subaward total updated from $8.7M to $12.33M: $3.63M for 17 EMS agencies announced Oct 16."},
    {"state": "Alabama", "changed_at": "2026-11-10", "summary": "Subaward total updated from $144M to more than $198M: a second round of 34 grants (~$55M) completes Year 1 (Oct 1)."},
    {"state": "Michigan", "changed_at": "2026-11-10", "summary": "First aggregate subaward figure recorded: $124.6M allocated and CMS-approved for 236 subrecipients per MDHHS testimony; $48.4M remains to allocate."},
    {"state": "Minnesota", "changed_at": "2026-11-10", "summary": "Subaward total updated from $0.88M to $12.5M: MDH states $12.5M has been awarded to named sole-source/competitive recipients; formula allocations still pending."},
    {"state": "Oklahoma", "changed_at": "2026-11-10", "summary": "Subaward total updated from $3.85M to at least $58.45M after OSDH's Q3 report itemized $39.6M (20 recipients) and $15M (15 recipients) awards."},
    {"state": "Florida", "changed_at": "2026-11-10", "summary": "Subaward total updated from $188M to $193.7M per CMS (45 organizations); the $5.7M difference from the state's figure is unexplained."},
    {"state": "California", "changed_at": "2026-11-10", "summary": "First named subrecipients: $166.72M recommended to 108 organizations across 45 counties (tentative); CMS says California has committed its full FY2026 funding."},
    {"state": "Idaho", "changed_at": "2026-11-10", "summary": "100+ subgrants (~$180M) announced Oct 28 with named recipients; CMS says Idaho has committed its full $186M. No exact aggregate published."},
    {"state": "Alaska", "changed_at": "2026-11-10", "summary": "Year 1 cycle complete: just under $249M awarded to 254 projects (Oct 22); recorded total will update when an exact figure is published."},
    {"state": "Wyoming", "changed_at": "2026-11-10", "summary": "CMS says Wyoming has committed its full $205M FY2026 funding (Oct 23); no recipients named."},
    {"state": "Georgia", "changed_at": "2026-11-10", "summary": "CMS confirms Georgia has committed its full $219M FY2026 funding (Oct 23)."},
    {"state": "Kansas", "changed_at": "2026-11-10", "summary": "Year 2 applications open for the $44M Regional Partnership and $11M Capital Investment programs; due Nov 13."},
    {"state": "Nebraska", "changed_at": "2026-11-10", "summary": "CMS announced more than $177M for Nebraska (Oct 13) without naming recipients; no aggregate recorded."},
    {"state": "Louisiana", "changed_at": "2026-11-10", "summary": "CMS announced $37.7M for the workforce initiative (Oct 9); no recipients named, so the $4.2M named-award total is unchanged."},
    {"state": "New Hampshire", "changed_at": "2026-11-10", "summary": "CMS announced $11M+ for rural EMS and Mobile Integrated Health (Oct 16); not added to the $154.2M hub total."},
]

# Federal-level (not state-specific) statutory/programmatic milestones for the
# Rural Health Transformation Program itself — the authorizing law, CMS's
# Notice of Funding Opportunity, application/award dates, the funds-obligation
# deadline, and reporting cadence. Same sourcing discipline as everything else
# here: every entry cites a source_url, and anything not confirmed on an
# official .gov primary source is marked "unverified" rather than stated as
# settled fact. category is one of: statute, application, award, obligation,
# reporting, other.
FEDERAL_MILESTONES = [
    {
        "title": "Rural Health Transformation Program established",
        "category": "statute",
        "start_date": "2025-07-04",
        "end_date": None,
        "source_url": "https://apply07.grants.gov/apply/opportunities/instructions/PKG00291485-instructions.pdf",
        "notes": (
            "Created by Section 71401 of Public Law 119-21 (the July 2025 reconciliation act), codified at "
            "42 U.S.C. § 1397ee(h). Establishes $50B over five budget periods, $10B available each, aligned to "
            "FY2026–FY2030. Per the NOFO: \"Baseline funding: We will distribute $25 billion equally among all "
            "approved States... Workload funding: We will distribute the other $25 billion based on the content "
            "and quality of your application and rural factors.\" No more than 10% of a state's allotment for a "
            "budget period may go to administrative costs (statutory)."
        ),
        "confidence": "confirmed",
    },
    {
        "title": "CMS Notice of Funding Opportunity (NOFO) released",
        "category": "application",
        "start_date": "2025-09-15",
        "end_date": None,
        "source_url": "https://www.cms.gov/newsroom/press-releases/cms-launches-landmark-50-billion-rural-health-transformation-program",
        "notes": "CMS opens the RHT Program application window (Opportunity CMS-RHT-26-001).",
        "confidence": "confirmed",
    },
    {
        "title": "Optional Letter of Intent deadline",
        "category": "application",
        "start_date": "2025-09-30",
        "end_date": None,
        "source_url": "https://apply07.grants.gov/apply/opportunities/instructions/PKG00291485-instructions.pdf",
        "notes": "Non-binding letter of intent, due 11:59pm ET, emailed to MAHARural@cms.hhs.gov. Not required to apply.",
        "confidence": "confirmed",
    },
    {
        "title": "State application deadline",
        "category": "application",
        "start_date": "2025-11-05",
        "end_date": None,
        "source_url": "https://www.cms.gov/newsroom/press-releases/all-50-states-seek-transform-rural-health-cms",
        "notes": "Full application due 11:59pm ET. All 50 states applied. One application period covers the entire five-year program — no separate planning-grant round.",
        "confidence": "confirmed",
    },
    {
        "title": "FY2026 awards announced to all 50 states",
        "category": "award",
        "start_date": "2025-12-29",
        "end_date": None,
        "source_url": "https://www.cms.gov/newsroom/press-releases/cms-announces-50-billion-awards-strengthen-rural-health-all-50-states",
        "notes": (
            "CMS's NOFO listed an expected award date of December 31, 2025; awards were announced two days "
            "early. First-year awards averaged ~$200M, ranging $147M–$281M per state."
        ),
        "confidence": "confirmed",
    },
    {
        "title": "Budget resubmission deadline",
        "category": "reporting",
        "start_date": "2026-01-30",
        "end_date": None,
        "source_url": "https://kffhealthnews.org/news/article/rural-health-transformation-state-distribution-technical-scores-variation-deadlines/",
        "notes": (
            "KFF Health News, citing the standard Notice of Award: \"States have until Jan. 30 to resubmit "
            "their budgets, and CMS then has 30 days to respond.\" Sourced from CMS's award-notice terms via "
            "KFF's reporting, not the NOFO document itself."
        ),
        "confidence": "confirmed",
    },
    {
        "title": "Annual reporting requirement",
        "category": "reporting",
        "start_date": "2025-12-29",
        "end_date": None,
        "source_url": "https://apply07.grants.gov/apply/opportunities/instructions/PKG00291485-instructions.pdf",
        "notes": (
            "Per the NOFO: recipients submit an annual non-competing continuation (NCC) application and an "
            "annual progress report to receive funding for each subsequent budget period, plus standard federal "
            "financial/FFATA reporting. The NOFO does not specify a separate quarterly reporting cadence — only "
            "annual reporting is stated explicitly."
        ),
        "confidence": "confirmed",
    },
    {
        "title": "Budget Period 1 ends / Budget Period 2 begins (approximate)",
        "category": "obligation",
        "start_date": "2026-10-31",
        "end_date": None,
        "source_url": "https://apply07.grants.gov/apply/opportunities/instructions/PKG00291485-instructions.pdf",
        "notes": (
            "Not a literal CMS-stated date — flagged unverified because it's our own calculation. The NOFO "
            "states budget periods run \"10 months for the first budget period and 12 months for each "
            "subsequent budget period,\" starting from the ~Dec 31, 2025 award date; 10 months out lands here. "
            "CMS does not spell out the exact day itself, so treat this as an approximate marker of when Year 2 "
            "scoring/funding activity begins, not a hard deadline."
        ),
        "confidence": "unverified",
    },
    {
        "title": "CMS announces Year 2 (FY2027) awards to all 50 states",
        "category": "award",
        "start_date": "2026-11-09",
        "end_date": None,
        "source_url": "https://www.cms.gov/newsroom/press-releases/trump-administration-announces-10-billion-second-year-rural-health-transformation-awards-all-50",
        "notes": (
            "CMS announced $10 billion in FY2027 (Year 2) awards with a per-state table, nine days after its Oct 31 target; "
            "CMS cited an additional administrative process requirement for the delay. Per the CMS fact sheet, half of each "
            "year's funding is baseline ($100M per state) and half is allocated on workload factors; states must obligate funds "
            "within the applicable budget period, all funds must be expended by Sept 30, 2032 or returned to Treasury, and more "
            "detailed quarterly reporting begins in November 2026. This tracker's award figures remain Year 1 (FY2026) amounts; "
            "Year 2 amounts are in CMS's table."
        ),
        "confidence": "confirmed",
    },
    {
        "title": "Budget Period 1 ends — Year 1 funds must be obligated (Oct 30, 2026)",
        "category": "obligation",
        "start_date": "2026-10-30",
        "end_date": None,
        "source_url": "https://www.pa.gov/content/dam/copapwp-pagov/en/dhs/documents/rural-health/2026-03-31-webinar/2026-03-30-rhtp-year-1-overview-slides.pdf",
        "notes": "Pennsylvania DHS's RHTP webinar slides (2026-03-30) list Oct 30, 2026 as the date Year 1 funds must be obligated, one day earlier than the approximate Oct 31 date above (which was our own calculation). Read directly from the slide text. Relayed by a state agency from its Notice of Award terms rather than from a CMS page; other state documents reportedly agree but were not independently checked.",
        "confidence": "confirmed",
    },
    {
        "title": "First annual report due to CMS (Aug 30, 2026)",
        "category": "reporting",
        "start_date": "2026-08-30",
        "end_date": None,
        "source_url": "https://www.pa.gov/content/dam/copapwp-pagov/en/dhs/documents/rural-health/2026-03-31-webinar/2026-03-30-rhtp-year-1-overview-slides.pdf",
        "notes": "PA DHS slides: first reporting period ended July 31, 2026, and the first annual report was due Aug 30, 2026; CMS's rescoring for the Year 2 award is based on this report. Read directly from the slide text; an American Action Forum piece independently reports the same Aug 30 date. Not seen on a CMS page.",
        "confidence": "confirmed",
    },
    {
        "title": "Year 2 (FY2027) funding expected to be awarded (Oct 31, 2026)",
        "category": "award",
        "start_date": "2026-10-31",
        "end_date": None,
        "source_url": "https://www.pa.gov/content/dam/copapwp-pagov/en/dhs/documents/rural-health/2026-03-31-webinar/2026-03-30-rhtp-year-1-overview-slides.pdf",
        "notes": "PA DHS slides (written March 2026) list Oct 31, 2026 as when Year 2 funding is awarded, after CMS rescoring based on the annual reports. An expected date from a state agency's slides, not a CMS commitment.",
        "confidence": "unverified",
    },
    {
        "title": "Quarterly reports to CMS begin (first due Nov 29, 2026)",
        "category": "reporting",
        "start_date": "2026-11-29",
        "end_date": None,
        "source_url": "https://www.pa.gov/content/dam/copapwp-pagov/en/dhs/documents/rural-health/2026-03-31-webinar/2026-03-30-rhtp-year-1-overview-slides.pdf",
        "notes": "PA DHS slides list quarterly reports due Nov 29, 2026 (covering Aug 1 - Oct 30), Mar 1, 2027 (Oct 31 - Jan 30), and May 30, 2027 (Jan 31 - Apr 30). Only Pennsylvania documents this cadence; the NOFO itself does not state a quarterly requirement (see the annual reporting entry above), and no CMS page was found confirming it.",
        "confidence": "unverified",
    },
    {
        "title": "Deadline to spend FY2026 (Year 1) award funds",
        "category": "obligation",
        "start_date": "2027-09-30",
        "end_date": None,
        "source_url": "https://apply07.grants.gov/apply/opportunities/instructions/PKG00291485-instructions.pdf",
        "notes": (
            "Per the NOFO: \"For each budget period, recipients will have until the end of the following fiscal "
            "year to spend awarded funding.\" The first budget period is 10 months (the remainder align to "
            "FY2026–FY2030); federal fiscal years end September 30, so FY2026 funds must be spent by the end "
            "of FY2027. The NOFO does not spell out an exact day-of-month \"obligation\" cutoff separate from "
            "this spend deadline, so none is stated here."
        ),
        "confidence": "confirmed",
    },
    {
        "title": "Policy-action commitment deadline (clawback risk)",
        "category": "obligation",
        "start_date": "2027-12-31",
        "end_date": None,
        "source_url": "https://apply07.grants.gov/apply/opportunities/instructions/PKG00291485-instructions.pdf",
        "notes": (
            "Verbatim from the NOFO's violation-of-agreement section: \"Failure to finalize State policy actions "
            "proposed in your application by the end of calendar year 2027. States will have until the end of "
            "calendar year 2028 to enact the relevant policies for factors B.2 and B.4 [Health and lifestyle; "
            "Nutrition Continuing Medical Education].\" States that pledged policy changes (e.g. licensure "
            "compacts, scope-of-practice reform) to earn technical-score funding must actually enact them by "
            "this date or CMS recovers the associated funds."
        ),
        "confidence": "confirmed",
    },
    {
        "title": "Final deadline — unspent funds return to U.S. Treasury",
        "category": "obligation",
        "start_date": "2032-10-01",
        "end_date": None,
        "source_url": "https://apply07.grants.gov/apply/opportunities/instructions/PKG00291485-instructions.pdf",
        "notes": (
            "Verbatim from the NOFO: \"Any funding that is unexpended or unobligated as of October 1, 2032, "
            "shall be returned to the Treasury of the United States.\" Statutory hard backstop for the whole "
            "five-year, $50B program."
        ),
        "confidence": "confirmed",
    },
]

STATUS_TAXONOMY = [
    "plan approved",
    "admin structure named",
    "RFA issued",
    "subawards announced",
    "funds obligated",
]

# --- Expansion to the remaining 40 states (2026-09-02 research pass) ---
# See app/new_states_data.py for the full data and sourcing notes. Merged
# here via extend/update rather than hand-merged into the lists above so
# the original 10 states' entries stay untouched and easy to diff.
from new_states_data import (  # noqa: E402
    NEW_SOURCES, NEW_AWARDS, NEW_STATUS_EVENTS, NEW_DEADLINES,
    NEW_PILLARS, NEW_OVERVIEW,
)

SOURCES.extend(NEW_SOURCES)
AWARDS.extend(NEW_AWARDS)
STATUS_EVENTS.extend(NEW_STATUS_EVENTS)
DEADLINES.extend(NEW_DEADLINES)
STATE_PILLARS.update(NEW_PILLARS)

# Per-state override for updated_at, for states whose overview text was
# revised after the initial 2026-09-02 research pass (rather than bumping
# every state's date just because one field changed).
_UPDATED_AT_OVERRIDES = {
    "Hawaii": "2026-09-07",
    "Delaware": "2026-09-29",
    "Indiana": "2026-09-13",
    "Louisiana": "2026-11-10",
    "Nevada": "2026-09-29",
    "New Hampshire": "2026-11-10",
    "New York": "2026-09-08",
    "Oklahoma": "2026-11-10",
    "Vermont": "2026-11-10",
    "South Carolina": "2026-09-21",
    "Connecticut": "2026-09-21",
    "Kansas": "2026-11-10",
    "Rhode Island": "2026-09-13",
    "Idaho": "2026-11-10",
    "Alaska": "2026-11-10",
    "Colorado": "2026-09-29",
    "Missouri": "2026-11-10",
    "Montana": "2026-11-10",
    "Texas": "2026-11-10",
    "Arkansas": "2026-09-29",
    "Michigan": "2026-11-10",
    "Minnesota": "2026-11-10",
    "California": "2026-11-10",
    "Florida": "2026-11-10",
    "Iowa": "2026-11-10",
    "Maryland": "2026-11-10",
    "Massachusetts": "2026-11-10",
    "Nebraska": "2026-11-10",
    "New Mexico": "2026-11-10",
    "North Dakota": "2026-11-10",
    "South Dakota": "2026-11-10",
    "Utah": "2026-11-10",
    "Washington": "2026-11-10",
    "Wyoming": "2026-11-10",
}

for _state, _fields in NEW_OVERVIEW.items():
    STATE_OVERVIEW[_state] = {
        "emphasis": _fields["emphasis"],
        "applicant_profile": _fields["applicant_profile"],
        "contact_name": _fields["contact_name"],
        "contact_email": _fields["contact_email"],
        "contact_note": _fields["contact_note"],
        "updated_at": _UPDATED_AT_OVERRIDES.get(_state, "2026-09-02"),
    }

# --- Nov 10 follow-up sweep (Oct 1 - Nov 10 developments missed by the earlier pass) ---
# See app/nov_pass_data.py for the rows and the rules they follow.
from nov_pass_data import (  # noqa: E402
    STATUS_EVENTS_ADD, DEADLINES_ADD, AWARD_OVERRIDES, COMMENTARY_ADD, CHANGELOG_ADD, TOUCHED_STATES,
)

STATUS_EVENTS.extend(STATUS_EVENTS_ADD)
DEADLINES.extend(DEADLINES_ADD)
COMMENTARY.extend(COMMENTARY_ADD)
STATE_CHANGELOG.extend(CHANGELOG_ADD)
for _award in AWARDS:
    _award.update(AWARD_OVERRIDES.get(_award["state"], {}))
for _state in TOUCHED_STATES:
    STATE_OVERVIEW[_state]["updated_at"] = "2026-11-10"

# --- Dec 2 follow-up sweep (Nov 10 - Dec 2 developments, plus CMS's Nov 9 Year 2 table) ---
# See app/dec_pass_data.py for the rows and the rules they follow.
from dec_pass_data import (  # noqa: E402
    STATUS_EVENTS_ADD as DEC_STATUS_EVENTS_ADD, DEADLINES_ADD as DEC_DEADLINES_ADD,
    COMMENTARY_ADD as DEC_COMMENTARY_ADD, CHANGELOG_ADD as DEC_CHANGELOG_ADD,
    FEDERAL_MILESTONES_ADD as DEC_FEDERAL_MILESTONES_ADD, TOUCHED_STATES as DEC_TOUCHED_STATES,
)

STATUS_EVENTS.extend(DEC_STATUS_EVENTS_ADD)
DEADLINES.extend(DEC_DEADLINES_ADD)
COMMENTARY.extend(DEC_COMMENTARY_ADD)
STATE_CHANGELOG.extend(DEC_CHANGELOG_ADD)
FEDERAL_MILESTONES.extend(DEC_FEDERAL_MILESTONES_ADD)
for _state in DEC_TOUCHED_STATES:
    STATE_OVERVIEW[_state]["updated_at"] = "2026-12-02"
