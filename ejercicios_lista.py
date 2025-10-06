class Lista:
    def __init__(self):
        self.elementos = []
    def guardar(self, elemento):
        self.elementos.append(elemento)
        with open("lista.txt", "a", encoding="utf-8") as f: f.write(elemento + "\n")
lista = Lista()
while True:
    d = input("Ingresar elemento: ")
    g = input("Deseas guardarlo (s/n): ").lower()
    if g == "s":
        lista.guardar(d)
        print(" Guardad")
    else:
        print(" No se guardó")
    s = input("Agregar otro (s/n): ").lower()
    if s != "s":
        break