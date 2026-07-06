"""Example: run train.py on a Phase 1 scene.

The repo now auto-detects the custom Phase 1 layout when the source folder
contains:
- train/sparse/0
- test/test_poses.csv

Usage:
    python examples/run_phase1_train.py -s ..\phase1\public_set\HCM0204

This script is only a convenience wrapper around the normal train.py CLI.
"""

from argparse import ArgumentParser
from pathlib import Path
import subprocess
import sys


def build_command(repo_root, source_path, model_path, eval_mode, disable_viewer, iterations):
    command = [
        sys.executable,
        str(repo_root / "train.py"),
        "-s",
        str(source_path),
        "-m",
        str(model_path),
        "--iterations",
        str(iterations),
        "--save_iterations",
        str(iterations),
        "--test_iterations",
        "7000",
        str(iterations),
        "--quiet",
    ]

    if eval_mode:
        command.append("--eval")
    if disable_viewer:
        command.append("--disable_viewer")

    return command


def main():
    parser = ArgumentParser(description="Run train.py on a Phase 1 scene")
    parser.add_argument(
        "-s",
        "--source_path",
        required=True,
        help="Path to a Phase 1 scene folder, for example phase1/public_set/HCM0204",
    )
    parser.add_argument(
        "-m",
        "--model_path",
        default=None,
        help="Optional output folder. Defaults to output/phase1_example",
    )
    parser.add_argument(
        "--iterations",
        type=int,
        default=30_000,
        help="Training iterations to pass through to train.py",
    )
    parser.add_argument(
        "--eval",
        action="store_true",
        help="Enable eval split so test/test_poses.csv is loaded as test cameras",
    )
    parser.add_argument(
        "--disable_viewer",
        action="store_true",
        help="Pass through to train.py to skip the network viewer",
    )
    args = parser.parse_args()

    repo_root = Path(__file__).resolve().parents[1]
    model_path = Path(args.model_path) if args.model_path else repo_root / "output" / "phase1_example"
    command = build_command(
        repo_root=repo_root,
        source_path=Path(args.source_path),
        model_path=model_path,
        eval_mode=args.eval,
        disable_viewer=args.disable_viewer,
        iterations=args.iterations,
    )

    print("Running:")
    print(" ".join(str(part) for part in command))
    raise SystemExit(subprocess.call(command, cwd=str(repo_root)))


if __name__ == "__main__":
    main()