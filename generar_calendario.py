import pandas as pd
from datetime import date


def crear_calendario(yr, csv = True, output_file = None, feriados_adicionales={}):
    # Feriados de Chile
    # Regla: si cae sábado -> viernes anterior; si cae domingo -> lunes siguiente
    # Excepción: 18 y 19 de septiembre nunca se trasladan
    feriados_chile = {
        date(yr, 1, 1): "Año Nuevo",
        date(yr, 4, 3): "Viernes Santo",
        date(yr, 4, 4): "Sábado Santo",
        date(yr, 5, 1): "Día del Trabajo",
        date(yr, 5, 21): "Día de las Glorias Navales",
        date(yr, 6, 29): "San Pedro y San Pablo",
        date(yr, 8, 14): "Asunción de la Virgen",           
        date(yr, 9, 18): "Independencia Nacional",
        date(yr, 9, 19): "Día de las Glorias del Ejército",
        date(yr, 10, 12): "Encuentro de Dos Mundos",
        date(yr, 10, 31): "Día de las Iglesias Evangélicas", 
        date(yr, 11, 1): "Día de Todos los Santos",          
        date(yr, 12, 8): "Inmaculada Concepción",
        date(yr, 12, 25): "Navidad",
    }
    
    # Agregar feriados adicionales
    feriados_chile.update(feriados_adicionales)
    
    # Generar todas las fechas del año
    fecha_inicio = date(yr, 1, 1)
    fecha_fin = date(yr, 12, 31)

    fechas = pd.date_range(start=fecha_inicio, end=fecha_fin, freq='D')

    # Crear DataFrame con información adicional
    df = pd.DataFrame({
        'fecha': fechas,
        'anio': fechas.year,
        'mes': fechas.month,
        'dia': fechas.day,
        'dia_semana': fechas.dayofweek,  # 0=Lunes, 6=Domingo
        'nombre_dia': fechas.day_name(),
        'nombre_mes': fechas.month_name(),
        'numero_semana': fechas.isocalendar().week,
        'dia_anio': fechas.dayofyear + 1,  # Día del año (1-366)
        'AAAA': fechas.year,
        'AAAAMM': fechas.year * 100 + fechas.month,
        'AAAAMMDD': fechas.year * 10000 + fechas.month * 100 + fechas.day,
    })

    # Mapear números de día a nombres en español
    dias_espanol = {
        0: 'Lunes',
        1: 'Martes',
        2: 'Miércoles',
        3: 'Jueves',
        4: 'Viernes',
        5: 'Sábado',
        6: 'Domingo'
    }
    df['nombre_dia_es'] = df['dia_semana'].map(dias_espanol)

    meses_espanol = {
        1: 'Enero',
        2: 'Febrero',
        3: 'Marzo',
        4: 'Abril',
        5: 'Mayo',
        6: 'Junio',
        7: 'Julio',
        8: 'Agosto',
        9: 'Septiembre',
        10: 'Octubre',
        11: 'Noviembre',
        12: 'Diciembre'
    }
    df['nombre_mes_es'] = df['mes'].map(meses_espanol)

    # Indicador de día hábil: lunes a viernes que no sea feriado en Chile
    fechas_feriados = pd.DatetimeIndex(list(feriados_chile.keys()))
    df['dia_habil'] = ((df['dia_semana'] < 5) & ~df['fecha'].isin(fechas_feriados)).astype(int)
    df['es_feriado'] = df['fecha'].isin(fechas_feriados).astype(int)
    df['feriado_descripcion'] = df['fecha'].map(feriados_chile).fillna('')
    
    # Contadores acumulativos de día hábil por año, mes y semana
    df['contador_anio'] = df.groupby('AAAA')['dia_habil'].cumsum()
    df['contador_mes'] = df.groupby('AAAAMM')['dia_habil'].cumsum()

    iso_cal = fechas.isocalendar()
    df['anio_iso'] = iso_cal.year.astype(int)
    df['semana_iso'] = iso_cal.week.astype(int)
    df['contador_semana'] = df.groupby(['anio_iso', 'semana_iso'])['dia_habil'].cumsum()

    # Si el primer día del período es no hábil (0), se reemplaza por 1
    def ajustar_primero(g):
        g = g.copy()
        if g.iloc[0] == 0:
            g.iloc[0] = 1
        return g

    df['contador_anio'] = df.groupby('AAAA')['contador_anio'].transform(ajustar_primero)
    df['contador_mes'] = df.groupby('AAAAMM')['contador_mes'].transform(ajustar_primero)
    df['contador_semana'] = df.groupby(['anio_iso', 'semana_iso'])['contador_semana'].transform(ajustar_primero)

    # Exportar a CSV
    if csv == True:
        nombre_archivo = output_file or f'calendario_{yr}.csv'
        df.to_csv(nombre_archivo, index=False, encoding='utf-8')
        print(f"Archivo exportado: {nombre_archivo}")
    else: 
        return df

if __name__ == "__main__":
    crear_calendario(2026, csv=True)
    