import getpass
from checker.analyzer import analyze
from rich.console import Console
from rich.table import Table
from checker.entropy import crack_time
from checker.hibp import check_pwned
from checker.hibp import check_pwned
def main():
    password = getpass.getpass("Enter a password to check: ")

    result = analyze(password)
    pwned = check_pwned(password)
    console = Console()
    entropy = result["entropy"]
    time_est = crack_time(entropy)

    table = Table(title="Password Analysis")
    table.add_column("Check", style="cyan", min_width=20)
    table.add_column("Result", min_width=10)

    for name, passed in result["checks"].items():
        table.add_row(name, "[green]✓ Pass[/green]" if passed else "[red]✗ Fail[/red]")

    console.print(table)
    console.print(f"\nScore:      {result['score']}/{result['max']}")
    console.print(f"Entropy:    {entropy} bits")
    console.print(f"Crack time: {time_est}")
    console.print(f"Breached:   {'[red]YES — seen ' + str(pwned) + ' times[/red]' if pwned else '[green]No known breaches[/green]'}")
if __name__ == "__main__":
    main()