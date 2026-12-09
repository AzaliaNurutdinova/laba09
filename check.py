import csv

with open("events.csv", encoding="utf-8-sig", newline="") as f:
    reader = csv.reader(f, delimiter=";")
    header = next(reader)
    rows = list(reader)
    for row in rows:
        assert len(row) == 5
    assert rows[-1][0] == "12", rows[-1]
    row3 = next(r for r in rows if r[0] == "3")
    assert row3[4] == "Нет связи | повтор через 5 с", row3[4]
    row10 = next(r for r in rows if r[0] == "10")
    assert row10[4] == 'Код 7; узел "А"', row10[4]
    print("OK, записей:", len(rows))