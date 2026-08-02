app/
├── api/                # Capa de Entrada (Rutas / Endpoints HTTP)
│   └── v1/
│       ├── endpoints/  # auth.py, users.py, items.py
│       └── router.py   # Concentrador de rutas
├── core/               # Configuración global del sistema
│   ├── config.py       # Lectura de variables de entorno (.env con Pydantic Settings)
│   └── security.py     # Hashing de passwords, creación/decodificación de JWT
├── db/                 # Capa de Persistencia (Base de Datos)
│   ├── base.py         # Configuración del Motor (Engine) y Sesiones
│   └── models/         # Modelos de SQLAlchemy / ORM
├── schemas/            # DTOs / Validación de datos (Modelos Pydantic)
│   ├── token.py
│   └── user.py
├── services/           # Lógica de Negocio (Operaciones de CRUD y reglas)
│   └── user_service.py
└── main.py             # Punto de entrada ASGI de la aplicación


We use a docker image of postgressql.

docker pull postgres

docker run -itd -e POSTGRES_USER=londodev -e POSTGRES_PASSWORD=londodev -p 5432:5432 -v ~/db:/var/lib/posgresql/data --name test-db postgres

-d container runs on detached mode
-i interactive mode
-t allow pseudo terminal inside our container

-e generate enviromental Variables
-p map port used

-v map a volume from local machine on ~/db folder with our data on container. persist data

-- name name the image

enter on container: 
docker exec -it name-db bash

enter on our db:
-U user
-d password

psql -U londodev -d londodev

we use psycop3 for compatibility