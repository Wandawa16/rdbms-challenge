from core.table import Table

def execute(db, parsed):
    cmd = parsed[0]

    if cmd == "CREATE":
        _, name, cols, pk, uniques = parsed
        table = Table(name, cols, pk, uniques)
        db.create_table(table)
        return f"Table '{name}' created"

    if cmd == "INSERT":
        _, name, values = parsed
        table = db.get_table(name)
        row = dict(zip(table.columns.keys(), values))
        table.insert(row)
        return "Row inserted"

    if cmd == "SELECT":
        _, name, where = parsed
        table = db.get_table(name)
        return table.select(where)

    if cmd == "UPDATE":
        _, name, updates, where = parsed
        table = db.get_table(name)
        table.update(updates, where)
        return "Row updated"

    if cmd == "DELETE":
        _, name, where = parsed
        table = db.get_table(name)
        table.delete(where)
        return "Row deleted"
