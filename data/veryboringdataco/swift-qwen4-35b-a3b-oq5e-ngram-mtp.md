# VeryBoringDataCo/Swift-Qwen4-35B-A3B-oQ5e-ngram-mtp

## Resumen

Swift-Qwen4-35B-A3B-oQ5e-ngram-mtp es una cuantización en formato MLX del modelo ukisai/Swift-Qwen4-35B-A3B, que a su vez es un fine-tune de Qwen/Qwen4-35B-A3B. La publica VeryBoringDataCo con la herramienta oMLX v0.8.6rc2 y está pensada exclusivamente para Apple Silicon (librería mlx), con pipeline image-text-to-text, lo que indica que el modelo base incorpora torre de visión.

Se trata de una cuantización mixta de precisión del nivel oQ5 en modo enhanced (oQ5e), con grupo de 64 y una matriz de importancia compartida entre todos los niveles oQ. Lo diferencial de este checkpoint es que preserva la cabeza de predicción multi-token (MTP) y mantiene la tabla de búsqueda n-gram sin cuantizar, a precisión original, lo que permite decodificación especulativa acelerada. El repositorio ocupa 67,5 GB en disco, de los cuales unos 26 GB corresponden a esa tabla n-gram, que oMLX puede mapear desde disco en lugar de cargarla en memoria.

Es relevante ahora porque ofrece una ruta de ejecución local en Mac de un modelo MoE de gran tamaño con visión y decodificación especulativa, con métricas medidas de prefill y generación, y licencia Apache 2.0 sin restricciones de uso comercial.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo qwen4_moe (etiqueta del repo: qwen4_moe); incluye torre de visión, cabeza MTP y tabla n-gram |
| Parametros totales | 35B en el nombre del modelo; recuento sin verificar (no se infiere tamaño de pesos ni VRAM a partir de él) |
| Parametros activos | 3B en el nombre del modelo (A3B); no verificado |
| Longitud de contexto | no disponible (se han probado prompts de hasta 64K en las pruebas de velocidad) |
| Tipos de cuantizacion | oQ5e (oQ nivel 5, variante enhanced con matriz de importancia), grupo 64; tabla n-gram sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors MLX (repo de 67,5 GB) |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos con 35B de parámetros totales y 3B activos según la nomenclatura. ukisai/Swift-Qwen4-35B-A3B es un fine-tune de ese modelo, sobre el que VeryBoringDataCo aplica únicamente cuantización de pesos, sin cambios en los pesos más allá de la reducción de precisión. El checkpoint incluye la torre de visión (pipeline image-text-to-text), una cabeza de predicción multi-token (MTP) preservada y una tabla n-gram almacenada a precisión original.

El proceso de cuantización usa oMLX v0.8.6rc2 con el cuantizador mixto oQ en nivel 5 enhanced, que emplea una matriz de importancia para decidir qué tensores conservan más precisión. La calibración se hizo con el conjunto integrado oqe_code_multilingual, muestras de 512 tokens, 128 solicitadas y ampliadas en pasos de 128 hasta 1.024 para cubrir todos los expertos, con semilla 4002 compartida por todos los niveles. La asignación de bits por tensor está registrada en config.json. La tabla n-gram representa unos 26 GB de cada build y puede mapearse desde disco mediante oMLX. No se dispone de información sobre datos de entrenamiento, número de tokens, RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento en modo thinking, con temperatura 0 documentada en las evaluaciones.
- Procesamiento de imágenes y texto (image-text-to-text) mediante la torre de visión incluida.
- Generación de código y resolución de problemas matemáticos y científicos, evidenciada por LiveCodeBench v6 y GPQA Diamond.
- Respuestas de conocimiento factual, evaluadas con SimpleQA sin herramientas ni búsqueda.
- Decodificación especulativa acelerada gracias a la cabeza MTP preservada y a la tabla n-gram sin cuantizar.
- Ejecución local en Apple Silicon mediante MLX y oMLX, con soporte de peticiones en paralelo (hasta 8 medidas).
- Idiomas soportados: no disponible. La calibración usó un conjunto multilingüe de código.
- Tool calling, function calling y uso de agentes: no disponible en la información proporcionada.

## Casos de uso

