# PhucDucAnhNguyen/assistant_env_lord-of-the-rigs

## Resumen

`PhucDucAnhNguyen/assistant_env_lord-of-the-rigs` no es un modelo de lenguaje, sino un entorno de ejecución empaquetado (repositorio de 4,1 GB) para reproducir el proyecto de investigación LoRD (Lord of the Rigs) del repositorio `valeoai/lord`, fijado al commit `02f7230`. Incluye el árbol de dependencias exacto del proyecto (`uv.lock` con Python 3.10, PyTorch 2.9.1 y CUDA 12.6), más `boto3`, y scripts de restauración, verificación de checksums, descarga de pesos y pruebas de humo. El autor lo publica como material de estudio asociado a una ficha del paper LoRD.

El paquete no contiene pesos de modelo ni imágenes de dataset: el modelo card indica explícitamente "No model weights, no dataset images". Los pesos de LoRD se descargan desde las fuentes originales durante la instalación, y los datos de Argoverse 2 se obtienen de un bucket público en tiempo de ejecución. El valor del repositorio es la reproducibilidad: permite reconstruir un entorno CUDA/PyTorch verificado por SHA256 y ejecutar una prueba de humo que compara los resultados de los planificadores LoRD-S, LoRD-B y LoRD-L con las puntuaciones guardadas (IoU 36,24 / 37,62 / 39,03 sobre 10 logs de validación).

La relevancia es acotada: no sirve como modelo desplegable, sino como artefacto de ingeniería para investigadores que quieran replicar o auditar el pipeline de LoRD (segmentación y planificación en conducción autónoma) sin resolver manualmente las incompatibilidades de CUDA, versiones y rutas de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el repositorio no contiene pesos; empaqueta el entorno del proyecto LoRD, que usa modelos de segmentación y planificadores) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No aplica / no disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | `other` / `mixed-third-party` (pesos de LoRD solo para uso no comercial; Argoverse 2 bajo CC BY-NC-SA 4.0; cada paquete conserva su licencia) |
| Formato de pesos | No aplica: el repo contiene `env.tar.gz` (4,1 GB), `requirements.txt`, `restore.py`, `SHA256SUMS`, `setup.py`, `assets.json` y `files/` |

## Arquitectura y entrenamiento

El artefacto es un entorno de software, no un modelo entrenado. El `env.tar.gz` de 4,1 GB contiene el entorno Python 3.10 con PyTorch 2.9.1 y CUDA 12.6 reconstruido a partir del `uv.lock` del repositorio `valeoai/lord` en el commit `02f7230`. `setup.py` clona el código en los commits estudiados, restaura el entorno, descarga los pesos de los autores, verifica todos los checksums y coloca los scripts del autor del paquete.

El flujo de ejecución se documenta de forma explícita: `hf download` para obtener los archivos, `setup.py` para montar el entorno en una carpeta destino y `smoke.sh` para la prueba de humo, que requiere una GPU e internet, descarga un log de validación de Argoverse 2 (aproximadamente 1 GB) del bucket público y compara LoRD-S, LoRD-B y LoRD-L con las puntuaciones guardadas. La variante `LOGS=all` repite la prueba con los 10 logs del estudio (aproximadamente 11 GB). No hay información sobre datos de entrenamiento, tokenización, RLHF ni DPO porque el repositorio no entrena ni contiene el modelo base.

## Capacidades

- Reproducción determinista de un entorno Python/CUDA con hashes SHA256 verificables: permite reconstruir el ambiente exacto usado en el estudio (Python 3.10, PyTorch 2.9.1, CUDA 12.6, más `boto3`).
- Prueba de humo automatizada (`smoke.sh`) que ejecuta la inferencia de los modelos de segmentación publicados y del planificador LoRD-S sobre logs de Argoverse 2 y compara con las puntuaciones guardadas.
- Descarga y verificación de los pesos de los autores y de los logs de validación mediante `get_data.sh NAME LOG_ID ...`.
- Ejecución de los modelos de segmentación publicados y del planificador LoRD-S (el model card indica que no se ejecutaron el entrenamiento ni los benchmarks de planificación).
- Almacenamiento de resultados del estudio en `data/`: IoU de vehículos por log, entradas modificadas, salidas del planificador, velocidad, logs de evaluación del repositorio y recuento de tiles.
- No dispone de capacidades de generación de texto, razonamiento lingüístico, tool calling, agentes ni multilingüismo: no es un LLM.

## Casos de uso

- Replicación de resultados de investigación: reconstruir el entorno con `setup.py` y validar que los IoU de LoRD-S, LoRD-B y LoRD-L coinciden con los guardados (36,24 / 37,62 / 39,03) para auditar el pipeline antes de publicar o extender el trabajo.
- Integración en pipelines CI/CD de investigación: el script de humo con un solo log (aproximadamente 1 GB) actúa como test de regresión y verifica que cambios en dependencias o en el código no degradan las puntuaciones.
- Auditoría de reproducibilidad: los archivos `SHA256SUMS`, `assets.json` y `requirements.txt` permiten trazar versiones exactas de paquetes, commits y pesos, lo que facilita la revisión por pares de artefactos de ML.
- Onboarding de nuevos miembros de equipo: `source env.sh; use_logs one` elimina la fricción de compilar CUDA y gestionar rutas, y permite empezar a ejecutar comandos del README de `lord/` en una sesión.
- Comparación de planificadores en conducción autónoma: los resultados almacenados en `data/` (IoU por log, salidas del planificador, velocidad) permiten contrastar variantes S, B y L sobre los mismos 10 logs sin reentrenar.
- Descarga y preparación de datos periféricos: `get_data.sh` automatiza la obtención y conversión de otros logs de validación de Argoverse 2, útil para equipos que necesitan ampliar el conjunto de evaluación.

