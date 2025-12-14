import os
import shutil
from responder.actions import log

def quarantine_file(path, quarantine_dir):
    if not path or not os.path.exists(path):
        return

    os.makedirs(quarantine_dir, exist_ok=True)
    filename = os.path.basename(path)
    dest = os.path.join(quarantine_dir, filename)

    try:
        shutil.move(path, dest)
        log(f"Quarantined file: {path}")
    except Exception as e:
        log(f"Quarantine failed: {e}")
