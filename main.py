
from rich.console import Console
from rich.panel import Panel
from rich.markdown import Markdown

from agents.coordinator import CoordinatorAgent


console = Console()


def main():

    console.print(
        Panel(
            "[bold cyan]MULTI-AGENT AI SOFTWARE DEVELOPMENT SYSTEM[/bold cyan]\n"
            "Planner | Developer | Reviewer | Tester | Coordinator",
            title="AI DEVELOPMENT TEAM"
        )
    )

    requirement = console.input(
        "\n[bold yellow]Describe the software you want to build:[/bold yellow]\n> "
    )

    if not requirement.strip():
        console.print("[red]Please enter a software requirement.[/red]")
        return

    coordinator = CoordinatorAgent()

    try:

        result = coordinator.run_workflow(
            requirement=requirement,
            execute_tests=False
        )

        if result["status"] == "COMPLETED":

            console.print(
                Panel(
                    "[bold green]PROJECT GENERATED AND REVIEW APPROVED![/bold green]",
                    title="SUCCESS"
                )
            )

            console.print("\n[bold cyan]GENERATED PROJECT FILES[/bold cyan]")

            for filename in result["files"]:
                console.print(f"  [green]✓[/green] {filename}")

            console.print(
                f"\nTotal files: {result['file_count']}"
            )

            console.print("\n[bold cyan]SAVED FILE LOCATIONS[/bold cyan]")

            for filepath in result["saved_files"]:
                console.print(f"[dim]{filepath}[/dim]")

            console.print(
                Panel(
                    Markdown(result["review"]["review"]),
                    title="CODE REVIEW REPORT"
                )
            )

            console.print("\n[bold cyan]TESTING STATUS[/bold cyan]")

            for test_file in result["test_files"]:
                console.print(f"[green]✓[/green] {test_file}")

            if result["test_result"] is None:
                console.print(
                    "[yellow]Test execution skipped for safety.[/yellow]"
                )
            elif result["test_result"]["passed"]:
                console.print("[green]All tests passed![/green]")
            else:
                console.print("[red]Some tests failed.[/red]")

        else:

            console.print(
                Panel(
                    "[bold red]Project review was not approved.[/bold red]",
                    title="REVIEW FAILED"
                )
            )

            console.print(
                Markdown(result["review"]["review"])
            )

    except Exception as error:

        console.print(
            Panel(
                f"[red]{error}[/red]",
                title="WORKFLOW ERROR"
            )
        )


if __name__ == "__main__":
    main()
