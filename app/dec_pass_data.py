"""Supplemental RHTP updates from the Dec 2, 2026 follow-up sweep of Nov 10 - Dec 2, 2026 developments
(plus a few Nov 5-9 items the earlier passes missed, e.g. CMS's Nov 9 Year 2 award table). Merged into the
tables at the bottom of seed_data.py, the same way nov_pass_data.py is, so earlier entries stay untouched.

Rules followed (README "Update policy"): sourced facts are appended as new dated rows, never edited in
place; a row is 'confirmed' only if its primary source was opened and read, and anything seen only in a
snippet, a secondary article or a page that could not be opened is 'unverified'. A new event never lowers a
state's stage. Year 2 award amounts appear as timeline rows (CMS bulletin of Nov 9); the award table stays FY26.
Rows dated 2026-12-02 come from undated pages and carry a FLAG saying so.
"""

STATUS_EVENTS_ADD = [{'state': 'Alaska',
  'status': 'subawards announced',
  'event_date': '2026-11-17',
  'source_url': 'https://health.alaska.gov/media/1azmqhlb/press-release-alaska-department-of-health-announces-rural-health-transformation-program-year-2-award-amount.pdf',
  'notes': 'Alaska DOH press release (Nov 17, 2026): DOH "recently received its Year 2 Notice of Award" from CMS; '
           'Alaska\'s Year 2 award amount is $272,653,149.35, "an increase of $478,293.63 from Year 1." The release '
           'lists six strategic initiatives (Healthy Beginnings, Health Care Access, Healthy Communities, Strengthen '
           "Workforce, Spark Technology, Pay for Value). DOH's RHTP page (read same pass) says Year 2 fall-cycle "
           'proposals are under review Nov-Dec 2026, applicant notifications are expected to begin in December 2026, '
           'and the earliest award start is Jan 1, 2027. FLAG: the release gives no Year 2 subaward amounts or '
           'recipients; the notification timeline comes from the program page, not the release. Release page 1 was '
           'read as an image render of the PDF.',
  'confidence': 'confirmed'},
 {'state': 'Arkansas',
  'status': 'subawards announced',
  'event_date': '2026-10-23',
  'source_url': 'https://www.dfa.arkansas.gov/news/brad-nye-named-dfa-chief-of-staff/',
  'notes': 'DFA release (Oct 23, 2026): Jim Hudson announced Brad Nye as DFA Chief of Staff effective Oct 31 '
           "(replacing retiring Alan McVey); Nye had directed Arkansas's RHTP since January 2026 and keeps leading "
           'it. Becca Caldwell (previously Director of Rural Services at the Arkansas Economic Development '
           'Commission) joins DFA as Program Director for RHTP, reporting to Nye; Hudson: "Becca is a natural choice '
           'to co-lead RHTP." FLAG: event date predates the Nov 10 window start but it is not in the tracker; no '
           'subaward news in this release.',
  'confidence': 'confirmed'},
 {'state': 'Arkansas',
  'status': 'subawards announced',
  'event_date': '2026-11-11',
  'source_url': 'https://www.arkansasonline.com/news/2026/nov/11/arkansas-awarded-2077-million-in-second/',
  'notes': 'UNVERIFIED (secondary source; no state release found): Arkansas Democrat-Gazette (Nov 11, 2026) reports '
           "Arkansas's Year 2 award at $207.7M (about 0.5% below Year 1's $208.8M); DFA communications director "
           'Scott Hardin says the state plans to release a Year 2 notice of funding opportunity in early January, '
           'Year 1 awardees must reapply for Year 2 ("receiving an award in year one does not guarantee funding for '
           'year two"), and the state had not yet submitted its quarterly progress report due Nov 30. FLAG: DFA\'s '
           "news page and arkansasrhtp.com carried no Year 2 notice as of Dec 2; CMS's own Nov 9 table prints "
           'Arkansas at $207,788,910.',
  'confidence': 'unverified'},
 {'state': 'Connecticut',
  'status': 'subawards announced',
  'event_date': '2026-11-06',
  'source_url': 'https://portal.ct.gov/dss/-/media/departments-and-agencies/dss/health-and-home-care/rural-health-transformation-program/notice-of-award.pdf',
  'notes': 'CMS Notice of Award hosted on the DSS RHTP page (Federal Award Date 11/06/2026; award '
           'RHTCMS332073-02-01): an Administrative Supplement amending the Budget Period 2 award, "increasing the '
           'BP2 funding." BP2 runs 10/31/2026-10/30/2027. Printed figures: federal funds obligated by this action '
           '$53,652,077.63; total federal funds obligated this budget period $100,000,000.00; total federal and '
           'non-federal approved this budget period $153,652,077.63; total award over the period of performance '
           '$307,901,183.16 (the DSS page also prints $307,901,183.16 for Budget Periods 1 and 2). Project Director: '
           'Daniel Mize Sinclair, Director, Rural Health Transformation Program; Authorized Official: Julie Vigil, '
           'Deputy Director. FLAG: dated Nov 6, before the Nov 10 window start, and the date DSS posted it is '
           "unknown; this is a federal-to-state action and does not show subrecipient obligations. DSS's page lists "
           'no Year 2 solicitations or subrecipient awards.',
  'confidence': 'confirmed'},
 {'state': 'Delaware',
  'status': 'subawards announced',
  'event_date': '2026-11-09',
  'source_url': 'https://news.delaware.gov/2026/11/09/delaware-secures-160294521-00-in-year-2-funding-to-continue-historic-investment-in-rural-health-care/',
  'notes': 'DHSS release (posted Nov 9, 2026): Delaware will receive $160,294,521.00 in Year 2 funding; total '
           'financial assistance award $317,689,484.86, 100% CMS-funded. Release says Delaware ranks fifth-largest '
           'by percentage increase, 10th-largest in dollars and fourth-largest per capita among states; plan has 15 '
           'projects/programs/initiatives; ~400,000 rural Delawareans, mainly Kent and Sussex. Quoted: Gov. Matt '
           'Meyer, DHSS Secretary Christen Linke Young, Surgeon General Dr. Neil Hockstein, CMS Administrator Dr. '
           'Mehmet Oz. FLAG: dated one day before the Nov 10 window start but not in the tracker; the release says '
           'Year 1 was "more than $150 million" while DHSS\'s program page prints a $157 million first-year award; '
           'it lists no Year 2 projects, timelines, solicitations or deadlines (refers readers to the DHSS RHTP '
           'page).',
  'confidence': 'confirmed'},
 {'state': 'Georgia',
  'status': 'subawards announced',
  'event_date': '2026-11-12',
  'source_url': 'https://dch.georgia.gov/announcement/2026-11-12/georgia-receives-2217-million-award-year-two-rural-health-transformation',
  'notes': 'DCH release (Nov 12, 2026): CMS awarded Georgia $221.7 million for Year 2 of GREAT Health, up from '
           '$218.8 million in Year 1; total RHTP funding now exceeds $440.5 million. Year 2 expands work across the '
           'same five initiatives (sustainable rural health system incl. alignment with the AHEAD Model; continuum '
           'of care; connecting communities via telehealth/mobile/new care models; workforce; technology). Stuart '
           'Portman, executive director of DCH\'s Medical Assistance Plans Division, says Georgia got "100 percent '
           'of GREAT Health funds fully committed" in Year 1 and plans the same in Year 2; Gov. Kemp quoted. '
           'Timelines and next steps to be shared "in the coming weeks"; a public webinar is set for Dec 10. FLAG: '
           "no specific Year 2 solicitations or deadlines named; CMS's table prints $221,731,766.",
  'confidence': 'confirmed'},
 {'state': 'Hawaii',
  'status': 'subawards announced',
  'event_date': '2026-11-09',
  'source_url': 'https://content.govdelivery.com/accounts/USCMSMEDICAID/bulletins/4322a78',
  'notes': "CMS release (Nov 9, 2026) state table lists Hawaii's FY 2027 (Year 2) award as $189,615,723 (Year 1 was "
           '$188,892,440). FLAG: stage unchanged; this row records the Year 2 award amount only. No Hawaii agency '
           'release with Year 2 plans, new solicitations or new named subawards was found for Nov 10 - Dec 2 '
           '(rhtp.hawaii.gov page text did not render usable content; engage.hawaii.gov/RHTP returned 404).',
  'confidence': 'confirmed'},
 {'state': 'Idaho',
  'status': 'subawards announced',
  'event_date': '2026-11-09',
  'source_url': 'https://content.govdelivery.com/accounts/USCMSMEDICAID/bulletins/4322a78',
  'notes': "CMS release (Nov 9, 2026) state table lists Idaho's FY 2027 (Year 2) award as $182,698,377, below Year "
           "1's $185,974,368. FLAG: stage unchanged; amount only. Idaho DHW's funding-opportunities page (stamped "
           'last updated 11-19-2026) still lists only Year 1 opportunities, all closed, with no Year 2 solicitations '
           'or deadlines posted.',
  'confidence': 'confirmed'},
 {'state': 'Illinois',
  'status': 'subawards announced',
  'event_date': '2026-11-09',
  'source_url': 'https://content.govdelivery.com/accounts/USCMSMEDICAID/bulletins/4322a78',
  'notes': "CMS release (Nov 9, 2026) state table lists Illinois' FY 2027 (Year 2) award as $190,458,454 (Year 1: "
           "$193,418,216). FLAG: stage unchanged; amount only. HFS's RHTP page (ruralhealthtp.html) still says "
           'subsequent-year funding will be determined by CMS annually and shows no Year 2 plans or announcement.',
  'confidence': 'confirmed'},
 {'state': 'Illinois',
  'status': 'subawards announced',
  'event_date': '2026-12-02',
  'source_url': 'https://omb.illinois.gov/PUBLIC/GATA/CSFA/Program.aspx?csfa=3950',
  'notes': "Illinois' state grant catalog (OMB GATA CSFA pages for the RHTP sub-programs) lists active awards with "
           'named recipients. Start 08/01/2026, end 06/30/2027 unless noted. ICAHN: $14,000,000 (Disease '
           'Prevention), $31,008,265 (Technological Innovation for Virtual Care), $5,000,000 (Workforce Expansion). '
           'Illinois Primary Health Care Association $15,500,000 and Community Behavioral Healthcare Association '
           '$10,500,000 (Community Care Infrastructure). University of Illinois at Chicago $14,000,000 and Illinois '
           'Community College Board $10,000,000 (Workforce Expansion); ICCB $8,000,000 and UIC $3,000,000 (Training '
           'Healthcare Support Workers); UIC $4,500,000 (Rural Health Education Pipeline). Illinois Department of '
           'Public Health $16,500,000 (EMS Enhancement). Healthcare Transformation Collaboratives, four awards '
           'totaling $8,000,000: SIHF Healthcare $2,300,000, OSF Healthcare System $2,300,000, Carle Foundation '
           '$2,187,135, Egyptian Health Department $1,212,865. Hospital Transformation planning grants (start '
           '10/02/2026 and 10/16/2026): the page shows only its top five - Southern Illinois Hospital Services '
           '$1,427,412; Deaconess Illinois Red Bud Regional Hospital $356,854; Decatur Memorial Hospital $356,853; '
           'Ferrell Hospital Community Foundation $356,853; Hammond Henry Dist Hospital $356,853 - and states total '
           "hospital-specific funding 'is estimated at $28,191,393.00' (approximately $290,000 per hospital). FLAG: "
           'these catalog pages carry no publication date, so event_date is the date they were read (not an '
           'announcement date); the ICAHN awards sum to $50,008,265, consistent with the $50,008,264 already '
           "recorded; the hospital list is truncated to five on the page; the catalog's award dates (Aug 2026 - Jun "
           '2027) differ from the budget-period dates (Jan - Oct 2026) printed on the same pages; no aggregate was '
           'computed.',
  'confidence': 'confirmed'},
 {'state': 'Indiana',
  'status': 'funds obligated',
  'event_date': '2026-11-13',
  'source_url': 'https://events.in.gov/event/gov-braun-makes-health-care-more-affordable-accessible-for-rural-hoosiers-with-209-million-in-federal-rural-health-transformation-funding',
  'notes': "Governor Braun's release (Nov 13, 2026) says: 'The first year funding has been 100% obligated with more "
           "than 250 grants totaling 92% of the funding' going to local organizations, and that 'Indiana has been "
           "awarded nearly $209 million for the second year'; Year 2 runs Oct 31, 2026 - Oct 30, 2027; total "
           'financial assistance award $415,836,487.99. Year 2 priorities named: care coordination (Indiana 211, '
           'CHWs, behavioral health, peer support), care closer to home (telehealth, mobile integrated health, '
           'remote monitoring, primary care access points, transportation, workforce), and SmartSNAP, Food is '
           'Medicine, OB/pediatric readiness, cardiovascular-kidney-metabolic centers, lifestyle medicine. No '
           "subrecipients named and no new application deadlines. FLAG: the state's GROW page dates the award 'Nov. "
           "13, 2026'; CMS's table was released Nov 9 and lists Indiana at $208,908,591.",
  'confidence': 'confirmed'},
 {'state': 'Indiana',
  'status': 'subawards announced',
  'event_date': '2026-12-02',
  'source_url': 'https://www.in.gov/grow-rural-health/regional-grants/',
  'notes': "The GROW Regional Grants page now states 'nearly 200 subrecipients have been selected' and reports "
           "'Total Surplus Funds Awarded: $16,249,593.22' (Regional: $8,724,000; Statewide: $7,525,593.22), "
           "described as 'dollars that remained available after the initial round of regional grant awards were "
           "allocated'. FLAG: the page shows no last-updated date, so event_date is the date it was read; the page "
           'names no surplus recipients; the eight regional awards already recorded sum to $112.4M.',
  'confidence': 'confirmed'},
 {'state': 'Iowa',
  'status': 'funds obligated',
  'event_date': '2026-11-09',
  'source_url': 'https://hhs.iowa.gov/news-release/2026-11-09/iowa-receives-216-million-year-2-funding-centers-medicare-and-medicaid-services-cms-advance-rural',
  'notes': "Iowa HHS release (Nov 9, 2026): 'Iowa was awarded $216,007,657.32 from the Centers for Medicare and "
           "Medicaid Services (CMS)' for Year 2, about $7 million more than Year 1's $209,040,063.71. Names the five "
           'Healthy Hometowns initiatives (Hometown Connections, Combat Cancer, Communities of Care, Health '
           'Information Exchange, EMS Community Care Mobile). FLAG: stage unchanged (Year 1 obligation recorded Oct '
           '9); this row records the Year 2 award. The release names no recipients, procurements or deadlines.',
  'confidence': 'confirmed'},
 {'state': 'Kansas',
  'status': 'subawards announced',
  'event_date': '2026-11-09',
  'source_url': 'https://content.govdelivery.com/accounts/KSOG/bulletins/43231b8',
  'notes': "Governor Kelly's release (Nov 9, 2026): Kansas received $225,896,116.63 for Year 2 (sixth-highest in the "
           'nation); Year 2 began Oct 31, 2026 and runs through end of October 2027. Year 2 plans: second round of '
           'funding for the Regional Partnerships Grant Program, Transformative Capital Investment (CAP) program and '
           'Community Health Worker + Accountable Food is Medicine program; continued funding for Emerging '
           'Technology grants and the Anchor Hospital Advancement Program; new non-emergent medical transportation '
           "grant program and a consumer-facing technologies program for rural Kansans with Alzheimer's. The release "
           'states Year 1 programs totaled $222 million, including $98.7 million in grants to rural providers and '
           'partners. FLAG: stage unchanged; the release gives no RFA identifiers or deadlines, and no Year 2 '
           "awardees have been announced. The earlier tracker note that Year 2 funding was 'pending CMS approval' is "
           'now superseded by this award.',
  'confidence': 'confirmed'},
 {'state': 'Kentucky',
  'status': 'subawards announced',
  'event_date': '2026-11-09',
  'source_url': 'https://content.govdelivery.com/accounts/USCMSMEDICAID/bulletins/4322a78',
  'notes': "CMS release (Nov 9, 2026) state table lists Kentucky's FY 2027 (Year 2) award as $211,330,599 (Year 1: "
           "$212,905,590.56 per the CMS Notice of Award). FLAG: stage unchanged; amount only. The state's RFA page "
           '(ruralhealthplan.ky.gov) shows no Year 2 opportunities or new awards.',
  'confidence': 'confirmed'},
 {'state': 'Louisiana',
  'status': 'subawards announced',
  'event_date': '2026-11-09',
  'source_url': 'https://content.govdelivery.com/accounts/USCMSMEDICAID/bulletins/4322a78',
  'notes': "CMS release (Nov 9, 2026) state table lists Louisiana's FY 2027 (Year 2) award as $211,858,378. FLAG: "
           "stage unchanged; amount only. LDH's own RHTP pages returned HTTP 403, so LDH's Year 2 release could not "
           'be opened (see the unverified row for secondary reporting).',
  'confidence': 'confirmed'},
 {'state': 'Louisiana',
  'status': 'subawards announced',
  'event_date': '2026-11-09',
  'source_url': 'https://www.kedm.org/louisiana-news/2026-11-09/louisiana-department-of-health-dedicated-to-the-advancement-of-rural-health',
  'notes': 'UNVERIFIED: KEDM Public Radio (Nov 9, 2026), apparently relaying an LDH release (LDH site returned 403, '
           'not opened), reports Louisiana received more than $498 million in requests across 551 applications, '
           "'obligated 100%' of available first-year funds, and Budget Period One funding adds 235 "
           'health-professional seats at five universities (LSU Eunice and ULM named). A later KEDM piece (Nov 17) '
           "says LDH's Year 2 plan is to expand outreach, streamline applications and release additional NOFOs, with "
           "regional meetings and webinars; no deadlines. FLAG: not recorded as 'funds obligated' because no "
           'official LDH page was opened; counts conflict across outlets (another outlet reports 195 awards from 529 '
           'applications); no recipients named.',
  'confidence': 'unverified'},
 {'state': 'Maine',
  'status': 'subawards announced',
  'event_date': '2026-11-09',
  'source_url': 'https://content.govdelivery.com/accounts/USCMSMEDICAID/bulletins/4322a78',
  'notes': "CMS release (Nov 9, 2026) state table lists Maine's FY 2027 (Year 2) award as $190,358,993. FLAG: stage "
           "unchanged; amount only. Maine DHHS's RHTP page returned HTTP 403, so no state-side Year 2 plans, new "
           'solicitations or new named awards could be verified; no Maine DHHS release for Nov 10 - Dec 2 was found.',
  'confidence': 'confirmed'},
 {'state': 'Maryland',
  'status': 'subawards announced',
  'event_date': '2026-11-25',
  'source_url': 'https://health.maryland.gov/pophealth/Pages/Rural-Health-Transformation-Program.aspx',
  'notes': "MDH's RHTP page (stamped 'last updated 11-25-2026') says CMS announced a second budget year award of "
           '$168.4M in November 2026, lists total award for Budget Periods 1 and 2 as $336,590,949.16, says the '
           "three Pillars 'will remain the same for Budget Period 2' and that 'Funding Opportunities will be "
           "forthcoming in the winter of 2026' (timelines and funding TBD for every Budget Period 2 row). CMS's "
           'table lists Maryland at $168,410,112. FLAG: stage unchanged; no Budget Period 2 solicitation, amount or '
           "deadline is posted. A reprint of the Governor's Year 2 release (Nov 10, 2026) gives $168,410,111; the "
           'governor.maryland.gov original was not opened.',
  'confidence': 'confirmed'},
 {'state': 'Massachusetts',
  'status': 'RFA issued',
  'event_date': '2026-11-09',
  'source_url': 'https://content.govdelivery.com/accounts/USCMSMEDICAID/bulletins/4322a78',
  'notes': 'CMS Year 2 table (bulletin dated Nov 9, 2026): Massachusetts $158,392,692 for Year 2 (FY2027), vs the '
           '$162,005,238.13 Year 1 award printed on mass.gov. FLAG: no EOHHS statement on Year 2 plans, no Year 1 '
           'RFA awardee list and no new RFAs found as of Dec 2, 2026 (mass.gov RHTP, Key Dates and newsletter pages '
           'show no items after the July 21 newsletter; Key Dates still says Year 1 funds subject to procurement are '
           'to be contracted by Fall 2026).',
  'confidence': 'confirmed'},
 {'state': 'Michigan',
  'status': 'subawards announced',
  'event_date': '2026-10-01',
  'source_url': 'https://www.michigan.gov/mdhhs/assistance-programs/medicaid/rural-health-transformation-program/rhtp-subrecipients',
  'notes': 'MDHHS Subrecipients page now reads "Award notices as of October 1, 2026" (the tracker\'s earlier row '
           'used the July 10 version). Five tables list 231 named award lines; adding the printed amounts gives '
           'about $161.7M ($161,740,847, our arithmetic; includes state-agency lines such as LEO Office of Rural '
           'Prosperity $16,130,623 and LEO High Speed Internet Office $9,104,425, and Michigan Center for Rural '
           'Health $3,000,000 + $400,000). FLAG: the page says amounts are contingent on CMS review; the CMU Rural '
           'Health Excellence Institute line is misprinted "$500,00" (counted as $50,000 here; $500,000 would raise '
           'the sum by $450,000); the figure differs from the $124.6M/236 subrecipients MDHHS gave legislators on '
           'Sept 22, so do not treat the sum as an official aggregate.',
  'confidence': 'confirmed'},
 {'state': 'Michigan',
  'status': 'subawards announced',
  'event_date': '2026-11-09',
  'source_url': 'https://content.govdelivery.com/accounts/USCMSMEDICAID/bulletins/4322a78',
  'notes': 'CMS Year 2 table (bulletin dated Nov 9, 2026): Michigan $170,613,270 for Year 2 (FY2027), vs '
           "$173,128,201.02 Year 1. FLAG: no MDHHS release on Year 2 found; MDHHS's RHTP Updates page (last item "
           'July 17) and Subrecipients page do not mention Year 2.',
  'confidence': 'confirmed'},
 {'state': 'Michigan',
  'status': 'subawards announced',
  'event_date': '2026-11-13',
  'source_url': 'https://www.michigan.gov/leo/news/2026/11/13/funding-announced-to-improve-health-care-in-rural-communities',
  'notes': 'LEO Office of Rural Prosperity release (Nov 13, 2026, headline "DEADLINE EXTENDED"): a competitive grant '
           'opportunity of approximately $6.43 million, in coordination with MDHHS, for technology-enabled rural '
           'health and social-care projects; awards $50,000-$700,000; eligible: rural health clinics, health care '
           'and social providers, local governments, community-based organizations; application deadline extended to '
           'Tue Nov 24, 3 p.m. EST; grant period expected Jan 1 - Sept 30, 2027. LEO will also work with statewide '
           'partners to direct additional funds to rural hospitals and RHCs for technology modernization. This is a '
           'solicitation, not an award, so the stage does not change. FLAG: the release does not state the original '
           'deadline or the release date.',
  'confidence': 'confirmed'},
 {'state': 'Minnesota',
  'status': 'subawards announced',
  'event_date': '2026-09-17',
  'source_url': 'https://www.health.state.mn.us/facilities/ruralhealth/ruraltrans/grants.html',
  'notes': "Per-recipient amounts for the $12.5M MDH has listed (the tracker's Nov 6 row named recipients without "
           'amounts). The nine awardee PDFs linked from the MDH grants page are each dated 09/17/2026: Minnesota '
           'Office of EMS, Rural Ambulance Treatment in Place, $281,000 (staff time) + $9,218,109 (grants to EMS '
           'agencies); Stratis Health $883,371; HealthForce MN $654,773; MN Community Health Worker Alliance '
           '$386,146; Technology Management Corp. $330,100; Minnesota Management and Budget (evaluation) $275,945; '
           'Minnesota Perinatal Organization $165,000; Minnesota Medical Association $165,007; Freya + Co $69,000; '
           'AscendRural/Sourcewell $25,000. They sum to $12,453,451, consistent with the page\'s "$12.5 million". '
           'FLAG: the direct-allocation grants to CAHs, FQHCs, Tribal Nations and CCBHCs/CMHCs are still described '
           'as "announced in the coming days" (page last updated 11/23/2026); the PDF dates are the 09/17 posting '
           'date, not a new announcement.',
  'confidence': 'confirmed'},
 {'state': 'Minnesota',
  'status': 'subawards announced',
  'event_date': '2026-11-09',
  'source_url': 'https://content.govdelivery.com/accounts/USCMSMEDICAID/bulletins/4322a78',
  'notes': 'CMS Year 2 table (bulletin dated Nov 9, 2026): Minnesota $190,833,571 for Year 2 (FY2027), vs '
           '$193,090,618.14 Year 1. FLAG: the MDH grants and program pages (updated 11/23 and 11/06/2026) now print '
           'the CMS disclaimer total as $293,090,618.14 while the older RFP/awardee PDFs print $193,090,618.14; the '
           'difference is unexplained (it is not Year 1 plus the $190.8M Year 2) and may be a typo. The grants page '
           'says "There are no open grants or contract opportunities available at this time."',
  'confidence': 'confirmed'},
 {'state': 'Mississippi',
  'status': 'subawards announced',
  'event_date': '2026-11-09',
  'source_url': 'https://content.govdelivery.com/accounts/USCMSMEDICAID/bulletins/4322a78',
  'notes': "CMS Year 2 table (bulletin dated Nov 9, 2026): Mississippi $204,677,190 for Year 2 (FY2027). The state's "
           'RHTP site prints a total award of $410,584,410.13, which equals the $205,907,220 Year 1 award plus this '
           'Year 2 amount (our arithmetic). The site announces a Year 2 Technical Assistance Webinar on Dec 3, 2026, '
           '10-11 a.m. CST, and a new Rural Graduate Medical Education Expansion Grant (see deadlines). FLAG: no '
           "gubernatorial Year 2 release was opened (Mississippi Today's Nov 9 article returned 403).",
  'confidence': 'confirmed'},
 {'state': 'Missouri',
  'status': 'subawards announced',
  'event_date': '2026-11-06',
  'source_url': 'https://dss.mo.gov/mhd/rural-health',
  'notes': 'DSS program page lists "Over $55 million" in new funding announced (dated 11/06/2026 on the page; '
           "Jefferson City News Tribune dates the governor's announcement Nov 10). The News Tribune breakdown (not "
           'confirmed on a primary page): Mobile Health Units $5M capital awards; workforce retention $11M; '
           'technology and ambient AI $37.5M (digital systems $24.4M, digital innovation pilots $8M, high-risk '
           'pregnancy monitoring $2.5M for Southeast and Southcentral Missouri, telehealth specialist access $1M, '
           'care certifications $1M). These are funding opportunities, not awards; see deadlines for the Digital '
           'Backbone window. FLAG: the DSS release itself could not be opened; the News Tribune items sum to $53.5M, '
           "not $55M; the program page's 11/06 date conflicts with the Nov 10 press date.",
  'confidence': 'unverified'},
 {'state': 'Missouri',
  'status': 'subawards announced',
  'event_date': '2026-11-12',
  'source_url': 'https://content.govdelivery.com/accounts/MODSS/bulletins/4326a9f',
  'notes': 'DSS release (Nov 12, 2026) "Missouri Commits $216 Million in First-Year Rural Health Investments": names '
           'two recipients, Scotland County Hospital (HVAC, roofing and facility systems) and Missouri Delta Medical '
           'Center, Sikeston (labor and delivery, behavioral health and diagnostic facilities), with no dollar '
           'amounts; lists five Year 1 pillar allocations (ToRCH Care Hub Activation $26M, Alternative Payment '
           'Models $8.2M, Digital Backbone $61M, Workforce $31M, Provider Transformation $42M); says Year 2 is '
           'approximately $218M (CMS table: $218,547,090 for FY2027; the DSS program page prints a total award of '
           '$434,823,907.98) and that $55M more in funding opportunities is planned, including an $11M workforce '
           'opportunity. FLAG: the five pillars sum to $168.2M, not $216M, and the release does not explain the gap; '
           '"commits" is not an official statement that funds are obligated, so the stage stays at subawards '
           'announced.',
  'confidence': 'confirmed'},
 {'state': 'Montana',
  'status': 'funds obligated',
  'event_date': '2026-11-09',
  'source_url': 'https://dphhs.mt.gov/News/2026/November/239-7-Mil-2nd-Year-Award-Rural-Health',
  'notes': 'DPHHS release (Nov 9, 2026): Montana received $239.7M for Year 2; the state says the award "builds upon '
           'the State\'s complete obligation of $233 million in year one funds"; total financial assistance award '
           'printed as $473,250,028.01. Year 1 recap: $10.8M in EMS ambulance/equipment grants; $3.6M to 17 EMS '
           'agencies for Community Integrated Health; Rural Health Center of Excellence (CoE) framework with a '
           '25-member advisory council and two selected partners. Year 2 plans: CoE facility application "announced '
           'by the end of the year"; first wave of EHR modernization grants; Tribal health and Community Health Aide '
           'Program (CHAP) rollout; workforce pipelines; a new home-visiting pilot for new and expecting parents. '
           'Release names Douglas Harrington, MD as DPHHS Director. FLAG: "complete obligation" is the state\'s own '
           "wording, not a CMS statement; the release's $10.8M EMS figure is larger than the $8.7M EMS equipment "
           'round already recorded and is not itemized; Daily Montanan (Sept 22, secondary, not opened) reported '
           'Harrington succeeding Charlie Brereton as director.',
  'confidence': 'confirmed'},
 {'state': 'Montana',
  'status': 'admin structure named',
  'event_date': '2026-11-19',
  'source_url': 'https://dphhs.mt.gov/News/2026/November/First-Meeting-Rural-Health-Advisory-Council',
  'notes': 'DPHHS release (Nov 19, 2026): first meeting of the 25-member RHTP Center of Excellence Advisory Council '
           '(terms through 2028; meets monthly, next meeting Dec 17, 2026). Names the two CoE partners: Deloitte '
           'Consulting LLP (CoE Strategy and Analytics vendor) and the Montana Health Research & Education '
           'Foundation (MHREF, CoE Implementation partner). No dollar amounts printed.',
  'confidence': 'confirmed'},
 {'state': 'Nebraska',
  'status': 'funds obligated',
  'event_date': '2026-11-10',
  'source_url': 'https://dhhs.ne.gov/Pages/Nebraska-Receives-219-2-Million-for-Second-Year-of-Rural-Health-Transformation-Program.aspx',
  'notes': 'DHHS release (Nov 10, 2026): Nebraska awarded $219.2M for Year 2 (disclaimer prints $219,247,775.42; '
           'eighth-largest nationally); "Nebraska received $218.5 million for year one, which has been fully '
           'obligated to implement all seven initiatives"; additional funding opportunities will be available in '
           'Year 2. Total award printed as $437,776,850.43. Quotes Gov. Pillen and Ashley Newmyer, DHHS Director of '
           'Public Health. FLAG: "fully obligated" is the state\'s own statement; it names no recipients or '
           "per-initiative amounts, and Flatwater Free Press's Nov 4 analysis (already tracked) questioned how much "
           'has reached rural hospitals.',
  'confidence': 'confirmed'},
 {'state': 'Nevada',
  'status': 'subawards announced',
  'event_date': '2026-10-01',
  'source_url': 'https://www.nvha.nv.gov/siteassets/content/community/rhtp/rht-funded-projects---bp1/rhtp-subrecipient-report-for-bp1_ms.pdf',
  'notes': 'NVHA\'s "RHTP Subrecipient Report for BP1" (24-page PDF linked from the RHT Funded Projects - BP1 page; '
           'says it was written "early October 2026", posting date not shown) itemizes every Budget Period 1 award. '
           'Printed TOTALS of the Funding Amount column: RHOAP $25,140,201.68 (37 projects); Flex Fund '
           '$58,231,228.10 (40); WRRAP Provider Recruitment and Retention $37,332,720.00 (20); WRRAP Apprenticeship '
           'and Training $13,567,720.49 (20); WRRAP Rural Workforce Projects $4,657,320.16 (4); RHIT $24,594,701.62 '
           '(26); Rural Tribal Health $8,095,961.77 (6); Rural Veterans $1,271,512.04 (1); Rural Corrections '
           '$976,255.00 (1); Presidential Fitness Test $1,377,413.00 (2). Those sum to $175,245,033.86 across 157 '
           'projects (our arithmetic; row sums match each printed total). This resolves part of the roughly $37M '
           'that the Aug 6 "nearly $150 million / 158 projects" claim left unitemized. FLAG: the report says amounts '
           'may not be final pending CMS approval; in the Recruitment and Retention table the printed award total '
           '($37.3M) exceeds the printed request total ($25.4M) and the $32.3M the text calls available, so treat '
           'that line with caution; the report is undated beyond "early October".',
  'confidence': 'confirmed'},
 {'state': 'Nevada',
  'status': 'subawards announced',
  'event_date': '2026-11-09',
  'source_url': 'https://content.govdelivery.com/accounts/USCMSMEDICAID/bulletins/4322a78',
  'notes': 'CMS Year 2 table (bulletin dated Nov 9, 2026): Nevada $182,403,722 for Year 2 (BP2/FY2027), vs '
           "$179,931,608.42 Year 1. NVHA's RHTP page (timeline updated Sept 2026) lays out the BP2 plan: first BP2 "
           'funding opportunities beginning Dec 29, 2026, with a first BP2 RFA public workshop Dec 18 at 10:30 a.m.; '
           'further BP2 RFAs published through Mar 5, 2027; BP2 applications evaluated spring 2027, awards finalized '
           'April-June 2027; Steering Committee meets Dec 7. The BP2 Applicant Guide lists planned releases (Flex '
           'Fund, Tribal Health Fund and RHIT in January; RHOAP in February; WRRAP in March). FLAG: no Nevada Year 2 '
           "press release was found; the state's pages still print the $179,931,608.42 Year 1 total (the Applicant "
           "Guide prints $279,931,608.42, apparently a typo); the Governor's newsroom shows no RHTP items between "
           'Oct 9 and Nov 19.',
  'confidence': 'confirmed'},
 {'state': 'New Hampshire',
  'status': 'subawards announced',
  'event_date': '2026-11-04',
  'source_url': 'https://healthynh.org/initiatives/rural-health-transformation-program/',
  'notes': 'Foundation for Healthy Communities (GO-NORTH hub) page, RFA files updated 11/4/26: the Critical Access '
           'and Acute Care Hospital RFA now prints "approximately $17.5 million" (the tracker\'s Nov 10 row said no '
           'amount was printed); a new Home Health and Community Care RFA (cover says issued mid-November 2026) '
           "anticipates approximately $4 million; the Primary Care Access RFA's initial-cohort award notification is "
           'now listed as "Delayed"; the Transformation Technical Assistance Center (T-TAC) RFQ, a consultant roster '
           'rather than a grant, accepts rolling applications. These are solicitations, so the stage does not '
           'change. FLAG: the event date is the page\'s "updated 11/4/26" mark; the Home Health RFA itself gives '
           'only "mid-November 2026".',
  'confidence': 'confirmed'},
 {'state': 'New Hampshire',
  'status': 'subawards announced',
  'event_date': '2026-11-09',
  'source_url': 'https://content.govdelivery.com/accounts/USCMSMEDICAID/bulletins/4322a78',
  'notes': 'CMS Year 2 table (bulletin dated Nov 9, 2026): New Hampshire $204,312,551 for Year 2 (FY2027), vs '
           '$204,016,550.20 Year 1. FLAG: no state or GO-NORTH release on Year 2 was found, and the FHC page and CMS '
           'disclaimers still print the Year 1 total; whether Year 2 contracts go back to the Executive Council is '
           'not confirmed.',
  'confidence': 'confirmed'},
 {'state': 'New Jersey',
  'status': 'subawards announced',
  'event_date': '2026-11-09',
  'source_url': 'https://content.govdelivery.com/accounts/USCMSMEDICAID/bulletins/4322a78',
  'notes': 'CMS Year 2 table (bulletin dated Nov 9, 2026): New Jersey $142,338,224 for Year 2 (FY2027), vs '
           '$147,250,805.85 Year 1 and the lowest of the ten states in this group. FLAG: no NJ DHS/DOH release on '
           'Year 2 or on a second grant round was found; nj.gov/rural-health-transformation still shows only the '
           '$147.25M Year 1 award and the latest NJ release found is Aug 21 (new website, Aug 24 Year Two Outlook '
           'webinar). A New Jersey Monitor headline seen in search results calls the amount the lowest of any state, '
           'but that article could not be opened.',
  'confidence': 'confirmed'},
 {'state': 'New Mexico',
  'status': 'subawards announced',
  'event_date': '2026-11-18',
  'source_url': 'https://www.einpresswire.com/article/957518688/state-awarded-211-million-to-improve-rural-health-care',
  'notes': 'UNVERIFIED: New Mexico Health Care Authority release dated Nov 18, 2026, read via an EIN Presswire copy '
           'because the hca.nm.gov URL '
           '(hca.nm.gov/2026/11/18/state-awarded-211-million-to-improve-rural-health-care/) returned 404. Release '
           'says CMS awarded $211.04 million for Year 2, bringing the total to more than $422 million across the '
           'first two years; Year 2 will focus on local partners, keeping rural hospitals and clinics strong, '
           'training and supporting workers, and local needs. Quote from Elisa Wrede, Rural Health Director. No '
           'recipients or deadlines. The CMS Year 2 table (Nov 9) prints New Mexico at $211,044,635. FLAG: '
           'Albuquerque Journal (Nov 23, 2026) reports the HCA has selected Guidehouse to run the Center for Rural '
           'Health Sustainability & Innovation and that about half of Year 1 money has not yet been announced; '
           'roughly $47 million of Year 1 funds is budgeted for a Rural Health Innovation Fund (no awards '
           'announced). That reporting is secondary and the Guidehouse selection was not confirmed on an HCA page.',
  'confidence': 'unverified'},
 {'state': 'North Carolina',
  'status': 'subawards announced',
  'event_date': '2026-11-12',
  'source_url': 'https://www.ncdhhs.gov/news/press-releases/2026/11/12/north-carolina-awarded-more-216-million-rural-health-transformation-program-funding',
  'notes': 'NCDHHS release (Nov 12, 2026): CMS awarded North Carolina $216,824,573.30 in continued RHTP funding for '
           'Year 2, which the release says includes the initial $100 million CMS gave all states the previous month. '
           'Total NCRHTP funding since April 2026 is stated as exceeding $429 million (Stevens Amendment total '
           'printed as $429,832,929.77). Year 2 priorities: continue programs with proven results, local and '
           'regional partnerships, rural workforce, technology, connecting communities to care and support. No '
           'recipient organizations are named. FLAG: the release does not say Year 2 funds are obligated or '
           'subawarded; status row is recorded only so the Year 2 award is dated, and does not change the stage '
           "(state is already at 'funds obligated' from the Nov 2 release). The NCDHHS program page dates the Year 2 "
           "award Nov 6, 2026 and says 'These funds are in the process of being allocated'. Public NCDHHS webinar on "
           'progress and next steps set for Dec 10 (see deadlines).',
  'confidence': 'confirmed'},
 {'state': 'Oklahoma',
  'status': 'subawards announced',
  'event_date': '2026-11-20',
  'source_url': 'https://ou.edu/news/articles/2026/november/44m-federal-funding-improve-healthcare-rural-oklahoma',
  'notes': 'OU News release (Nov 20, 2026): the University of Oklahoma College of Medicine and OU Health received '
           '$12.4 million in budget period 1 and expect about $44.3 million over the five-year program from the '
           'Oklahoma RHTP. Components: rural medical residencies $34.6M, maternal-fetal medicine telehealth for '
           "high-risk pregnancies $7.2M, telestroke $2.4M (14 sites, goal of 23). Release gives Oklahoma's "
           "two-budget-period total as $450,574,491.21. FLAG: this is OU's own announcement; it does not name the "
           'state agency (OSDH) that made the award, and the component amounts sum to $44.2M versus the $44.3M '
           "headline (as printed). Not found on OSDH's recipients page, which showed no recipients when fetched "
           '(page last modified Nov 17, 2026).',
  'confidence': 'confirmed'},
 {'state': 'Oregon',
  'status': 'subawards announced',
  'event_date': '2026-11-09',
  'source_url': 'https://www.oregon.gov/oha/ERD/Pages/Oregon-again-awarded-197.3M-to-build-on-rural-healthcare-access-improvements-11.09.2026.aspx',
  'notes': "OHA release (Nov 9, 2026): Oregon again awarded about $197.3 million for Year 2; OHA's RHTP page prints "
           'the exact figure as $197,254,519.76 and a combined Year 1 + Year 2 total of $394,526,097.43. OHA says it '
           "has granted funds to 'well over 300 organizations' (rural hospitals, rural health clinics, FQHCs, "
           'community mental health programs, Tribes, nonprofits). Year 2 plan: mainly use the 2027 funds to advance '
           'projects that received first-year grants; if Oregon receives more funding in later years, a second phase '
           'would offer larger competitive grants for longer-term regional projects. Example projects named in the '
           'release include Wallowa Memorial Hospital (obstetric and C-section training), Siskiyou Health Center '
           '(mobile clinic), Cornerstone Whole Healthcare Organization (reopening a Jordan Valley clinic), Seaside '
           'Fire & Rescue (ambulance), and an 11-hospital Cascades Rural High Value Network. No new application '
           'deadlines or solicitations. FLAG: release is dated Nov 9, one day before the window start, but was not '
           "previously in the tracker. The OHA page's Awardee FAQ header is dated 11/20/26 (not opened in detail).",
  'confidence': 'confirmed'},
 {'state': 'South Carolina',
  'status': 'subawards announced',
  'event_date': '2026-11-10',
  'source_url': 'https://www.einpresswire.com/article/955842243/south-carolina-s-scra-leads-with-inaugural-awards-from-5m-tech-catalyst-fund-to-advance-rural-health-innovation',
  'notes': 'UNVERIFIED (partly): SCRA release dated Nov 10, 2026 (read via EIN Presswire) names the first four Tech '
           'Catalyst Fund recipients, a rural health innovation initiative run by SCRA with SCDHHS: ElectroWire '
           'Medical, Pressiant Health Inc., PulManage Inc., Robinhood Health, combined $2.2 million, from a $5 '
           "million Year 1 fund; nearly 100 applications; more Year 1 recipients to be announced 'in the coming "
           "days'. The official scra.org/techcatalyst page was opened and confirms the four company names and six "
           "'Announcing Soon' slots, but lists no amounts, so the $2.2M and $5M figures rest on the release copy "
           'only. No per-company amounts printed. HERE Columbia (Nov 16) says six more companies await federal '
           'approval (secondary).',
  'confidence': 'unverified'},
 {'state': 'South Dakota',
  'status': 'subawards announced',
  'event_date': '2026-11-10',
  'source_url': 'https://doh.sd.gov/healthcare-professionals/rural-health/rural-health-transformation-project/',
  'notes': 'SD DOH RHT page lists a Nov 10, 2026 release, "Gov. Rhoden Announces Year Two Rural Health '
           'Transformation Funding", and states Gov. Rhoden and DOH announced $187.7 million in Year Two funding '
           '(CMS table: $187,653,446). The page describes a Year 2 roadmap running October 2026 through October 2027 '
           'with quarterly milestones (workforce training, technology, program expansion, reporting, sustainability '
           'planning) and lists no new RFPs or deadlines. FLAG: the release itself could not be opened (direct URL '
           "returned 404), so the facts rest on the state's program page. Dakota News Now (Nov 10) additionally "
           'reports SD committed all $189.5M of Year 1 through 234 agreements; that came only from the news story, '
           'not an official page read, so the stage is not advanced to funds obligated.',
  'confidence': 'confirmed'},
 {'state': 'Tennessee',
  'status': 'subawards announced',
  'event_date': '2026-11-09',
  'source_url': 'https://www.tn.gov/health/news/2026/11/9/tennessee-announces--422-million-in-rural-health-transformation-grants-for-138-projects-statewide.html',
  'notes': 'TDH release (Nov 9, 2026): 138 RHTP grantee projects totaling $422,241,081.71 "over the program\'s '
           'five-year lifecycle". By priority area: Maternal/Infant and Child Health Healthcare Resiliency 19 '
           'projects $119,364,743.48; Service Line Expansion and Co-Location 15 projects $99,972,723.69; Health '
           'Technology and Innovation (Long Range) 10 projects $63,342,213.64; Make Rural Tennessee Healthy Again 11 '
           'projects $51,556,696.61; Health Technology and Innovation (Short-Range) 18 projects $34,097,421.60; End '
           'Zone for Chronic Disease Prevention 9 projects $23,499,937.50; Tennessee Memory Care Assessment Network '
           '1 project $16,499,997.30; Rural Fetal and Infant Health 2 projects $5,767,796.66; HART 52 projects '
           '$5,655,050.23; Perinatal/Pediatric Behavioral Teleconsultation 1 project $2,484,501.00. FLAG: BACKFILL, '
           'dated one day before the Nov 10 tracker update and not previously captured. The release names no '
           "grantees; TDH's grants page lists recipients inline by priority area (page shows last-updated Nov 2, "
           '2026). The $422M is a multi-year commitment figure, not a Year 1 draw, so it is not recorded as a '
           'subaward total.',
  'confidence': 'confirmed'},
 {'state': 'Tennessee',
  'status': 'subawards announced',
  'event_date': '2026-11-19',
  'source_url': 'https://www.tn.gov/health/news/2026/11/19/tennessee-receives-increased-rural-health--transformation-funding-in-year-two-.html',
  'notes': 'TDH release (Nov 19, 2026): CMS award determination dated Nov 9, 2026 gives Tennessee $210.34 million '
           'for Year 2 (CMS table: $210,344,524), versus $206.89 million in Year 1; two-year combined $417.23 '
           'million. The release says Tennessee ranked ninth in dollar growth and 15th in total award. Gov. Lee: '
           '"This increased investment reflects the progress of our rural communities". Year 2 plans are stated only '
           'in general terms (sustain partnerships, expand access to coordinated care); no new RFAs or deadlines are '
           'announced, and readers are pointed to an email sign-up for future funding opportunities. FLAG: the '
           "release's financial-assistance footnote lists $206,888,882.11, which matches Year 1 and may be an error.",
  'confidence': 'confirmed'},
 {'state': 'Texas',
  'status': 'RFA issued',
  'event_date': '2026-11-23',
  'source_url': 'https://resources.hhs.texas.gov/rfa/hhs0017518',
  'notes': "HHSC RFA page for HHS0017518, Rural Texas Strong Initiative 2 (Rural Texas Patients in the Driver's "
           'Seat): release date Nov 23, 2026; applications due Jan 8, 2027 at 10:30 am CST; the page says HHSC "is '
           'accepting Applications". Eligible: Clinically Integrated Networks, Accountable Care Organizations or '
           'similar cooperatives. No funding amount is printed on the page. An earlier HHSC bulletin (Nov 6) had '
           "listed Initiative 2 and Initiative 3 (HHS0017519) as coming soon with dates to be released. HHSC's "
           "program page still shows Initiatives 3 and 5 open/close dates as TBD. Replaces the tracker's estimated "
           'Initiative 2 deadline.',
  'confidence': 'confirmed'},
 {'state': 'Texas',
  'status': 'subawards announced',
  'event_date': '2026-12-02',
  'source_url': 'https://pfd.hhs.texas.gov/rural-health-transformation-program',
  'notes': 'HHSC program page (undated; 2026-12-02 is the date it was read, not an announcement date) lists '
           'awarded-contract totals: Initiative 1 109 contracts $426,707,527.29; Initiative 4 157 contracts '
           '$90,357,174.27; Initiative 6 133 contracts $128,813,828.89, with recipient lists in a shared Excel file '
           '(rhtp-award-recipients.xlsx; contents not read). FLAG: these three totals sum to about $645.9M, above '
           'the $563,295,386.36 total award printed on the same page, so they are presumably multi-year contract '
           "values; do not add to the Year 1 subaward total. Also FLAG: the page's $563.3M total award appears to be "
           'the two-year figure (about $281.3M plus $282.0M, my arithmetic, not stated on the page).',
  'confidence': 'confirmed'},
 {'state': 'Utah',
  'status': 'subawards announced',
  'event_date': '2026-11-09',
  'source_url': 'https://content.govdelivery.com/accounts/USCMSMEDICAID/bulletins/4322a78',
  'notes': "CMS bulletin (Nov 9, 2026) Year 2 table: Utah FY 2027 award $191,923,052 (Year 1: $195,743,566). DHHS's "
           'RHTP page gives no Year 2 amount and says only that CMS moved Year 2 announcements to Oct 30, 2026.',
  'confidence': 'confirmed'},
 {'state': 'Utah',
  'status': 'subawards announced',
  'event_date': '2026-12-02',
  'source_url': 'https://dhhs.utah.gov/?p=7056',
  'notes': 'DHHS\'s RHTP page now has an "RHTP Awardee Announcement" section stating DHHS "has formally announced '
           'the grant awardees" and linking a Google Doc '
           '(docs.google.com/document/d/1IDrbHOZTIIzUEtvlQXfC7RHPO0dhJktxW0Lkm52mt1M) that names Year 1 awardees. '
           'Named awards include: Utah Hospital Association $9,891,739 (RISE 2.5) and $38,300,000 (SPRINT '
           'capital/financial sustainability); Utah Education and Telehealth Network $26,500,000 (LIFT 5.1 '
           'telehealth consortium) and $20,900,000 (SPRINT technology/AI/interoperability); HK Consulting '
           '$11,000,000 (semantic data model); Dept of Agriculture and Food $11,000,000; UDOT $11,000,000; Dept of '
           'Public Safety $12,500,000 (rural EMS); Association for Utah Health $5,766,435 (RISE 2.5); Utah Health '
           'Information Network $3,000,000; RTI International $1,668,126.29 (evaluation); 11 New Models of Care '
           'awards totaling $10,065,595.63 (e.g. Northwest Band of the Shoshone Nation $1,225,675, Uintah Basin '
           "Medical Center $1,315,000, Moab Free Health Clinic $830,879.75). The document's listed amounts sum to "
           '$193,095,906.92 (my own sum) against the $195,743,566 first-year award. FLAG: the doc and page carry no '
           'date (2026-12-02 is the date read); the document\'s own text still says DHHS is "preparing to formally '
           'announce" awardees, while the page says it has announced them. Most named awards are to administrators '
           'or fiscal agents (UHA, UETN) that will re-grant to hospitals via the Nov 20 solicitations already '
           "tracked. The Utah Hospital Association's Nov 10 release (about $48.2M as fiscal agent, roughly 60 "
           'contracts) is consistent with its $9.89M + $38.3M here, but was read only via a press-release reprint.',
  'confidence': 'confirmed'},
 {'state': 'Vermont',
  'status': 'funds obligated',
  'event_date': '2026-11-09',
  'source_url': 'https://content.govdelivery.com/accounts/USCMSMEDICAID/bulletins/4322a78',
  'notes': 'CMS bulletin (Nov 9, 2026) Year 2 table: Vermont FY 2027 award $189,996,036 (Year 1: $195,053,740). '
           'Vermont Public (Nov 12) reports the state expects nearly $190M next year, mostly mirroring Year 1 plans, '
           'and that Gov. Scott said Gifford Medical Center in Randolph will receive about $3.5M from the first wave '
           '(AI scribe, simulation training, Maple Mountain residency); the Gifford figure is from the news story '
           "only and is unverified. FLAG: Vermont's state RHT page returned HTTP 403, so no state-page update after "
           'Nov 6 could be checked.',
  'confidence': 'confirmed'},
 {'state': 'Virginia',
  'status': 'subawards announced',
  'event_date': '2026-11-09',
  'source_url': 'https://content.govdelivery.com/accounts/USCMSMEDICAID/bulletins/4322a78',
  'notes': 'CMS bulletin (Nov 9, 2026) Year 2 table: Virginia FY 2027 award $195,710,118 (Year 1: $189,544,888). '
           "Virginia's RFA Navigator footer prints a combined Budget Year 1 and 2 award of $385,255,005.93, which "
           'matches. No Virginia Year 2 initiative plan was found on the state site.',
  'confidence': 'confirmed'},
 {'state': 'Washington',
  'status': 'funds obligated',
  'event_date': '2026-11-09',
  'source_url': 'https://content.govdelivery.com/accounts/USCMSMEDICAID/bulletins/4322a78',
  'notes': 'CMS bulletin (Nov 9, 2026) Year 2 table: Washington FY 2027 award $177,060,212 (Year 1: $181,257,515), a '
           'decrease. Washington State Standard (Nov 20, via OPB) says a budget for Year 2 spending is expected by '
           "the end of the year; that is from the news article, not an HCA page. FLAG: HCA's program pages could not "
           'be read (long navigation-heavy pages) so no HCA Year 2 notice was confirmed.',
  'confidence': 'confirmed'},
 {'state': 'West Virginia',
  'status': 'subawards announced',
  'event_date': '2026-11-05',
  'source_url': 'https://governor.wv.gov/article/governor-morrisey-announces-reopening-labor-and-delivery-services-greenbrier-valley-medical',
  'notes': "Governor's release (Nov 5, 2026): reopening of labor and delivery at Greenbrier Valley Medical Center "
           'through a Vandalia Health and WVSOM partnership, supported by a "nearly $4 million" RHTP award that also '
           "funds West Virginia's second freestanding birthing center, prenatal/postpartum care and telehealth; "
           'phased implementation from July 1, 2027. FLAG: BACKFILL (predates the Nov 10 update, not previously '
           'captured). The release does not explicitly name the award recipient, and the Vandalia-WVSOM academic '
           'agreement is only a letter of intent. Not added to the subaward total.',
  'confidence': 'confirmed'},
 {'state': 'West Virginia',
  'status': 'subawards announced',
  'event_date': '2026-11-24',
  'source_url': 'https://governor.wv.gov/article/governor-morrisey-announces-more-53-million-improve-rural-healthcare-nutrition-and',
  'notes': "Governor's release (Nov 24, 2026): more than $5.3M in RHTP awards through the WV School of Osteopathic "
           'Medicine: $4,022,594 for the WISH program (nutrition, wellness and chronic-disease prevention in eight '
           'southern counties; partners include Save the Children, receiving nearly $1.7M, Local Health Inc., Nudj '
           'Health, Robert C. Byrd Clinic and the MAHA Center); $458,655 Robert C. Byrd Clinic (patient navigation, '
           'remote monitoring, AI documentation); $455,792 CareStrong return-to-work program; $402,890 rural '
           'healthcare training (two faculty positions, education technology). The release says more awards will be '
           'announced. FLAG: not added to the subaward total because earlier tranche figures may overlap.',
  'confidence': 'confirmed'},
 {'state': 'West Virginia',
  'status': 'subawards announced',
  'event_date': '2026-12-02',
  'source_url': 'https://governor.wv.gov/article/governor-morrisey-announces-34-million-promote-healthier-living-across-west-virginia',
  'notes': "Governor's release (Dec 2, 2026): about $3.4M under the Personal Health Accelerator initiative: WVU "
           'Research Corporation $1,404,431; Healthy Harrison $1,700,000; FARMacy WV $295,567 (wellness coaching, '
           'community health challenges, Food is Medicine, produce prescriptions, wearables). FLAG: not added to the '
           'subaward total because earlier tranche figures may overlap.',
  'confidence': 'confirmed'},
 {'state': 'Wisconsin',
  'status': 'subawards announced',
  'event_date': '2026-11-18',
  'source_url': 'https://www.dhs.wisconsin.gov/node/154076',
  'notes': 'DHS RHTP Technology page (last revised Nov 18, 2026) lists Budget Year 1 awards "subject to CMS review": '
           'Rural Technology Transformation funds $39,740,002 to 33 organizations (largest: Mile Bluff Medical '
           'Center $3,000,000; Family Health Center of Marshfield $2,762,337; Upland Hills Health $2,154,243; Scenic '
           'Bluffs Health Center $2,023,123; Bellin Gundersen $1,699,901); Rural Dental Efficiency and Access '
           '$9,500,722 to 37 organizations (e.g. Ascension Wisconsin $550,000; Kenosha Community Health Center '
           '$550,000); statewide EHR (Rural Health Care Collaborative, Epic as vendor) $29,000,000; No Wrong Door '
           'platform $9,398,000; United Way 211/WIRE $2,000,000; WISHIN $499,078; Veterans telehealth $1,000,000; '
           'Farmer Wellness $195,384. Advances Wisconsin from RFA issued: named recipients now exist. FLAG: stage is '
           'not advanced to funds obligated because no source states Wisconsin has obligated all of its award.',
  'confidence': 'confirmed'},
 {'state': 'Wisconsin',
  'status': 'subawards announced',
  'event_date': '2026-11-18',
  'source_url': 'https://www.dhs.wisconsin.gov/node/154421',
  'notes': 'DHS RHTP Implementation page (last revised Nov 18, 2026): $69.9 million in competitive Budget Year 1 '
           'grants (applications June-July, projects began October) and $79,373,358.70 to 16 implementation '
           'partners: Universities of Wisconsin $22,587,792; Wisconsin Technical College System $22,587,792; Dept of '
           'Workforce Development $15,888,343.35; Marquette University School of Dentistry $5,000,000; Office of the '
           'Commissioner of Insurance $3,000,000; United Way of Wisconsin $2,000,000; UW Population Health Institute '
           '(Envision) $2,250,000; others $195K-$1.0M. The Workforce page (node/153621, same revision date) names 49 '
           'Community Health Worker grantees totaling $19,942,572 (e.g. Marshfield Clinic Health System $860,718; '
           'Southwestern Wisconsin CAP $685,350; Mayo Clinic Health System $600,000). The page shows Phase 2 Full '
           'Implementation as November 2026 to October 2027.',
  'confidence': 'confirmed'},
 {'state': 'Wisconsin',
  'status': 'subawards announced',
  'event_date': '2026-11-19',
  'source_url': 'https://www.dhs.wisconsin.gov/node/154576',
  'notes': 'DHS release (Nov 19, 2026), "DHS Provides Update on First Year of Work to Build Rural Health Care '
           'Innovation and Partnerships": Year 2 award $203,695,089.04 received from CMS on Nov 6, 2026 (CMS table: '
           '$203,695,089; total financial assistance $407,365,094.25); DHS has awarded "over $70 million to 122 '
           'grantees" in Year 1 plus nearly $80 million to 16 implementation partners; care coordination planning '
           'grants will be awarded "in the coming weeks" as Year 2 programming; a statewide shared EHR was built '
           'with first-year funds. FLAG: the release does not use the words obligated or fully awarded.',
  'confidence': 'confirmed'},
 {'state': 'Wisconsin',
  'status': 'subawards announced',
  'event_date': '2026-12-02',
  'source_url': 'https://www.dhs.wisconsin.gov/node/154236',
  'notes': 'DHS RHTP Coordinated Care page (last revised Dec 2, 2026): Initiative 3 Budget Year 1 awards include '
           'Health Navigator Services (OCI) $3,000,000; Data Portal upgrade $3,708,794.62 (vendor not named); Rural '
           'Health Clinic payment-system conversion $398,365; Sources of Strength expansion $499,921 (CESA 6). Care '
           'Coordination Grants: up to $10M for a six-month planning period in 2026 with no awardees named yet; the '
           'full application is to follow (page says February 2027 in one place and Spring 2027 in another). Each of '
           '11 Tribal Nations receives $500,000 a year. FLAG: the Care Coordination planning awards were not yet '
           'named on the page.',
  'confidence': 'confirmed'},
 {'state': 'Wyoming',
  'status': 'subawards announced',
  'event_date': '2026-11-09',
  'source_url': 'https://content.govdelivery.com/accounts/USCMSMEDICAID/bulletins/4322a78',
  'notes': "CMS bulletin (Nov 9, 2026) Year 2 table: Wyoming FY 2027 award $207,231,931. Wyoming DOH's program page "
           'prints $412,236,673.93 for Budget Periods 1 and 2 combined, consistent with $205M Year 1 plus this '
           'amount. FLAG: the WDH page is undated and shows only the Year 1 timeline; no Year 2 plan or RFAs were '
           'found.',
  'confidence': 'confirmed'}]

