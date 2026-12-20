# pribeiro99/muse-glimmer-thor-spark

## Resumen

Muse Glimmer Thor Spark es un repositorio de receta e inferencia para desplegar el modelo Muse Glimmer 1.5 (checkpoint NVFP4 de 30B) sobre hardware NVIDIA ARM64: Jetson AGX Thor y, de forma experimental, DGX Spark (GB10). No contiene pesos ni binarios de NVIDIA: incluye parches para vLLM, un lanzador (`./muse`), scripts de descarga con verificación de hash y mediciones reproducibles. El modelo base es un transformer de 30B con proyecciones feed-forward calibradas en NVFP4 y un asistente de decodificación especulativa DFlash2.

Su relevancia radica en que demuestra cómo exprimir un modelo de 30B en FP4 sobre memoria unificada de 128 GB, combinando dos layouts de pesos (Marlin con activaciones BF16 y CUTLASS con activaciones FP4) y seleccionando el kernel dentro de un operador personalizado de PyTorch según el número de filas del batch. En el perfil corto (32.768 tokens, dos slots, 2 GiB de KV cache) se reporta una latencia de primer token de 159 ms en prosa con el camino mixto frente a 398 ms con Marlin, a costa de unos 11 GiB adicionales de memoria. En el perfil largo (un slot, 18 GiB de KV cache BF16, presupuesto de 409.600 tokens) se validan entradas de hasta 408.500 tokens con recuperación de argumentos 4/4 en una única prueba.

La licencia es Apache 2.0 y el foco es benchmarking reproducible en edge y estaciones de trabajo ARM64, no un modelo nuevo entrenado por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con proyecciones feed-forward calibradas en NVFP4 y asistente de decodificación especulativa DFlash2 (detalles internos de capas no disponibles) |
| Parametros totales | 30B (según el nombre del checkpoint de referencia, Muse-Glimmer-1.5-30B-NVFP4) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 409.600 tokens en perfil largo (incluye definiciones de herramientas y salida); 32.768 tokens en perfil corto |
| Tipos de cuantizacion | NVFP4 (checkpoint calibrado); activaciones BF16 en Marlin y FP4 en CUTLASS; KV cache en BF16 (18 GiB en perfil largo) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Checkpoint NVFP4 para vLLM; overlay BF16 para el shard de visión compartido; descarga con hash verificado |

## Arquitectura y entrenamiento

El repositorio no entrena un modelo propio: empaqueta parches de vLLM para ejecutar Muse Glimmer 1.5 en NVFP4 sobre Jetson Thor y DGX Spark. La innovación técnica está en la gestión de kernels. Las proyecciones feed-forward usan cuantización NVFP4 calibrada y el repositorio mantiene dos layouts de pesos para esas capas: Marlin con activaciones BF16, que gana en matrices pequeñas, y CUTLASS con activaciones FP4, que gana en matrices grandes. Un operador personalizado de PyTorch selecciona el kernel según el número de filas: Marlin hasta 64 filas (incluidos los grafos de decodificación capturados) y CUTLASS por encima. La atención y el asistente DFlash2 conservan su ruta Marlin original. El paralelismo tensorial no está soportado.

Las mediciones de kernels individuales justifican el diseño: en la primera proyección fusionada gate/up, 16 filas tardan 0,651 ms con Marlin y 0,933 ms con CUTLASS; a 2.048 filas, 26,990 ms frente a 2,602 ms. La decodificación especulativa usa DFlash2 con 15 tokens de borrador. Para visión, una conversión en CPU expande solo el shard de visión compartido a un overlay BF16 separado para el loader de vLLM, sin modificar los ficheros originales. No se dispone de información sobre el dataset de entrenamiento, el número de tokens ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto en prosa y código Python (se miden throughput de 30,06–31,73 tokens/s en prosa y 75,21–80,42 tokens/s en Python).
- Razonamiento y respuesta directa en modo greedy con decodificación especulativa DFlash2.
- Soporte de tool calling nativo con mensajes estilo Messages y seguimiento de la llamada (verificado con `benchmarks/smoke.py`).
- Flujos de agente con múltiples turnos y presupuesto de contexto de hasta 409.600 tokens, incluidas definiciones de herramientas.
- Recuperación de valores exactos en contextos largos sintéticos (prueba Pi con 256K y 408.500 tokens).
- Capacidad de visión experimental mediante overlay BF16 del shard de visión (perfil `vision`).
- Capacidades multilingües: no disponible.

