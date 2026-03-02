import csv
import random

def generar_notas_pokemon(archivo_entrada):
    pokemons_con_notas = []

    try:
        # 1. Leer el archivo CSV original
        with open(archivo_entrada, mode='r', encoding='utf-8') as f:
            # Usamos delimiter=';' porque tu archivo usa punto y coma
            reader = csv.DictReader(f, delimiter=';')
            
            for fila in reader:
                nombre = fila['Nombre'].strip()
                apellido = fila[' Apellido(s)'].strip()
                
                # 2. Generar nota aleatoria con 1 decimal (ej: 7.5)
                nota = round(random.uniform(0, 10), 1)
                
                pokemons_con_notas.append({
                    'Nombre Completo': f"{nombre} {apellido}",
                    'Nota': nota
                })

        # 3. Ordenar alfabéticamente por nombre
        pokemons_con_notas.sort(key=lambda x: x['Nombre Completo'])

        # 4. Mostrar resultados
        print(f"{'POKÉMON':<30} | {'NOTA':<5}")
        print("-" * 40)
        for p in pokemons_con_notas:
            # Añadimos un pequeño comentario según la nota por pura diversión
            comentario = "✅" if p['Nota'] >= 5 else "❌"
            print(f"{p['Nombre Completo']:<30} | {p['Nota']:<5} {comentario}")

    except FileNotFoundError:
        print("Error: No se encontró el archivo .csv. Asegúrate de que se llame igual.")

# Ejecutar la función con tu archivo
generar_notas_pokemon('pokemons_participantes_curso.csv')