import logging
import os
import shutil
import subprocess
import psutil
from datetime import datetime

logging.basicConfig(
    filename="logs/antivirus.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def log(msg):
    logging.info(msg)

def kill_process(pid):
    try:
        psutil.Process(pid).kill()
        log(f"Killed process PID={pid}")
        return True
    except Exception as e:
        log(f"Kill failed PID={pid}: {e}")
        return False


def suspend_process(pid):
    try:
        psutil.Process(pid).suspend()
        log(f"Suspended process PID={pid}")
        return True
    except Exception as e:
        log(f"Suspend failed PID={pid}: {e}")
        return False


def dump_memory(pid):
    try:
        subprocess.run(
            ["tools/procdump.exe", "-ma", str(pid)],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL
        )
        log(f"Memory dump created PID={pid}")
    except Exception as e:
        log(f"Memory dump failed PID={pid}: {e}")