- Asistente de código local en Mac: el modelo obtiene 57,1 % en LiveCodeBench v6 con pensamiento activado; sirve para revisión, explicación y generación de código sin salir del equipo, consumiendo 77,5 GB de pico de memoria en ese benchmark.
- Razonamiento científico y técnico en estación de trabajo: 84,3 % en GPQA Diamond con 121 minutos para 198 preguntas a temperatura 0, adecuado para consultas de física, química o biología en lote.
- Análisis de documentos largos: las pruebas de velocidad cubren prompts de 8K a 64K con 140 a 91 tokens/s en una petición, lo que permite procesar contratos, informes o expedientes extensos en locales.
- Procesamiento por lotes overnight: con 4 u 8 peticiones en paralelo se alcanzan 311 y 356 tokens/s de salida a 8K, útil para tareas de extracción y resumen no interactivas.
- Exploración multimodal: al incluir torre de visión y pipeline image-text-to-text, permite describir imágenes y responder preguntas sobre capturas o diagramas en local.
- Búsqueda de hechos pura (sin herramientas): SimpleQA da 9,0 % en 300 preguntas, lo que aconseja usarlo con recuperación externa y no como fuente de conocimiento factual.
- Entorno de evaluación e investigación: al ser cuantizado con semilla y parámetros documentados y estar disponibles todos los niveles oQ (de 55,5 GB a 80,0 GB), facilita reproducir comparativas de degradación por cuantización.

## Benchmarks y rendimiento

Las evaluaciones publicadas corresponden al nivel **oQ4e-ngram-mtp**, no al oQ5e de esta ficha; el resto de niveles no se ha evaluado. Se hicieron en local, no son resultado oficial de leaderboard, con pensamiento activado, temperatura 0, máximo de 250.000 tokens de salida, 4 peticiones en paralelo y la tabla n-gram mapeada desde disco. Una pasada única, con diferencias de varios puntos entre pasadas similares.

| Benchmark | Puntuación | Cortadas por límite | Minutos | Memoria pico | Tokens de salida |
|---|---|---|---|---|---|
| GPQA Diamond | 84,3 % | 8 de 198 | 121 | 81,7 GB | 3.130.783 |
| LiveCodeBench v6 | 57,1 % | 24 de 175 | 265 | 77,5 GB | 7.295.033 |
| SimpleQA (muestra de 300) | 9,0 % | 15 de 300 | 156 | 80,0 GB | 4.231.457 |

Rendimiento medido en un Mac Studio (M5 Ultra, 256 GB) con oMLX v0.8.6rc2, prompt indicado y 1.024 tokens generados:

| Prompt | Peticiones paralelas | Prefill tok/s | Salida tok/s | Tiempo | Memoria pico |
|---|---|---|---|---|---|
| 8K | 1 | 9.277 | 196 | 5,2 s | 30,5 GB |
| 8K | 8 | 7.269 | 356 | 23,0 s | 34,6 GB |
| 16K | 1 | 9.974 | 179 | 5,7 s | 31,5 GB |
| 16K | 8 | 7.674 | 260 | 31,5 s | 36,5 GB |
| 32K | 1 | 10.083 | 140 | 7,3 s | 32,4 GB |
| 32K | 8 | 7.798 | 170 | 48,3 s | 40,8 GB |
| 64K | 1 | 10.010 | 91 | 11,3 s | 34,4 GB |
| 64K | 8 | 7.657 | 99 | 82,7 s | 52,4 GB |

## Requisitos de hardware

- VRAM/unified memory pico medida: entre 30,5 GB (8K, 1 petición) y 52,4 GB (64K, 8 peticiones) en las pruebas de velocidad; 77,5-81,7 GB de pico en las evaluaciones con pensamiento activado y salidas de millones de tokens. El tamaño en disco del repositorio es 67,5 GB.
- Hardware de referencia: Mac Studio con M5 Ultra y 256 GB de memoria unificada. No hay medidas publicadas para otras configuraciones.
- GPU recomendadas: Apple Silicon con memoria unificada suficiente; no se ha probado con GPUs NVIDIA (A100, H100, RTX 4090) porque el formato es MLX.
- Encaje en hardware de consumo: no disponible. Con 30,5 GB de pico mínimo medido, no cabe en Macs con menos de 32 GB de memoria unificada y las pruebas de 64K exigen más de 52 GB.
- Despliegue: oMLX v0.8.6rc2, que incluye el cargador de esta arquitectura. Requiere activar trust_remote_code (el repo trae tokenizer y processor personalizados) y la opción de offload SSD de la tabla n-gram para no cargar sus 26 GB en memoria. Otros runtimes MLX no han sido probados.
- Latencia y throughput: 196 tokens/s con 1 petición a 8K y 91 tokens/s a 64K; en paralelo, 356 tokens/s de salida con 8 peticiones a 8K. El prefill oscila entre 7.269 y 10.083 tokens/s según la longitud del prompt y la concurrencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repo (Swift-Qwen4-35B-A3B-oQ5e-ngram-mtp) | 35B / 3B activos (no verificado) | no disponible | Medido sobre oQ4e: GPQA 84,3 %, LCB v6 57,1 %, SimpleQA 9,0 % | Apache 2.0 | MLX en Hugging Face, 67,5 GB |
| Swift-Qwen4-35B-A3B-oQ4e-ngram-mtp | 35B / 3B activos (no verificado) | no disponible | GPQA 84,3 %, LCB v6 57,1 %, SimpleQA 9,0 % | Apache 2.0 | MLX, 63,4 GB |
| Swift-Qwen4-35B-A3B-oQ8e-ngram-mtp | 35B / 3B activos (no verificado) | no disponible | no evaluado | Apache 2.0 | MLX, 80,0 GB |
| ukisai/Swift-Qwen4-35B-A3B (base sin cuantizar) | 35B / 3B activos (no verificado) | no disponible | no disponible | Apache 2.0 (heredada) | Hugging Face |

