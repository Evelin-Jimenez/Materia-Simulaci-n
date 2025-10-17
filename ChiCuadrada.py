import pandas as pd
from scipy.stats import chi2_contingency

# Cargar datos desde el archivo de Excel
archivo = "Datos.xlsx"
datos = pd.read_excel(archivo)

# Primer tabla: Tabla Observada (O)
tabla_observada = pd.crosstab(datos['Grupo de edad'], datos['Género favorito'], margins=True, margins_name='Total')
print("Tabla Observada (O) con totales:")
print(tabla_observada, "\n")

# Eliminar la fila y columna de totales para el cálculo estadístico
tabla_sin_totales = tabla_observada.iloc[:-1, :-1]

# Realizar chi-cuadrada
chi2_stat, p_valor, grados_libertad, tabla_esperada_array = chi2_contingency(tabla_sin_totales)

# Segunda tabla: Tabla Esperada (E)
tabla_esperada = pd.DataFrame(tabla_esperada_array,
                              index=tabla_sin_totales.index,
                              columns=tabla_sin_totales.columns)

# Agregar totales a la tabla esperada
tabla_esperada['Total'] = tabla_esperada.sum(axis=1)
fila_total_E = tabla_esperada.sum().to_frame().T
fila_total_E.index = ['Total']
tabla_esperada = pd.concat([tabla_esperada, fila_total_E])
print("Tabla Esperada (E) con totales:")
print(tabla_esperada.round(2), "\n")

# Tabla de cálculo chi-cuadrada para cada celda
tabla_chi_cuadrada = (tabla_sin_totales - tabla_esperada.iloc[:-1, :-1]) ** 2 / tabla_esperada.iloc[:-1, :-1]

# Agregar totales a la tabla chi-cuadrada
tabla_chi_cuadrada['Total'] = tabla_chi_cuadrada.sum(axis=1)
fila_total_chi = tabla_chi_cuadrada.sum().to_frame().T
fila_total_chi.index = ['Total']
tabla_chi_cuadrada = pd.concat([tabla_chi_cuadrada, fila_total_chi])
print("Tabla de cálculo Chi-cuadrada (por celda) con totales:")
print(tabla_chi_cuadrada.round(4), "\n")

# Suma total de chi-cuadrada
total_chi2 = tabla_chi_cuadrada.loc['Total', 'Total']
print(f"Suma total del estadístico Chi-cuadrada: {total_chi2:.4f}\n")

# Resultado final
print(f"Grados de libertad: {grados_libertad}")
print(f"Valor p: {p_valor:.4f}")

if p_valor < 0.05:
    print("Conclusión: Existe asociación significativa (rechazamos H0).")
else:
    print("Conclusión: No hay asociación significativa (no rechazamos H0).")

