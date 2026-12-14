
CREATE SCHEMA IF NOT EXISTS bronze;
CREATE SCHEMA IF NOT EXISTS silver;
CREATE SCHEMA IF NOT EXISTS gold;

DROP TABLE IF EXISTS silver.countries_snapshot;

CREATE TABLE IF NOT EXISTS bronze.countries_raw (
  id bigserial PRIMARY KEY,
  payload jsonb NOT NULL,
  extracted_at timestamptz NOT NULL DEFAULT now(),
  run_id uuid
);

CREATE TABLE IF NOT EXISTS silver.countries_snapshot (
    run_id           uuid NOT NULL,
    alpha_3          text NOT NULL,
    has_missing_code boolean,
    alpha_2          text,
    ccn3             text,
    cioc             text,
    common_name      text,
    official_name    text,
    has_missing_name boolean,
    native_names     jsonb,
    translations     jsonb,
    alternates       jsonb,
    capitals         jsonb,
    flag             jsonb,
    flag_emoji       text,
    region           text,
    subregion        text,
    area_km2         numeric,
    area_miles2      numeric,
    borders          jsonb,
    continents       jsonb,
    latitude         numeric,
    longitude        numeric,
    currencies       jsonb,
    languages        jsonb,
    population       bigint,
    timezones        jsonb,
    tlds             jsonb,
    postal_code      jsonb,
    government_type  text,
    landlocked       boolean,
    memberships      jsonb,
    extracted_at     timestamptz,
    snapshot_date    date NOT NULL DEFAULT current_date,
    PRIMARY KEY (run_id, alpha_3)
);