DEADLINES_ADD = [{'state': 'Alaska',
  'title': 'RHTP Statewide Convening (Anchorage)',
  'start_date': '2027-01-06',
  'end_date': '2027-01-07',
  'source_url': 'https://health.alaska.gov/en/education/rural-health-transformation-program/',
  'notes': "Jan 6-7, 2027 in Anchorage per DOH's RHTP page (Day 1 8:30 AM-5:00 PM AKT, Day 2 9:00 AM-3:15 PM AKT; "
           'free, limited virtual option; registration via Eventbrite). Year 2 priorities listed: care coordination, '
           'EMS, pay-for-value readiness. Informational event, not an application deadline.',
  'confidence': 'confirmed'},
 {'state': 'Georgia',
  'title': 'GREAT Health Public Webinar (Winter 2026): Year 2 priorities and funding opportunities',
  'start_date': '2026-12-10',
  'end_date': None,
  'source_url': 'https://dch.georgia.gov/events/2026-12-10/great-health-public-webinar-winter-2026',
  'notes': 'Thursday Dec 10, 2026, 2 p.m. (no time zone printed). DCH event page lists DCH progress updates, Year 2 '
           'award news, launch of the GREAT Health Advisory Council, and presentations from subgrantees (UGA '
           'Institute of Disaster Management; Georgia AHEC Network). The Nov 12 DCH release says it will cover Year '
           '1 accomplishments, Year 2 priorities and future funding opportunities. Informational event, registration '
           'required, no registration deadline printed.',
  'confidence': 'confirmed'},
 {'state': 'Georgia',
  'title': 'GREAT Health Advisory Council December meeting',
  'start_date': '2026-12-17',
  'end_date': None,
  'source_url': 'https://dch.georgia.gov/events/2026-12-17/great-health-advisory-council-december-meeting',
  'notes': 'Thursday Dec 17, 2026, 1 p.m.; Zoom registration required. Focus: orienting the 20-member council to the '
           'GREAT Health initiatives and strategies. The council page lists prior meetings on Aug 31 (inaugural) and '
           'Oct 6, 2026, and names 20 members (e.g., Keri Conley, Georgia Hospital Association; Dr. Matthew Lyon, '
           'Medical College of Georgia; Brian Steines, Northeast Georgia Health System). Informational meeting, not '
           'an application deadline.',
  'confidence': 'confirmed'},
 {'state': 'Iowa',
  'title': 'Cardiovascular Health Hub Program RFP (COMPADM26007) - applications due',
  'start_date': '2026-09-21',
  'end_date': '2026-11-17',
  'source_url': 'https://hhs.iowa.gov/media/19473/download',
  'notes': 'Iowa HHS RFP #COMPADM26007 (Healthy Hometowns Cardiovascular Health Hub Program): issued Sept 21, 2026; '
           'mandatory letter of intent Oct 19; applications due Nov 17, 2026 by noon; notice of intent to award on '
           'or around Jan 19, 2027. Anticipates about $33,361,333 for the first contract year (Jan 29 - Oct 30, '
           '2027) for an undetermined number of awards; contract term Jan 29, 2027 - Sept 30, 2031; Option 1 '
           'regional hub-and-spoke network, Option 2 expand hub capacity. FLAG: text decoded directly from the '
           "state's PDF; the RFP says Iowa's Year 2 award was anticipated by Oct 15, 2026 and amounts could change.",
  'confidence': 'confirmed'},
 {'state': 'Kansas',
  'title': 'Year 2 Regional Partnership grants - tentative award notification',
  'start_date': '2026-12-18',
  'end_date': None,
  'source_url': 'https://www.kdhe.ks.gov/DocumentCenter/View/60564/Year-2-Regional-Partnership-Grant-Program-Request-for-Application-PDF',
  'notes': "UNVERIFIED: a search-result snippet of KDHE's Year 2 RPGP RFA lists a tentative award notification of "
           "12/18/2026 (applications closed Nov 13). KDHE's site returns HTTP 403, so the RFA could not be opened. "
           "FLAG: the RFA reportedly marks award dates tentative and subject to the State's receipt of funds.",
  'confidence': 'unverified'},
 {'state': 'Kentucky',
  'title': 'Rapid Response to Recovery: Transportation Support RFA - application deadline',
  'start_date': '2026-11-06',
  'end_date': '2026-11-06',
  'source_url': 'https://ruralhealthplan.ky.gov/Pages/Request_For_Applications.aspx',
  'notes': "Kentucky's RFA page lists 'Rapid Response to Recovery: Transportation Support' with an application "
           "deadline of 'November 6, 2026'. FLAG: the page gives no posting date, so start_date is set equal to the "
           'deadline; no award information is posted.',
  'confidence': 'confirmed'},
 {'state': 'Maryland',
  'title': 'MD RHTP Stakeholder Update webinar (Budget Period 1 progress, Budget Period 2 plans)',
  'start_date': '2026-12-17',
  'end_date': None,
  'source_url': 'https://health.maryland.gov/pophealth/Pages/Rural-Health-Transformation-Program.aspx',
  'notes': "MDH's RHTP page (last updated 11-25-2026) lists 'Webinar: MD RHTP Stakeholder Update', 'Thursday, "
           "December 17 - 12:00 p.m.', to 'Learn about progress and investments made during Budget Period 1 and "
           "plans for Budget Period 2!', via a Google Meet link or phone dial-in. FLAG: the page does not print a "
           'year; Dec 17 is a Thursday in 2026, so the year is inferred.',
  'confidence': 'unverified'},
 {'state': 'Michigan',
  'title': 'LEO Rural Health Technology Innovation Grant (~$6.43M) application deadline (extended)',
  'start_date': '2026-11-24',
  'end_date': None,
  'source_url': 'https://www.michigan.gov/leo/news/2026/11/13/funding-announced-to-improve-health-care-in-rural-communities',
  'notes': "3 p.m. EST via LEO's EGrAMs site; awards $50,000-$700,000; grant period expected Jan 1 - Sept 30, 2027. "
           'The Nov 13 release says the deadline was extended but does not give the original date. Start date here '
           'is the due date.',
  'confidence': 'confirmed'},
 {'state': 'Mississippi',
  'title': 'Rural Graduate Medical Education Expansion Grant (Workforce Expansion Initiative) application window',
  'start_date': '2026-11-24',
  'end_date': '2026-12-22',
  'source_url': 'https://mississippirhtp.com/funding/',
  'notes': 'Deadline Dec 22, 2026 at 5 p.m. CST; NOFO, application and an overview webinar are linked on the funding '
           'page (webinar date not printed). Aims: recruit and retain GME program directors, faculty and '
           'administrators for rural Mississippi, add rural residency and fellowship positions, and support Rural '
           'Track Programs. No dollar amount printed on the page.',
  'confidence': 'confirmed'},
 {'state': 'Mississippi',
  'title': 'Year 2 Technical Assistance Webinar',
  'start_date': '2026-12-03',
  'end_date': None,
  'source_url': 'https://mississippirhtp.com/news-updates/',
  'notes': '10:00-11:00 a.m. CST; informational webinar on Year 2 of the Mississippi RHTP (registration link on the '
           'news page). Not a funding deadline.',
  'confidence': 'confirmed'},
 {'state': 'Missouri',
  'title': 'Digital Backbone + Ambient AI application window',
  'start_date': '2026-11-18',
  'end_date': '2026-12-16',
  'source_url': 'https://dss.mo.gov/mhd/rural-health',
  'notes': 'DSS program page: opens 11/18/2026, closes 12/16/2026; review through mid-January; award announcement '
           '01/15/2027. A Nov 17 Digital Backbone provider webinar preceded it. FLAG: the page prints review dates '
           'with a 2026 year that appears to be a typo for 2027; no per-provider amounts are printed (the Year 1 '
           'Digital Backbone pillar is $61M in the Nov 12 release, $56,159,145.29 in an earlier DSS figure).',
  'confidence': 'confirmed'},
 {'state': 'Missouri',
  'title': 'Remote Patient Monitoring and Digital Innovation funding: application windows',
  'start_date': '2026-12-16',
  'end_date': '2027-01-13',
  'source_url': 'https://dss.mo.gov/mhd/rural-health',
  'notes': 'DSS program page lists both windows as 12/16/2026 to 01/13/2027, with review to 02/10/2027 and award '
           'announcement 02/12/2027. Amounts are not printed on the page (News Tribune reports $8M for digital '
           'innovation pilots; unverified).',
  'confidence': 'confirmed'},
 {'state': 'Nevada',
  'title': "Children's Behavioral Health Transformation (CBHT) WRRAP Recruitment and Retention RFA",
  'start_date': '2026-10-27',
  'end_date': '2026-12-10',
  'source_url': 'https://www.childrensbh.nv.gov/Grants/',
  'notes': 'Released Oct 27, 2026, closes Dec 10, 2026; the CBHT project has $2,000,000 in RHTP funds for subgrants '
           "to rural communities to recruit and retain children's behavioral health providers. Overview webinar held "
           'Nov 17; FAQ updated 11/25/26. Funds flow to Nevada Medicaid by MOU.',
  'confidence': 'confirmed'},
 {'state': 'Nevada',
  'title': 'Medicaid Reentry RHIT and FLEX applications (rural detention facilities)',
  'start_date': '2026-12-15',
  'end_date': None,
  'source_url': 'https://www.nvha.nv.gov/RHTP/rht-nofos/',
  'notes': "NVHA's funding page lists the due date as Dec 15, 2026 (tagged NEW); the Medicaid Reentry site says "
           'Nevada Medicaid received over $10 million to help rural adult and youth detention facilities prepare for '
           'reentry services and posts two applications (RHIT and Rural Reentry Flex); FAQ updated 11.30.2026. Start '
           'date here is the due date; the release date and per-application amounts are not printed.',
  'confidence': 'confirmed'},
 {'state': 'Nevada',
  'title': 'First BP2 RFA public workshop',
  'start_date': '2026-12-18',
  'end_date': None,
  'source_url': 'https://www.nvha.nv.gov/RHTP/',
  'notes': "10:30 a.m.; NVHA's RHTP page announces the first Budget Period 2 RFA public workshop. The Sept 2026 "
           'timeline PDF says the first BP2 funding opportunities launch beginning Dec 29, 2026 and BP2 RFAs '
           'continue through Mar 5, 2027 (planned, not firm).',
  'confidence': 'confirmed'},
 {'state': 'New Hampshire',
  'title': 'FHC (GO-NORTH hub) Home Health and Community Care RFA — priority cohort deadline',
  'start_date': '2027-01-07',
  'end_date': None,
  'source_url': 'https://healthynh.org/initiatives/rural-health-transformation-program/',
  'notes': 'Anticipates about $4 million (per the RFA); portal opens early December 2026; information session Wed '
           'Dec 9, 2026, 11:30 a.m.-12:30 p.m. (registration required); initial cohort notified Feb 21, 2027; '
           'rolling applications afterward with 45-60 day notice. Start date here is the due date.',
  'confidence': 'confirmed'},
 {'state': 'North Carolina',
  'title': 'NCDHHS public RHTP webinar: progress, priorities and next steps',
  'start_date': '2026-12-10',
  'end_date': None,
  'source_url': 'https://www.ncdhhs.gov/news/press-releases/2026/11/12/north-carolina-awarded-more-216-million-rural-health-transformation-program-funding',
  'notes': 'Public webinar listed in the Nov 12, 2026 NCDHHS release; registration required via the Zoom link in the '
           'release. Not an application deadline. Release lists no application deadlines; funding opportunities are '
           'on the NCDHHS grant opportunities page.',
  'confidence': 'confirmed'},
 {'state': 'Rhode Island',
  'title': 'Rhode Island Rural Health Innovation Fellowship application',
  'start_date': '2027-01-30',
  'end_date': None,
  'source_url': 'https://nemic.org/rhtp-fellowship',
  'notes': "UNVERIFIED as a state action: the deadline was read on the program host's page (New England Medical "
           "Innovation Center), which says the fellowship is part of Rhode Island's RHTP and gives the application "
           'deadline as January 30, 2027; program dates TBD; 16 hours of professional development; open to rural '
           'healthcare administrators, nurses, public health leaders, workers and educators connected to rural Rhode '
           'Island. The Rural Health Information Hub lists the same deadline. FLAG: EOHHS and OHIC pages returned '
           '403, so a state-side announcement could not be read; a Nov 17 aggregator item says EOHHS announced it, '
           'not verified.',
  'confidence': 'unverified'},
 {'state': 'Texas',
  'title': "Rural Texas Strong Initiative 2 (Patients in the Driver's Seat), RFA HHS0017518: applications due",
  'start_date': '2026-11-23',
  'end_date': '2027-01-08',
  'source_url': 'https://resources.hhs.texas.gov/rfa/hhs0017518',
  'notes': 'Due Jan 8, 2027 at 10:30 am CST; open to clinically integrated networks, ACOs or similar cooperatives. '
           "Supersedes the estimated Initiative 2 deadline. Initiatives 3 and 5 dates remain TBD on HHSC's program "
           'page.',
  'confidence': 'confirmed'},
 {'state': 'Utah',
  'title': 'RISE 2.2 Rural Clinical Preceptor Stipend, Year 2 Cycle 1: applications due',
  'start_date': '2026-11-25',
  'end_date': '2026-12-16',
  'source_url': 'https://dhhs.utah.gov/ruralhealth/funding-opportunities',
  'notes': 'Funding-opportunities page lists this window as Nov 25 to Dec 16, 2026 (due 11:59 PM MT), up to $200,000 '
           "in each of Year 1 and Year 2. FLAG: the page shows no posted date, so the listing's date is as printed.",
  'confidence': 'confirmed'},
 {'state': 'Virginia',
  'title': 'Mobile and Hybrid Care regional RFAs (five Planning District Commission collaboratives): applications '
           'due',
  'start_date': '2026-10-23',
  'end_date': '2026-11-23',
  'source_url': 'https://www.ruralhealthtransformationva.virginia.gov/media/governorvirginiagov/rural-health-transformation/pdf/RHT-RFA-Navigator.pdf',
  'notes': 'RFA Navigator lists five regional RFAs (SWVA; Roanoke-Alleghany/Central Shenandoah/New River Valley; '
           'Northern Piedmont; Southside; Eastern Shore, Northern Neck, Middle Peninsula and Hampton Roads), each '
           'Oct 23 to Nov 23, 2026, with $11.8M printed as available under each listing and an anticipated Notice of '
           'Award of Jan 8, 2027 on the SWVA listing. FLAG: whether $11.8M is per region or shared is not clear. The '
           'window has closed as of Dec 2.',
  'confidence': 'confirmed'},
 {'state': 'Virginia',
  'title': 'Consumer Tech for Education and Lifestyle Change (Virginia Foundation for Healthy Youth): applications '
           'due',
  'start_date': '2026-11-10',
  'end_date': '2026-12-17',
  'source_url': 'https://www.ruralhealthtransformationva.virginia.gov/media/governorvirginiagov/rural-health-transformation/pdf/RHT-RFA-Navigator.pdf',
  'notes': 'Navigator timeline Nov 10 to Dec 17, 2026; awards of $300k to $1.5M; open to health systems, providers '
           'and community organizations partnering with digital technology companies.',
  'confidence': 'confirmed'},
 {'state': 'Virginia',
  'title': 'Integrated Care for Duals (Dept for Aging and Rehabilitative Services): proposals due',
  'start_date': '2026-11-20',
  'end_date': '2026-12-21',
  'source_url': 'https://www.ruralhealthtransformationva.virginia.gov/media/governorvirginiagov/rural-health-transformation/pdf/RHT-RFA-Navigator.pdf',
  'notes': 'Navigator timeline Nov 20 to Dec 21, 2026; one award anticipated, issued as a Request for Proposal '
           'rather than an RFA.',
  'confidence': 'confirmed'}]

