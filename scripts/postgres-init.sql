CREATE TABLE IF NOT EXISTS rrie_manifest (
    run_id text PRIMARY KEY,
    config_fingerprint text NOT NULL,
    dataset_fingerprint text NOT NULL,
    status text NOT NULL,
    created_at timestamptz NOT NULL DEFAULT now()
);