Otros modelos comparables de la misma categoría (MoE con visión de tamaño similar) no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Es una cuantización de pesos: la puntuación de los benchmarks corresponde al nivel oQ4e, no al oQ5e; no hay evaluación del nivel de esta ficha.
- El rendimiento degrada con la longitud del prompt: de 196 tokens/s a 8K se pasa a 91 tokens/s a 64K con una petición. Con peticiones en paralelo a 64K el tiempo de pared llega a 82,7 s.
- Las evaluaciones se hicieron en una sola pasada y, según el autor, pasadas repetidas de builds comparables difirieron varios puntos: las diferencias pequeñas no deben interpretarse como señal.
- Los cortes por límite de tokens son frecuentes en razonamiento largo (8 de 198 en GPQA, 24 de 175 en LiveCodeBench, 15 de 300 en SimpleQA).
- SimpleQA con 9,0 % de acierto indica riesgo alto de alucinación en conocimiento factual: conviene combinar con búsqueda o RAG.
- Los modelos MoE sesgan con frecuencia la selección de expertos hacia idiomas dominantes del entrenamiento; en este modelo no hay información de idiomas soportados ni de sesgos conocidos.
- No hay datos sobre tool calling ni comportamiento agéntico; no debe asumirse soporte.
- La licencia Apache 2.0 permite uso comercial sin restricciones adicionales, pero el repo declara que el modelo base es de terceros y se limita a la misma licencia.
- Solo funciona con MLX y oMLX v0.8.6rc2; otros runtimes MLX no han sido probados y no hay build GGUF ni safetensors compatibles con vLLM o llama.cpp.
- Requiere trust_remote_code por los archivos de tokenizer y processor de código personalizado del repo base.
- El repo tiene 0 descargas y 0 likes; no hay evidencia de uso en producción ni de pruebas independientes.
- La tabla n-gram ocupa unos 26 GB; sin el offload SSD hay riesgo de agotar la memoria del equipo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/VeryBoringDataCo/Swift-Qwen4-35B-A3B-oQ5e-ngram-mtp
- Modelo base (fine-tune): https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Herramienta de cuantización oMLX: https://github.com/jundot/omlx
- Otros niveles oQ del mismo base:
  - https://huggingface.co/VeryBoringDataCo/Swift-Qwen4-35B-A3B-oQ2e-ngram-mtp
  - https://huggingface.co/VeryBoringDataCo/Swift-Qwen4-35B-A3B-oQ2.5e-ngram-mtp
  - https://huggingface.co/VeryBoringDataCo/Swift-Qwen4-35B-A3B-oQ2.7e-ngram-mtp
  - https://huggingface.co/VeryBoringDataCo/Swift-Qwen4-35B-A3B-oQ3e-ngram-mtp
  - https://huggingface.co/VeryBoringDataCo/Swift-Qwen4-35B-A3B-oQ3.5e-ngram-mtp
  - https://huggingface.co/VeryBoringDataCo/Swift-Qwen4-35B-A3B-oQ4e-ngram-mtp
  - https://huggingface.co/VeryBoringDataCo/Swift-Qwen4-35B-A3B-oQ6e-ngram-mtp
  - https://huggingface.co/VeryBoringDataCo/Swift-Qwen4-35B-A3B-oQ8e-ngram-mtp
- Licencia: archivo LICENSE en el propio repositorio (Apache 2.0)
