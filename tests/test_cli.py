"""Tests for the CLI module."""

from typer.testing import CliRunner

from podcast_pipeline.cli import app

runner = CliRunner()


def test_version():
    """Test that --version prints version info."""
    result = runner.invoke(app, ["--version"])
    assert result.exit_code == 0
    assert "podcast-pipeline version" in result.stdout


def test_help():
    """Test that --help shows usage info."""
    result = runner.invoke(app, ["--help"])
    assert result.exit_code == 0
    assert "podcast-pipeline" in result.stdout
    assert "AI-powered podcast production" in result.stdout


def test_new_command_requires_video():
    """Test that 'new' command requires video path argument."""
    result = runner.invoke(app, ["new"])
    assert result.exit_code != 0


def test_new_command_with_video():
    """Test 'new' command with video path."""
    result = runner.invoke(app, ["new", "test_video.mp4"])
    assert result.exit_code == 0
    assert "Creating new job from" in result.stdout


def test_new_command_with_name():
    """Test 'new' command with custom job name."""
    result = runner.invoke(app, ["new", "test_video.mp4", "--name", "my-episode"])
    assert result.exit_code == 0
    assert "Job name" in result.stdout
    assert "my-episode" in result.stdout


def test_status_command():
    """Test 'status' command."""
    result = runner.invoke(app, ["status", "test-job-id"])
    assert result.exit_code == 0
    assert "Checking status for job" in result.stdout


def test_run_command():
    """Test 'run' command."""
    result = runner.invoke(app, ["run", "test-job-id"])
    assert result.exit_code == 0
    assert "Running pipeline for job" in result.stdout


def test_run_command_with_stage():
    """Test 'run' command with specific stage."""
    result = runner.invoke(app, ["run", "test-job-id", "--stage", "transcribe"])
    assert result.exit_code == 0
    assert "Stage:" in result.stdout
    assert "transcribe" in result.stdout


def test_review_command():
    """Test 'review' command."""
    result = runner.invoke(app, ["review", "test-job-id"])
    assert result.exit_code == 0
    assert "Launching review UI for job" in result.stdout


def test_review_command_with_port():
    """Test 'review' command with custom port."""
    result = runner.invoke(app, ["review", "test-job-id", "--port", "9000"])
    assert result.exit_code == 0
    assert "Port:" in result.stdout
    assert "9000" in result.stdout