## Casos de uso

- Atención al cliente automatizada: con 32.768 tokens en el perfil corto y dos slots, el modelo puede mantener conversaciones multi-turno con historial extenso y tiempo de primer token bajo (159 ms en prosa con kernels mixtos), adecuado para interfaces interactivas.
- Generación de código en producción: el throughput de 75–80 tokens/s en Python y el soporte de tool calling permiten integrarlo en pipelines de CI/CD o asistentes de edición, aunque para tareas cortas de código el autor recomienda empezar con Marlin por su menor huella de memoria.
- Agentes con contexto muy largo: el perfil largo de 409.600 tokens admite cargar definiciones de herramientas y documentos extensos; en la prueba de 408.500 tokens recuperó 4/4 argumentos correctos en el primer turno.
- Análisis de documentos y extracción de datos: la prueba de ledger y la de registros sintéticos muestran uso para localizar valores exactos dispersos en corpus largos, con la advertencia de que en el caso del ledger la respuesta final fue incorrecta en ambos perfiles.
- Despliegue en edge con Jetson AGX Thor: el lanzador `./muse` con Docker, perfil corto y 16,84 GiB de carga en Marlin permite servir el modelo en un único dispositivo de 128 GB de memoria unificada.
- Prototipado en DGX Spark (GB10): el repositorio incluye una ruta SM 12.1 con passthrough de GPU en Docker, pensada para máquinas con 128 GB de memoria unificada, aunque solo se ha probado la construcción de argumentos.
- Benchmarking de kernels de cuantización: los scripts y resultados (`results/timing.csv`, `results/runs/`) sirven para comparar Marlin frente a CUTLASS en NVFP4 sobre ARM64.

## Benchmarks y rendimiento

Mediciones en un Jetson AGX Thor de 128 GB en modo MAXN, checkpoint NVFP4 editado, respuestas directas greedy y DFlash2 con 15 tokens de borrador. Perfil corto: 32.768 tokens, dos slots, 2 GiB de KV cache; límites del planificador de 4.096 tokens por batch en Marlin y 2.048 en mixto.

| Medición | Marlin | Mixto |
|---|---:|---:|
| Tiempo al primer token en prosa (mediana de tres prompts) | 398 ms | 159 ms |
| Throughput en prosa (tokens/s de pared) | 30,06 | 31,73 |
| Throughput en Python (tokens/s de pared) | 80,42 | 75,21 |
| Tiempo al primer token en ledger | 9,070 s | 3,429 s |
| Ledger correcto | No | No |
| Memoria de carga del modelo en vLLM | 16,84 GiB | 27,81 GiB |

Perfil largo: un slot, 18 GiB de KV cache BF16 y presupuesto de 409.600 tokens.

| Entrada | Argumentos correctos | Primer turno | Turno de recibo |
|---|---:|---:|---:|
| 261.045 tokens | 3/3 | 310,25 s | 2,38 s |
| 408.500 tokens | 4/4 | 632,19 s | 3,22 s |

