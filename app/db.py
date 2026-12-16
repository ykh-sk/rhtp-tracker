import os

import psycopg2
import psycopg2.extras

SCHEMA = """
CREATE TABLE IF NOT EXISTS sources (
    state TEXT PRIMARY KEY,
    official_url TEXT NOT NULL,
    lead_agency TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS awards (
    id SERIAL PRIMARY KEY,
    state TEXT NOT NULL REFERENCES sources(state),
    fiscal_year TEXT NOT NULL,
    amount INTEGER NOT NULL,
    status TEXT NOT NULL,
    source_url TEXT NOT NULL,
    verified_at TEXT NOT NULL,
    subawards_amount INTEGER,
    subawards_label TEXT,
    usaspending_url TEXT
);

CREATE TABLE IF NOT EXISTS status_events (
    id SERIAL PRIMARY KEY,
    state TEXT NOT NULL REFERENCES sources(state),
    status TEXT NOT NULL,
    source_url TEXT NOT NULL,
    event_date TEXT NOT NULL,
    notes TEXT NOT NULL,
    confidence TEXT NOT NULL DEFAULT 'confirmed' CHECK (confidence IN ('confirmed', 'unverified', 'personal'))
);

CREATE TABLE IF NOT EXISTS deadlines (
    id SERIAL PRIMARY KEY,
    state TEXT NOT NULL REFERENCES sources(state),
    title TEXT NOT NULL,
    start_date TEXT NOT NULL,
    end_date TEXT,
    source_url TEXT NOT NULL,
    notes TEXT,
    confidence TEXT NOT NULL DEFAULT 'confirmed' CHECK (confidence IN ('confirmed', 'unverified', 'personal'))
);

CREATE TABLE IF NOT EXISTS state_analysis (
    id SERIAL PRIMARY KEY,
    state TEXT NOT NULL REFERENCES sources(state),
    kind TEXT NOT NULL CHECK (kind IN ('pro', 'con')),
    sort_order INTEGER NOT NULL,
    text TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS commentary (
    id SERIAL PRIMARY KEY,
    title TEXT NOT NULL,
    source_name TEXT NOT NULL,
    url TEXT NOT NULL,
    published_date TEXT,
    state TEXT REFERENCES sources(state),
    angle TEXT NOT NULL CHECK (angle IN ('opinion', 'analysis', 'investigative', 'news')),
    summary TEXT
);

CREATE TABLE IF NOT EXISTS state_overview (
    state TEXT PRIMARY KEY REFERENCES sources(state),
    emphasis TEXT,
    applicant_profile TEXT,
    contact_name TEXT,
    contact_email TEXT,
    contact_note TEXT,
    updated_at TEXT NOT NULL
);

-- One row per MATERIAL change to a state's overview/pillars/analysis/award
-- figures (a number, a status, a contact, a pillar list changing) — not for
-- wording/copy-editing touch-ups. This is what "Updated" badges read from,
-- and it's the audience-facing record of what changed and why.
CREATE TABLE IF NOT EXISTS state_changelog (
    id SERIAL PRIMARY KEY,
    state TEXT NOT NULL REFERENCES sources(state),
    changed_at TEXT NOT NULL,
    summary TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS state_pillars (
    id SERIAL PRIMARY KEY,
    state TEXT NOT NULL REFERENCES sources(state),
    sort_order INTEGER NOT NULL,
    name TEXT NOT NULL,
    source_url TEXT,
    description TEXT
);

ALTER TABLE state_pillars ADD COLUMN IF NOT EXISTS description TEXT;

-- Federal-level (not state-specific) statutory/programmatic milestones for
-- the Rural Health Transformation Program itself: the law, NOFO release,
-- application windows, award notifications, the funds-obligation deadline,
-- reporting cadence. Rendered as its own "Federal guidelines" panel and
-- cross-referenced from the calendar, distinct from any one state's deadlines.
-- Added after initial launch: CREATE TABLE IF NOT EXISTS is a no-op against an
-- existing table, so the column needs its own idempotent migration here too.
ALTER TABLE awards ADD COLUMN IF NOT EXISTS usaspending_url TEXT;

CREATE TABLE IF NOT EXISTS federal_milestones (
    id SERIAL PRIMARY KEY,
    title TEXT NOT NULL,
    category TEXT NOT NULL CHECK (category IN ('statute', 'application', 'award', 'obligation', 'reporting', 'other')),
    start_date TEXT NOT NULL,
    end_date TEXT,
    source_url TEXT NOT NULL,
    notes TEXT,
    confidence TEXT NOT NULL DEFAULT 'confirmed' CHECK (confidence IN ('confirmed', 'unverified', 'personal'))
);

-- Hospital/health-system OPERATORS (the businesses that own and run
-- hospitals) — a curated "business landscape" layer distinct from the
-- per-state RHTP funding data above. Sized small/mid/large/major by
-- hospital_count; see app/health_systems_data.py for the sourced dataset.
CREATE TABLE IF NOT EXISTS health_systems (
    id SERIAL PRIMARY KEY,
    name TEXT NOT NULL,
    tier TEXT NOT NULL CHECK (tier IN ('small', 'mid', 'large', 'major')),
    ownership_type TEXT NOT NULL CHECK (ownership_type IN ('nonprofit', 'for-profit')),
    hq_city TEXT NOT NULL,
    hq_state TEXT NOT NULL,
    hq_lat DOUBLE PRECISION NOT NULL,
    hq_lon DOUBLE PRECISION NOT NULL,
    hospital_count INTEGER NOT NULL,
    notes TEXT,
    source_url TEXT NOT NULL,
    verified_at TEXT NOT NULL,
    confidence TEXT NOT NULL DEFAULT 'confirmed' CHECK (confidence IN ('confirmed', 'approximate'))
);

-- One row per hospital in a curated operator's own official location
-- directory — lets the live Health Systems map tag an individual HIFLD
-- facility as "part of <company>" by matching name/city/state. A snapshot
-- (see app/health_system_rosters_data.py for the sourced list and how it's
-- kept current), not a live feed — deliberately partial: only the operators
-- listed here get tagged, everyone else on the live map reads as
-- unidentified rather than silently guessed.
CREATE TABLE IF NOT EXISTS hospital_roster (
    id SERIAL PRIMARY KEY,
    company TEXT NOT NULL,
    name TEXT NOT NULL,
    city TEXT NOT NULL,
    state TEXT NOT NULL,
    source_url TEXT NOT NULL,
    verified_at TEXT NOT NULL
);

-- Replaces the old client-side HIFLD fetch (its hospital layer turned out to
-- be a frozen 2016-17 snapshot last edited 2018-02-05, not a current source —
-- see README's "How this data stays current"). This is CMS's own "Hospital
-- General Information" dataset (Medicare-registered hospitals; excludes
-- freestanding long-term-care and rehab hospitals, which CMS tracks through
-- separate quality-reporting programs), geocoded once server-side since
-- data.cms.gov sends no CORS headers for a browser to fetch it directly.
-- A bulk import, not hand-curated per row like the tables above — freshness
-- is tracked once for the whole set in cms_hospitals_meta, not per row.
CREATE TABLE IF NOT EXISTS cms_hospitals (
    id TEXT PRIMARY KEY,
    name TEXT NOT NULL,
    address TEXT,
    city TEXT NOT NULL,
    state TEXT NOT NULL,
    zip TEXT,
    county TEXT,
    phone TEXT,
    type TEXT,
    ownership TEXT,
    emergency TEXT,
    rating TEXT,
    lat DOUBLE PRECISION NOT NULL,
    lon DOUBLE PRECISION NOT NULL,
    geo_precision TEXT NOT NULL CHECK (geo_precision IN ('address', 'zip', 'city'))
);

CREATE TABLE IF NOT EXISTS cms_hospitals_meta (
    id INTEGER PRIMARY KEY DEFAULT 1,
    dataset_modified TEXT NOT NULL,
    geocoded_at TEXT NOT NULL,
    row_count INTEGER NOT NULL,
    source_url TEXT NOT NULL,
    CHECK (id = 1)
);

-- Category / strategy-signal taxonomy + a one-line note per system, merged in from the
-- standalone "Health System Atlas". Public, curated, and reloaded by seed.py like the
-- tables above — but UNSOURCED (confidence is always 'unverified'; see
-- app/bd_profiles_data.py for provenance and the hand-written operator crosswalk).
-- bd_key = slug(operator name when matched, else the profile's own name).
CREATE TABLE IF NOT EXISTS bd_profiles (
    bd_key TEXT PRIMARY KEY,
    name TEXT NOT NULL,
    operator_name TEXT,
    match_type TEXT CHECK (match_type IN ('exact', 'renamed', 'partial')),
    hq_place TEXT NOT NULL,
    hq_lat DOUBLE PRECISION NOT NULL,
    hq_lon DOUBLE PRECISION NOT NULL,
    category TEXT NOT NULL,
    strategy_tags TEXT[] NOT NULL DEFAULT '{}',
    note TEXT,
    atlas_names TEXT NOT NULL,
    part_of TEXT,
    basis TEXT NOT NULL,
    confidence TEXT NOT NULL DEFAULT 'unverified' CHECK (confidence = 'unverified')
);

-- AHRQ Compendium of U.S. Health Systems (2023 system file): 639 U.S. health systems with published
-- size, ownership and money figures. A sourced, bulk federal dataset (see app/ahrq_data.py for what is
-- used and why). Home-office coordinates are derived from CMS hospital locations (geo_precision).
CREATE TABLE IF NOT EXISTS ahrq_systems (
    sys_id TEXT PRIMARY KEY,
    name TEXT NOT NULL,
    city TEXT NOT NULL,
    state TEXT NOT NULL,
    lat DOUBLE PRECISION NOT NULL,
    lon DOUBLE PRECISION NOT NULL,
    geo_precision TEXT NOT NULL CHECK (geo_precision IN ('city', 'city-manual', 'state')),
    hospitals INTEGER,
    acute_hospitals INTEGER,
    beds INTEGER,
    discharges INTEGER,
    physician_groups INTEGER,
    physicians INTEGER,
    primary_care_physicians INTEGER,
    nurse_practitioners INTEGER,
    physician_assistants INTEGER,
    nursing_homes INTEGER,
    ownership_code INTEGER,
    ownership TEXT,
    net_revenue BIGINT,
    total_revenue BIGINT,
    major_teaching BOOLEAN,
    very_major_teaching BOOLEAN,
    high_dsh BOOLEAN,
    high_uc_burden BOOLEAN,
    offers_insurance BOOLEAN,
    aha_sysid TEXT
);

-- Hand-written link from this site's systems (operators / BD profiles) to AHRQ systems; see
-- app/ahrq_crosswalk_data.py. bd_key is slug(name) as everywhere else.
CREATE TABLE IF NOT EXISTS ahrq_crosswalk (
    bd_key TEXT PRIMARY KEY,
    sys_id TEXT NOT NULL UNIQUE,
    match_type TEXT NOT NULL CHECK (match_type IN ('exact', 'renamed', 'partial'))
);

ALTER TABLE bd_profiles ADD COLUMN IF NOT EXISTS part_of TEXT;

-- Private BD outreach tracking, written only through the password-gated /api/bd/* routes.
-- Deliberately NOT cleared by seed.py (unlike every table above): this is hand-entered
-- working data, not seed data, so re-seeding the curated tables must never wipe it.
-- bd_key matches bd_profiles.bd_key / slug(health_systems.name).
CREATE TABLE IF NOT EXISTS bd_outreach (
    bd_key TEXT PRIMARY KEY,
    status TEXT NOT NULL DEFAULT 'not_contacted'
        CHECK (status IN ('not_contacted', 'researching', 'contacted', 'in_discussion', 'piloting', 'declined')),
    owner TEXT NOT NULL DEFAULT '',
    notes TEXT NOT NULL DEFAULT '',
    updated_at TIMESTAMPTZ NOT NULL DEFAULT now()
);

-- Private free-text notes per state (e.g. how a round of email outreach went). Written only through the
-- password-gated /api/bd/state_notes routes; like bd_outreach, never cleared by seed.py.
CREATE TABLE IF NOT EXISTS bd_state_notes (
    abbr TEXT PRIMARY KEY,
    note TEXT NOT NULL DEFAULT '',
    updated_at TIMESTAMPTZ NOT NULL DEFAULT now()
);

-- Private hospital target list (CMS non-profit acute / critical-access hospitals, segmented by hospital and system
-- size, with Medicare-activity signals and a hand-verified program layer for the top-ranked hospitals).
-- Loaded by seed.py from app/bd_targets.json, which is NOT committed (this repository is public); served only through
-- the password-gated /api/bd/hospitals route. If the local file is absent, seed.py leaves this table untouched.
CREATE TABLE IF NOT EXISTS bd_target_hospitals (
    ccn TEXT PRIMARY KEY,
    name TEXT NOT NULL,
    city TEXT,
    state TEXT NOT NULL,
    hospital_type TEXT,
    beds INTEGER,
    beds_source TEXT,
    segment TEXT NOT NULL,
    system TEXT,
    system_size TEXT,
    system_basis TEXT,
    meets_criteria TEXT,
    coverage TEXT,
    signals JSONB NOT NULL DEFAULT '{}',
    verified BOOLEAN NOT NULL DEFAULT false,
    v_oncology TEXT,
    v_obesity TEXT,
    v_diabetes TEXT,
    v_orthopedics TEXT,
    v_aging TEXT,
    v_rpm TEXT,
    v_note TEXT,
    flags TEXT
);

-- Private BD data layers (e.g. "jami": competitor customers, "annie": a teammate's PfH target list with contacts).
-- One row per layer; payload is {"source": ..., "items": [...]}. Written only through the password-gated
-- PUT /api/bd/layers/<key> (the Outreach tab's "Data layers" import) or by seed.py from app/bd_layers.json,
-- which is NOT committed (this repository is public). Never cleared by seed.py. main.py also runs
-- BD_LAYERS_DDL on first use, so a deploy works before anyone re-seeds.
CREATE TABLE IF NOT EXISTS bd_layers (
    layer_key TEXT PRIMARY KEY,
    source TEXT NOT NULL DEFAULT '',
    payload JSONB NOT NULL,
    updated_at TIMESTAMPTZ NOT NULL DEFAULT now()
);

-- Failed BD logins, kept only to throttle guessing (per client IP, short window). Not seed data.
CREATE TABLE IF NOT EXISTS bd_login_failures (
    ip TEXT NOT NULL,
    at TIMESTAMPTZ NOT NULL DEFAULT now()
);

CREATE TABLE IF NOT EXISTS bd_files (
    name TEXT PRIMARY KEY,
    content BYTEA NOT NULL,
    updated_at TIMESTAMPTZ NOT NULL DEFAULT now()
);
"""


