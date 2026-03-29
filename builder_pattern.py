#!/usr/bin/env python3
"""Builder pattern. Zero dependencies."""

class Builder:
    def __init__(self, cls=None):
        self._data = {}; self._cls = cls

    def set(self, key, value):
        self._data[key] = value; return self

    def __getattr__(self, name):
        if name.startswith('_'): raise AttributeError(name)
        def setter(value): self._data[name] = value; return self
        return setter

    def build(self):
        if self._cls: return self._cls(**self._data)
        return dict(self._data)

class QueryBuilder:
    def __init__(self):
        self._table = ""; self._columns = ["*"]; self._where = []
        self._order = []; self._limit = None; self._offset = None; self._joins = []

    def select(self, *cols): self._columns = list(cols); return self
    def from_table(self, table): self._table = table; return self
    def where(self, condition): self._where.append(condition); return self
    def order_by(self, col, desc=False):
        self._order.append(f"{col} DESC" if desc else col); return self
    def limit(self, n): self._limit = n; return self
    def offset(self, n): self._offset = n; return self
    def join(self, table, on): self._joins.append(f"JOIN {table} ON {on}"); return self

    def build(self):
        sql = f"SELECT {', '.join(self._columns)} FROM {self._table}"
        for j in self._joins: sql += f" {j}"
        if self._where: sql += " WHERE " + " AND ".join(self._where)
        if self._order: sql += " ORDER BY " + ", ".join(self._order)
        if self._limit is not None: sql += f" LIMIT {self._limit}"
        if self._offset is not None: sql += f" OFFSET {self._offset}"
        return sql

class HTMLBuilder:
    def __init__(self, tag):
        self.tag = tag; self.attrs = {}; self.children = []; self.text = ""
    def attr(self, key, val): self.attrs[key] = val; return self
    def add_child(self, child): self.children.append(child); return self
    def set_text(self, text): self.text = text; return self
    def build(self):
        attrs = " ".join(f'{k}="{v}"' for k,v in self.attrs.items())
        opening = f"<{self.tag}{' '+attrs if attrs else ''}>"
        inner = self.text + "".join(c.build() if isinstance(c, HTMLBuilder) else str(c) for c in self.children)
        return f"{opening}{inner}</{self.tag}>"

if __name__ == "__main__":
    q = QueryBuilder().select("name","age").from_table("users").where("age > 18").limit(10).build()
    print(q)
