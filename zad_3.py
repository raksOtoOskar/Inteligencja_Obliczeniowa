import os
from openpyxl import load_workbook

FOLDER = os.path.dirname(os.path.abspath(__file__))
PLIK = os.path.join(FOLDER, "zad_1.xlsx")   # instancja 29 
ARKUSZ = "Arkusz2"                           

def load_matrix(path, sheet=None):
    wb = load_workbook(path, data_only=True)
    ws = wb[sheet] if sheet else wb.active
    n = 0
    while ws.cell(row=1, column=2 + n).value is not None:   
        n += 1
    d = []
    for i in range(n):
        wiersz = []
        for j in range(n):
            v = ws.cell(row=2 + i, column=2 + j).value
            wiersz.append(0 if v is None else v)
        d.append(wiersz)
    return d

def tour_length(tour, d):
    suma = 0
    for k in range(len(tour) - 1):
        suma += d[tour[k]][tour[k + 1]]
    suma += d[tour[-1]][tour[0]]        # powrot do startu
    return suma

def nearest_neighbor(d, start):
    n = len(d)
    tour = [start]
    odwiedzone = {start}
    biezace = start
    while len(tour) < n:
        najblizsze = None
        for j in range(n):
            if j not in odwiedzone and (najblizsze is None or d[biezace][j] < d[biezace][najblizsze]):
                najblizsze = j
        tour.append(najblizsze)
        odwiedzone.add(najblizsze)
        biezace = najblizsze
    return tour

d = load_matrix(PLIK, ARKUSZ)
t = nearest_neighbor(d, 0)         
print(f"Instancja {len(d)}, NN z miasta 1:")
print(f"  dlugosc = {tour_length(t, d):.2f}")
print("  trasa   =", [c + 1 for c in t])


print("\nDo wklejenia w Excelu:")
print("\n".join(str(c + 1) for c in t))