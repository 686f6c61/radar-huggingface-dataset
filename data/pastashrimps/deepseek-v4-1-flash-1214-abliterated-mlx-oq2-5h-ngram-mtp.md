# pastashrimps/DeepSeek-V4.1-Flash-1214-Abliterated-MLX-oQ2.5h-NGRAM-mtp

## Resumen

DeepSeek-V4.1-Flash-1214-Abliterated-MLX-oQ2.5h-NGRAM-mtp es una conversión cuantizada en formato MLX oQh (oQ2.5h, con tablas trellis mixtas) del checkpoint DeepSeek V4.1 Flash 1214, publicada por el usuario pastashrimps. Parte del modelo base Jundot/DeepSeek-V4.1-Flash-1214-oQ2.5h-ngram-mtp y le aplica una edición de reducción de rechazos ("abliterated") procedente de OpenUncensored, con el objetivo de operar un modelo MoE de 253.431.104.546 parámetros en memoria unificada de Apple Silicon.

La relevancia de esta ficha radica en su empaquetado para Apple Silicon: los pesos fuera de las tablas Engram ocupan 204,07 GiB (28,92 GiB menos que la variante abliterated oQ4e), mientras que las tablas FP8 de N-gram permanecen en SSD mediante el offload de Engram de oMLX. El repositorio pesa 421,9 GB en 26 shards e incluye el modelo drafter MTP embebido (DSpark), por lo que no se necesita un adaptador ni un draft separado.

El checkpoint está orientado a generación de texto y a tareas image-text-to-text (pipeline configurado como image-text-to-text) con vía de decodificación especulativa integrada. La ejecución de referencia reportada por el autor fue en un Mac con 256 GB de memoria unificada (M5 Ultra) y hasta 200.000 tokens de entrada con un pico de 209,36 GiB en MLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (deepseek_v41) con tablas Engram de N-gram, stack de visión y tres etapas de predicción DSpark MTP; formato MLX oQh/T6 trellis |
| Parametros totales | 253.431.104.546 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible como límite formal; se midió una petición de 200.000 tokens de entrada |
| Tipos de cuantizacion | oQ2.5h (preset mixto de oMLX); 3,094 bits por peso excluyendo Engram, 4,422 bits sobre el total de tensores; codificación T6 trellis y mxfp8 en ciertas capas |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | MLX safetensors (26 shards), librería `mlx` |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos (MoE) basado en DeepSeek V4.1 Flash 1214. Sobre los pesos originales FP8 se reconstruyeron 62 proyecciones, se aplicó una edición de rango dos en alta precisión y el resultado se codificó directamente en oMLX T6. La edición abliterated es estrecha: solo cambian 62 pesos empaquetados y sus 62 tensores de escala de fila; los 2.410 tensores restantes de 2.534 coinciden byte a byte con el checkpoint de Jundot, incluidos los expertos enrutados, los signos de rotación, el stack de visión y las tres etapas de predicción DSpark.

La cuantización es mixta (oQ2.5h, con soporte oQh v2): fuera de Engram se alcanzan 3,094 bits por peso, y con las tablas FP8 de N-gram incluidas, 4,422 bits por peso. Las cuatro tablas FP8 y sus escalas coinciden con la variante oQ4e, igual que los 112 tensores MTP. El modelo incluye un drafter MTP embebido (DSpark) que permite decodificación especulativa con hasta cinco posiciones de borrador y selección adaptativa de profundidad.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset o si hubo etapas de RLHF o DPO; esos datos corresponden al modelo original de DeepSeek y no se detallan en esta ficha.

## Capacidades

- Generación de texto autoregresiva en un MoE de 253.431 M de parámetros con cuantización mixta de bajos bits.
- Entrada y salida multimodal de imagen y texto: el pipeline del Hub está declarado como `image-text-to-text` y los pesos de visión se conservan byte a byte respecto al modelo base.
- Decodificación especulativa mediante DSpark MTP embebido: en la ejecución medida a 200.000 tokens se aceptaron 102 de 105 propuestas DSpark.
- Razonamiento multi-paso y soporte de agentes: las etiquetas del repo incluyen `text-generation` y el modelo está pensado para ejecutarse dentro de una aplicación oMLX, aunque no se publican evaluaciones específicas de agentes.
- Capacidad multilingüe: no disponible (el Hub no declara idiomas).
- Reducción de rechazos ("abliterated"): el autor advierte que es un edit intencional y que pueden persistir negativas y que las salvaguardas pueden ser más débiles.
- Memoria extendida vía offload: el offload de Engram mantiene las tablas de N-gram en SSD, lo que permite ventanas de contexto muy largas en Mac de 256 GB.

