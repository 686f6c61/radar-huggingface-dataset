# PhucDucAnhNguyen/assistant_env_longstream

## Resumen

`PhucDucAnhNguyen/assistant_env_longstream` no es un modelo de lenguaje, sino un paquete de entorno reproducible publicado en Hugging Face para ejecutar el proyecto de investigacion LongStream (repositorio `3DAgentWorld/LongStream`, commit `72399ad`). El paquete contiene el entorno empaquetado (`env.tar.gz`, 3,2 GB), scripts de restauracion, listas de paquetes, enlaces a pesos externos con sumas SHA-256 y los resultados experimentales del autor (trayectorias de camara estimadas, escalas por tramo, tiempos y puntuaciones sobre secuencias de KITTI).

Su relevancia es de reproducibilidad: permite reconstruir en un solo comando el codigo, el entorno de Python y los pesos de terceros necesarios para ejecutar LongStream, y verificar el resultado con una prueba de humo sobre 200 fotogramas de un clip de KITTI. El repositorio ocupa 3,3 GB y no incluye pesos de modelo ni imagenes del dataset.

Aunque la ficha sigue el esquema habitual de modelos, la practica totalidad de los campos de especificaciones de un modelo de IA generativa no son aplicables a este artefacto y se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo; es un entorno de ejecucion empaquetado para LongStream) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | `other` / `mixed-third-party` (cada paquete conserva su propia licencia; parte del codigo, CroCo, es CC BY-NC-SA 4.0) |
| Formato de pesos | no incluidos en el repo; los pesos se descargan mediante enlaces con verificacion SHA-256 definidos en `assets.json` |

Datos adicionales del artefacto:

| Parametro | Valor |
|---|---|
| Tipo de artefacto | Entorno empaquetado (`env.tar.gz`, 3,2 GB) + scripts + resultados |
| Tamano del repositorio | 3,3 GB |
| Plataforma | Linux x86_64, RHEL 9 |
| Python | 3.10 |
| PyTorch / CUDA | PyTorch 2.6.0 con CUDA 12.4 |
| GPU probadas por el autor | RTX A5000 y RTX A4000 |
| Requisito de GPU para la prueba de humo | 12 GB de VRAM o mas |
| Commit de codigo de referencia | `72399ad` (LongStream) |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El paquete no define una arquitectura de red neuronal propia: es un entorno de software que prepara la ejecucion de LongStream, un sistema de estimacion de trayectorias de camara y escalas sobre secuencias de video. El contenido se organiza en `env.tar.gz` (entorno), `requirements.txt` (lista de paquetes), `restore.py` y `SHA256SUMS` (verificacion y descompresion), `setup.py` junto con `assets.json` y `files/` (clonado del codigo en los commits estudiados, descarga de pesos de los autores con comprobacion de integridad, scripts propios y prueba de humo) y `data/` (resultados del autor: trayectorias estimadas, escala de cada tramo, tiempos y puntuaciones en secuencias y clips de KITTI, sin imagenes ni mapas de profundidad).

Los pesos a los que apunta el entorno no se alojan en este repositorio. La model card indica que el fichero de pesos ocupa 14,3 GB porque incluye tambien el estado del optimizador, y que su pagina de modelo no declara licencia. No se proporcionan datos sobre el proceso de entrenamiento de LongStream, sus datos de entrenamiento, ni si hubo RLHF o DPO.

## Capacidades

- Reconstruccion reproducible de un entorno de investigacion: `setup.py` clona el codigo en los commits de referencia, restaura el entorno, descarga los pesos de los autores y verifica cada suma de comprobacion.
- Ejecucion de una prueba de humo (`smoke.sh`) que descarga un clip de KITTI del archivo publico, ejecuta LongStream sobre sus 200 fotogramas y compara la trayectoria y las escalas con la ejecucion guardada.
- Almacenamiento de resultados de referencia del autor: trayectorias de camara estimadas, escala por tramo, tiempos y puntuaciones sobre secuencias y clips de KITTI.
- Restauracion del entorno unicamente (`restore.py`) sin ejecutar el pipeline completo.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, vision, tool calling ni agentes: no es un modelo.
- No se declara soporte multilingue ni idiomas disponibles.

## Casos de uso

