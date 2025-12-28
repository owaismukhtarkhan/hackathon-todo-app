"""Command-line interface for Todo application."""

from rich.console import Console
from rich.table import Table
from rich.prompt import Prompt, Confirm
from rich.panel import Panel
from typing import Optional, Dict
import uuid as uuid_module

from src.service import TodoManager
from src.models import Todo
from src.exceptions import TodoError


class TodoCLI:
    """Command-line interface for Todo application."""

    def __init__(self) -> None:
        """Initialize CLI with service layer."""
        self.manager = TodoManager()
        self.console = Console()
        # Internal index to UUID mapping for UX improvement
        self._index_to_uuid: Dict[int, uuid_module.UUID] = {}

    def _rebuild_index(self) -> None:
        """Rebuild index mapping from current todos."""
        todos = self.manager.list_todos()
        self._index_to_uuid = {i: todo.id for i, todo in enumerate(todos, start=1)}

    def display_menu(self) -> None:
        """Show the main menu."""
        # Ensure index is up to date before showing menu
        self._rebuild_index()

        menu = Panel(
            "[bold cyan]Todo Agentic App - Phase I[/bold cyan]\n\n"
            "[1] View All Todos\n"
            "[2] Add New Todo\n"
            "[3] Edit Todo\n"
            "[4] Mark Complete/Incomplete\n"
            "[5] Remove Todo\n"
            "[6] Exit",
            title="Main Menu",
            border_style="cyan"
        )
        self.console.print(menu)

    def display_todos(self) -> None:
        """Render all todos in a rich table with numeric indices."""
        # Rebuild index before displaying
        self._rebuild_index()

        todos = self.manager.list_todos()

        if not todos:
            self.console.print("[yellow]No todos found.[/yellow]")
            return

        table = Table(title="Todo List")
        table.add_column("#", style="cyan", width=6, justify="right")
        table.add_column("ID", style="dim", width=36)
        table.add_column("Status", style="green", width=8)
        table.add_column("Title", style="white")
        table.add_column("Description", style="dim")

        for idx, todo in enumerate(todos, start=1):
            status = "X" if todo.is_completed else " "
            table.add_row(
                f"{idx}",
                str(todo.id),
                status,
                todo.title,
                todo.description or ""
            )

        self.console.print(table)

    def _get_uuid_by_index(self, index_str: str) -> Optional[uuid_module.UUID]:
        """Convert numeric index to UUID."""
        try:
            index = int(index_str)
            if index in self._index_to_uuid:
                return self._index_to_uuid[index]
            return None
        except ValueError:
            return None

    def add_todo_interactive(self) -> None:
        """Prompt user to add a new todo."""
        self.console.print("\n[bold]Add New Todo[/bold]")

        title = Prompt.ask("Title", console=self.console)
        description = Prompt.ask(
            "Description (optional)",
            default="",
            console=self.console
        ) or None

        try:
            todo = self.manager.add_todo(title, description)
            # Rebuild index after adding
            self._rebuild_index()
            self.console.print(
                f"[green]OK Todo created: {todo.title}[/green]"
            )
        except TodoError as e:
            self.console.print(f"[red]Error: {e}[/red]")

    def edit_todo_interactive(self) -> None:
        """Prompt user to edit an existing todo by index."""
        self.display_todos()
        self.console.print("\n[bold]Edit Todo[/bold]")

        try:
            index_str = Prompt.ask(
                "Enter Todo number (#)",
                console=self.console,
                default=""
            )
            if not index_str:
                return

            # Convert index to UUID
            uuid_value = self._get_uuid_by_index(index_str)
            if uuid_value is None:
                self.console.print(f"[red]Error: Invalid todo number: {index_str}[/red]")
                return

            title = Prompt.ask(
                "New Title (leave unchanged)",
                default="",
                console=self.console
            ) or None

            description = Prompt.ask(
                "New Description (leave unchanged)",
                default="",
                console=self.console
            ) or None

            if title is None and description is None:
                self.console.print("[yellow]No changes made.[/yellow]")
                return

            todo = self.manager.update_todo(uuid_value, title, description)
            self.console.print(
                f"[green]OK Todo updated: {todo.title}[/green]"
            )

        except ValueError:
            self.console.print("[red]Error: Invalid UUID format.[/red]")
        except TodoError as e:
            self.console.print(f"[red]Error: {e}[/red]")

    def toggle_todo_interactive(self) -> None:
        """Prompt user to toggle todo completion status by index."""
        self.display_todos()
        self.console.print("\n[bold]Toggle Todo Status[/bold]")

        try:
            index_str = Prompt.ask(
                "Enter Todo number (#)",
                console=self.console,
                default=""
            )
            if not index_str:
                return

            # Convert index to UUID
            uuid_value = self._get_uuid_by_index(index_str)
            if uuid_value is None:
                self.console.print(f"[red]Error: Invalid todo number: {index_str}[/red]")
                return

            todo = self.manager.toggle_todo(uuid_value)

            status = "complete" if todo.is_completed else "incomplete"
            self.console.print(
                f"[green]OK Todo marked as {status}: {todo.title}[/green]"
            )

        except ValueError:
            self.console.print("[red]Error: Invalid UUID format.[/red]")
        except TodoError as e:
            self.console.print(f"[red]Error: {e}[/red]")

    def delete_todo_interactive(self) -> None:
        """Prompt user to delete a todo by index."""
        self.display_todos()
        self.console.print("\n[bold]Remove Todo[/bold]")

        try:
            index_str = Prompt.ask(
                "Enter Todo number (#)",
                console=self.console,
                default=""
            )
            if not index_str:
                return

            # Convert index to UUID
            uuid_value = self._get_uuid_by_index(index_str)
            if uuid_value is None:
                self.console.print(f"[red]Error: Invalid todo number: {index_str}[/red]")
                return

            # Confirm deletion
            todo = self.manager.get_todo(uuid_value)
            if not Confirm.ask(
                f"Delete '{todo.title}'?",
                console=self.console
            ):
                self.console.print("[yellow]Cancelled.[/yellow]")
                return

            self.manager.delete_todo(uuid_value)
            # Rebuild index after deletion
            self._rebuild_index()
            self.console.print(
                f"[green]OK Todo deleted: {todo.title}[/green]"
            )

        except ValueError:
            self.console.print("[red]Error: Invalid UUID format.[/red]")
        except TodoError as e:
            self.console.print(f"[red]Error: {e}[/red]")

    def run(self) -> None:
        """Main application loop."""
        self.console.print(
            "[bold green]Welcome to Todo Agentic App![/bold green]"
        )

        while True:
            self.display_menu()

            choice = Prompt.ask(
                "\nSelect an option",
                choices=["1", "2", "3", "4", "5", "6"],
                console=self.console
            )

            if choice == "1":
                self.console.clear()
                self.display_todos()
            elif choice == "2":
                self.console.clear()
                self.add_todo_interactive()
            elif choice == "3":
                self.console.clear()
                self.edit_todo_interactive()
            elif choice == "4":
                self.console.clear()
                self.toggle_todo_interactive()
            elif choice == "5":
                self.console.clear()
                self.delete_todo_interactive()
            elif choice == "6":
                self.console.print(
                    "[bold green]Goodbye![/bold green]"
                )
                break

            Prompt.ask("\nPress Enter to continue", default="", console=self.console)
            self.console.clear()


def main() -> None:
    """Entry point for the CLI application."""
    cli = TodoCLI()
    cli.run()


if __name__ == "__main__":
    main()
