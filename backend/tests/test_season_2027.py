import json

from apex.ingestion.normalize import DATA_DIR, load_circuits, load_seed


def test_2027_seed_calendar_and_grid():
    s = load_seed(2027)
    assert len(s.events) == 24 and sum(e.has_sprint for e in s.events) == 10
    assert all(e.status == "scheduled" for e in s.events) and not s.results
    assert len(s.drivers) == 22 and len(s.teams) == 11
    circuits = load_circuits()
    assert all(e.circuit_id in circuits and circuits[e.circuit_id].get("type") for e in s.events)


def test_2027_entry_list_matches_seed_grid():
    entries = json.loads((DATA_DIR / "entries" / "2027.json").read_text())
    registry = json.loads((DATA_DIR / "registry" / "registry.json").read_text())["drivers"]
    r1 = next(e for e in entries if e["round"] == 1)
    assert r1["status"] == "confirmed" and len(set(r1["drivers"])) == 22
    seed_ids = {registry[d]["source_ids"]["seed"] for d in r1["drivers"]}
    assert seed_ids == set(load_seed(2027).drivers)
