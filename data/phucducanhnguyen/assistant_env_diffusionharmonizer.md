# PhucDucAnhNguyen/assistant_env_diffusionharmonizer

## Resumen
Este repositorio de Hugging Face no contiene pesos de un modelo, sino un entorno de ejecución empaquetado (3,4 GB) para reproducir el estudio DiffusionHarmonizer de NVIDIA, referenciado en el commit `0bca99b` del repositorio `NVIDIA/harmonizer`. Lo publica el usuario PhucDucAnhNguyen y su propósito es permitir que terceros restauren el entorno, el código, los pesos enlazados y las métricas de la ejecución original con un único comando.

El paquete resuelve el problema de reproducibilidad: la lista original de dependencias no se guardó y el entorno se reconstruyó con Python 3.10, PyTorch 2.6.0 con CUDA 12.6 y cosmos-predict2 1.0.9, fijando el resto de versiones a lo publicado antes del 28 de diciembre de 2026. Incluye `env.tar.gz`, `requirements.txt`, `restore.py`, `SHA256SUMS`, `setup.py`, `assets.json`, scripts propios, un test de humo (`smoke.sh`) y registros de la ejecución original en `data/`.

Su relevancia es acotada: no es un modelo utilizable para inferencia general, sino un artefacto de ingeniería para validar resultados y latencias del estudio DiffusionHarmonizer sobre Linux x86_64. La tarjeta advierte de que solo se probó inferencia, no entrenamiento, y de que no contiene pesos ni imágenes del conjunto de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (entorno de ejecucion para el pipeline DiffusionHarmonizer, sobre cosmos-predict2 1.0.9) |
| Parametros totales | no disponible (sin pesos en el repositorio) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other / mixed-third-party (cada paquete mantiene su propia licencia) |
| Formato de pesos | no contiene pesos; enlaces con sha256 en `assets.json`; fichero exportado referenciado como `harmonizer_nontemporal.pt` |

## Arquitectura y entrenamiento
No se trata de un modelo entrenado, sino de un entorno empaquetado que envuelve el pipeline DiffusionHarmonizer de NVIDIA, construido sobre cosmos-predict2 1.0.9. El repositorio guarda el entorno comprimido (`env.tar.gz`, 3,4 GB), el listado de paquetes (`requirements.txt`), utilidades de verificación y restauración (`restore.py`, `SHA256SUMS`, `setup.py`, `assets.json`) y los resultados de la ejecución original (puntuaciones en JSON y registros de texto en `data/`).

La reconstrucción del entorno partió de una lista de paquetes original perdida: solo se conservaron Python 3.10, torch 2.6.0 y cosmos-predict2 1.0.9, y el resto se derivó de los pins de cosmos-predict2 1.0.9 y del `requirements.txt` del repositorio, sin paquetes publicados después del 28 de diciembre de 2026. `transformer-engine` y Megatron se sustituyen por implementaciones mínimas en `stub/` (mediante `shim.py`, que debe importarse primero); `flash-attn`, `natten` y `torch-tensorrt` no se instalan, por lo que el codificador de texto y la ruta de TensorRT no funcionan. Los ficheros base de Cosmos-Predict2 sujetos a acceso restringido no se usan: `prepare_base.py` genera sustitutos a partir del checkpoint publicado. Tampoco se aplican los dos parches al Dockerfile sobre cosmos-predict2, y el modelo de un solo fotograma exportado (`harmonizer_nontemporal.pt`) falló con un error de forma durante el estudio y no se corrigió. No se probó el entrenamiento.

## Capacidades
- Restauración reproducible del entorno mediante descarga y `setup.py`, que clona el código en los commits estudiados, restaura el entorno, descarga los pesos de los autores y verifica todas las sumas de comprobación.
- Evaluación de pares de ejemplo: `smoke.sh` puntúa los tres pares de ejemplo del repositorio de los autores y compara con la ejecución guardada.
- Prueba de latencia y reproducción del clip de la página del proyecto con `FULL=1`.
- Ejecución del pipeline DiffusionHarmonizer en modo solo inferencia.
- Verificación de integridad de ficheros con `SHA256SUMS`.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión generalista, tool calling ni capacidades de agente.

