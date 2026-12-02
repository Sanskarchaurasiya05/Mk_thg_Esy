import sys
from datetime import datetime, timezone

from .collector import check_directory, get_cpu_info, get_system_info


def run_checks(dirs):
    errors = []
    report = {"timestamp": datetime.now(timezone.utc).isoformat()}

    for name, func in (("system_info", get_system_info), ("cpu", get_cpu_info)):
        try:
            report[name] = func()
        except Exception as exc:
            report[name] = None
            errors.append(f"{name}: {type(exc).__name__}: {exc}")

    sysinfo = report.get("system_info") or {}
    report["system"] = sysinfo.get("system", "unknown")
    report["python_version"] = sysinfo.get("python_version", "unknown")

    directories = [check_directory(d) for d in dirs]
    report["directories"] = directories

    checks = {"python_available": bool(sys.executable)}
    for d in directories:
        checks[f"{d['path']}_exists"] = d["exists"]
        if d["error"]:
            errors.append(f"{d['path']}: {d['error']}")

    report["checks"] = checks
    report["errors"] = errors

    failed = [k for k, v in checks.items() if not v]
    if errors or len(failed) == len(checks):
        report["status"] = "unhealthy"
    elif failed:
        report["status"] = "degraded"
    else:
        report["status"] = "healthy"
    return report