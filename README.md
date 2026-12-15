# Sistema de Evaluación Académica

Aplicación web desarrollada con Python y Flask para evaluar estudiantes según el algoritmo indicado.

## Archivos
- `app.py`: aplicación Flask y lógica de evaluación.
- `templates/index.html`: formulario, tabla y resumen.
- `requirements.txt`: dependencias.
- `gunicorn.conf.py`: configura Gunicorn para escuchar en `0.0.0.0` y en el puerto de la variable `PORT`.

## Probar localmente
1. Instala Python 3.
2. Abre una terminal en esta carpeta.
3. (Opcional pero recomendado) Crea y activa un entorno virtual:
   - Windows: `python -m venv venv` y `venv\\Scripts\\activate`
   - macOS/Linux: `python3 -m venv venv` y `source venv/bin/activate`
4. Instala dependencias: `pip install -r requirements.txt`
5. Inicia la aplicación: `python app.py`
6. Abre `http://127.0.0.1:5000` en el navegador.

## Probar los casos
- Reprobado por faltas: asistencia 70, notas 8 y 9.
- Reprobado por notas: asistencia 90, notas 3 y 4.
- Aprobado sin recuperación: asistencia 90, notas 8 y 7.
- Recuperación aprobada: asistencia 90, notas 6 y 6, recuperación 8.
- Recuperación reprobada: asistencia 90, notas 5 y 5, recuperación 6.

Las notas se consideran en escala de 0 a 10 y la asistencia en porcentaje de 0 a 100. El promedio de recuperación se calcula con el promedio del ciclo y la nota de recuperación.

## Preparado para Render
- Build Command: `pip install -r requirements.txt`
- Start Command: `gunicorn app:app`

La aplicación lee `PORT` cuando se ejecuta directamente con Python. Además, `gunicorn.conf.py` configura el enlace de Gunicorn usando esa misma variable, por lo que el comando `gunicorn app:app` funciona con el puerto asignado por Render.

## Captura de pantalla
Con la aplicación abierta en el navegador y varios estudiantes registrados, toma una captura:
- Windows: `Win + Shift + S`
- macOS: `Shift + Command + 4`
- Linux: usa la herramienta de capturas de pantalla de tu entorno.

Guarda la imagen como evidencia de la página funcionando.
