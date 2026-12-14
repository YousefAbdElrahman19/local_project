
INSERT INTO silver.countries_snapshot (
    run_id, alpha_3, alpha_2, ccn3, cioc,
    common_name, official_name, has_missing_name,
    native_names, translations, alternates, capitals,
    flag, flag_emoji, region, subregion, area_km2, area_miles2,
    borders, continents, latitude, longitude,
    currencies, languages, population, timezones, tlds,
    postal_code, government_type, landlocked, memberships,
    extracted_at
)
SELECT
    run_id,
    payload->'codes'->>'alpha_3',
    payload->'codes'->>'alpha_2',
    payload->'codes'->>'ccn3',
    payload->'codes'->>'cioc',
    coalesce(payload->'names'->>'common', ''),
    trim(payload->'names'->>'official'),
    (coalesce(payload->'names'->>'common', '') = ''),
    payload->'names'->'native',
    payload->'names'->'translations',
    payload->'names'->'alternates',
    payload->'capitals',
    (payload->>'flag')::jsonb,
    (payload->>'flag')::jsonb->>'emoji',
    payload->>'region',
    payload->>'subregion',
    (payload->'area'->>'kilometers')::numeric,
    (payload->'area'->>'miles')::numeric,
    payload->'borders',
    payload->'continents',
    (payload->'coordinates'->>'lat')::numeric,
    (payload->'coordinates'->>'lng')::numeric,
    payload->'currencies',
    payload->'languages',
    (payload->>'population')::bigint,
    payload->'timezones',
    payload->'tlds',
    payload->'postal_code',
    payload->>'government_type',
    (payload->>'landlocked')::boolean,
    payload->'memberships',
    extracted_at
FROM bronze.countries_raw
WHERE run_id IS NOT NULL
ON CONFLICT (run_id, alpha_3) DO NOTHING;