## Benchmarks y rendimiento

El repositorio no publica benchmarks de modelos de lenguaje. Los únicos números proporcionados son los IoU de vehículo por log guardados en `data/`, medidos por el autor del paquete sobre 10 logs de validación de Argoverse 2:

| Modelo | IoU de vehículo (media sobre 10 logs) |
|---|---|
| LoRD-S | 36,24 |
| LoRD-B | 37,62 |
| LoRD-L | 39,03 |

Estos valores se reprodujeron exactamente hasta el último dígito guardado sobre una NVIDIA L40S el 31 de diciembre de 2026, antes de empaquetar el entorno. La copia restaurada solo se probó con un log. No se ejecutaron el entrenamiento ni los benchmarks de planificación.

## Requisitos de hardware

- Una GPU NVIDIA con soporte CUDA 12.6 es requisito para la prueba de humo y la inferencia (`smoke.sh` necesita una GPU e internet).
- El autor validó el entorno en una NVIDIA L40S; no se especifica VRAM mínima ni máxima.
- No hay datos de VRAM estimada, latencia ni throughput.
- Despliegue: no procede vLLM, llama.cpp, Ollama ni TGI. El despliegue es local mediante `setup.py`, `restore.py` y los scripts de shell del repositorio; las dependencias se gestionan con `uv.lock`.
- La conversión de datos es secuencial y la carga de datos no usa workers, porque Ray y los process pools fallan cuando la ruta temporal es larga. Esto limita el paralelismo en máquinas con espacio de trabajo profundo.
- La descarga completa de los 10 logs de validación supone aproximadamente 11 GB de datos, además del paquete de 4,1 GB y los pesos descargados por `setup.py`.

## Comparativa con modelos similares

| Repositorio | Contenido | Tamano | Licencia | Uso |
|---|---|---|---|---|
| `PhucDucAnhNguyen/assistant_env_lord-of-the-rigs` | Entorno empaquetado con scripts de restauración, checksums y resultados del estudio | 4,1 GB | `mixed-third-party` (uso no comercial) | Reproducción y auditoría del proyecto LoRD |
| `valeoai/lord` (repositorio original, commit `02f7230`) | Código fuente, README y `uv.lock` sin entorno empaquetado | No disponible | No disponible en la información proporcionada | Implementación de referencia de LoRD |
| `kyutai/ovie-512` | Pesos necesarios para el entrenamiento (no descargados por el paquete) | No disponible | No disponible en la información proporcionada | Entrenamiento de LoRD |
| Modelos de lenguaje de uso general (p. ej. familias de 7-70B) | No comparables: son modelos, no entornos | No aplica | Varía | No aplica |

La comparación relevante es frente al repositorio original `valeoai/lord`, que no distribuye un entorno precompilado; el paquete de `PhucDucAnhNguyen` aporta el entorno CUDA/PyTorch verificado, la automatización de descargas y los resultados de referencia.

## Limitaciones y advertencias

- No es un modelo: no contiene pesos ni imágenes de dataset. No puede usarse para inferencia directa sin ejecutar `setup.py` y descargar los pesos y datos desde las fuentes originales.
- Licencia de uso no comercial: los pesos de LoRD son solo para uso no comercial y Argoverse 2 está bajo CC BY-NC-SA 4.0; el paquete se publica como `mixed-third-party`, con cada dependencia bajo su propia licencia.
- Las bibliotecas CUDA y cuDNN incluidas en PyTorch están sujetas a los términos de NVIDIA, no a una licencia open source.
- `boto3` se instaló después del `uv.lock` sin fijar versión, por lo que su versión puede diferir de la de la primera ejecución; el resto de paquetes del primer log de instalación mantiene la misma versión.
- La conversión de datos es secuencial y la carga no usa workers: Ray y los process pools fallan con rutas temporales largas.
- Solo se ejecutaron los modelos de segmentación publicados y el planificador LoRD-S; no se ejecutaron el entrenamiento ni los benchmarks de planificación. El entrenamiento requiere los pesos de OVIE (`kyutai/ovie-512`), que no se descargan.
- La prueba de humo necesita GPU e internet y al menos 1 GB de descarga (aproximadamente 11 GB con los 10 logs).
- La copia restaurada se validó solo con un log; la validación con los 10 logs se hizo antes de empaquetar el entorno.
- No hay información sobre sesgos, alucinación ni comportamiento multilingüe porque no es un modelo de lenguaje; cualquier uso en conducción autónoma debe considerar que Argoverse 2 son datos de validación académica, no de producción.
- Fecha de prueba documentada: 31 de diciembre de 2026, sobre una NVIDIA L40S.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/PhucDucAnhNguyen/assistant_env_lord-of-the-rigs
- Repositorio original de LoRD: https://github.com/valeoai/lord
- Estudio asociado (LoRD Lord of the Rigs): https://phucnda.github.io/assistant/papers/lord-of-the-rigs/
- Referencia a pesos de OVIE para entrenamiento: `kyutai/ovie-512` (no incluidos en el paquete)