## Casos de uso

- Análisis de repositorios completos en local: con 200.000 tokens de entrada medidos y un pico de 209,36 GiB, se pueden alimentar bases de código extensas en un Mac con 256 GB de memoria unificada y hacer preguntas sobre arquitectura o dependencias.
- Asistente de revisión de código en Apple Silicon: el modelo se carga con oMLX y el drafter MTP integrado acelera el decode (105,8 tok/s a 200.000 tokens; 43,0 tok/s a 32.768; 17,2 tok/s a 1.024), útil para sesiones interactivas de larga duración.
- Investigación sobre ediciones de reductores de rechazo: es un punto de partida para comparar el efecto de la edición de rango dos aplicada sobre pesos FP8 frente a los checkpoints originales, manteniendo el resto de tensores idénticos.
- Procesado documental multimodal: al conservar el stack de visión, sirve para flujos de pregunta-respuesta sobre imágenes y documentos escaneados sincronizados con texto largo.
- Prototipado de inferencia especulativa: los contadores DSpark (102/105 propuestas aceptadas en el caso de 200k) lo convierten en un banco de pruebas para evaluar políticas de profundidad de borrador y aceptación.
- Experimentación en formato oQh v2 y trellis sobre MLX: permite medir el equilibrio entre bits por peso (3,094 sin Engram) y calidad en hardware Apple, sin requerir GPUs de datacenter.

## Benchmarks y rendimiento

Datos medidos por el autor en oMLX Code (Python), dos sesiones, M5 Ultra de 256 GB:

| Prueba | Prompt | TTFT | Decode | Observaciones |
|---|---|---|---|---|
| Prompt largo | 200.000 tokens | 72,09 s | 105,8 tok/s | respuesta de 128 tokens en 73,30 s totales; 102/105 propuestas DSpark aceptadas; pico 209,36 GiB |
| Prompt medio | 32.768 tokens | no disponible | 43,0 tok/s | — |
| Prompt corto | 1.024 tokens | no disponible | 17,2 tok/s | — |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otras tareas estándar en la información disponible. El propio autor indica que precisión de código, razonamiento, recuperación, visión y tasas de rechazo todavía no se han evaluado en este checkpoint.

## Requisitos de hardware

- VRAM/memoria unificada: 204,07 GiB de pesos fuera de Engram antes de KV cache, búferes de trabajo, macOS y otras aplicaciones; pico medido de 209,36 GiB en MLX con 200.000 tokens de entrada.
- Almacenamiento: 421,88 GB de shards en un SSD rápido, más espacio libre para la descarga y la caché.
- GPU recomendadas: Apple Silicon de gran memoria (Mac con 256 GB, M5 Ultra en la medición del autor). No es viable en GPUs de consumo con menos de 200 GB de memoria; no cabe en RTX 4090 (24 GB) ni en A100 de 80 GB en configuración estándar.
- Opciones de despliegue: oMLX 0.8.9 con soporte oQh v2 (Jundot indica 0.8.6rc2 o superior para este formato); las herramientas genéricas de MLX pueden no disponer de los kernels trellis necesarios. No se reporta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Configuración obligatoria: activar SSD N-gram Offload, dejar MoE Expert Offload desactivado, activar Lightning MTP con profundidad adaptativa (hasta cinco posiciones), CED Prefill activado y TurboQuant KV desactivado.
- Latencia y throughput estimados: 17,2 tok/s a 1.024 tokens, 43,0 tok/s a 32.768 y 105,8 tok/s a 200.000 en decodificación; TTFT de 72,09 s para 200.000 tokens de entrada. Son observaciones individuales y dependen del contenido del prompt, del warmup y de la aceptación del borrador.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Formato / cuantización | Almacenamiento fuera de Engram | Licencia | Implementación |
|---|---|---|---|---|---|
| pastashrimps/DeepSeek-V4.1-Flash-1214-Abliterated-MLX-oQ2.5h-NGRAM-mtp (este) | 253.431 M | MLX oQ2.5h, 3,094 bits/peso | 204,07 GiB | MIT | oMLX, Apple Silicon |
| pastashrimps/DeepSeek-V4.1-Flash-1214-abliterated-MLX-oQ4e-ngram-mtp | no disponible en la información | MLX oQ4e | 287,92 GiB (acumulado antes, -29,1% frente a este) | no disponible en la información | oMLX |
| Jundot/DeepSeek-V4.1-Flash-1214-oQ2.5h-ngram-mtp | no disponible en la información | MLX oQh v2, oQ2.5h | no disponible | no disponible en la información | oMLX 0.8.6rc2+ |
| DeepSeek-V4.1-Flash-1214 (original) | no disponible en la información | FP8 nativo | no disponible | no disponible en la información | no disponible |

