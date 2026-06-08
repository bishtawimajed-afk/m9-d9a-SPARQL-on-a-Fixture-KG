from rdflib import Graph
from queries.drill import q1, q2, q3, q4, q5

g = Graph()
g.parse("fixtures/mini_kg.ttl", format="turtle")

print("--- Q1: All Books and Titles ---")
q1_result = g.query(q1())
for row in q1_result:
    print(f"Book: {row.book} | Title: {row.title}")

print("\n--- Q2: Books after 2010 ---")
q2_result = g.query(q2())
for row in q2_result:
    print(f"Book: {row.book} | Year: {row.year}")

print("\n--- Q3: Books and Author Names ---")
q3_result = g.query(q3())
for row in q3_result:
    print(f"Book: {row.book} | Author: {row.author_name}")

print("\n--- Q4: Optional Topics ---")
q4_result = g.query(q4())
for row in q4_result:
    print(f"Book: {row.book} | Topic: {row.topic}")

print("\n--- Q5: Ask Multi-Authors ---")
q5_result = g.query(q5())
print(f"Result: {q5_result.askAnswer}")