## Casos de uso
- Auditoría de reproducibilidad: descargar el repositorio, ejecutar `setup.py` y `smoke.sh` para comprobar que las puntuaciones coinciden con las guardadas antes de confiar en los resultados del estudio.
- Replicación de latencias: usar `FULL=1` para repetir la prueba de latencia en hardware propio y compararla con la referencia.
- Línea base de investigación: servir como punto de partida fijado en el tiempo (paquetes atérmicos al 28 de diciembre de 2026) para comparar experimentos posteriores sobre DiffusionHarmonizer.
- Validación de infraestructura GPU: comprobar compatibilidad de CUDA 12.6, PyTorch 2.6.0 y cosmos-predict2 1.0.9 en un nodo Linux x86_64 antes de montar un entorno real.
- Conservación de registros de experimentos: recuperar las puntuaciones JSON y los registros de texto de la ejecución original para análisis o trazabilidad.
- Depuración de fallos conocidos: inspeccionar el fallo de forma `harmonizer_nontemporal.pt` o la ausencia de `flash-attn` y `torch-tensorrt` para decidir si el entorno es suficiente para un flujo concreto.
- Integración en piezas de CI: invocar `restore.py` en un trabajo de integración y ejecutar las comprobaciones de `SHA256SUMS` para detectar derivas del entorno.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta solo reporta la prueba de validación del propio entorno: el 31 de diciembre de 2026 se restauró desde esta descarga en una carpeta vacía sobre una RTX A5000, las puntuaciones de los pares de ejemplo fueron idénticas a la ejecución guardada y las del clip coincidieron con una tolerancia de 0,000001.

## Requisitos de hardware
- GPU: el test de humo necesita una GPU con aproximadamente 10 GB de memoria; se validó en una NVIDIA RTX A5000.
- VRAM: no se especifican requisitos distintos del test de humo; el tamaño del repositorio (3,4 GB) corresponde al entorno, no a pesos.
- Sistema: Linux x86_64, Python 3.10, PyTorch 2.6.0 con CUDA 12.6, construido sobre RHEL 9.
- Espacio en disco: al menos 3,4 GB para la descarga más el espacio del entorno restaurado y de la carpeta destino; la ruta completa de la carpeta destino no puede superar los 90 caracteres.
- Despliegue: no hay rutas de despliegue tipo vLLM, llama.cpp, Ollama o TGI; la ejecución se hace con `setup.py`, `restore.py` y `smoke.sh`.
- Latencia y throughput: no disponibles; la tarjeta solo indica que `FULL=1` repite la prueba de latencia.

## Comparativa con modelos similares

| Alternativa | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PhucDucAnhNguyen/assistant_env_diffusionharmonizer | no disponible (entorno sin pesos) | no disponible | validación sobre RTX A5000 con puntuaciones identicas a la ejecucion guardada | other / mixed-third-party | Hugging Face, 0 descargas |
| NVIDIA/harmonizer (repositorio de codigo) | no disponible | no disponible | no disponible | no disponible | GitHub |
| cosmos-predict2 1.0.9 | no disponible | no disponible | no disponible | no disponible | base de Cosmos-Predict2 (ficheros bajo acceso restringido por licencia de NVIDIA) |

## Limitaciones y advertencias
- El repositorio no incluye pesos ni imágenes del conjunto de datos; cualquier uso que requiera el modelo real depende de descargas externas verificadas por sha256.
- Solo funciona en Linux x86_64 (construido sobre RHEL 9) con Python 3.10, PyTorch 2.6.0 y CUDA 12.6.
- El entorno es una reconstrucción: la lista original de paquetes se perdió y las versiones se fijaron a lo disponible antes del 28 de diciembre de 2026.
- Los ficheros base de Cosmos-Predict2 sujetos a acceso restringido no se usan; entrenar desde la base de Cosmos exige los ficheros reales y la licencia de NVIDIA.
- `transformer-engine` y Megatron son sustitutos mínimos que requieren importar `shim` primero; sin `flash-attn`, `natten` y `torch-tensorrt`, el codificador de texto y la ruta de TensorRT no funcionan.
- Los dos parches del Dockerfile sobre cosmos-predict2 no se aplican.
- El modelo exportado de un solo fotograma (`harmonizer_nontemporal.pt`) se descarga, pero falló por un error de forma y no se corrigió.
- Solo se probó inferencia; el entrenamiento no se validó.
- La ruta completa de la carpeta destino no puede superar los 90 caracteres.
- Licencias mixtas: cada paquete conserva su licencia y las bibliotecas de CUDA y cuDNN incluidas en PyTorch se rigen por los términos de NVIDIA, no por una licencia de código abierto; el uso comercial debe revisarse caso por caso.
- Riesgo de alucinación y sesgos: no aplicable, al no ser un modelo de generación de texto; no obstante, no se dispone de documentación sobre sesgos del pipeline DiffusionHarmonizer.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/PhucDucAnhNguyen/assistant_env_diffusionharmonizer
- Repositorio de codigo DiffusionHarmonizer: https://github.com/NVIDIA/harmonizer
- Pagina del estudio: https://phucnda.github.io/assistant/papers/diffusionharmonizer/
