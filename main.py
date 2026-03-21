"""CLI entrypoint for AI Code Helper."""

import argparse
import sys

from assistant.io_utils import infer_language, read_code_from_file, write_output
from assistant.workflows import analyze_code


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Analyze code with OpenAI: explain, detect bugs, and optimize."
    )
    parser.add_argument("--file", help="Path to a code file to analyze.")
    parser.add_argument("--code", help="Raw code snippet to analyze.")
    parser.add_argument("--lang", help="Optional language hint (python, javascript, etc).")
    parser.add_argument("--output", help="Optional file path to save analysis.")
    return parser.parse_args()


def main() -> int:
    args = parse_args()

    if not args.file and not args.code:
        print("Provide --file or --code input.")
        return 1

    if args.file and args.code:
        print("Use only one input source: --file or --code.")
        return 1

    try:
        if args.file:
            code_text = read_code_from_file(args.file)
            language = args.lang or infer_language(args.file)
        else:
            code_text = args.code
            language = args.lang

        result = analyze_code(code_text=code_text, language_hint=language)
    except Exception as exc:
        print(f"Error: {exc}")
        return 1

    if args.output:
        write_output(args.output, result)
        print(f"Analysis saved to: {args.output}")
    else:
        print(result)

    return 0


if __name__ == "__main__":
    sys.exit(main())