- Reproduccion de experimentos academicos: un grupo de investigacion clona el entorno en una maquina Linux con GPU de 12 GB o mas y ejecuta `smoke.sh` para comprobar que su ejecucion coincide con la trayectoria y escalas guardadas por el autor, antes de lanzar experimentos propios.
- Auditoria de resultados publicados: el directorio `data/` permite comparar tiempos, escalas y puntuaciones en secuencias de KITTI con los reportados en el articulo sin necesidad de volver a ejecutar el pipeline.
- Puesta en marcha rapida en un cluster: `setup.py` resuelve el clonado de codigo, la restauracion del entorno y la descarga y verificacion de pesos, reduciendo el trabajo manual de configuracion en nodos RHEL 9 con CUDA 12.4.
- Base para entornos contenedorizados: `requirements.txt`, `SHA256SUMS` y el entorno empaquetado sirven de entrada para construir una imagen Docker que replique la configuracion estudiada.
- Formacion y transferencia de conocimiento: el paquete fija commits concretos y versiones de Python, PyTorch y CUDA, lo que permite a terceros partir de una configuracion identica y documentar desviaciones.
- Validacion de integridad de artefactos: las sumas SHA-256 de `assets.json` y `SHA256SUMS` permiten comprobar que los pesos descargados de terceros no han sido alterados antes de ejecutar el pipeline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El autor incluye en `data/` puntuaciones y tiempos de sus ejecuciones sobre secuencias y clips de KITTI, pero no se proporcionan los valores numericos en la model card ni en los metadatos del repositorio.

## Requisitos de hardware

- VRAM: la prueba de humo `smoke.sh` requiere una GPU con 12 GB o mas. No se indica un minimo distinto para el uso general del pipeline.
- GPU validadas por el autor: RTX A5000 y RTX A4000.
- GPU no soportadas: el entorno esta compilado contra CUDA 12.4 y la model card advierte de que no esta pensado para GPUs mas nuevas que esa version de CUDA, citando explicitamente la B200.
- Sistema: Linux x86_64, RHEL 9, Python 3.10, PyTorch 2.6.0 con CUDA 12.4.
- Almacenamiento: 3,3 GB para el repositorio, 3,2 GB del entorno empaquetado y 14,3 GB del fichero de pesos externo (incluye estado del optimizador).
- Restriccion de ruta: la ruta absoluta de la carpeta de destino puede tener como maximo 78 caracteres.
- Dependencia externa: `ffmpeg` no esta incluido en el entorno; los scripts `run.py` de los autores lo necesitan para videos, mientras que los scripts suministrados en el paquete no.
- Opciones de despliegue: no se documentan opciones como vLLM, llama.cpp, Ollama o TGI, al no tratarse de un modelo de lenguaje. El despliegue se realiza mediante `setup.py`, `restore.py` y `smoke.sh` sobre el entorno proporcionado.
- Latencia y throughput: no disponible; el directorio `data/` contiene tiempos de ejecucion, pero no se publican cifras en la informacion disponible.

## Comparativa con modelos similares

No disponible. El artefacto es un entorno de ejecucion reproducible, no un modelo, y no se identifican en la informacion proporcionada paquetes equivalentes de comparacion.

## Limitaciones y advertencias

- No es un modelo: no contiene pesos ni capacidad de inferencia generativa, por lo que no se le pueden aplicar metricas de modelos de lenguaje.
- Licencias mixtas: el repositorio se publica como `other` con nombre `mixed-third-party`; cada paquete mantiene su propia licencia. Parte del codigo (CroCo) esta bajo CC BY-NC-SA 4.0, lo que prohibe el uso comercial.
- Las librerias CUDA y cuDNN incluidas en PyTorch se distribuyen bajo los terminos de NVIDIA, que no son una licencia de codigo abierto.
- El fichero de pesos externo (14,3 GB) no declara licencia en su pagina de modelo, lo que supone un riesgo para cualquier uso mas alla de la investigacion.
- Compatibilidad limitada: solo Linux x86_64, RHEL 9, Python 3.10 y CUDA 12.4; no funciona en GPUs posteriores a esa version de CUDA, como la B200.
- `ffmpeg` no esta incluido, por lo que el `run.py` de los autores no funcionara para videos sin una instalacion manual.
- La ruta de destino tiene un limite de 78 caracteres, lo que puede romper despliegues en arboles de directorios profundos.
- Requiere descargar pesos de terceros y un clip de KITTI de un archivo publico, con lo que la ejecucion depende de servicios externos.
- El repositorio no contiene imagenes, mapas de profundidad ni pesos, solo resultados agregados; cualquier reejecucion necesita datos externos.
- No hay informacion sobre sesgos, alucinacion o cobertura idiomatica, al no tratarse de un modelo de lenguaje.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/PhucDucAnhNguyen/assistant_env_longstream
- Codigo de LongStream: https://github.com/3DAgentWorld/LongStream
- Articulo LongStream: https://phucnda.github.io/assistant/papers/longstream/
