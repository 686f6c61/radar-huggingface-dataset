# PhucDucAnhNguyen/assistant_env_driverender

## Resumen

`assistant_env_driverender` no es un modelo de lenguaje, sino un entorno reproducido (un paquete de software y dependencias de 4,5 GB) para ejecutar DriveRender, un sistema de generación de vídeo para conducción autónoma presentado en el artículo homónimo. Lo publica el usuario de Hugging Face PhucDucAnhNguyen como material de estudio reproducible: contiene el entorno empaquetado (`env.tar.gz`), listas de dependencias, scripts de restauración, sumas SHA256 y los resultados y tiempos obtenidos por el autor del repositorio.

El propósito es permitir que terceros reproduzcan las puntuaciones publicadas en el artículo de DriveRender sin reconstruir a mano un entorno Python con CUDA. El paquete fija Linux x86_64, Python 3.12, PyTorch 2.10.0 con CUDA 12.8 y solo descarga el modelo de 1,3B parámetros en modo de 2 pasos (los ficheros de 14B, de 30,7 GB cada uno, están enlazados pero no se ejecutaron). No incluye pesos de modelo ni imágenes del conjunto de datos.

Es relevante ahora por su valor como artefacto de reproducibilidad científica: documenta cómo un entorno borrado se reconstruyó a partir de los pines del repositorio, verificando que las puntuaciones guardadas se recuperan con una desviación inferior a 0,00002 dB en una RTX A5000, y deja explícitos los límites (inferencia con atención de PyTorch, sin FlashAttention, y sin herramientas de preparación de clips como Pi3X o GMOS).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: entorno de software reproducible (no es un modelo). El sistema empaquetado es DriveRender, un generador de vídeo condicionado para conducción autónoma |
| Parametros totales | No disponible para el entorno. El modelo que se descarga y ejecuta es de 1,3B; existen ficheros de 14B (30,7 GB cada uno) no ejecutados |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (inferencia en BF16) |
| Idiomas soportados | No disponible |
| Licencia | `other` / `mixed-third-party` (cada paquete mantiene su propia licencia; las bibliotecas CUDA y cuDNN de PyTorch se rigen por los términos de NVIDIA, no por una licencia open source) |
| Formato de pesos | No disponible en el repositorio (no contiene pesos; `setup.py` descarga los pesos de los autores con verificación sha256) |

Otros datos del artefacto: tamaño del repositorio 4,5 GB; ficheros principales `env.tar.gz`, `requirements.txt`, `restore.py`, `SHA256SUMS`, `setup.py`, `assets.json`, `files/`, `data/` (puntuaciones y tiempos en JSON, comprobaciones de ruido y tablas en texto, `rebuilt_env/`); commit de DriveRender fijado `7576337`; 0 descargas y 0 likes en el momento de la consulta; creado el 2026-12-31.

## Arquitectura y entrenamiento

El artefacto no entrena ni contiene un modelo propio. Empaqueta un entorno de ejecución construido sobre RHEL 9, Linux x86_64, Python 3.12, PyTorch 2.10.0 y CUDA 12.8, reconstruido a partir de los pines del repositorio de DriveRender con paquetes liberados hasta el 28 de diciembre de 2026. El entorno original se perdió sin listado de paquetes (usaba Python 3.13.5), de modo que esta es una reconstrucción declarada.

La restauración se automatiza con `setup.py`: clona el código en los commits estudiados, descomprime el entorno, descarga los pesos de los autores, verifica todas las sumas de comprobación y coloca los scripts del autor del repositorio. `smoke.sh` ejecuta el ejemplo de los autores (escena 161 de Argoverse 2, modelo de 1,3B, 2 pasos), la primera parte de la sonda de verificación y compara cada puntuación con la guardada. La ejecución completa (`work/driverender/run/full.sh`) tarda unos 25 minutos en una RTX A5000 y reproduce todas las puntuaciones guardadas dentro de un margen de 0,00002 dB.

## Capacidades

- Reproducción completa del entorno en Linux x86_64 con Python 3.12 y PyTorch 2.10.0/CUDA 12.8, orientado a inferencia en BF16.
- Ejecución del ejemplo oficial de DriveRender (Argoverse 2, escena 161) con el modelo de 1,3B y 2 pasos.
- Verificación automática de integridad mediante `SHA256SUMS` y comprobación de puntuaciones contra las guardadas en `data/` (incluida `rebuilt_env/`).
- Script de humo (`smoke.sh`) que requiere GPU con BF16; en la configuración de referencia el pico de generación es de 8,6 GB.
- Recuperación solo del entorno (`restore.py`) sin descargar pesos.
- Ejecución de la batería completa de pruebas y mediciones con `work/driverender/run/full.sh`.
- No incluye: pesos del modelo dentro del repositorio, imágenes o fotogramas generados, herramientas de preparación de clips (Pi3X, GMOS, SDK de conjuntos de datos), ni la instalación del repositorio como paquete Python (`env.sh` configura `PYTHONPATH`).

## Casos de uso

