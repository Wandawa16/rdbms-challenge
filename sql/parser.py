import re

def parse(sql):
    sql = sql.strip().rstrip(";")

    if sql.startswith("CREATE TABLE"):
        return parse_create(sql)
    if sql.startswith("INSERT"):
        return parse_insert(sql)
    if sql.startswith("SELECT"):
        return parse_select(sql)
    if sql.startswith("UPDATE"):
        return parse_update(sql)
    if sql.startswith("DELETE"):
        return parse_delete(sql)

    raise Exception("Unsupported SQL")

def parse_create(sql):
    name = re.search(r"CREATE TABLE (\w+)", sql).group(1)
    body = re.search(r"\((.*)\)", sql).group(1)

    columns = {}
    pk = None
    uniques = []

    for col in body.split(","):
        parts = col.strip().split()
        col_name = parts[0]
        col_type = parts[1]
        columns[col_name] = col_type

        if "PRIMARY" in parts:
            pk = col_name
        if "UNIQUE" in parts:
            uniques.append(col_name)

    return ("CREATE", name, columns, pk, uniques)

def parse_insert(sql):
    name = re.search(r"INTO (\w+)", sql).group(1)
    values = re.search(r"VALUES\s*\((.*)\)", sql).group(1)
    values = [v.strip().strip("'") for v in values.split(",")]
    return ("INSERT", name, values)

def parse_select(sql):
    name = re.search(r"FROM (\w+)", sql).group(1)
    where = None
    if "WHERE" in sql:
        col, val = re.search(r"WHERE (\w+) = '?(.*?)'?$", sql).groups()
        where = (col, val)
    return ("SELECT", name, where)

def parse_update(sql):
    name = re.search(r"UPDATE (\w+)", sql).group(1)
    set_col, set_val = re.search(r"SET (\w+) = '?(.*?)'?\s", sql).groups()
    where_col, where_val = re.search(r"WHERE (\w+) = '?(.*?)'?$", sql).groups()
    return ("UPDATE", name, {set_col: set_val}, (where_col, where_val))

def parse_delete(sql):
    name = re.search(r"FROM (\w+)", sql).group(1)
    col, val = re.search(r"WHERE (\w+) = '?(.*?)'?$", sql).groups()
    return ("DELETE", name, (col, val))