Mediciones de kernels individuales en la primera proyección fusionada gate/up: 16 filas, 0,651 ms (Marlin) frente a 0,933 ms (CUTLASS); 2.048 filas, 26,990 ms frente a 2,602 ms. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Memoria: carga del modelo en vLLM de 16,84 GiB con Marlin y 27,81 GiB con kernels mixtos en perfil corto; el perfil largo requiere 18 GiB de KV cache BF16 y está pensado para máquinas con 128 GB de memoria unificada.
- GPU recomendadas: Jetson AGX Thor de 128 GB (probado) y DGX Spark / GB10 (experimental, solo construcción de argumentos verificada). No se mencionan A100, H100 ni RTX 4090; el repositorio está orientado a hosts Linux ARM64 con GPU.
- Espacio en disco: unos 20 GB para el contenedor más un objetivo y su asistente, y 3,84 GB adicionales para el modo largo.
- Software: JetPack 7.1, driver 580 y CUDA 13.0 en el host para Thor; contenedor con CUDA 13.2 cuyos PTX fallan en ese host, por lo que el instalador monta tres extensiones desde una wheel oficial de vLLM para ARM64 con CUDA 13.0. Python 3.11+, Docker, NVIDIA Container Toolkit, Bash, curl, patch, tar y unzip.
- Despliegue: vLLM con parches propios, lanzador `./muse` (perfiles `serve`, `vision`, `verify`) y servidor en loopback en el puerto 18003. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver la tabla de benchmarks; el throughput de pared es de 30–32 tokens/s en prosa y 75–80 tokens/s en Python en perfil corto.
- Restricciones: el paralelismo tensorial no está soportado; ejecutar en una GPU inactiva y usar una ruta de checkout sin espacios ni dos puntos.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la información proporcionada. Como referencia de categoría, el repositorio apunta a checkpoints alternativos del mismo modelo base:

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Muse Glimmer 1.5 30B NVFP4 (Meta) | 30B | Hasta 409.600 tokens en perfil largo | Apache 2.0 (según el repositorio) | Hugging Face, checkpoint por defecto |
| Muse Glimmer 1.5 30B NVFP4 Uncensored (Bzzimmy) | 30B | Igual | Apache 2.0 (según el repositorio) | Hugging Face, edición comunitaria con `fetch.py --abl` |
| Muse Glimmer 1.5 30B NVFP4 assistant | no disponible | no disponible | Apache 2.0 (según el repositorio) | Hugging Face, asistente DFlash2 |

No se han publicado comparativas frente a otros modelos de 30B en la información disponible.

## Limitaciones y advertencias

- Los kernels cambian la precisión de las activaciones y pueden cambiar la respuesta; las comparativas entre perfiles no son equivalencias exactas.
- En la prueba de ledger, ambos perfiles obtuvieron la entrada final incorrecta; el modelo puede fallar en tareas de razonamiento estructurado pese a la baja latencia.
- El camino mixto consume unos 11 GiB más de memoria que Marlin; para tareas cortas de código o presupuestos ajustados se recomienda Marlin.
- Las pruebas de contexto largo son ensayos únicos de recuperación, no evaluaciones estadísticamente robustas.
- La edición comunitaria Uncensored modifica el comportamiento del modelo y requiere revisar su model card antes de usarla.
- El soporte para DGX Spark es experimental: solo se ha verificado la construcción de argumentos, no la ejecución en hardware real.
- No hay soporte de paralelismo tensorial, lo que limita el escalado a un único dispositivo.
- El servidor escucha en loopback en el puerto 18003; debe mantenerse privado.
- La ruta de Thor depende de un build mixto específico de la receta con digest fijado; no actualizar el contenedor sin revisar la compatibilidad.
- No se dispone de información sobre sesgos, idiomas soportados ni evaluación de alucinación.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/pribeiro99/muse-glimmer-thor-spark
- Código fuente en GitHub: https://github.com/pauloacribeiro92/muse-glimmer-thor-spark
- Mediciones en bruto: https://github.com/pauloacribeiro92/muse-glimmer-thor-spark/tree/main/results
- Tiempos de kernels: https://github.com/pauloacribeiro92/muse-glimmer-thor-spark/blob/main/results/linear.txt
- Checkpoint NVFP4 de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Asistente DFlash2: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant
- Edición comunitaria de Bzzimmy: https://huggingface.co/Bzzimmy/Muse-Glimmer-1.5-30B-NVFP4-Uncensored
