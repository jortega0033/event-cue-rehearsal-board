# Command line entry: help, version and the not-yet-built commands.
import argparse
import sys

from cue_board import __version__

# Parent ticket that builds each command.
STUBS = {"preflight": 2, "init": 2, "serve": 5}


def main(argv=None):
    p = argparse.ArgumentParser(prog="cue_board")
    p.add_argument("--version", action="version", version=f"cue_board {__version__}")
    sub = p.add_subparsers(dest="command")
    for name in STUBS:
        sub.add_parser(name)
    # Options of init and serve are added by their tickets.
    args, _ = p.parse_known_args(argv)
    if args.command is None:
        p.print_help()
        return 0
    print(f"not implemented yet: see #{STUBS[args.command]}", file=sys.stderr)
    return 1
