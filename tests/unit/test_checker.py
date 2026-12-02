from modules.system_health import run_checks


def test_existing_directory_is_healthy(tmp_path):
    report = run_checks([str(tmp_path)])
    assert report["status"] == "healthy"


def test_missing_directory_is_degraded(tmp_path):
    missing = tmp_path / "does_not_exist"
    report = run_checks([str(tmp_path), str(missing)])
    assert report["status"] == "degraded"
    assert report["checks"][f"{missing}_exists"] is False


def test_report_has_required_fields(tmp_path):
    report = run_checks([str(tmp_path)])
    for key in ("system", "python_version", "status", "checks", "errors"):
        assert key in report