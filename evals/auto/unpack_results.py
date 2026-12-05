"""把 results-packed/*.json 还原成 results-round6c/、results-round6-gemini/ 目录，score.py 才能读。
用法：python3 unpack_results.py"""
import json, os, glob
here = os.path.dirname(os.path.abspath(__file__))
for pk in glob.glob(os.path.join(here, "results-packed", "*.json")):
    for rel, text in json.load(open(pk, encoding="utf-8")).items():
        p = os.path.join(here, rel)
        os.makedirs(os.path.dirname(p), exist_ok=True)
        open(p, "w", encoding="utf-8").write(text)
print("done")
