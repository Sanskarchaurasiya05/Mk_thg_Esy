import os
import platform
import sys
from pathlib import Path


def get_system_info():
    return {
        "system": platform.system() or "unknown",
        "os_release": platform.release(),
        "python_version": platform.python_version(),
        "python_executable": sys.executable,
    }


def get_cpu_info():
    info = {
        "architecture": platform.machine() or "unknown",
        "processor": platform.processor() or "unknown",
        "logical_cores": os.cpu_count(),
    }
    try:
        l1, l5, l15 = os.getloadavg()
        info["load_average"] = {"1m": l1, "5m": l5, "15m": l15}
    except (AttributeError, OSError):
        info["load_average"] = None
    return info


def check_directory(path_str):
    result = {"path": path_str, "exists": False, "is_directory": False,
              "readable": False, "error": None}
    try:
        path = Path(path_str).expanduser()
        result["exists"] = path.exists()
        result["is_directory"] = path.is_dir()
        result["readable"] = result["is_directory"] and os.access(path, os.R_OK)
    except (OSError, RuntimeError, ValueError) as exc:
        result["error"] = f"{type(exc).__name__}: {exc}"
    return result