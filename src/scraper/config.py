"""
Configuración del scraper — PsycoLead-Scraper
Edita este archivo para ajustar ciudades, filtros y delays.
"""

# ======================================================
# LOCALIDADES OBJETIVO
# ======================================================
LOCALITIES_BY_PROVINCE = {
    "A Coruña": (
        "A Coruña", "Ames", "Arteixo", "Boiro", "Cambre", "Carballo",
        "Culleredo", "Ferrol", "Narón", "Oleiros", "Ribeira",
        "Santiago de Compostela",
    ),
    "Albacete": (
        "Albacete", "Hellín", "Villarrobledo", "Almansa", "La Roda",
        "Caudete", "Tobarra", "La Gineta", "Tarazona de la Mancha", "Madrigueras",
    ),
    "Alicante": (),
    "Almería": (
        "Adra", "Albox", "Almería", "Berja", "Cuevas del Almanzora",
        "El Ejido", "Huércal-Overa", "Níjar", "Roquetas de Mar", "Vícar",
    ),
    "Álava": (
        "Vitoria-Gasteiz", "Llodio", "Amurrio", "Salvatierra/Agurain",
        "Oyón/Oion", "Iruña Oka/Iruña de Oca", "Alegría-Dulantzi",
        "Ayala/Aiara", "Zuia", "Legutio",
    ),
    "Asturias": ("Avilés", "Gijón", "Oviedo"),
    "Ávila": (
        "Ávila", "Arévalo", "Arenas de San Pedro", "Candeleda",
        "Las Navas del Marqués", "Sotillo de la Adrada", "El Tiemblo",
        "Cebreros", "La Adrada", "El Barco de Ávila",
    ),
    "Badajoz": (
        "Almendralejo", "Badajoz", "Don Benito", "Jerez de los Caballeros",
        "Mérida", "Montijo", "Olivenza", "Villafranca de los Barros",
        "Villanueva de la Serena", "Zafra",
    ),
    "Illes Balears": ("Palma de Mallorca",),
    "Barcelona": ("Barcelona",),
    "Bizkaia": ("Barakaldo", "Basauri", "Bilbao", "Durango", "Galdakao",
                    "Getxo", "Leioa", "Portugalete", "Santurtzi", "Sestao",),
    "Burgos": (
        "Aranda de Duero", "Belorado", "Briviesca", "Burgos", "Lerma",
        "Medina de Pomar", "Miranda de Ebro", "Roa de Duero",
        "Salas de los Infantes", "Villarcayo de Merindad de Castilla la Vieja",
    ),
    "Cáceres": (
        "Arroyo de la Luz", "Cáceres", "Coria", "Jaraíz de la Vera",
        "Miajadas", "Moraleja", "Navalmoral de la Mata", "Plasencia",
        "Talayuela", "Trujillo",
    ),
    "Cádiz": (
        "Algeciras", "Arcos de la Frontera", "Cádiz", "Chiclana de la Frontera",
        "El Puerto de Santa María", "Jerez de la Frontera", "La Línea de la Concepción",
        "Puerto Real", "San Fernando", "Sanlúcar de Barrameda",
    ),
    "Cantabria": (
        "Camargo", "Castro-Urdiales", "El Astillero", "Laredo",
        "Los Corrales de Buelna", "Piélagos", "Santa Cruz de Bezana",
        "Santander", "Santoña", "Torrelavega",
    ),
    "Castellón": (),
    "Ciudad Real": (
        "Ciudad Real", "Puertollano", "Tomelloso", "Alcázar de San Juan",
        "Valdepeñas", "Manzanares", "Daimiel", "La Solana", "Campo de Criptana",
        "Almagro",
    ),
    "Córdoba": (
        "Baena", "Cabra", "Córdoba", "La Carlota", "Lucena",
        "Montilla", "Palma del Río", "Pozoblanco", "Priego de Córdoba",
        "Puente Genil",
    ),
    "Cuenca": (
        "Campillo de Altobuey", "Cuenca", "Horcajo de Santiago",
        "Las Pedroñeras", "Mota del Cuervo", "Quintanar del Rey",
        "San Clemente", "Tarancón", "Villaescusa de Haro",
        "Villamayor de Santiago",
    ),
    "Girona": (),
    "Granada": (
        "Albolote", "Almuñécar", "Armilla", "Atarfe", "Baza",
        "Granada", "Las Gabias", "Loja", "Maracena", "Motril",
    ),
    "Guadalajara": (
        "Azuqueca de Henares", "Cabanillas del Campo", "El Casar",
        "Guadalajara", "Humanes", "Marchamalo", "Molina de Aragón",
        "Sigüenza", "Torija", "Villanueva de la Torre",
    ),
    "Gipuzkoa": (
        "Donostia/San Sebastián", "Irun", "Errenteria", "Eibar", "Zarautz",
        "Arrasate/Mondragón", "Hernani", "Tolosa", "Lasarte-Oria", "Azpeitia",
    ),
    "Huelva": (
        "Aljaraque", "Almonte", "Ayamonte", "Huelva", "Isla Cristina",
        "Lepe", "Moguer", "La Palma del Condado", "Punta Umbría",
        "Valverde del Camino",
    ),
    "Huesca": (
        "Barbastro", "Binéfar", "Fraga", "Huesca", "Jaca", "Monzón",
        "Sabiñánigo", "Sariñena", "Tamarite de Litera", "Binaced",
    ),
    "Jaén": (
        "Alcalá la Real", "Andújar", "Baeza", "Bailén", "Jaén",
        "La Carolina", "Linares", "Martos", "Torredelcampo", "Úbeda",
    ),
    "La Rioja": (
        "Logroño", "Calahorra", "Arnedo", "Haro", "Lardero", "Alfaro",
        "Nájera", "Villamediana de Iregua", "Santo Domingo de la Calzada",
        "Autol",
    ),
    "León": (
        "Astorga", "Bembibre", "Cacabelos", "Camponaraya", "Fabero",
        "La Bañeza", "La Robla", "León", "Ponferrada",
        "San Andrés del Rabanedo", "Sariegos", "Valencia de Don Juan",
        "Valverde de la Virgen", "Villaquilambre", "Villablino",
    ),
    "Lleida": (
        "Alcarràs", "Balaguer", "Cervera", "La Seu d'Urgell", "Lleida",
        "Les Borges Blanques", "Mollerussa", "Solsona", "Tàrrega", "Vielha",
    ),
    "Lugo": (
        "Burela", "Chantada", "Foz", "Guitiriz", "Lugo",
        "Monforte de Lemos", "Ribadeo", "Sarria", "Vilalba", "Viveiro",
    ),
    "Madrid": ("Madrid",),
    "Málaga": (
        "Antequera", "Benalmádena", "Estepona", "Fuengirola", "Marbella",
        "Málaga", "Mijas", "Rincón de la Victoria", "Torremolinos",
        "Vélez-Málaga",
    ),
    "Murcia": ("Murcia",),
    "Navarra": (
        "Ansoáin", "Barañáin", "Berriozar", "Burlada",
        "Estella-Lizarra", "Pamplona", "Tafalla", "Tudela",
        "Valle de Egüés", "Zizur Mayor",
    ),
    "Ourense": (
        "A Rúa", "Allariz", "Barbadás", "Celanova", "O Barco de Valdeorras",
        "O Carballiño", "Ourense", "Ribadavia", "Verín", "Xinzo de Limia",
    ),
    "Palencia": (
        "Aguilar de Campoo", "Cervera de Pisuerga", "Dueñas", "Grijota",
        "Guardo", "Herrera de Pisuerga", "Palencia", "Saldaña",
        "Venta de Baños", "Villamuriel de Cerrato",
    ),
    "Las Palmas": ("Las Palmas de Gran Canaria",),
    "Pontevedra": (
        "A Estrada", "Cangas do Morrazo", "Lalín", "Marín", "Moaña",
        "Nigrán", "O Porriño", "Ponteareas", "Pontevedra", "Redondela", "Vigo",
        "Vilagarcía de Arousa",
    ),
    "Salamanca": (
        "Alba de Tormes", "Béjar", "Carbajosa de la Sagrada",
        "Ciudad Rodrigo", "Doñinos de Salamanca", "Guijuelo",
        "Peñaranda de Bracamonte", "Salamanca", "Santa Marta de Tormes",
        "Villamayor",
    ),
    "Santa Cruz de Tenerife": (),
    "Segovia": (
        "Segovia", "Cuéllar", "El Espinar", "Palazuelos de Eresma",
        "Real Sitio de San Ildefonso", "La Lastrilla", "San Cristóbal de Segovia",
        "Cantalejo", "Nava de la Asunción", "Carbonero el Mayor",
    ),
    "Sevilla": (
        "Alcalá de Guadaíra", "Camas", "Coria del Río", "Dos Hermanas",
        "Écija", "La Rinconada", "Los Palacios y Villafranca", "Mairena del Aljarafe",
        "Sevilla", "Utrera",
    ),
    "Soria": (
        "Soria", "Almazán", "El Burgo de Osma", "Ólvega", "Ágreda",
        "San Esteban de Gormaz", "San Leonardo de Yagüe", "Golmayo",
        "Duruelo de la Sierra", "Arcos de Jalón",
    ),
    "Tarragona": (),
    "Teruel": (
        "Alcañiz", "Andorra", "Calamocha", "Calanda", "Cella",
        "Híjar", "Monreal del Campo", "Teruel", "Utrillas", "Valderrobres",
    ),
    "Toledo": (
        "Toledo", "Talavera de la Reina", "Illescas", "Seseña", "Torrijos",
        "Fuensalida", "Yuncos", "Ocaña", "Quintanar de la Orden", "Mora",
    ),
    "Valencia": ("Valencia",),
    "Valladolid": (
        "Arroyo de la Encomienda", "Cigales", "Íscar", "Laguna de Duero",
        "Medina del Campo", "Peñafiel", "Tordesillas", "Tudela de Duero",
        "Valladolid", "Zaratán",
    ),
    "Zamora": (
        "Benavente", "Burganes de Valverde", "Fermoselle",
        "Morales del Vino", "Puebla de Sanabria", "Toro", "Villalpando",
        "Zamora",
    ),
    "Zaragoza": (
        "Alagón", "Calatayud", "Caspe", "Cuarte de Huerva",
        "Ejea de los Caballeros", "La Almunia de Doña Godina",
        "Tarazona", "Utebo", "Villanueva de Gállego", "Zaragoza",
    ),
}

