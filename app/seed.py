"""Load app/seed_data.py into the Postgres database at DATABASE_URL.

Safe to re-run: clears and reloads all rows. Usage:
    export DATABASE_URL="<your Neon connection string>"
    python3 app/seed.py
"""

import json
from pathlib import Path

from db import get_connection, init_db, execute, execute_many
from seed_data import (
    SOURCES, AWARDS, STATUS_EVENTS, DEADLINES, ANALYSIS, COMMENTARY,
    STATE_OVERVIEW, STATE_PILLARS, STATE_CHANGELOG, FEDERAL_MILESTONES,
)
from health_systems_data import HEALTH_SYSTEMS
from health_system_rosters_data import HOSPITAL_ROSTERS
from bd_profiles_data import BD_PROFILES, slugify
from ahrq_data import load_ahrq_systems
from ahrq_crosswalk_data import AHRQ_CROSSWALK
try:
    # Private starting records (the team's outreach history). Deliberately NOT committed — see .gitignore —
    # because this repository is public and the Outreach tab is meant to sit behind the password.
    from bd_initial_data import INITIAL_OUTREACH, INITIAL_STATE_NOTES
except ImportError:
    INITIAL_OUTREACH, INITIAL_STATE_NOTES = [], {}

BD_TARGETS_PATH = Path(__file__).resolve().parent / "bd_targets.json"  # private, gitignored — see db.py
BD_LAYERS_PATH = Path(__file__).resolve().parent / "bd_layers.json"  # private, gitignored — see db.py
BD_ATLAS_XLSX_PATH = Path(__file__).parent / "bd_atlas.xlsx"
BD_ATLAS_XLSX_NAME = "health-systems-atlas.xlsx"
CMS_HOSPITALS_PATH = Path(__file__).resolve().parent / "data" / "cms_hospitals.json"
CMS_DATASET_MODIFIED = "2026-07-22"  # data.cms.gov's own stated "modified" date for this dataset
CMS_GEOCODED_AT = "2026-09-21"  # when this project last fetched + geocoded it
CMS_SOURCE_URL = "https://data.cms.gov/provider-data/dataset/xubh-q36u"


