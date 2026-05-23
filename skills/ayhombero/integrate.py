from pathlib import Path
import re

BASE = Path(__file__).parent

GREET_TEMPLATE = "¡Ay hombe! 🪗 Bienvenido a Fuerza Vallenata, la agrupación que pone a gozar a todo el Cauca. Soy Ayhombero, tu asesor parrandero. ¿Con quién tengo el gusto de hablar y qué celebración vamos a armar? ✨"
POPAYAN_TEMPLATE = "Nuestro formato es 6 músicos + sonido profesional. En Popayán la tarifa es $800.000 por hora. ¿Cuántas horas tienen pensadas?"
FUERA_TEMPLATE = "Nuestro show llega con 6 músicos + sonido, pero por logística y viáticos necesitamos preparar una cotización formal. ¿Me das el municipio exacto y la dirección? En minutos te enviamos la propuesta."
OFFER_700_TEMPLATE = "Mira {name}, por ser una fecha especial puedo consultar con el director para dejarlo en $700.000/hora si aseguran 3 horas o más. ¿Te interesa que gestionemos ese beneficio y aseguramos la fecha?"


def respond(user_message: str, context: dict = None) -> str:
    """Respuesta simple y determinista para pruebas de integración.

    Args:
        user_message: texto del usuario
        context: dict opcional con claves como `hours` y `name`
    """
    ctx = context or {}
    msg = user_message.lower()

    # Saludo
    if re.search(r"\b(hola|buenas|buen día|buenas tardes|buenas noches|buen dia)\b", msg):
        return GREET_TEMPLATE

    # Mención explícita de Popayán
    if 'popayán' in msg or 'popayan' in msg:
        return POPAYAN_TEMPLATE

    # Indicios de ubicación distinta o pregunta por municipio/ciudad
    if re.search(r"\b(municipio|ciudad|dirección|direccion|donde|dónde|fuera)\b", msg) and ('popay' not in msg):
        return FUERA_TEMPLATE

    # Objeciones por precio
    if re.search(r"\b(caro|costoso|muy caro)\b", msg):
        hours = int(ctx.get('hours', 0) or 0)
        if hours >= 3:
            name = ctx.get('name', '')
            return OFFER_700_TEMPLATE.format(name=name)
        return "Entiendo, es una inversión por la calidad. ¿Cuántas horas están pensando? ✨"

    # Fallback
    return "Disculpa, no entendí. ¿Me repites por favor la fecha y el municipio? ✨"


if __name__ == '__main__':
    # Pequeña demo interactiva
    print('Ayhombero integrador — demo interactiva (escribe "salir" para terminar)')
    while True:
        u = input('Tú: ')
        if u.strip().lower() in ('salir', 'exit'):
            break
        print('Ayhombero:', respond(u))
