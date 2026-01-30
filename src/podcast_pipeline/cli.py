"""Command-line interface for podcast-pipeline."""

import typer
from rich.console import Console

from podcast_pipeline import __version__

app = typer.Typer(
    name="podcast-pipeline",
    help="AI-powered podcast production pipeline for multi-platform content.",
    add_completion=True,
    no_args_is_help=True,
)

console = Console()


def version_callback(value: bool) -> None:
    """Print version and exit."""
    if value:
        console.print(f"podcast-pipeline version {__version__}")
        raise typer.Exit()


@app.callback()
def main(
    version: bool | None = typer.Option(
        None,
        "--version",
        "-v",
        help="Show version and exit.",
        callback=version_callback,
        is_eager=True,
    ),
) -> None:
    """Podcast Pipeline - Transform raw recordings into multi-platform content."""
    pass


@app.command()
def new(
    video_path: str = typer.Argument(..., help="Path to the input video file"),
    name: str | None = typer.Option(
        None,
        "--name",
        "-n",
        help="Custom name for the job (defaults to video filename)",
    ),
) -> None:
    """Create a new job from a video file."""
    console.print(f"[green]Creating new job from:[/green] {video_path}")
    if name:
        console.print(f"[blue]Job name:[/blue] {name}")
    # TODO: Implement job creation logic
    console.print("[yellow]Job creation not yet implemented[/yellow]")


@app.command()
def status(
    job_id: str = typer.Argument(..., help="Job ID to check status for"),
) -> None:
    """Check the status of a job."""
    console.print(f"[blue]Checking status for job:[/blue] {job_id}")
    # TODO: Implement status checking logic
    console.print("[yellow]Status checking not yet implemented[/yellow]")


@app.command()
def run(
    job_id: str = typer.Argument(..., help="Job ID to run"),
    stage: str | None = typer.Option(
        None,
        "--stage",
        "-s",
        help="Specific stage to run (default: all remaining)",
    ),
) -> None:
    """Run pipeline stages for a job."""
    console.print(f"[green]Running pipeline for job:[/green] {job_id}")
    if stage:
        console.print(f"[blue]Stage:[/blue] {stage}")
    # TODO: Implement pipeline execution logic
    console.print("[yellow]Pipeline execution not yet implemented[/yellow]")


@app.command()
def review(
    job_id: str = typer.Argument(..., help="Job ID to review"),
    port: int = typer.Option(
        8501,
        "--port",
        "-p",
        help="Port for the review UI",
    ),
) -> None:
    """Launch the review UI for a job."""
    console.print(f"[green]Launching review UI for job:[/green] {job_id}")
    console.print(f"[blue]Port:[/blue] {port}")
    # TODO: Implement Streamlit UI launch
    console.print("[yellow]Review UI not yet implemented[/yellow]")


if __name__ == "__main__":
    app()
