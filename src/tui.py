import cmd

from src.kevlar import Engine


class KevlarShell(cmd.Cmd):
    prompt = "kevlar > "

    def __init__(self, engine: Engine):
        super().__init__()
        self.engine = engine

    def do_exit(self, arg):
        """Exit the Kevlar shell"""
        return True

    def do_GET(self, arg) -> None:
        """Usage: GET <key>"""
        value = self.engine.get(arg)
        if value:
            print(value)
        else:
            print("")

    def do_SET(self, arg) -> None:
        """Usage: SET <key> <value>"""
        try:
            key, value = arg.split(maxsplit=1)
            self.engine.set(key, value)
        except ValueError:
            print("Expected <key> <value>")
