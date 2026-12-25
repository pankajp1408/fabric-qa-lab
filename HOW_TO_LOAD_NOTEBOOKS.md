# How to load lab notebooks into Fabric without manual import

Written 25 Dec 2026.

## Where things are
- Repository (public): https://github.com/pankajp1408/fabric-qa-lab , folder `notebooks/`
- `notebooks/index.txt`: names of all notebooks to load, one per line, without `.ipynb`
- Fabric workspace `ws_devlearning`, notebook `Load_from_GitHub`

## Add a new notebook
1. Upload `<name>.ipynb` to `notebooks/` (GitHub web page > Add file > Upload files).
2. Add `<name>` as a new line in `notebooks/index.txt`.
3. Open `Load_from_GitHub` in Fabric and click Run all.

The loader only creates notebooks that are missing. It never overwrites or deletes.
To replace a notebook, load it under a new name.

## Status
Tested on 25 Dec 2026: the run succeeded in under 3 minutes (19 already there, 6 created,
including `Loader_test`). If a run stops with HTTP 430 (Spark capacity full), wait until
other Spark sessions end and run it again.

## Rules
- The repository is public: fake data only, no keys, no client or company material.
- Stop the Spark session after the run.
