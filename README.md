# Generador de Calendario

Script en Python que genera un calendario anual con identificación de días hábiles para Chile, incluyendo feriados oficiales y contadores acumulativos por año, mes y semana.

## Requisitos

- Python 3.7+
- pandas

```
pip install pandas
```

## Uso rápido

```python
from generar_calendario import crear_calendario

# Generar calendario 2026 y exportar a CSV
crear_calendario(2026)

# Generar calendario 2027 y devolver DataFrame (sin CSV)
df = crear_calendario(2027, csv=False)

# Con feriados adicionales
crear_calendario(2026, feriados_adicionales={date(2026, 2, 16): "Feriado regional"})

# Con nombre de archivo personalizado
crear_calendario(2026, output_file="mi_calendario_2026.csv")
```

## Parámetros

| Parámetro | Tipo | Default | Descripción |
|-----------|------|---------|-------------|
| `yr` | `int` | — | Año (ej. 2026) |
| `csv` | `bool` | `True` | Si `True` exporta a CSV, si `False` retorna DataFrame |
| `output_file` | `str` | `None` | Nombre del archivo CSV de salida. Por defecto `calendario_{yr}.csv` |
| `feriados_adicionales` | `dict` | `{}` | Feriados extra `{date: "descripción"}` |

## Columnas del archivo generado

| Columna | Tipo | Descripción |
|---------|------|-------------|
| `fecha` | date | Fecha (YYYY-MM-DD) |
| `anio` | int | Año |
| `mes` | int | Mes (1-12) |
| `dia` | int | Día del mes (1-31) |
| `dia_semana` | int | Día de la semana (0=Lunes, 6=Domingo) |
| `nombre_dia` | str | Nombre del día en inglés |
| `nombre_mes` | str | Nombre del mes en inglés |
| `numero_semana` | int | Número de semana ISO |
| `dia_anio` | int | Día del año (1-366) |
| `AAAA` | int | Año en 4 dígitos |
| `AAAAMM` | int | Año + mes (ej. 202601) |
| `AAAAMMDD` | int | Año + mes + día (ej. 20260101) |
| `nombre_dia_es` | str | Nombre del día en español |
| `nombre_mes_es` | str | Nombre del mes en español |
| `dia_habil` | int | 1 si es día hábil, 0 si no |
| `es_feriado` | int | 1 si es feriado, 0 si no |
| `feriado_descripcion` | str | Nombre del feriado (vacío si no es feriado) |
| `contador_anio` | int | Día hábil acumulado en el año |
| `contador_mes` | int | Día hábil acumulado en el mes |
| `contador_semana` | int | Día hábil acumulado en la semana |
| `anio_iso` | int | Año ISO (para agrupación semanal correcta) |
| `semana_iso` | int | Número de semana ISO |

## Lógica de día hábil

Se considera **día hábil** si cumple ambas condiciones:

1. Es lunes a viernes (`dia_semana < 5`)
2. No es feriado nacional en Chile

## Feriados considerados

Los feriados siguen la regla de traslado chilena:
- Si cae **sábado** → se traslada al **viernes anterior**
- Si cae **domingo** → se traslada al **lunes siguiente**
- **18 y 19 de septiembre** nunca se trasladan

### Feriados fijos incluidos

| Fecha | Feriado |
|-------|---------|
| 1 de enero | Año Nuevo |
| Viernes Santo | Variable (abril) |
| Sábado Santo | Variable (abril) |
| 1 de mayo | Día del Trabajo |
| 21 de mayo | Día de las Glorias Navales |
| 29 de junio | San Pedro y San Pablo |
| 15 de agosto (trasladado) | Asunción de la Virgen |
| 18 de septiembre | Independencia Nacional |
| 19 de septiembre | Día de las Glorias del Ejército |
| 12 de octubre | Encuentro de Dos Mundos |
| 31 de octubre | Día de las Iglesias Evangélicas |
| 1 de noviembre | Día de Todos los Santos |
| 8 de diciembre | Inmaculada Concepción |
| 25 de diciembre | Navidad |

**Nota:** Para Viernes Santo y Sábado Santo, las fechas varían cada año según la Semana Santa. El script usa valores fijos que deben actualizarse según el año.

## Contadores acumulativos

Los contadores (`contador_anio`, `contador_mes`, `contador_semana`) funcionan así:

- Se incrementan en **1** por cada **día hábil**
- En días **no hábiles** se **mantienen** en el último valor
- En los feriados (como 18 y 19 de septiembre) el contador no avanza
- Si el periodo comienza en un día no hábil, el contador parte en **1** igualmente

### Ejemplo (septiembre)

| Fecha | Día | dia_habil | contador_mes |
|-------|-----|-----------|--------------|
| 17/09 | Jueves | 1 | 13 |
| 18/09 | Viernes (feriado) | 0 | 13 |
| 19/09 | Sábado (feriado) | 0 | 13 |
| 20/09 | Domingo | 0 | 13 |
| 21/09 | Lunes | 1 | 14 |

## Ejecución directa

```bash
python generar_calendario.py
```

Genera `calendario_2026.csv` con todos los campos descritos.
