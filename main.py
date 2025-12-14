import time
from rich.console import Console
from rich.live import Live

from monitor.process_monitor import get_processes, build_table
from responder.policy_engine import apply_policy
from config.settings import REFRESH_INTERVAL

console = Console()

def main():
    console.print("[bold green]🛡️ Process Monitoring Antivirus Started[/bold green]")
    time.sleep(0.2)

    with Live(console=console, refresh_per_second=1) as live:
        while True:
            # 1. Collect processes (CPU/Memory only)
            processes = get_processes()

            # 2. Apply reaction policies
            for proc in processes:
                apply_policy(proc)

            # 3. Render table
            table = build_table(processes)  # VT column may still show "N/A"
            live.update(table)

            time.sleep(REFRESH_INTERVAL)

if __name__ == "__main__":
    main()