COMMENTARY_ADD = [{'title': 'Alabama gets $199 million rural health award as concerns over cuts persist',
  'source_name': 'Alabama Political Reporter',
  'url': 'https://www.alreporter.com/2026/11/10/alabama-rural-health-transformation-program-awarded-199-million-for-fy-2027',
  'published_date': '2026-11-10',
  'state': 'Alabama',
  'angle': 'news',
  'summary': "Reports Alabama's Year 2 (FY2027) award of $199,278,801, down from $203,404,326 in Year 1, with ADECA "
             'administering. Alabama Republicans (Rep. Dale Strong, Sen. Katie Britt) cite more than $400M received; '
             'Democratic Reps. Terri Sewell and Shomari Figures say the funds will not offset roughly $1.3 trillion '
             'in Medicaid, ACA and SNAP cuts, and Sewell says small-hospital administrators find eligibility '
             'requirements burdensome. Contains no ADECA statement on Year 2 plans.'},
 {'title': 'Arkansas awarded $207.7 million in second installment from federal Rural Health Transformation Program',
  'source_name': 'Arkansas Democrat-Gazette',
  'url': 'https://www.arkansasonline.com/news/2026/nov/11/arkansas-awarded-2077-million-in-second/',
  'published_date': '2026-11-11',
  'state': 'Arkansas',
  'angle': 'news',
  'summary': "Reports Arkansas's Year 2 award of $207.7M (about 0.5% below Year 1). DFA's Scott Hardin says a Year 2 "
             'funding notice is planned for early January and Year 1 awardees must reapply. Includes Mississippi '
             'County Hospital System CEO Lacey Carter on procurement and cancer-infusion plans, and Harold Miller of '
             "the Center for Healthcare Quality and Payment Reform criticizing the program's telehealth focus."},
 {'title': 'Florida awarded $203 million in second-year federal rural health grants',
  'source_name': 'WUSF / Health News Florida',
  'url': 'https://www.wusf.org/health-news-florida/2026-11-12/florida-awarded-203-million-in-second-year-federal-rural-health-grants',
  'published_date': '2026-11-12',
  'state': 'Florida',
  'angle': 'analysis',
  'summary': "Florida's Year 2 award of $203.8M is about $6.1M (2.9%) below Year 1's $209.9M, the largest dollar "
             "decline of any state. CMS records show Florida made no commitments to any of the program's 19 state "
             'policy actions, a factor CMS weighs in awards without disclosing weights. No Florida official comment '
             'or Year 2 spending plan is reported.'},
 {'title': 'Rural Health Transformation Committee prepares for year two, awarded less than year one',
  'source_name': 'CBS2 Idaho News (KBOI)',
  'url': 'https://idahonews.com/news/local/rural-health-transformation-committee-prepares-for-year-two-awarded-less-than-year-one',
  'published_date': '2026-11-19',
  'state': 'Idaho',
  'angle': 'news',
  'summary': "Reports Idaho is set to receive $182,698,377 for Year 2, about $3.3 million below Year 1's "
             '$185,974,368, and that all Year 1 funds were obligated about two weeks before the deadline. At the Nov '
             '19 committee meeting, Health and Welfare Director Juliet Charron said DHW is asking CMS why the award '
             'dropped; recommendations for Year 2 included releasing solicitations as early as possible, giving the '
             'committee more review time, simplifying applications and exploring AI automation. The article says '
             'Charron is leaving her post in the coming weeks and names no specific Year 2 solicitations or '
             'deadlines.'},
 {'title': 'Indiana plans for nearly $209 million in second round of rural healthcare funds',
  'source_name': 'WFYI / Indiana Public Media',
  'url': 'https://www.ipm.org/2026-12-01/indiana-plans-for-nearly-209-million-in-second-round-of-rural-healthcare-funds',
  'published_date': '2026-12-01',
  'state': 'Indiana',
  'angle': 'news',
  'summary': 'Covers the state Department of Health meeting where the eight GROW regional groups gave Year 1 updates '
             '(shared electronic health records, a mobile dental clinic, badge-tap log-in for nurses in Region Two). '
             'Says Year 2 focus areas are maternal and infant health, chronic disease prevention and technology '
             'upgrades, and that Indiana was among about half of states to get an increase (a little over $2 '
             "million). Health Commissioner Lindsay Weaver describes regions that had been 'suffering in silos'. No "
             'deadlines are given.'},
 {'title': 'Grants helping rural hospitals add services ahead of Medicaid cuts',
  'source_name': 'Kansas News Service / Lawrence Journal-World',
  'url': 'https://www2.ljworld.com/living/health/2026/nov/27/grants-helping-rural-hospitals-add-services-ahead-of-medicaid-cuts/',
  'published_date': '2026-11-27',
  'state': 'Kansas',
  'angle': 'news',
  'summary': 'Profiles how Year 1 RHTP money is being used in Kansas: Wilson Medical Center (Neodesha) expanded its '
             'attached rural health clinic and is recruiting providers, and Labette Medical Center bought a laser '
             'for kidney-stone removal. Notes health systems recently applied for Year 2 funds, that the program is '
             'meant to cushion 2025 federal Medicaid cuts, and quotes KDHE chief of staff Matt Lara saying the '
             "federal government saw that Kansas 'is performing'."},
 {'title': 'Louisiana receives $211.9 million to improve Rural Health Transformation Program',
  'source_name': 'KEDM Public Radio',
  'url': 'https://www.kedm.org/louisiana-news/2026-11-17/louisiana-receives-211-9-million-to-improve-rural-health-transformation-program',
  'published_date': '2026-11-17',
  'state': 'Louisiana',
  'angle': 'news',
  'summary': "Reports LDH's announcement of the Year 2 award ($211.9 million, about $3.5 million above Year 1, "
             'roughly $420.2 million over two years) and Year 2 plans: expanded outreach to potential applicants, a '
             'streamlined application process, additional NOFOs, and regional meetings and webinars on priorities, '
             'eligibility and funding limits. Quotes LDH Secretary Bruce Greenstein and Julie Foster Hagan, '
             "executive director of LDH's Office of Rural Health Transformation and Sustainability. No deadlines or "
             'recipients are given.'},
 {'title': 'Gov. Kehoe announces more than $55M in rural healthcare funding for Missouri',
  'source_name': 'Jefferson City News Tribune',
  'url': 'https://www.newstribune.com/news/2026/nov/10/gov-kehoe-announces-more-than-55m-in-rural/',
  'published_date': '2026-11-10',
  'state': 'Missouri',
  'angle': 'news',
  'summary': "Reports the governor's announcement of more than $55M in new RHTP and Healthier Communities Together "
             'funding opportunities (mobile health units, workforce retention, digital systems, ambient AI, remote '
             'monitoring), says Year 1 delivered $75M in direct awards to 36 rural providers and set up 27 ToRCH '
             'Care Hubs, and lists the Nov 12 and Nov 17 provider webinars. The subtotals do not fully add up to the '
             '$55M headline.'},
 {'title': 'New Mexico receives another $211 million for rural healthcare. Where will it go?',
  'source_name': 'Albuquerque Journal',
  'url': 'https://www.abqjournal.com/business/new-mexico-received-another-211-million-for-rural-healthcare-where-will-it-go/3166821',
  'published_date': '2026-11-23',
  'state': 'New Mexico',
  'angle': 'news',
  'summary': "Reports that about half of New Mexico's Year 1 money has not yet been announced, roughly $47 million "
             'is budgeted for a Rural Health Innovation Fund, and only two initiative awards have been announced so '
             'far (Guidehouse for the rural health center, and up to $74 million for Healthy Horizons hubs). A rural '
             'hospital network leader says the dollars have not started to flow to hospitals. The state must submit '
             'its Year 2 budget by the end of November, and the HCA secretary warns six to eight rural hospitals '
             'could close under Medicaid changes.'},
 {'title': 'New York receives $207M for Rural Transformation Program',
  'source_name': 'The Daily Gazette',
  'url': 'https://www.dailygazette.com/ade/cjfund/health/new-york-207-million-rural-transformation-program-funds/article_93f6aac3-5d0a-4a49-91ec-b58b80e48659.html',
  'published_date': '2026-11-27',
  'state': 'New York',
  'angle': 'news',
  'summary': "Covers New York's roughly $207 million Year 2 award and says the state plans about $79 million for "
             'cybersecurity and telehealth technology and $30 million for technology in the patient-centered medical '
             'home model; recipients are unclear and no new application process was announced. The head of the state '
             'rural health association criticizes the hospital-involvement requirement in planning as having pushed '
             'out grassroots groups and says the program will not offset Medicaid cuts. Plan figures are as reported '
             'by the paper, not from an NYSDOH page.'},
 {'title': "North Dakota's rural health money allocated but details not yet public",
  'source_name': 'North Dakota Monitor (via Valley News Live)',
  'url': 'https://www.valleynewslive.com/2026/11/17/north-dakotas-rural-health-money-allocated-details-not-yet-public/',
  'published_date': '2026-11-17',
  'state': 'North Dakota',
  'angle': 'news',
  'summary': 'Reports that North Dakota met the end-of-October deadline to obligate Year 1 funds, partly by '
             'contracting third parties for applications and awards, and received about 800 Year 1 grant '
             'applications. Recipient names and per-award amounts are not public; the state says a breakdown will '
             'follow once agreements are signed, with contracting expected to finish by end of 2026 or early '
             'January. Year 2 draft budgets are with CMS awaiting approval, budget revisions are due at the end of '
             'November, and the state is considering more third-party partners for Year 2.'},
 {'title': '6 Northeast Ohio hospitals get rural health grants but face other cuts',
  'source_name': 'Ideastream Public Media',
  'url': 'https://www.ideastream.org/health/2026-11-24/6-northeast-ohio-hospitals-receive-rural-health-grants-as-medicaid-cuts-loom',
  'published_date': '2026-11-24',
  'state': 'Ohio',
  'angle': 'news',
  'summary': 'Local look at the one-time grants of just over $1.3 million each to 22 Ohio rural hospitals, six of '
             'them in Northeast Ohio. Names Fisher-Titus Medical Center (technology, an ambulatory pharmacist, a '
             'nephrology clinic) and Ashtabula Regional Medical Center (surgical, lab, respiratory and imaging '
             'equipment, IT), and notes Wooster Community Hospital as a recipient. Hospital leaders say the grants '
             'will not offset Medicaid changes starting next year; the Ohio Hospital Association reports 55% of '
             "Ohio's rural hospitals had a 0% or lower operating margin in 2025."},
 {'title': 'Federal Rural Health Grants Reach Across South Carolina',
  'source_name': 'HERE Columbia',
  'url': 'https://www.herecolumbia.com/2026/11/16/south-carolina-rural-health-transformation-grants-projects/',
  'published_date': '2026-11-16',
  'state': 'South Carolina',
  'angle': 'news',
  'summary': 'Names Year 1 recipients from the 228-grant, $167.3 million round: Hampton Regional Medical Center '
             '(nine grants, $13.3 million), MUSC Health and its rural hospitals (about $18.5 million across 18 '
             'grants, including $4.5 million for telehealth), McLeod Health ($2.8 million obstetric surgical robot) '
             'and ReGenesis Health Care ($440,000 mobile dental unit). Says facility upgrades took the largest '
             'share, about $67.7 million, and that South Carolina is cleared for close to $196 million in Year 2, '
             'with no details on how it will be distributed. Figures are as reported by the outlet.'},
 {'title': 'Vermont to get nearly $190M in federal rural health funding',
  'source_name': 'Vermont Public',
  'url': 'https://vermontpublic.org/local-news/2026-11-12/vermont-to-get-nearly-190m-federal-rural-health-funding',
  'published_date': '2026-11-12',
  'state': 'Vermont',
  'angle': 'news',
  'summary': "Reports Vermont's Year 2 award is about $190M, slightly below Year 1, partly because CMS credited the "
             'state in Year 1 for a certificate-of-need change it did not make. Notes the money offsets little of '
             'the up to 49,000 Medicaid coverage losses state analysts expect, and says Gifford Medical Center will '
             'receive about $3.5M of first-wave funds.'},
 {'title': 'Washington slated to get another $177M in rural health funding',
  'source_name': 'Washington State Standard (via OPB)',
  'url': 'https://www.opb.org/article/2026/11/20/washington-rural-health-funding/',
  'published_date': '2026-11-20',
  'state': 'Washington',
  'angle': 'news',
  'summary': "Covers Washington's $177M Year 2 award, ninth lowest nationally and one of the larger year-over-year "
             'drops, set against expected Medicaid coverage losses. Lists Year 1 spending by category (workforce '
             'over $33M, tribes $19.4M, technology nearly $24M, behavioral health almost $22M, hospitals over $59M) '
             'and says the Year 2 budget is expected by year-end.'},
 {'title': 'Second-Year Rural Health Fund Awards Per Rural Resident Continue to Vary Widely',
  'source_name': 'KFF',
  'url': 'https://www.kff.org/medicaid/second-year-rural-health-fund-awards-per-rural-resident-continue-to-vary-widely/',
  'published_date': '2026-11-13',
  'state': None,
  'angle': 'analysis',
  'summary': 'Levinson and Hulver find Year 2 awards average $200 million per state ($142 million New Jersey to $282 '
             'million Texas), within 4% of Year 1 in every state, and under $100 per rural resident in twelve states '
             'versus over $500 in eight. Notes CMS says it will release state progress reports only on request, and '
             'that first quarterly reports are due Nov 29, 2026.'},
 {'title': 'Rural Health Transformation Program Funding: A Narrow Redistribution for Year 2',
  'source_name': 'American Action Forum',
  'url': 'https://www.americanactionforum.org/weekly-checkup/rural-health-transformation-funding-year-2/',
  'published_date': '2026-11-13',
  'state': None,
  'angle': 'analysis',
  'summary': 'Michael Baker reports 25 states gained and 25 lost funding versus FY2026, with only about $68 million '
             '(under 0.7% of the $10 billion) effectively shifting and a median absolute change of 1.3%. Notes CMS '
             'did not release a full reconciliation of state scores between years.'},
 {'title': 'Rural Health Transformation Program Year 2 awards largely mirror prior-year disbursements',
  'source_name': 'HFMA',
  'url': 'https://www.hfma.org/payment-reimbursement-and-managed-care/rural-health-transformation-program-year-2-awards/',
  'published_date': '2026-11-12',
  'state': None,
  'angle': 'news',
  'summary': 'Describes Year 2 changes from Year 1 as small, reiterates the 15% cap on provider payments and the '
             "program's limits against projected rural Medicaid losses of $137 billion over 10 years."},
 {'title': 'Democrats Demand Answers From Oz After Delay in $50B Rural Health Awards',
  'source_name': 'KFF Health News (via The Daily Yonder)',
  'url': 'https://dailyyonder.com/democrats-demand-answers-from-oz-after-delay-in-50b-rural-health-awards/2026/12/02/',
  'published_date': '2026-12-02',
  'state': None,
  'angle': 'news',
  'summary': 'Sarah Jane Tribble reports on the 18-lawmaker letter to CMS Administrator Oz over the nine-day Year 2 '
             "delay and lack of transparency; Illinois' Year 2 allocation fell about $3 million (roughly 1.5%) with "
             "no explanation given, and CMS did not respond to the outlet's questions. Republication date shown is "
             'Dec 2; the original KFF Health News date was not confirmed.'}]

