# StreamIntro

Pantalla de espera creativa **por terminal** para tus streams/videos y para los meetups de la
comunidad HTB en La Paz, Bolivia.

Mientras compartes pantalla y suena tu playlist lo-fi de Spotify de fondo, en la terminal se ve:

- Un título grande en ASCII art arriba (por defecto "BIENVENIDOS!", cambialo con `--title` para
  cualquier tipo de contenido).
- Al centro, el nombre de la máquina/reto (opcional) y un contador regresivo gigante que tú
  defines, con el mensaje que quieras ("EN BREVE COMENZAMOS", "STARTING SOON", etc.), que cambia
  de verde → amarillo → rojo según se acerca el inicio.
- Abajo, tips genéricos que van rotando (playlist, chat, etc.).
- Al llegar a cero, cambia automáticamente a una pantalla "🔴 EN VIVO" y hace un beep de terminal
  en los últimos segundos (10, 5, 4, 3, 2, 1).

Se queda corriendo hasta que presionas `Ctrl+C` (así decides tú cuándo cambiar de ventana para
empezar).

## Instalación

```bash
pip3 install -r requirements.txt
```

## Uso rápido

Edita las variables al principio de `run.sh` (minutos, título, máquina, mensaje) y ejecuta:

```bash
./run.sh
```

## Uso con argumentos (para variar cada stream sin tocar el archivo)

```bash
python3 stream_intro.py \
  --minutes 15 \
  --title "BIENVENIDOS!" \
  --machine "Administrator" \
  --message "EN BREVE COMENZAMOS"
```

## Opciones

| Flag          | Descripción                                                          | Default                  |
|---------------|-----------------------------------------------------------------------|---------------------------|
| `--minutes`   | Minutos de cuenta regresiva                                          | 15                        |
| `--seconds`   | Segundos extra a sumar a `--minutes`                                 | 0                         |
| `--title`     | Título grande de cabecera                                            | `BIENVENIDOS!`            |
| `--machine`   | Nombre de la máquina/reto de hoy (se muestra sobre el contador)      | ninguno                   |
| `--message`   | Mensaje bajo el contador                                             | `EN BREVE COMENZAMOS`     |
| `--tips`      | Tips que rotan en el pie, separados por `;`                          | tips genéricos en español |
| `--no-sound`  | Desactiva el beep de terminal de los últimos segundos                | beep activado             |

Ejemplo con tips propios:

```bash
python3 stream_intro.py --minutes 10 \
  --tips "Sígueme en Twitch: mrbl4ck;Hoy hacemos algo distinto;Meetup La Paz el próximo mes"
```

## Tips para el stream

- Pon la terminal en pantalla completa (o el tamaño que vayas a compartir) **antes** de lanzar el
  script — el layout se adapta al tamaño de la terminal al iniciar y si la redimensionas.
- La música (Spotify, playlist lo-fi) la sigues manejando aparte, tal cual la tienes ahora; este
  script solo controla lo que se ve en la terminal.
- Cuando quieras cortar la cuenta regresiva antes de tiempo, `Ctrl+C` en cualquier momento.

## Archivos

- `stream_intro.py` — script principal.
- `run.sh` — wrapper con variables editables para lanzar rápido sin recordar los flags.
- `requirements.txt` — dependencias Python (`rich`, `pyfiglet`).
