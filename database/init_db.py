import sqlite3

connection = sqlite3.connect("instruments.db")
cursor = connection.cursor()

cursor.execute("DROP TABLE IF EXISTS instruments")

cursor.execute("""
CREATE TABLE instruments (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    type TEXT NOT NULL,
    brand TEXT NOT NULL,
    price REAL NOT NULL,
    stock_quantity INTEGER NOT NULL
)
""")

instruments = [
    ("Guitare électrique", "cordes", "Fender", 799.99, 10),
    ("Piano numérique", "clavier", "Yamaha", 1299.00, 5),
    ("Saxophone alto", "vent", "Selmer", 1999.50, 2),
    ("Batterie acoustique", "percussions", "Tama", 999.90, 4),
    ("Violon", "cordes", "Stentor", 499.00, 6),
    ("Clarinette", "vent", "Buffet Crampon", 799.00, 3),
    ("Guitare acoustique", "cordes", "Taylor", 899.00, 7),
    ("Piano droit", "clavier", "Kawai", 3499.00, 1),
    ("Trompette", "vent", "Bach", 1149.00, 2),
    ("Synthétiseur", "clavier", "Roland", 1099.00, 5),
    ("Basse électrique", "cordes", "Ibanez", 699.00, 4),
    ("Xylophone", "percussions", "Adams", 399.00, 8),
    ("Harmonica", "vent", "Hohner", 49.00, 20),
    ("Ukulélé", "cordes", "Kala", 89.99, 15),
    ("Violoncelle", "cordes", "Cecilio", 899.00, 3),
    ("Boîte à rythmes", "percussions", "Alesis", 249.00, 6),
    ("Flûte traversière", "vent", "Yamaha", 699.00, 5),
    ("Accordéon", "clavier", "Hohner", 1599.00, 2),
    ("Marimba", "percussions", "Majestic", 3499.00, 1),
    ("Orgue électronique", "clavier", "Hammond", 2299.00, 1)
]

cursor.executemany("""
INSERT INTO instruments (name, type, brand, price, stock_quantity)
VALUES (?, ?, ?, ?, ?)
""", instruments)

connection.commit()
connection.close()

print("Database has been initialized.")
