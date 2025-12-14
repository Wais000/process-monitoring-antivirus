from rich.table import Table

def build_table(processes):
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
