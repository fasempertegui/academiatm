"""Carga manual de datos iniciales: sedes, horarios y canchas.

Uso con Docker Compose:
    docker compose exec web python scripts/inicializar_datos.py
"""

import os
from pathlib import Path
import sys

import psycopg


SCRIPT_SQL = Path(__file__).with_name("datos_ejemplo.sql")
VARIABLES_CONEXION = ("DB_NAME", "DB_USER", "DB_PASSWORD", "DB_HOST", "DB_PORT")


def main():
    faltantes = [nombre for nombre in VARIABLES_CONEXION if not os.environ.get(nombre)]
    if faltantes:
        print(
            f"Faltan variables de conexión: {', '.join(faltantes)}. "
            "Ejecutá el script con: docker compose exec web python scripts/inicializar_datos.py",
            file=sys.stderr,
        )
        return 1

    sql = SCRIPT_SQL.read_text(encoding="utf-8")
    try:
        with psycopg.connect(
            dbname=os.environ["DB_NAME"],
            user=os.environ["DB_USER"],
            password=os.environ["DB_PASSWORD"],
            host=os.environ["DB_HOST"],
            port=os.environ["DB_PORT"],
            connect_timeout=10,
        ) as conexion:
            conexion.add_notice_handler(
                lambda aviso: print(aviso.message_primary) if aviso.message_primary else None
            )
            with conexion.transaction(), conexion.cursor() as cursor:
                cursor.execute(sql)
    except psycopg.Error as error:
        print(
            f"No se pudieron cargar los datos iniciales en PostgreSQL: {error}",
            file=sys.stderr,
        )
        return 1

    print("Inicialización finalizada. Los datos existentes se conservaron.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
