import psutil
import time
from rich.table import Table

def get_processes():
    """
    Collect running processes with:
    - name, pid, exe path
    - CPU % (non-blocking)
    - Memory in MB
    """
    processes = []

    # Warm-up for CPU %
    for proc in psutil.process_iter():
        try:
            proc.cpu_percent(interval=None)
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            continue
    time.sleep(0.2)  # short delay to get accurate CPU %

    for proc in psutil.process_iter(attrs=['pid', 'name', 'exe']):
        try:
            processes.append({
                "name": proc.info['name'] or "N/A",
                "pid": proc.info['pid'],
                "exe": proc.info['exe'],
                "cpu": proc.cpu_percent(interval=None),
                "mem": proc.memory_info().rss / (1024 * 1024)
            })
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            continue

    return processes

def build_table(processes):
    """
    Build a Rich table to display process information
    """
    table = Table(title="🛡️ Process Monitoring Antivirus")

    table.add_column("Process Name", style="cyan", no_wrap=True)
    table.add_column("PID", style="magenta")
    table.add_column("CPU %", justify="right")
    table.add_column("Memory (MB)", justify="right")
    table.add_column("VT Detections", justify="right")

    if not processes:
        table.add_row("No processes found", "-", "-", "-", "-")
        return table

    for p in sorted(processes, key=lambda x: x["cpu"], reverse=True)[:30]:
        vt = p.get("vt", "N/A")
        table.add_row(
            p["name"],
            str(p["pid"]),
            f"{p['cpu']:.1f}",
            f"{p['mem']:.1f}",
            str(vt)
        )

    return table