_DSN_ENV_VARS = ("DATABASE_URL", "POSTGRES_URL", "DATABASE_URL_UNPOOLED", "POSTGRES_URL_NON_POOLING")


def get_connection():
    dsn = next((os.environ[name] for name in _DSN_ENV_VARS if os.environ.get(name)), None)
    if not dsn:
        raise RuntimeError(
            "No database connection string found. Set DATABASE_URL to your Neon connection string "
            "(export DATABASE_URL=... locally — Vercel's Neon integration sets this, or one of "
            f"{_DSN_ENV_VARS[1:]}, automatically in production)."
        )
    return psycopg2.connect(dsn, cursor_factory=psycopg2.extras.RealDictCursor)


def init_db():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(SCHEMA)
    conn.commit()
    conn.close()


def query(conn, sql, params=None):
    """SELECT helper: returns a list of dict-like rows."""
    cur = conn.cursor()
    cur.execute(sql, params or {})
    return cur.fetchall()


def execute(conn, sql, params=None):
    """INSERT/UPDATE/DELETE helper for a single statement."""
    cur = conn.cursor()
    cur.execute(sql, params or {})


def execute_many(conn, sql, param_list):
    # executemany() sends one row per network round trip, which took long enough over a distant
    # connection for seed.py to time out. execute_batch() sends many statements per round trip.
    cur = conn.cursor()
    psycopg2.extras.execute_batch(cur, sql, param_list, page_size=500)