- **Reproducción de resultados del artículo de DriveRender**: ejecutar `full.sh` para regenerar las puntuaciones y tiempos guardados en `data/` y comprobar la reproducibilidad numérica del sistema, útil para revisión por pares.
- **Puesta en marcha rápida de un entorno de investigación**: clonar los commits fijados y descargar pesos verificados con una sola orden (`setup.py`), evitando depurar dependencias CUDA y versiones de PyTorch incompatibles.
- **Validación de que una ampliación de entorno no rompe el modelo**: usar una ampliación de entorno con una superposición de la línea base; ejecutar `smoke.sh` en cada cambio y comparar puntuaciones antes de lanzar experimentos largos.
- **Establecer la línea base de DriveRender**: el repositorio guarda `rebuilt_env/` para comparar; cada entorno alternativo se contrasta frente a esta línea base en dB.
- **Estimación de recursos y planificación de experimentos**: los tiempos guardados en `data/*.json` (aprox. 25 minutos para la batería completa en RTX A5000, pico de 8,6 GB en generación) permiten dimensionar experimentos y GPUs.
- **Punto de partida para trabajo posterior en conducción autónoma con vídeo generativo**: el script de instalación descarga pesos de los autores; aunque el avatar solo ejecuta el ejemplo de Argoverse 2, se puede reutilizar el entorno para tareas de generación de vídeo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los únicos datos numéricos que proporciona el repositorio son de reproducibilidad: todas las puntuaciones guardadas se recuperan dentro de 0,00002 dB en una RTX A5000; el modelo de 1,3B en 2 pasos alcanza un pico de 8,6 GB de memoria durante la generación y la batería completa lleva aproximadamente 25 minutos en esa GPU.

## Requisitos de hardware

- GPU con soporte BF16 obligatoria para `smoke.sh`; configuración de referencia: 24 GB de VRAM (RTX A5000).
- Pico de memoria medido: 8,6 GB durante la generación con el modelo de 1,3B en 2 pasos. Cabe en GPUs de consumo con 12–16 GB, aunque no se han probado oficialmente (no disponible).
- No se ejecutaron los ficheros de 14B (30,7 GB cada uno): requisitos de VRAM para ese tamaño, no disponible.
- Sistemas: Linux x86_64, Python 3.12, PyTorch 2.10.0, CUDA 12.8, construido sobre RHEL 9.
- Atención de PyTorch estándar; no hay FlashAttention, lo que previsiblemente limita el rendimiento y la memoria frente a implementaciones aceleradas.
- Despliegue: no aplica servir el entorno como servicio; se ejecuta con scripts en local. La ruta absoluta de la carpeta destino puede tener como máximo 75 caracteres.
- Latencia y throughput detallados: no disponibles; `data/` contiene los tiempos de ejecución guardados.
- La restauración completa descarga un entorno de 4,5 GB más los pesos de los autores.

## Comparativa con modelos similares

No disponible: este artefacto es un entorno de software reproducible, no un modelo, por lo que no hay comparación directa por parámetros, contexto o rendimiento; como referencia, el rango de modelos de vídeo condicionados para conducción autónoma más cercano sería el propio DriveRender con sus variantes de 1,3B y 14B, donde el avatar solo cubre la de 1,3B.

## Limitaciones y advertencias

- No contiene pesos ni datos: `setup.py` descarga los pesos de los autores y su licencia es responsabilidad de esos autores.
- Licencia mixta (`other` / `mixed-third-party`): cada paquete mantiene su licencia; CUDA y cuDNN incluidos con PyTorch se rigen por los términos de NVIDIA, no por una licencia open source. Verificar antes de cualquier uso comercial o redistribución.
- Reconstrucción de entorno: el entorno original se borró sin listado de paquetes y este se reconstruyó con pines hasta el 28 de diciembre de 2026; la reproducibilidad se verificó numéricamente en una RTX A5000, pero no en otras GPUs.
- Solo inferencia y sin FlashAttention; rendimiento limitado por la atención de PyTorch.
- Solo se ejecutó el modelo de 1,3B en 2 pasos y la escena 161 de Argoverse 2; los ficheros de 14B están sin probar.
- Faltan Pi3X, GMOS y SDK de conjuntos de datos, por lo que preparar clips nuevos no es posible con este paquete.
- No se incluyen fotogramas ni vídeos generados (muestran escenas de Argoverse 2, nuScenes y PandaSet); las nuevas ejecuciones se comparan por puntuación y no píxel a píxel.
- Limitación operativa: la ruta de la carpeta destino no puede superar 75 caracteres.
- El repositorio no tiene pipeline declarado, idiomas ni tipos de cuantización; todos esos campos son no disponibles.
- Riesgo de alucinación y sesgos: no aplica directamente al no ser un modelo; cualquier sesgo del vídeo generado procede del sistema DriveRender subyacente, no evaluado aquí.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/PhucDucAnhNguyen/assistant_env_driverender
- Repositorio de código DriveRender (commit `7576337`): https://github.com/XUjiayi777/DriveRender
- Página del estudio: https://phucnda.github.io/assistant/papers/driverender/
