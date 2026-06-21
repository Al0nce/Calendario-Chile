from datetime import date, timedelta


def calcular_semana_santa(anio):
    """Calcula la fecha de Domingo de Resurrección usando el algoritmo de Gauss."""
    a = anio % 19
    b = anio // 100
    c = anio % 100
    d = b // 4
    e = b % 4
    f = (b + 8) // 25
    g = (b - f + 1) // 3
    h = (19 * a + b - d - g + 15) % 30
    i = c // 4
    k = c % 4
    l = (32 + 2 * e + 2 * i - h - k) % 7
    m = (a + 11 * h + 22 * l) // 451
    mes = (h + l - 7 * m + 114) // 31
    dia = ((h + l - 7 * m + 114) % 31) + 1
    return date(anio, mes, dia)


def obtener_feriados_base(anio):
    """Retorna diccionario con feriados base de Chile para un año dado."""
    # Calcular Semana Santa
    domingo_pascua = calcular_semana_santa(anio)
    viernes_santo = domingo_pascua - timedelta(days=2)
    sabado_santo = domingo_pascua - timedelta(days=1)
    
    return {
        date(anio, 1, 1): "Año Nuevo",
        viernes_santo: "Viernes Santo",
        sabado_santo: "Sábado Santo",
        date(anio, 5, 1): "Día del Trabajo",
        date(anio, 5, 21): "Día de las Glorias Navales",
        date(anio, 6, 29): "San Pedro y San Pablo",
        date(anio, 8, 15): "Asunción de la Virgen",
        date(anio, 9, 18): "Independencia Nacional",
        date(anio, 9, 19): "Día de las Glorias del Ejército",
        date(anio, 10, 12): "Encuentro de Dos Mundos",
        date(anio, 10, 31): "Día de las Iglesias Evangélicas",
        date(anio, 11, 1): "Día de Todos los Santos",
        date(anio, 12, 8): "Inmaculada Concepción",
        date(anio, 12, 25): "Navidad",
    }
