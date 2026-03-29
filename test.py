from builder_pattern import Builder, QueryBuilder, HTMLBuilder
b = Builder().set("name", "Alice").set("age", 30)
assert b.build() == {"name": "Alice", "age": 30}
q = QueryBuilder().select("name","age").from_table("users").where("age>18").order_by("name").limit(10).build()
assert "SELECT name, age FROM users" in q
assert "WHERE age>18" in q
assert "LIMIT 10" in q
h = HTMLBuilder("div").attr("class","box").add_child(HTMLBuilder("p").set_text("Hello")).build()
assert '<div class="box"><p>Hello</p></div>' == h
print("builder_pattern tests passed")
