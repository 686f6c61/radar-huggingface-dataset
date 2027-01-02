# PhucDucAnhNguyen/assistant_env_dpvo

## Resumen

Este repositorio no contiene un modelo de lenguaje, sino un entorno empaquetado para ejecutar Deep Patch Visual Odometry (DPVO), un sistema de odometría visual desarrollado por el laboratorio de visión por computador de la Universidad de Princeton. El paquete reproduce el entorno de investigación correspondiente al commit `0ac95b6` del repositorio oficial de DPVO, con dependencias fijadas (Python 3.10, PyTorch 2.3.1 y CUDA 12.1) y scripts de instalación y verificación automatizada.

El contenido incluye el entorno comprimido (3,2 GB), listas de dependencias, scripts de restauración con comprobación de sumas SHA-256, enlaces a pesos con su hash y resultados de ejecuciones propias sobre el conjunto de datos KITTI: trayectorias de cámara estimadas, movimiento y confianza por fotograma, puntuaciones en JSON y el coste de un paso de entrenamiento. No se distribuyen ni pesos del modelo ni imágenes de conjunto de datos, y no hay pruebas de cierre de bucle ni visor instalados.

Su relevancia es de reproducibilidad: permite reconstruir de forma verificable un entorno de investigación de odometría visual monocular con requisitos de hardware moderados (una GPU con 4 GB de VRAM es suficiente para el smoke test), algo poco habitual en este tipo de publicaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no aplica (entorno de ejecucion para DPVO, sistema de odometria visual basado en aprendizaje) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | mixta: codigo MIT, pesos sin licencia propia, librerias CUDA/cuDNN bajo terminos de NVIDIA, licencia del paquete `other` / `mixed-third-party` |
| Formato de pesos | no disponible (el repositorio no incluye pesos; `setup.py` descarga los pesos de los autores con verificacion de sha256) |

## Arquitectura y entrenamiento

El objeto empaquetado es DPVO (Deep Patch Visual Odometry), un método de odometría visual monocula que estima la trayectoria de la cámara a partir de secuencias de vídeo mediante parches de profundidad procesados por una red neuronal recurrente. La ficha no proporciona detalles de la arquitectura interna, del volumen de tokens o datos de entrenamiento, ni de técnicas de ajuste (RLHF, DPO u otras), por lo que esos datos deben consultarse en el artículo y el repositorio originales.

El paquete sí documenta el proceso de reproducción: `setup.py` clona el código en los commits estudiados, restaura el entorno, descarga los pesos de los autores y verifica las sumas de comprobación; `restore.py` permite restaurar únicamente el entorno. Se incluyen resultados de ejecuciones propias sobre KITTI con cinco semillas, el error de trayectoria, la deriva de escala y el coste de un paso de entrenamiento.

## Capacidades

- Estimación de trayectoria de cámara (odometría visual) en secuencias de vídeo monoculares.
- Salida por fotograma de movimiento estimado, métricas de confianza y puntuaciones en formato JSON.
- Evaluación reproducible frente a ejecuciones de referencia sobre KITTI (error de trayectoria y deriva de escala).
- Verificación automática de integridad mediante sumas SHA-256 de entorno, pesos y archivos.
- Smoke test con dos clips de KITTI que compara los resultados con cinco ejecuciones guardadas.
- Documentación de los puntos de extensión para datos KITTI completos (`scripts/common.py`).
- No incluye, ni está probado, cierre de bucle (DPV-SLAM), recuperación de imágenes ni visor.

## Casos de uso

- Reproducción de resultados de investigación: reconstruir el entorno exacto (Python 3.10, PyTorch 2.3.1, CUDA 12.1) para replicar las cifras de DPVO sobre KITTI sin resolver manualmente conflictos de dependencias.
- Puesta en marcha rápida en laboratorio: un smoke test con dos clips descargados del archivo público de KITTI valida la instalación en una GPU de 4 GB antes de lanzar experimentos largos.
- Integración en sistemas SLAM y robótica: servir de base para pipelines de odometría visual monocular que consumen las trayectorias y puntuaciones generadas por el modelo.
- Auditoría de dependencias y licencias: el paquete documenta licencias por componente (MIT para el código, términos de NVIDIA para CUDA y cuDNN, pesos sin licencia) y sirve de base para revisiones de cumplimiento antes de uso comercial.
- Benchmark interno de trayectoria y deriva de escala: las ejecuciones guardadas y el código de comparación permiten usar KITTI como referencia fija para medir cambios de firmware, drivers o versiones de PyTorch.
- Docencia y formación en visión por computador: el entorno evita las incompatibilidades conocidas (evo fijado en 1.28.0, código fuente en `PYTHONPATH`) y permite que los estudiantes se centren en los conceptos de odometría visual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye ejecuciones propias sobre KITTI (trayectorias, deriva de escala y resumen sobre semillas aleatorias), pero no se proporcionan cifras numéricas en la información disponible para elaborar una tabla. El coste de un paso de entrenamiento está incluido en `data/`, pero su valor no se detalla.

## Requisitos de hardware

- VRAM mínima para el smoke test: 4 GB en una NVIDIA GPU; el resto de requisitos del entorno completo no está cuantificado.
- Arquitecturas de GPU soportadas: desde Pascal hasta Hopper. Las GPUs Blackwell no son compatibles con PyTorch 2.3.1 del entorno.
- Sistema operativo: Linux x86_64, construido sobre RHEL 9 con gcc 11.5.
- Software: Python 3.10, PyTorch 2.3.1 con CUDA 12.1; `evo` fijado en 1.28.0.
- Memoria en disco: 3,2 GB para el entorno comprimido, más los pesos descargados por `setup.py` y los clips de KITTI obtenidos por el smoke test.
- Restricción práctica: la ruta absoluta de la carpeta de destino puede tener como máximo 78 caracteres.
- Despliegue: mediante los scripts `setup.py`, `restore.py` y `smoke.sh`; no se mencionan opciones como vLLM, llama.cpp u Ollama, que no aplican a este tipo de entorno.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No hay información suficiente para comparar con otros entornos empaquetados de DPVO; no disponible.

## Limitaciones y advertencias

- Este repositorio no es un modelo de lenguaje: no contiene pesos ni capacidades de generación de texto, razonamiento, código o multilingüismo.
- Licencia mixta: el código es MIT, pero los pesos de los autores no tienen licencia propia, y CUDA y cuDNN se distribuyen bajo términos de NVIDIA, no como código abierto. Verificar antes de cualquier uso comercial.
- Compatibilidad de hardware restringida: sin soporte para GPUs Blackwell en el PyTorch incluido; requiere NVIDIA de Pascal a Hopper.
- El paquete instalado omite `dpvo/loop_closure`, por lo que es obligatorio mantener la carpeta de código fuente en `PYTHONPATH`.
- `evo` debe quedarse en 1.28.0: los scripts de evaluación originales fallan con evo 1.38.
- El cierre de bucle (DPV-SLAM), la recuperación de imágenes asociada y el visor no están instalados ni probados.
- No se incluyen secuencias completas de KITTI ni imágenes; `scripts/common.py` indica dónde se esperan.
- Límite de 78 caracteres en la ruta de instalación, que puede provocar fallos en entornos con rutas profundas.
- Comportamiento dependiente de la versión exacta de CUDA, gcc y PyTorch; los resultados pueden variar si se reproduce el entorno por otros medios.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/PhucDucAnhNguyen/assistant_env_dpvo
- Repositorio oficial de DPVO: https://github.com/princeton-vl/DPVO
- Estudio y documentación del paquete: https://phucnda.github.io/assistant/papers/dpvo/
