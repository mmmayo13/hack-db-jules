import pickle

class Database:
    def __init__(self, name):
        self.db_name = name
        self.data = {}

    def __str__(self):
        return self.db_name

    def set_name(self, name):
        self.db_name = name

    def add(self, key, value):
        self.data[key] = value

    def delete(self, key):
        if key in self.data:
            del self.data[key]

    def get(self, key):
        return self.data.get(key)

    def count(self):
        return len(self.data)

    def purge(self):
        self.data.clear()

    def get_sorted_items(self):
        return sorted(self.data.items())

    def get_all_items(self):
        return self.data.items()

    def get_keys(self):
        return self.data.keys()

    def get_sorted_keys(self):
        return sorted(self.data.keys())

    def get_values(self):
        return self.data.values()

    def min_key(self):
        if self.data:
            return min(self.data.keys())
        return None

    def max_key(self):
        if self.data:
            return max(self.data.keys())
        return None

    def has_key(self, key):
        return key in self.data

    def has_value(self, value):
        return value in self.data.values()

    def save(self, filename):
        try:
            with open(filename, 'wb') as f:
                pickle.dump(self.data, f)
            return f"Data saved to {filename}"
        except Exception as e:
            return f"Error saving: {e}"

    def load(self, filename):
        try:
            with open(filename, 'rb') as f:
                self.data = pickle.load(f)
            return "Data loaded successfully"
        except Exception as e:
            return f"Error loading: {e}"