Las comparaciones disponibles son de almacenamiento e identidad de tensores, no de calidad. El autor indica explícitamente que la comparación con oQ4e cubre únicamente el almacenamiento y la identidad de los tensores.

## Limitaciones y advertencias

- La edición abliterated es intencional pero estrecha: puede quedar un comportamiento de rechazo y las salvaguardas pueden ser más débiles. Deben revisarse las salidas antes de ejecutar código o conceder acceso a herramientas.
- Riesgo de alucinación: no se han publicado evaluaciones de precisión en este checkpoint; la cuantización mixta de ~3 bits/peso fuera de Engram no está validada frente al modelo original con benchmarks estándar.
- Sesgos conocidos: no disponible; no se describe auditoría de sesgos.
- Idiomas soportados y límite formal de contexto: no disponibles; el contexto máximo observado es de 200.000 tokens de entrada, sin especificar el máximo de generación.
- Restricciones de licencia: MIT, permite uso comercial sin restricciones adicionales según la licencia del repositorio; conviene revisar la licencia del modelo base de DeepSeek para usos derivados.
- Requisitos de producción: solo está verificada la ejecución con oMLX con soporte oQh v2 y kernels trellis. Sin esa capa, las herramientas MLX genéricas pueden fallar al cargar los pesos.
- Dependencia de SSD: el offload de Engram exige un SSD rápido con 421,88 GB libres; el rendimiento depende de la latencia del almacenamiento.
- Las métricas de desplicación son observaciones individuales en dos sesiones de oMLX Code (Python), no curvas reproducibles con semilla.

## Enlaces

- [Hugging Face: pastashrimps/DeepSeek-V4.1-Flash-1214-Abliterated-MLX-oQ2.5h-NGRAM-mtp](https://huggingface.co/pastashrimps/DeepSeek-V4.1-Flash-1214-Abliterated-MLX-oQ2.5h-NGRAM-mtp)
- [Modelo base en el Hub: Jundot/DeepSeek-V4.1-Flash-1214-oQ2.5h-ngram-mtp](https://huggingface.co/Jundot/DeepSeek-V4.1-Flash-1214-oQ2.5h-ngram-mtp/tree/2eefb47a1ce78053ea61bf96b482b80ee31381bc)
- [Checkpoint original FP8: deepseek-ai/DeepSeek-V4.1-Flash-1214](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214/tree/8108c1f477ea07125394e8be834696f6f9b13cfe)
- [Edición de reducción de rechazos: OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored](https://huggingface.co/OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored/tree/fd9ada7b1790658c30f1b930e5bcff3ca2d0a409)
- [Variante abliterated oQ4e del mismo autor](https://huggingface.co/pastashrimps/DeepSeek-V4.1-Flash-1214-abliterated-MLX-oQ4e-ngram-mtp/tree/56fa4433b1ba1b837ec9163ece77051c9b1188cc)
- [Runtime oMLX](https://github.com/jundot/omlx)
- [Release oMLX v0.8.9](https://github.com/jundot/omlx/releases/tag/v0.8.9)
- [Benchmark de 200.000 tokens](https://omlx.ai/benchmarks/performance/ni403ci3)
- [Benchmark de 1.024 tokens](https://omlx.ai/benchmarks/performance/af6995xk)
- [Benchmark de 32.768 tokens](https://omlx.ai/benchmarks/performance/7cxfb08k)
- [BENCHMARKS.md](https://huggingface.co/pastashrimps/DeepSeek-V4.1-Flash-1214-Abliterated-MLX-oQ2.5h-NGRAM-mtp/blob/main/BENCHMARKS.md)
- [CONVERSION.md](https://huggingface.co/pastashrimps/DeepSeek-V4.1-Flash-1214-Abliterated-MLX-oQ2.5h-NGRAM-mtp/blob/main/CONVERSION.md)
- [SHA256SUMS](https://huggingface.co/pastashrimps/DeepSeek-V4.1-Flash-1214-Abliterated-MLX-oQ2.5h-NGRAM-mtp/blob/main/SHA256SUMS)
- [Licencia MIT](https://huggingface.co/pastashrimps/DeepSeek-V4.1-Flash-1214-Abliterated-MLX-oQ2.5h-NGRAM-mtp/blob/main/LICENSE)
