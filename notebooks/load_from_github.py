# Creates in this Fabric workspace every notebook listed in index.txt that is not there yet
import requests                                   # to download files from GitHub
base = "https://raw.githubusercontent.com/pankajp1408/fabric-qa-lab/main/notebooks/"
have = {n.displayName for n in notebookutils.notebook.list()}      # notebooks already in the workspace
for name in requests.get(base + "index.txt", timeout=60).text.split():
    if name in have:                              # never overwrite an existing notebook
        print("already there:", name)
        continue
    reply = requests.get(base + name + ".ipynb", timeout=60)       # download one notebook
    reply.raise_for_status()                      # stop if the download failed
    notebookutils.notebook.create(name, "Loaded from GitHub", reply.text)
    print("created:", name)
