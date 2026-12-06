import json, pathlib

META = pathlib.Path("meta.json")

def save_meta(note_id, meta):
    data = json.loads(META.read_text()) if META.exists() else {}
    data[note_id] = meta
    META.write_text(json.dumps(data))