CHANGELOG_ADD = [{'state': 'Alaska',
  'changed_at': '2026-12-02',
  'summary': 'Year 2 award recorded: $272,653,149.35 (DOH, Nov 17); fall-cycle applicant notifications expected from '
             'December; statewide convening Jan 6-7, 2027 added.'},
 {'state': 'Arkansas',
  'changed_at': '2026-12-02',
  'summary': 'New RHTP Program Director named (Becca Caldwell, Oct 23, working under Director Brad Nye); unverified '
             'press report that the Year 2 funding notice is planned for early January 2027.'},
 {'state': 'Connecticut',
  'changed_at': '2026-12-02',
  'summary': 'Year 2 (Budget Period 2) notice of award dated Nov 6 added: BP2 total $153.65M, cumulative award '
             '$307.9M.'},
 {'state': 'Delaware',
  'changed_at': '2026-12-02',
  'summary': 'Year 2 award of $160,294,521 added (DHSS, Nov 9); total financial assistance award $317.7M; no Year 2 '
             'solicitations yet.'},
 {'state': 'Georgia',
  'changed_at': '2026-12-02',
  'summary': 'Year 2 award of $221.7M added (DCH, Nov 12); public webinar Dec 10 and advisory council meeting Dec 17 '
             'added.'},
 {'state': 'Hawaii',
  'changed_at': '2026-12-02',
  'summary': "Year 2 (FY 2027) award recorded: $189,615,723 per CMS's Nov 9 table; no new Hawaii subawards or "
             'solicitations found.'},
 {'state': 'Idaho',
  'changed_at': '2026-12-02',
  'summary': 'Year 2 award recorded at $182,698,377 (down from $185,974,368); DHW still lists no Year 2 '
             'solicitations; Director Charron reported to be leaving in coming weeks.'},
 {'state': 'Illinois',
  'changed_at': '2026-12-02',
  'summary': 'Year 2 award recorded ($190,458,454); state grant catalog now shows named awardees beyond ICAHN '
             '(IPHCA, CBHA, UIC, ICCB, IDPH, four collaboratives, hospital planning grants).'},
 {'state': 'Indiana',
  'changed_at': '2026-12-02',
  'summary': "Status advanced to 'funds obligated': Governor's Nov 13 release says Year 1 is 100% obligated across "
             '250+ grants; Year 2 award of nearly $209M; $16.2M surplus funds awarded.'},
 {'state': 'Iowa',
  'changed_at': '2026-12-02',
  'summary': 'Year 2 award recorded: $216,007,657.32 (Nov 9); Cardiovascular Health Hub RFP (due Nov 17, about '
             '$33.4M first-year) added.'},
 {'state': 'Kansas',
  'changed_at': '2026-12-02',
  'summary': 'Year 2 award recorded: $225,896,116.63 (Nov 9) with Year 2 program plans incl. new NEMT and '
             "Alzheimer's technology programs; RPGP tentative award date (unverified) added."},
 {'state': 'Kentucky',
  'changed_at': '2026-12-02',
  'summary': 'Year 2 award recorded: $211,330,599; Transportation Support RFA (deadline Nov 6) added.'},
 {'state': 'Louisiana',
  'changed_at': '2026-12-02',
  'summary': 'Year 2 award recorded: $211,858,378; unverified secondary reporting on Year 1 applications and Year 2 '
             'NOFO plans added.'},
 {'state': 'Maine',
  'changed_at': '2026-12-02',
  'summary': "Year 2 award recorded: $190,358,993 per CMS's Nov 9 table."},
 {'state': 'Maryland',
  'changed_at': '2026-12-02',
  'summary': 'Year 2 award recorded ($168.4M; $336,590,949.16 across both budget periods); MDH says Budget Period 2 '
             'funding opportunities come winter 2026; Dec 17 stakeholder webinar listed.'},
 {'state': 'Massachusetts',
  'changed_at': '2026-12-02',
  'summary': 'Year 2 award noted ($158.4M, CMS table Nov 9); no new EOHHS awards, RFAs or announcements found since '
             'the Oct RFA.'},
 {'state': 'Michigan',
  'changed_at': '2026-12-02',
  'summary': 'Subrecipients page now dated Oct 1 (231 named lines, about $161.7M listed); LEO $6.43M technology '
             'grant added (due Nov 24); Year 2 award $170.6M noted.'},
 {'state': 'Minnesota',
  'changed_at': '2026-12-02',
  'summary': 'Per-recipient amounts added for the $12.5M of MDH awards (largest: Office of EMS $9.5M for '
             'treatment-in-place); Year 2 award $190.8M noted; no open solicitations.'},
 {'state': 'Mississippi',
  'changed_at': '2026-12-02',
  'summary': 'Rural GME Expansion Grant (Nov 24 - Dec 22) and Dec 3 Year 2 webinar added; Year 2 award $204.7M '
             'noted.'},
 {'state': 'Missouri',
  'changed_at': '2026-12-02',
  'summary': 'DSS Nov 12 release (named hospitals, Year 2 about $218M) added; Digital Backbone + Ambient AI window '
             '(Nov 18 - Dec 16) and RPM/Digital Innovation windows (Dec 16 - Jan 13) added; $55M+ funding '
             'opportunities noted (unverified detail).'},
 {'state': 'Montana',
  'changed_at': '2026-12-02',
  'summary': "Stage advanced to 'funds obligated' on the state's Nov 9 statement of complete Year 1 obligation; Year "
             '2 award $239.7M and plans added; Center of Excellence council convened Nov 19 (Deloitte and MHREF '
             'named).'},
 {'state': 'Nebraska',
  'changed_at': '2026-12-02',
  'summary': "Stage advanced to 'funds obligated': DHHS says the $218.5M Year 1 award is fully obligated; Year 2 "
             'award $219.2M announced Nov 10.'},
 {'state': 'Nevada',
  'changed_at': '2026-12-02',
  'summary': 'Official BP1 subrecipient report itemizes about $175.2M across 157 projects; CBHT ($2M, due Dec 10) '
             'and Medicaid Reentry (over $10M, due Dec 15) solicitations and BP2 timeline (first RFAs from Dec 29) '
             'added; Year 2 award $182.4M noted.'},
 {'state': 'New Hampshire',
  'changed_at': '2026-12-02',
  'summary': 'FHC Home Health and Community Care RFA (about $4M, due Jan 7, 2027) added; hospital RFA now shows '
             'about $17.5M; primary care award notice listed as delayed; Year 2 award $204.3M noted.'},
 {'state': 'New Jersey',
  'changed_at': '2026-12-02',
  'summary': 'Year 2 award noted ($142.3M, down from $147.25M; CMS table Nov 9); no new state grant round found.'},
 {'state': 'New Mexico',
  'changed_at': '2026-12-02',
  'summary': 'Unverified: HCA release (Nov 18, via wire copy) on $211.04M Year 2 award; local press says about half '
             'of Year 1 funds are still unannounced.'},
 {'state': 'North Carolina',
  'changed_at': '2026-12-02',
  'summary': 'Year 2 award of $216,824,573.30 (NCDHHS, Nov 12) added with Year 2 priorities; public progress webinar '
             'set for Dec 10.'},
 {'state': 'Oklahoma',
  'changed_at': '2026-12-02',
  'summary': 'OU College of Medicine / OU Health named as a recipient: $12.4M in budget period 1 and about $44.3M '
             "expected over five years (residencies, maternal-fetal telehealth, telestroke); per OU's own release."},
 {'state': 'Oregon',
  'changed_at': '2026-12-02',
  'summary': "Year 2 award of $197,254,519.76 (OHA, Nov 9) added: Year 2 mostly builds on Year 1 grants; 'well over "
             "300 organizations' funded so far."},
 {'state': 'Rhode Island',
  'changed_at': '2026-12-02',
  'summary': 'Unverified: Rural Health Innovation Fellowship (RHTP-funded) accepting applications through Jan 30, '
             '2027.'},
 {'state': 'South Carolina',
  'changed_at': '2026-12-02',
  'summary': 'Unverified: first four Tech Catalyst Fund recipients (about $2.2M of a $5M fund) named Nov 10; '
             'hospital recipient detail (MUSC, Hampton Regional) added via local press.'},
 {'state': 'South Dakota',
  'changed_at': '2026-12-02',
  'summary': 'Year 2 award of $187.7M announced Nov 10 (CMS table $187,653,446); Year 2 roadmap runs Oct 2026 to Oct '
             '2027.'},
 {'state': 'Tennessee',
  'changed_at': '2026-12-02',
  'summary': "Year 2 award of $210.34M (Nov 19); TDH's Nov 9 list of 138 projects totaling $422.2M over five years "
             'added by priority area.'},
 {'state': 'Texas',
  'changed_at': '2026-12-02',
  'summary': 'Initiative 2 RFA posted Nov 23, applications due Jan 8, 2027 (replaces the estimated date); HHSC page '
             'now lists Initiative 1, 4 and 6 contract totals.'},
 {'state': 'Utah',
  'changed_at': '2026-12-02',
  'summary': "Status advanced to subawards announced: DHHS's linked awardee document names Year 1 awardees (mostly "
             'fiscal agents); RISE 2.2 Year 2 stipend round due Dec 16; Year 2 award $191.9M.'},
 {'state': 'Vermont', 'changed_at': '2026-12-02', 'summary': 'Year 2 award of $190.0M (CMS table, Nov 9) added.'},
 {'state': 'Virginia',
  'changed_at': '2026-12-02',
  'summary': 'Year 2 award of $195.7M added; three new RFA windows added from the state RFA Navigator (Consumer Tech '
             'due Dec 17; Duals RFP due Dec 21; regional Mobile and Hybrid Care closed Nov 23).'},
 {'state': 'Washington',
  'changed_at': '2026-12-02',
  'summary': 'Year 2 award of $177.1M (CMS table, Nov 9), a decrease from Year 1; Year 2 budget expected by year-end '
             'per press.'},
 {'state': 'West Virginia',
  'changed_at': '2026-12-02',
  'summary': 'Three more named award rounds added: Greenbrier birthing center ~$4M (Nov 5), WVSOM awards $5.3M (Nov '
             '24), Personal Health Accelerator $3.4M (Dec 2); not added to the subaward total.'},
 {'state': 'Wisconsin',
  'changed_at': '2026-12-02',
  'summary': 'Status advanced from RFA issued to subawards announced: DHS pages (Nov 18 and Dec 2) name technology, '
             'dental and CHW grantees and 16 implementation partners; Year 2 award $203.7M (Nov 19).'},
 {'state': 'Wyoming', 'changed_at': '2026-12-02', 'summary': 'Year 2 award of $207.2M (CMS table, Nov 9) added.'}]

