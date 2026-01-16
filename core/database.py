class Database:
    def __init__(self):
        self.tables = {}

    def create_table(self, table):
        if table.name in self.tables:
            raise Exception(f"Table '{table.name}' already exists")
        self.tables[table.name] = table

    def get_table(self, name):
        if name not in self.tables:
            raise Exception(f"Table '{name}' does not exist")
        return self.tables[name]