CITIES = [
    city
    for localities in LOCALITIES_BY_PROVINCE.values()
    for city in localities
]

# Plantilla de búsqueda (no tocar {city}, se reemplaza automáticamente)
SEARCH_QUERY = "Clínica de psicología en {city}"

# ======================================================
# FILTROS DE CUALIFICACIÓN
# ======================================================
MIN_REVIEWS = 20    # Mínimo de reseñas para considerar el lead
MIN_RATING = 4.0    # Mínimo de puntuación (estrellas)

# ======================================================
# ANTI-BLOQUEO (delays en segundos, rango [min, max])
# ======================================================
DELAY_BETWEEN_SEARCHES = (5, 10)    # Pausa entre ciudades
DELAY_BETWEEN_RESULTS = (2, 4)      # Pausa entre cada resultado
DELAY_SCROLL = (1, 3)               # Pausa entre scrolls del feed

# Máximo de scrolls antes de parar (evita loops infinitos)
MAX_SCROLLS = 20

# ======================================================
# USER AGENTS (para simular diferentes navegadores)
# ======================================================
USER_AGENTS = [
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/125.0.0.0 Safari/537.36",
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/125.0.0.0 Safari/537.36",
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.5 Safari/605.1.15",
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:126.0) Gecko/20100101 Firefox/126.0",
    "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/125.0.0.0 Safari/537.36",
]
