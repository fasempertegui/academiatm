# Academia de Tenis TM

Aplicación web para la gestión integral de la **Academia de Tenis TM** en la ciudad de Salta. Reúne en un solo lugar la organización de clases, las reservas de canchas, los planes mensuales, las membresías de socios, el control de caja y las comunicaciones con alumnos, profesores y jugadores.

## ¿Qué problema resuelve?

En lugar de llevar el día a día en cuadernos, planillas sueltas y mensajes dispersos, el sistema centraliza toda la operación de la academia en sus sedes (como Sociedad Española y Sirio Libanesa) para evitar superposiciones de horarios, ordenar los cobros y darle a cada persona acceso claro a su propia actividad.

## ¿Qué se puede hacer en el sistema?

- **Sedes, canchas y horarios:** configurar cada sede con su ubicación, servicios, canchas y horarios de funcionamiento, además de feriados, horarios especiales y bloqueos por clima o mantenimiento.
- **Agenda diaria:** consultar de un vistazo qué turnos de una hora están libres u ocupados en cada cancha y gestionar clases, reservas y bloqueos sin superposiciones.
- **Clases y asistencia:** mantener una planilla semanal por sede, generar las clases del mes, asignar profesores y participantes, recibir avisos de ausencia anticipados y registrar la asistencia real de cada encuentro.
- **Reservas de canchas:** reservar turnos de manera particular o usando una membresía de socio, invitar a otros jugadores (que pueden aceptar o rechazar desde su cuenta) y administrar cancelaciones según las reglas de la academia.
- **Planes mensuales y membresías:** gestionar la oferta de planes de clases (individuales o grupales) y membresías con horas mensuales, registrar contrataciones y consultar si cada persona desea continuar el mes siguiente.
- **Caja y cobros:** registrar ingresos en efectivo, transferencia, tarjeta o QR, admitir pagos parciales y devoluciones, anotar gastos operativos y controlar la apertura y el cierre de cada caja.
- **Notificaciones y seguimiento:** enviar avisos y recordatorios dentro de la aplicación y por correo electrónico, junto con reportes e historial de acciones para la administración.

## ¿Quiénes lo usan?

Todo funciona dentro de una misma aplicación con accesos adaptados a cada perfil:

- **Portal para personas (público, jugadores, alumnos y profesores):** permite conocer las sedes y la oferta vigente, reservar canchas, responder invitaciones, ver próximas clases y reservas, avisar ausencias y consultar contrataciones y avisos propios.
- **Panel de administración:** concentra la configuración de sedes y horarios, la gestión de usuarios, la planilla y generación de clases, las contrataciones, la caja diaria, los reportes y los pendientes por revisar.

## Cómo ejecutar el proyecto

### Requisitos

- Tener instalado [Docker](https://www.docker.com/).
- Tener libres los puertos `8000` (aplicación), `8025` (buzón de prueba de correos) y `8080` (visor de base de datos), o redefinirlos mediante variables de entorno.

### Configuración con variables de entorno

Para desarrollo local el sistema arranca con valores por defecto sin necesidad de crear ningún archivo adicional. Para personalizar puertos, hosts permitidos, credenciales, envío de correos o preparar un entorno de producción, copiar `.env.example` como `.env` y ajustar los valores necesarios:

```bash
cp .env.example .env
```

Al desplegar en producción (`DEBUG=0`), definir al menos `SECRET_KEY`, `ALLOWED_HOSTS`, `CSRF_TRUSTED_ORIGINS`, `DB_PASSWORD`, `EMAILS_URL_PUBLICA` y la configuración real de correo con `EMAILS_SIMULACION=0`.

### Arranque

1. Abrir una consola en la carpeta del proyecto.
2. Iniciar el sistema:

   ```bash
   docker compose up --build -d
   ```

3. Una vez iniciado, se puede acceder desde el navegador a:
   - **Aplicación:** `http://localhost:8000`
   - **Buzón de correos de prueba (Mailpit):** `http://localhost:8025`
   - **Visor de base de datos (Adminer):** `http://localhost:8080`

### Carga opcional de datos iniciales

El sistema arranca con la base de datos vacía. Si se desea cargar las sedes, sus horarios y sus canchas iniciales, ejecutar manualmente:

```bash
docker compose exec web python scripts/inicializar_datos.py
```

Para crear un usuario administrador desde la consola:

```bash
docker compose exec web python manage.py crear_administrador
```

### Detener y volver a iniciar

- Para detener los servicios:

  ```bash
  docker compose stop
  ```

- Para volver a iniciarlos:

  ```bash
  docker compose start
  ```
