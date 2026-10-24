import argparse
from src.kevlar import KevlarAppendOnlyEngine
from src.tui import KevlarShell


def main():

    parser = argparse.ArgumentParser(
        prog="kevlar",
        description="The bulletproof KV store",
    )
    parser.add_argument("filename")
    args = parser.parse_args()

    engine = KevlarAppendOnlyEngine(args.filename)
    print("Kevlar DB 0.1.0 \n")
    KevlarShell(engine).cmdloop()


if __name__ == "__main__":
    main()
