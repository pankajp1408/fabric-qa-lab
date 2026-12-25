# fabric-qa-lab

Practice QA run for DataStage-to-Fabric style checks. All data here is synthetic.

## Run it in Microsoft Fabric (no file upload needed)

1. Create a notebook and attach a practice lakehouse (for example `lh_ds_lab`) as the default.
2. Paste this into the first cell and run it.

```python
# 1) tools to download a file and read it
import urllib.request, json
# 2) address of the practice QA notebook in GitHub
u = "https://raw.githubusercontent.com/pankajp1408/fabric-qa-lab/main/QA_Run.ipynb"
# 3) download it and run its code cells one by one; stop at the first error
for c in json.load(urllib.request.urlopen(u))["cells"]: c["cell_type"] == "code" and get_ipython().run_cell("".join(c["source"])).raise_error()
```

3. Success looks like: `Engine self-test OK: 48 checks behaved as expected`.
   The `FAIL` lines marked `Seeded defect` are deliberate: they show the checker catching planted mistakes.
4. Stop the Spark session when done.

The run writes its files to `Files/QA_Kit` in the attached lakehouse.

## Rules

- Public repository: practice data only. Never add real client jobs, data, names or passwords.
- A ready notebook named `QA_Run_from_GitHub` already exists in the practice workspace.
