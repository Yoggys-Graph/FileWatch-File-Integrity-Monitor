import os
from filewatch import (
    hash_file,
    build_snapshot,
    save_baseline,
    load_baseline,
    compare_snapshots,
)

def write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text)

def test_hash_changes_with_content(tmp_path):
    file = tmp_path / "a.txt"
    write(file, "hello")
    first = hash_file(str(file))
    write(file, "hellp")
    assert hash_file(str(file)) != first

def test_snapshot_includes_subfolders(tmp_path):
    write(tmp_path / "a.txt", "one")
    write(tmp_path / "notes" / "b.txt", "two")
    snapshot = build_snapshot(str(tmp_path))
    assert set(snapshot) == {"a.txt", os.path.join("notes", "b.txt")}

def test_no_changes(tmp_path):
    write(tmp_path / "a.txt", "one")
    snapshot = build_snapshot(str(tmp_path))
    changes = compare_snapshots(snapshot, snapshot)
    assert changes == {"added": [], "modified": [], "deleted": []}

def test_added_modified_deleted(tmp_path):
    write(tmp_path / "keep.txt", "same")
    write(tmp_path / "edit.txt", "before")
    write(tmp_path / "gone.txt", "bye")
    old = build_snapshot(str(tmp_path))

    write(tmp_path / "edit.txt", "after")
    write(tmp_path / "new.txt", "hi")
    (tmp_path / "gone.txt").unlink()
    new = build_snapshot(str(tmp_path))

    changes = compare_snapshots(old, new)
    assert changes["added"] == ["new.txt"]
    assert changes["modified"] == ["edit.txt"]
    assert changes["deleted"] == ["gone.txt"]

def test_baseline_save_and_load(tmp_path):
    write(tmp_path / "a.txt", "one")
    baseline_file = str(tmp_path / "baseline.json")
    saved = save_baseline(str(tmp_path), baseline_file)
    assert load_baseline(baseline_file) == saved

def test_missing_baseline_returns_none(tmp_path):
    assert load_baseline(str(tmp_path / "nope.json")) is None