FEDERAL_MILESTONES_ADD = [{'title': "Congressional Democrats' bicameral oversight letter to CMS Administrator Oz on RHTP Year 2 delay, "
           'transparency and clawbacks',
  'category': 'other',
  'start_date': '2026-11-24',
  'end_date': None,
  'source_url': 'https://www.bennet.senate.gov/2026/11/24/bennet-budzinski-sewell-colleagues-demand-cms-get-rural-health-transformation-program-dollars-to-the-front-lines/',
  'notes': "Press release on Sen. Bennet's official site dated Nov 24, 2026 (the linked letter PDF's filename is "
           'dated 11.19.26; press coverage dated it Nov 23). Led by Sen. Michael Bennet (D-CO) and Reps. Nikki '
           'Budzinski (D-IL) and Terri Sewell (D-AL), with 15 additional signers. Addressed to CMS Administrator Dr. '
           'Mehmet Oz. Asks CMS for: a public, searchable, downloadable tracking system following funds from award '
           'to expenditure; the metrics for evaluating states and adjusting awards; when CMS may withhold, reduce or '
           'recover funds (including how a 90-day remediation period works) and a commitment not to recover funds '
           'already paid to compliant subrecipients; steps to reach hospitals at greatest risk of closure; and what '
           '"administrative process" delayed complete awards until Nov 9, and whether the Nov 30 revised-budget '
           'deadline will be extended. Requested written responses by Nov 25, 2026 and a briefing. This is a request '
           'from minority-party members, not legislation. KFF Health News (Dec 2) reported CMS had not responded to '
           'its questions and no response to the letter was reported; no CMS reply was found.',
  'confidence': 'confirmed'},
 {'title': 'Revised Budget Period 2 budgets due back to CMS (Nov 30, 2026)',
  'category': 'reporting',
  'start_date': '2026-11-30',
  'end_date': None,
  'source_url': 'https://kffhealthnews.org/rural-health/rural-health-transformation-program-funding-delays-states-cms/',
  'notes': "KFF Health News (Nov 5, 2026) quotes a CMS official's email to states saying budget revisions triggered "
           'by the new Year 2 allocations are "due back to CMS" by Nov. 30. The Bennet/Budzinski/Sewell letter '
           '(above) also refers to a "November 30 revised budget deadline". No CMS page stating this deadline was '
           'found, so it is relayed from press and a congressional letter only. Whether CMS extended it is unknown.',
  'confidence': 'unverified'}]

TOUCHED_STATES = ['Alaska', 'Arkansas', 'Connecticut', 'Delaware', 'Georgia', 'Hawaii', 'Idaho', 'Illinois', 'Indiana', 'Iowa', 'Kansas', 'Kentucky', 'Louisiana', 'Maine', 'Maryland', 'Massachusetts', 'Michigan', 'Minnesota', 'Mississippi', 'Missouri', 'Montana', 'Nebraska', 'Nevada', 'New Hampshire', 'New Jersey', 'New Mexico', 'North Carolina', 'Oklahoma', 'Oregon', 'Rhode Island', 'South Carolina', 'South Dakota', 'Tennessee', 'Texas', 'Utah', 'Vermont', 'Virginia', 'Washington', 'West Virginia', 'Wisconsin', 'Wyoming']
