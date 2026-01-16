class Table:
    def __init__(self, name, columns, primary_key=None, unique_keys=None):
        self.name = name
        self.columns = columns
        self.primary_key = primary_key
        self.unique_keys = unique_keys or []

        self.rows = []
        self.indexes = {}

        self._init_indexes()

    def _init_indexes(self):
        if self.primary_key:
            self.indexes[self.primary_key] = {}
        for col in self.unique_keys:
            self.indexes[col] = {}

    def insert(self, row):
        for col in row:
            if col not in self.columns:
                raise Exception(f"Unknown column '{col}'")

        for col, index in self.indexes.items():
            if row[col] in index:
                raise Exception(f"Duplicate value '{row[col]}' for UNIQUE column '{col}'")

        self.rows.append(row)

        for col, index in self.indexes.items():
            index[row[col]] = row

    def select(self, where=None):
        if not where:
            return self.rows

        col, value = where
        if col in self.indexes:
            row = self.indexes[col].get(value)
            return [row] if row else []

        return [r for r in self.rows if r[col] == value]

    def update(self, updates, where):
        col, value = where
        for row in self.select(where):
            for k, v in updates.items():
                row[k] = v

    def delete(self, where):
        col, value = where
        self.rows = [r for r in self.rows if r[col] != value]
        for index in self.indexes.values():
            index.pop(value, None)