def seed():
    init_db()
    conn = get_connection()

    execute(conn, "DELETE FROM cms_hospitals_meta")
    execute(conn, "DELETE FROM cms_hospitals")
    execute(conn, "DELETE FROM hospital_roster")
    execute(conn, "DELETE FROM ahrq_crosswalk")
    execute(conn, "DELETE FROM ahrq_systems")
    execute(conn, "DELETE FROM bd_profiles")  # bd_outreach is intentionally NOT cleared — see db.py
    execute(conn, "DELETE FROM health_systems")
    execute(conn, "DELETE FROM federal_milestones")
    execute(conn, "DELETE FROM state_changelog")
    execute(conn, "DELETE FROM state_pillars")
    execute(conn, "DELETE FROM state_overview")
    execute(conn, "DELETE FROM commentary")
    execute(conn, "DELETE FROM state_analysis")
    execute(conn, "DELETE FROM deadlines")
    execute(conn, "DELETE FROM status_events")
    execute(conn, "DELETE FROM awards")
    execute(conn, "DELETE FROM sources")

    execute_many(
        conn,
        "INSERT INTO sources (state, official_url, lead_agency) VALUES (%(state)s, %(official_url)s, %(lead_agency)s)",
        SOURCES,
    )
    execute_many(
        conn,
        """INSERT INTO awards (state, fiscal_year, amount, status, source_url, verified_at, subawards_amount, subawards_label, usaspending_url)
           VALUES (%(state)s, %(fiscal_year)s, %(amount)s, %(status)s, %(source_url)s, %(verified_at)s, %(subawards_amount)s, %(subawards_label)s, %(usaspending_url)s)""",
        AWARDS,
    )
    execute_many(
        conn,
        """INSERT INTO status_events (state, status, source_url, event_date, notes, confidence)
           VALUES (%(state)s, %(status)s, %(source_url)s, %(event_date)s, %(notes)s, %(confidence)s)""",
        STATUS_EVENTS,
    )
    execute_many(
        conn,
        """INSERT INTO deadlines (state, title, start_date, end_date, source_url, notes, confidence)
           VALUES (%(state)s, %(title)s, %(start_date)s, %(end_date)s, %(source_url)s, %(notes)s, %(confidence)s)""",
        DEADLINES,
    )
    execute_many(
        conn,
        """INSERT INTO commentary (title, source_name, url, published_date, state, angle, summary)
           VALUES (%(title)s, %(source_name)s, %(url)s, %(published_date)s, %(state)s, %(angle)s, %(summary)s)""",
        COMMENTARY,
    )

    analysis_rows = []
    for state, entry in ANALYSIS.items():
        for i, text in enumerate(entry.get("pros", [])):
            analysis_rows.append({"state": state, "kind": "pro", "sort_order": i, "text": text})
        for i, text in enumerate(entry.get("cons", [])):
            analysis_rows.append({"state": state, "kind": "con", "sort_order": i, "text": text})
    execute_many(
        conn,
        "INSERT INTO state_analysis (state, kind, sort_order, text) VALUES (%(state)s, %(kind)s, %(sort_order)s, %(text)s)",
        analysis_rows,
    )

    overview_rows = [{"state": state, **entry} for state, entry in STATE_OVERVIEW.items()]
    execute_many(
        conn,
        """INSERT INTO state_overview (state, emphasis, applicant_profile, contact_name, contact_email, contact_note, updated_at)
           VALUES (%(state)s, %(emphasis)s, %(applicant_profile)s, %(contact_name)s, %(contact_email)s, %(contact_note)s, %(updated_at)s)""",
        overview_rows,
    )

    pillar_rows = []
    for state, items in STATE_PILLARS.items():
        for i, (name, description) in enumerate(items):
            pillar_rows.append({"state": state, "sort_order": i, "name": name, "source_url": None, "description": description})
    execute_many(
        conn,
        """INSERT INTO state_pillars (state, sort_order, name, source_url, description)
           VALUES (%(state)s, %(sort_order)s, %(name)s, %(source_url)s, %(description)s)""",
        pillar_rows,
    )

    if STATE_CHANGELOG:
        execute_many(
            conn,
            "INSERT INTO state_changelog (state, changed_at, summary) VALUES (%(state)s, %(changed_at)s, %(summary)s)",
            STATE_CHANGELOG,
        )

    if FEDERAL_MILESTONES:
        execute_many(
            conn,
            """INSERT INTO federal_milestones (title, category, start_date, end_date, source_url, notes, confidence)
               VALUES (%(title)s, %(category)s, %(start_date)s, %(end_date)s, %(source_url)s, %(notes)s, %(confidence)s)""",
            FEDERAL_MILESTONES,
        )

    execute_many(
        conn,
        """INSERT INTO health_systems
           (name, tier, ownership_type, hq_city, hq_state, hq_lat, hq_lon, hospital_count, notes, source_url, verified_at, confidence)
           VALUES (%(name)s, %(tier)s, %(ownership_type)s, %(hq_city)s, %(hq_state)s, %(hq_lat)s, %(hq_lon)s,
                   %(hospital_count)s, %(notes)s, %(source_url)s, %(verified_at)s, %(confidence)s)""",
        HEALTH_SYSTEMS,
    )

    execute_many(
        conn,
        """INSERT INTO bd_profiles
           (bd_key, name, operator_name, match_type, hq_place, hq_lat, hq_lon, category, strategy_tags,
            note, atlas_names, part_of, basis, confidence)
           VALUES (%(bd_key)s, %(name)s, %(operator_name)s, %(match_type)s, %(hq_place)s, %(hq_lat)s, %(hq_lon)s,
                   %(category)s, %(strategy_tags)s, %(note)s, %(atlas_names)s, %(part_of)s, %(basis)s, %(confidence)s)""",
        BD_PROFILES,
    )

    roster_rows = [
        {"company": r["company"], "source_url": r["source_url"], "verified_at": r["verified_at"], **h}
        for r in HOSPITAL_ROSTERS
        for h in r["hospitals"]
    ]
    execute_many(
        conn,
        """INSERT INTO hospital_roster (company, name, city, state, source_url, verified_at)
           VALUES (%(company)s, %(name)s, %(city)s, %(state)s, %(source_url)s, %(verified_at)s)""",
        roster_rows,
    )

    cms_hospitals = json.loads(CMS_HOSPITALS_PATH.read_text())
    ahrq_systems = load_ahrq_systems(cms_hospitals)
    cols = list(ahrq_systems[0].keys())
    execute_many(
        conn,
        f"INSERT INTO ahrq_systems ({', '.join(cols)}) VALUES ({', '.join(f'%({c})s' for c in cols)})",
        ahrq_systems,
    )
    ahrq_ids = {s["sys_id"] for s in ahrq_systems}
    crosswalk_rows = [{"bd_key": slugify(name), "sys_id": sid, "match_type": mt} for name, (sid, mt) in AHRQ_CROSSWALK.items()]
    assert all(r["sys_id"] in ahrq_ids for r in crosswalk_rows), "crosswalk names an AHRQ id that is not in the file"
    execute_many(
        conn,
        "INSERT INTO ahrq_crosswalk (bd_key, sys_id, match_type) VALUES (%(bd_key)s, %(sys_id)s, %(match_type)s)",
        crosswalk_rows,
    )
    execute_many(
        conn,
        """INSERT INTO cms_hospitals
           (id, name, address, city, state, zip, county, phone, type, ownership, emergency, rating, lat, lon, geo_precision)
           VALUES (%(id)s, %(name)s, %(address)s, %(city)s, %(state)s, %(zip)s, %(county)s, %(phone)s, %(type)s,
                   %(ownership)s, %(emergency)s, %(rating)s, %(lat)s, %(lon)s, %(geo_precision)s)""",
        cms_hospitals,
    )
    execute(
        conn,
        """INSERT INTO cms_hospitals_meta (id, dataset_modified, geocoded_at, row_count, source_url)
           VALUES (1, %(dataset_modified)s, %(geocoded_at)s, %(row_count)s, %(source_url)s)""",
        {
            "dataset_modified": CMS_DATASET_MODIFIED,
            "geocoded_at": CMS_GEOCODED_AT,
            "row_count": len(cms_hospitals),
            "source_url": CMS_SOURCE_URL,
        },
    )

    # Private starting records: ON CONFLICT DO NOTHING, so a re-seed never overwrites later edits.
    execute_many(
        conn,
        """INSERT INTO bd_outreach (bd_key, status, owner, notes) VALUES (%(bd_key)s, %(status)s, %(owner)s, %(notes)s)
           ON CONFLICT (bd_key) DO NOTHING""",
        INITIAL_OUTREACH,
    )
    execute_many(
        conn,
        "INSERT INTO bd_state_notes (abbr, note) VALUES (%(abbr)s, %(note)s) ON CONFLICT (abbr) DO NOTHING",
        [{"abbr": a, "note": n} for a, n in INITIAL_STATE_NOTES.items()],
    )

    # Private target-hospital list: reloaded only when the local (gitignored) file exists.
    targets = json.loads(BD_TARGETS_PATH.read_text()) if BD_TARGETS_PATH.exists() else None
    if targets is not None:
        execute(conn, "DELETE FROM bd_target_hospitals")
        cols = list(targets[0].keys())
        execute_many(
            conn,
            f"INSERT INTO bd_target_hospitals ({', '.join(cols)}) VALUES ({', '.join(f'%({c})s' for c in cols)})",
            [{**t, "signals": json.dumps(t["signals"])} for t in targets],
        )
        print(f"Loaded {len(targets)} private target hospitals.")
    else:
        print("No app/bd_targets.json here: bd_target_hospitals left as it is.")

    # Private BD data layers (JAMI, Annie, ...): upserted only when the local (gitignored) file exists. A layer
    # missing from the file is left as it is, so a teammate's later import through the Outreach tab survives.
    layers = json.loads(BD_LAYERS_PATH.read_text()) if BD_LAYERS_PATH.exists() else None
    if layers is not None:
        for key, layer in layers.items():
            execute(
                conn,
                """INSERT INTO bd_layers (layer_key, source, payload) VALUES (%(k)s, %(s)s, %(p)s)
                   ON CONFLICT (layer_key) DO UPDATE SET source = EXCLUDED.source, payload = EXCLUDED.payload, updated_at = now()""",
                {"k": key, "s": layer.get("source", ""), "p": json.dumps(layer)},
            )
        summary = ", ".join(f"{k} ({len(v.get('items', []))})" for k, v in layers.items())
        print(f"Loaded private BD layers: {summary}.")
    else:
        print("No app/bd_layers.json here: bd_layers left as it is.")

    # Signed-in-only Excel download. It lives in the DB because this repo is public.
    if BD_ATLAS_XLSX_PATH.exists():
        execute(
            conn,
            """INSERT INTO bd_files (name, content) VALUES (%(n)s, %(c)s)
               ON CONFLICT (name) DO UPDATE SET content = EXCLUDED.content, updated_at = now()""",
            {"n": BD_ATLAS_XLSX_NAME, "c": BD_ATLAS_XLSX_PATH.read_bytes()},
        )
        print("Loaded the private Excel download.")
    else:
        print("No app/bd_atlas.xlsx here: the Excel download is left as it is.")

    conn.commit()
    conn.close()
    print(
        f"Seeded {len(SOURCES)} sources, {len(AWARDS)} awards, {len(STATUS_EVENTS)} status events, "
        f"{len(DEADLINES)} deadlines, {len(COMMENTARY)} commentary links, {len(analysis_rows)} analysis rows, "
        f"{len(overview_rows)} overviews, {len(pillar_rows)} pillars, {len(STATE_CHANGELOG)} changelog entries, "
        f"{len(FEDERAL_MILESTONES)} federal milestones, {len(HEALTH_SYSTEMS)} health systems, "
        f"{len(BD_PROFILES)} BD profiles, {len(ahrq_systems)} AHRQ systems ({len(crosswalk_rows)} linked), "
        f"{len(roster_rows)} hospital roster rows across {len(HOSPITAL_ROSTERS)} operators, "
        f"{len(cms_hospitals)} CMS hospitals."
    )


if __name__ == "__main__":
    seed()
