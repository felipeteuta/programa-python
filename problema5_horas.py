# ==============================================
# Nombre del estudiante: Andrés Felipe Bejarano Teuta
# Grupo: 213022_1181
# Programa Académico: Ingeniería de Sistemas
# Curso: Fundamentos de Programación — Código 213022
# Fase 5 — Evaluación Final POA — Problema 5
# Autor: Declaro que este código es de mi autoría
# ==============================================

# MATRIZ DE DATOS: [Nombre, Lunes, Martes, Miércoles, Jueves, Viernes]
REGISTRO_HORAS = [
    ["Carlos", 8, 9, 7, 8, 9],
    ["María", 8, 8, 8, 8, 8],
    ["Pedro", 6, 7, 8, 7, 6],
    ["Ana", 9, 8, 10, 8, 9]
]

UMBRAL_JORNADA = 40

def calcular_total_horas(fila):
    """Calcula la suma total de horas semanales de un recurso."""
    total = 0
    for dia in range(1, 6):
        total += fila[dia]
    return total

def clasificar_jornada(total_horas):
    """Determina si hay sobretiempo o es horario estándar."""
    if total_horas > UMBRAL_JORNADA:
        return "Sobretiempo"
    else:
        return "Horario estándar"

def main():
    print("=" * 60)
    print("       REPORTE DE HORAS SEMANALES TRABAJADAS")
    print("=" * 60)
    print(f"{'Nombre':<15} {'Total Horas':^12} {'Clasificación':<20}")
    print("-" * 60)
    
    for recurso in REGISTRO_HORAS:
        total = calcular_total_horas(recurso)
        clasificacion = clasificar_jornada(total)
        print(f"{recurso[0]:<15} {total:^12} {clasificacion:<20}")
    
    print("=" * 60)

if __name__ == "__main__":
    main()
