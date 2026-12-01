from typing import TYPE_CHECKING, Any, List

if TYPE_CHECKING:
    import typer

# `challenge` is left out of __all__ so star-imports cannot raise NoChallengeError.
__all__ = ["app", "main"]

_app: "typer.Typer | None" = None


def _build_app() -> "typer.Typer":
    import typer

    from pwnv.cli.challenge import app as challenge_app
    from pwnv.cli.challenge_env import app as challenge_env_app
    from pwnv.cli.ctf import app as ctf_app
    from pwnv.cli.doctor import app as doctor_app
    from pwnv.cli.init import app as init_app
    from pwnv.cli.note import app as note_app
    from pwnv.cli.plugin import app as plugin_app
    from pwnv.cli.reset import app as reset_app
    from pwnv.cli.shell import app as shell_app
    from pwnv.cli.solve import app as solve_app
    from pwnv.cli.status import app as status_app
    from pwnv.cli.workspace import app as workspace_app

    challenge_app.add_typer(challenge_env_app, name="env")
    challenge_app.add_typer(note_app, name="note")

    app = typer.Typer()
    app.add_typer(challenge_app, name="challenge")
    app.add_typer(ctf_app, name="ctf")
    app.add_typer(doctor_app)
    app.add_typer(init_app)
    app.add_typer(reset_app)
    app.add_typer(shell_app)
    app.add_typer(solve_app)
    app.add_typer(status_app)
    app.add_typer(plugin_app, name="plugin")
    app.add_typer(workspace_app, name="workspace")
    return app


def _get_app() -> "typer.Typer":
    global _app

    if _app is None:
        _app = _build_app()
    return _app


def __getattr__(name: str) -> Any:
    if name == "app":
        return _get_app()
    if name == "challenge":
        from pwnv.api import current

        return current()
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")


def __dir__() -> List[str]:
    return sorted({*__all__, "api", "challenge"})


def main() -> None:
    import sys

    if sys.argv[1:2] == ["shell-init"]:
        from pwnv.cli.shell import app

        app(args=sys.argv[2:], prog_name="pwnv shell-init")
        return
    _get_app()()
