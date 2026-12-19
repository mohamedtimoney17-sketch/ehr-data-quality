"""Local FHIR-style training records. No real patients or identifiers."""
from random import Random
from pathlib import Path
import json

def generate():
    rng = Random(27)
    patients = [dict(resourceType="Patient", id=f"demo-{i}") for i in range(120)]
    entries = patients.copy()
    for i in range(480):
        site = ["North", "Central", "South"][i // 160]
        error = rng.randrange(100)
        person = "unmatched" if error < 3 else patients[i % 120]["id"]
        row = dict(resourceType="Observation", id=f"obs-{i}",
                   status="entered-in-error" if 3 <= error < 5 else "final",
                   code={"coding":[{"system":"http://loinc.org","code":"29463-7"}]},
                   performer=[{"display":site}], subject={"reference":f"Patient/{person}"})
        if 5 <= error < 9:
            row["dataAbsentReason"]={"text":"unknown"}
        else:
            unit = "[lb_av]" if 9 <= error < (24 if site=="Central" else 12) else "kg"
            row["valueQuantity"]={"value":round(rng.uniform(50,100)*(2.20462 if unit!="kg" else 1),1),
                                  "system":"http://unitsofmeasure.org","code":unit}
        entries.append(row)
    bundle = dict(resourceType="Bundle",type="collection",entry=[{"resource":r} for r in entries])
    Path(__file__).with_name("bundle.json").write_text(json.dumps(bundle,indent=2))

def flatten():
    generate()
    items=[e["resource"] for e in json.loads(Path(__file__).with_name("bundle.json").read_text())["entry"]]
    ids=[r["id"] for r in items if r["resourceType"]=="Patient"]
    observations=[]
    for r in items:
        if r["resourceType"]!="Observation":
            continue
        q=r.get("valueQuantity",{})
        observations.append(dict(obs_id=r["id"],site=r["performer"][0]["display"],
            subject=r["subject"]["reference"],status=r["status"],value=q.get("value"),unit=q.get("code")))
    assert len(ids)==len(set(ids))==120 and len(observations)==480
    assert len({o['obs_id'] for o in observations})==480
    return ids,observations
