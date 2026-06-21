import pandas as pd
from datetime import date

from feriados import obtener_feriados_base
from utils import ajustar_primero


# Constantes de configuración
DIAS_ESPANOL = {
    0: 'Lunes',
    1: 'Martes',
    2: 'Miércoles',
    3: 'Jueves',
    4: 'Viernes',
    5: 'Sábado',
    6: 'Domingo'
}

MESES_ESPANOL = {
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

def crear_calendario(anio, csv=False, output_file=None, feriados_adicionales=None):
    """
    Genera un calendario anual con identificación de días hábiles para Chile.
    
    Parámetros:
    -----------
    anio : int
        Año para generar el calendario (ej. 2026)
    csv : bool, default False
        Si True exporta a CSV, si False retorna DataFrame
    output_file : str, optional
        Nombre del archivo CSV de salida. Por defecto 'calendario_{anio}.csv'
    feriados_adicionales : dict, optional
        Feriados extra en formato {date: "descripción"}
    
    Retorna:
    --------
    pd.DataFrame or None
        DataFrame con el calendario si csv=False, None si csv=True
    """
    # Validación de entrada
    if not isinstance(anio, int) or anio < 1900 or anio > 2100:
        raise ValueError("El año debe ser un entero entre 1900 y 2100")
    
    if feriados_adicionales is None:
        feriados_adicionales = {}
    
    # Obtener feriados base y agregar adicionales
    feriados_chile = obtener_feriados_base(anio)
    feriados_chile.update(feriados_adicionales)
    
    # Generar todas las fechas del año
    fecha_inicio = date(anio, 1, 1)
    fecha_fin = date(anio, 12, 31)

    fechas = pd.date_range(start=fecha_inicio, end=fecha_fin, freq='D')

    # Crear DataFrame con información básica
    df = pd.DataFrame({
        'fecha': fechas,
        'anio': fechas.year,
        'mes': fechas.month,
        'dia': fechas.day,
        'dia_semana': fechas.dayofweek,  # 0=Lunes, 6=Domingo
        'numero_semana': fechas.isocalendar().week,
        'dia_anio': fechas.dayofyear + 1,  # Día del año (1-366)
        'AAAA': fechas.year,
        'AAAAMM': fechas.year * 100 + fechas.month,
        'AAAAMMDD': fechas.year * 10000 + fechas.month * 100 + fechas.day,
    })

    # Mapear números a nombres en español
    df['nombre_dia_es'] = df['dia_semana'].map(DIAS_ESPANOL)
    df['nombre_mes_es'] = df['mes'].map(MESES_ESPANOL)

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
    df['contador_anio'] = df.groupby('AAAA')['contador_anio'].transform(ajustar_primero)
    df['contador_mes'] = df.groupby('AAAAMM')['contador_mes'].transform(ajustar_primero)
    df['contador_semana'] = df.groupby(['anio_iso', 'semana_iso'])['contador_semana'].transform(ajustar_primero)

    # Exportar a CSV
    if csv:
        nombre_archivo = output_file or f'calendario_{anio}.csv'
        df.to_csv(nombre_archivo, index=False, encoding='utf-8')
        print(f"Archivo exportado: {nombre_archivo}")
    else:
        return df

if __name__ == "__main__":
    crear_calendario(2026, csv=True)
    