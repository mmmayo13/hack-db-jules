#!/usr/bin/env python3
from database import Database
import sys
import os

class HackDB:
    def __init__(self):
        self.db_name = ""
        self.db = None
        self.db_list = []
        self.commands = {
            "make-db": self.make_db,
            "use-db": self.use_db,
            "no-db": self.no_db,
            "kill-db": self.kill_db,
            "show-db": self.show_db,
            "show-all": self.show_all,
            "sort-all": self.sort_all,
            "show-keys": self.show_keys,
            "sort-keys": self.sort_keys,
            "show-vals": self.show_vals,
            "count": self.count,
            "add": self.add,
            "get": self.get,
            "del": self.delete,
            "min-key": self.min_key,
            "max-key": self.max_key,
            "has-key": self.has_key,
            "has-val": self.has_val,
            "purge-all": self.purge_all,
            "import-csv": self.import_csv,
            "import-tsv": self.import_tsv,
            "load": self.load,
            "save": self.save,
            "quit": self.quit,
        }
        self.clear_screen()
        print("HackDB v0.2 up and running...")
        self.db_console()

    def clear_screen(self):
        if os.name == 'nt':
            os.system('cls')
        else:
            os.system('clear')

    def db_console(self):
        while True:
            try:
                prompt = f"{self.db_name}> " if self.db_name else "> "
                input_str = input(prompt)
                self.db_interpreter(input_str)
            except (EOFError, KeyboardInterrupt):
                self.quit()

    def db_interpreter(self, input_str):
        parts = input_str.split()
        if not parts:
            return
        command = parts[0]
        args = parts[1:]
        if command in self.commands:
            self.commands[command](args)
        else:
            print(f"Unknown command: {command}")

    def make_db(self, args):
        if not args:
            print("make-db usage: make-db <database_name>")
            return
        db_name = args[0]
        if any(db.db_name == db_name for db in self.db_list):
            print("Database name in use")
        else:
            self.db_list.append(Database(db_name))

    def use_db(self, args):
        if not args:
            print("use-db usage: use-db <database_name>")
            return
        if self.db_name:
            print("Already using a database")
            return
        db_name = args[0]
        for db in self.db_list:
            if db.db_name == db_name:
                self.db_name = db_name
                self.db = db
                return
        print(f"Database '{db_name}' not found.")

    def no_db(self, args=None):
        if not self.db_name:
            print("No database open")
        else:
            self.db_name = ""
            self.db = None

    def kill_db(self, args):
        if not args:
            print("kill-db usage: kill-db <database_name>")
            return
        db_name = args[0]
        if any(db.db_name == db_name for db in self.db_list):
            confirm = input(f"Are you sure you want to kill database '{db_name}'? (y/n): ")
            if confirm.lower() == 'y':
                self.db_list = [db for db in self.db_list if db.db_name != db_name]
                if self.db_name == db_name:
                    self.db_name = ""
                    self.db = None
                print(f"Database '{db_name}' killed.")
            else:
                print("Kill operation cancelled.")
        else:
            print(f"Database '{db_name}' not found.")

    def show_db(self, args=None):
        for db in self.db_list:
            print(db)

    def show_all(self, args=None):
        if not self.db:
            print("No database in use.")
            return
        for key, value in self.db.get_all_items():
            print(f"{key}, {value}")

    def sort_all(self, args=None):
        if not self.db:
            print("No database in use.")
            return
        for key, value in self.db.get_sorted_items():
            print(f"{key}, {value}")

    def show_keys(self, args=None):
        if not self.db:
            print("No database in use.")
            return
        for key in self.db.get_keys():
            print(key)

    def sort_keys(self, args=None):
        if not self.db:
            print("No database in use.")
            return
        for key in self.db.get_sorted_keys():
            print(key)

    def show_vals(self, args=None):
        if not self.db:
            print("No database in use.")
            return
        for value in self.db.get_values():
            print(value)

    def count(self, args=None):
        if not self.db:
            print("No database in use.")
            return
        print(self.db.count())

    def add(self, args):
        if not self.db:
            print("No database in use.")
            return
        if not args:
            print("add usage: add <key>, <value>")
            return
        record = " ".join(args)
        if "," in record:
            key, value = record.split(",", 1)
            self.db.add(key.strip(), value.strip())
        else:
            print("add usage: add <key>, <value>")

    def get(self, args):
        if not self.db:
            print("No database in use.")
            return
        if not args:
            print("get usage: get <key>")
            return
        key = " ".join(args)
        value = self.db.get(key)
        if value is not None:
            print(value)
        else:
            print(f"Key '{key}' not found.")

    def delete(self, args):
        if not self.db:
            print("No database in use.")
            return
        if not args:
            print("del usage: del <key>")
            return
        key = " ".join(args)
        self.db.delete(key)

    def min_key(self, args=None):
        if not self.db:
            print("No database in use.")
            return
        print(self.db.min_key())

    def max_key(self, args=None):
        if not self.db:
            print("No database in use.")
            return
        print(self.db.max_key())

    def has_key(self, args):
        if not self.db:
            print("No database in use.")
            return
        if not args:
            print("has-key usage: has-key <key>")
            return
        key = " ".join(args)
        print(self.db.has_key(key))

    def has_val(self, args):
        if not self.db:
            print("No database in use.")
            return
        if not args:
            print("has-val usage: has-val <value>")
            return
        value = " ".join(args)
        print(self.db.has_value(value))

    def purge_all(self, args):
        if not self.db:
            print("No database in use.")
            return
        if not args or args[0] != "-y":
            print("purge-all usage: purge-all -y")
            return
        self.db.purge()

    def import_csv(self, args):
        if not self.db:
            print("No database in use.")
            return
        if not args:
            print("import-csv usage: import-csv <filename>")
            return
        filename = args[0]
        try:
            with open(filename, 'r') as f:
                for line in f:
                    key, value = line.strip().split(',', 1)
                    self.db.add(key.strip(), value.strip())
        except Exception as e:
            print(f"Error importing csv: {e}")

    def import_tsv(self, args):
        if not self.db:
            print("No database in use.")
            return
        if not args:
            print("import-tsv usage: import-tsv <filename>")
            return
        filename = args[0]
        try:
            with open(filename, 'r') as f:
                for line in f:
                    key, value = line.strip().split('\t', 1)
                    self.db.add(key.strip(), value.strip())
        except Exception as e:
            print(f"Error importing tsv: {e}")

    def load(self, args):
        if not self.db:
            print("No database in use.")
            return
        if not args:
            print("load usage: load <filename>")
            return
        filename = args[0]
        print(self.db.load(filename))

    def save(self, args):
        if not self.db:
            print("No database in use.")
            return
        if not args:
            print("save usage: save <filename>")
            return
        filename = args[0]
        print(self.db.save(filename))

    def quit(self, args=None):
        print("\nExiting.")
        sys.exit(0)

if __name__ == "__main__":
    HackDB()
