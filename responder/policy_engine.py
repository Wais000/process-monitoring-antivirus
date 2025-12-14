from config.policies import POLICIES
from responder.actions import kill_process, suspend_process, dump_memory, log
from responder.quarantine import quarantine_file
from config.settings import QUARANTINE_DIR

def apply_policy(proc):
    name = proc["name"]
    pid = proc["pid"]
    exe = proc.get("exe")
    vt = proc.get("vt", 0)
    mem = proc["mem"]

    # Kill by name
    if name in POLICIES["kill_by_name"]:
        if kill_process(pid):
            quarantine_file(exe, QUARANTINE_DIR)

    # VirusTotal detection threshold
    elif isinstance(vt, int) and vt > POLICIES["vt_detection_limit"]:
        suspend_process(pid)
        dump_memory(pid)
        quarantine_file(exe, QUARANTINE_DIR)

    # High memory usage warning
    elif mem > POLICIES["memory_limit_mb"]:
        log(f"High memory usage warning PID={pid} MEM={mem:.1f}MB")
