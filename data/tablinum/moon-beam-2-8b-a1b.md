# tablinum/Moon-Beam-2-8B-A1B

## Resumen

Moon-beam 2 · 8B-A1B es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) con bucle interno, desarrollado por tablinum. Continúa a Moon-Beam-8B-A1B, que a su vez se construye sobre inclusionAI/Ling-3.0-tiny. Su particularidad principal es que las capas intermedias del transformer (12 a 19) se ejecutan dos veces por token, y el modelo se ha entrenado hasta una ventana de contexto de 3.145.728 tokens mediante YaRN ×24 sobre la ventana nativa de 131.072 tokens.

El modelo tiene 7.893.392.800 parámetros totales y aproximadamente 1.000 millones activos por token, lo que lo sitúa en la categoría de MoE eficiente en cómputo. Emplea una arquitectura BailingMoeV3 con atención híbrida: 6 capas MLA (Multi-head Latent Attention, con caché creciente) y 18 capas KDA (con estado de tamaño fijo), además de 128 expertos enrutados con top-8 y un experto compartido.

La relevancia del lanzamiento reside en su apuesta por el contexto largo extremo y en la publicación abierta de pesos, código de bucle, mediciones y resultados negativos, con licencia MIT. El autor reconoce que el modelo por sí solo pierde capacidad de recuperación y razonamiento multi-hecho más allá de 128K tokens, y ofrece un runtime (terrabeam) con memoria de contexto largo que cierra buena parte de esa brecha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BailingMoeV3 con bucle interno (looped MoE); atencion hibrida MLA + KDA |
| Parametros totales | 7.893.392.800 |
| Parametros activos | ~1B (top-8 de 128 expertos enrutados + 1 compartido) |
| Longitud de contexto | 3.145.728 tokens (YaRN ×24 sobre 131.072 nativos) |
| Tipos de cuantizacion | BF16 (pesos completos); GGUF con escalones hasta Lite-Beam de 2,07 GB |
| Idiomas soportados | Ingles (segun model card) |
| Licencia | MIT |
| Formato de pesos | safetensors (BF16) + GGUF; requiere loop.json y loop.safetensors para el bucle |

## Arquitectura y entrenamiento

La arquitectura se organiza en un preludio (capas 0 a 11), una banda con bucle (capas 12 a 19, ejecutadas dos veces por token) y una coda (capas 20 a 23). El acondicionamiento por pasada incluye un embedding aprendido por pasada, un adaptador de reentrada (RMSNorm → 1536→256 → SiLU → 256→1536) y una reinyeccion de entrada antes de la segunda pasada; la segunda pasada dispone ademas de sus propios routers. Cada pasada mantiene su propia cache MLA KV y su estado KDA.

La atencion combina 6 capas MLA (con cache creciente) y 18 capas KDA (con estado de tamano fijo), aplicando YaRN ×24 sobre las dimensiones RoPE de las capas MLA. El MoE cuenta con 128 expertos enrutados (top-8, con enrutamiento group-limited 8×4) mas un experto compartido, con routers en fp32 y sesgo de balanceo de carga. La model card no detalla el volumen de tokens de entrenamiento ni la composicion del dataset, ni si hubo RLHF o DPO; unicamente indica que es un fine-tune sobre Moon-Beam-8B-A1B y que la etapa de contexto largo no altera el razonamiento de contexto corto (GSM8K 95,15% con bucle desactivado / 94,84% con bucle activado frente a 95,45% / 95,38% antes de dicha etapa).

## Capacidades

- Generacion de texto conversacional en ingles con plantilla de chat.
- Razonamiento matematico de contexto corto (GSM8K ~95%).
- Recuperacion de claves explicitas en ventanas muy largas (60-90% estilo RULER hasta 2M tokens).
- Procesamiento de contexto extremo (hasta 3.145.728 tokens) con YaRN ×24.
- Razonamiento multi-paso y multi-hecho, con limitaciones mas alla de 128K sin memoria externa.
- Soporte de inferencia con bucle activado o desactivado (passes=1 desactiva el bucle).
- Integracion con runtime terrabeam para memoria de contexto largo (session ledger).
- No se documenta soporte de tool calling, function calling, vision ni audio en la informacion disponible.

## Casos de uso

- Analisis de documentos extensos: con 3,1M tokens de contexto, el modelo puede ingerir libros completos, expedientes o bases de codigo y responder preguntas sobre ellos, aunque para recall fiable conviene usar terrabeam con memoria de contexto largo.
- Auditoria de conversaciones largas: el session ledger de terrabeam indexa la conversacion y anade los pasajes relevantes sin tocar el prompt cacheado, lo que permite mantener coherencia en sesiones de cientos de miles de tokens.
- Investigacion sobre arquitecturas looped MoE: al publicarse pesos, codigo de bucle y resultados negativos, sirve como banco de pruebas para estudiar el efecto del bucle en capas intermedias.
- Razonamiento matematico y de contexto corto: su GSM8K cercano al 95% lo hace util para tareas de calculo y resolucion de problemas donde no se necesita contexto largo.
- Despliegue en hardware modesto: la version GGUF Lite-Beam de 2,07 GB permite ejecutar el modelo en equipos con poca VRAM o RAM mediante llama.cpp con el runtime mbloop-b2.
- Recuperacion de informacion en corpus masivos: la capacidad de retrieval de claves explicitas hasta 2M tokens lo hace adecuado para motores de busqueda semantica sobre grandes volumenes documentales.
- Experimentacion con cuantizacion y contextos extremos: los distintos escalones GGUF (de BF16 a Lite-Beam) permiten medir el compromiso entre precision, memoria y calidad en ventanas de millones de tokens.

## Benchmarks y rendimiento

| Metrica | Modelo solo | Con memoria de contexto largo de terrabeam |
|---|---:|---:|
| Recall de conversacion, 128K (n=24) | 45,8% | 95,8% |
| Recall de conversacion, 512K (n=24) | 4,2% | 100% |
| BABILong qa1-qa5, 128K (n=20) | 15% | 50% |
| GSM8K (bucle desactivado) | 95,15% | no aplica |
| GSM8K (bucle activado) | 94,84% | no aplica |
| GSM8K antes de la etapa de contexto largo (bucle off / on) | 95,45% / 95,38% | no aplica |

La model card indica que el modelo, por si solo, mantiene un 60-90% de retrieval estilo RULER hasta 2M tokens, pero el recall y el razonamiento multi-hecho caen por debajo de 128K. Las evaluaciones finales a traves de terrabeam seguian en curso en el momento de la publicacion.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 15,8 GB de pesos, mas cache KV y estado KDA; el repo ocupa 15,8 GB.
- Version GGUF Lite-Beam: 2,07 GB, apta para equipos con recursos limitados.
- GPU recomendadas: no especificadas en la informacion disponible; por tamano, una GPU de 24 GB (RTX 3090/4090) puede alojar los pesos BF16, y A100/H100 son adecuadas para contextos muy largos.
- Cabe en GPU de consumo en cuantizaciones GGUF reducidas (Lite-Beam y escalones intermedios).
- Opciones de despliegue: transformers con loop_infer.py (implementacion de referencia, no un servidor rapido), llama.cpp con el runtime mbloop-b2 y terrabeam como orquestador.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Moon-beam 2 · 8B-A1B | 7,89B totales / ~1B activos | 3.145.728 | MIT | Looped MoE, atencion MLA+KDA, requiere runtime especifico para el bucle |
| Moon-Beam-8B-A1B (version 1) | 8B totales / ~1B activos | no disponible en la informacion | MIT | Modelo base del que parte esta version |
| inclusionAI/Ling-3.0-tiny | no disponible en la informacion | no disponible en la informacion | MIT | Modelo base original sobre el que se construye la familia Moon-Beam |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que no es posible contrastar rendimiento numerico.

## Limitaciones y advertencias

- El modelo por si solo pierde recall y razonamiento multi-hecho mas alla de 128K tokens (recall de conversacion del 4,2% a 512K); se recomienda terrabeam con memoria de contexto largo para esos casos.
- Solo se declara soporte de ingles; no hay evidencia de capacidades multilingues.
- No se documentan capacidades de tool calling, vision ni audio.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- Sesgos conocidos no documentados en la model card.
- El uso del bucle requiere archivos adicionales (loop.json, loop.safetensors) y codigo especifico; cargar solo con AutoModelForCausalLM da la version de una sola pasada sin bucle.
- Las evaluaciones finales a traves de terrabeam estaban en curso en el momento de la publicacion, por lo que los resultados pueden actualizarse.
- Licencia MIT, sin restricciones conocidas para uso comercial, en linea con el modelo base Ling-3.0-tiny.

## Enlaces

- Hugging Face (pesos completos): https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B
- GGUF: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-GGUF
- Checkpoint 1 GGUF: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-GGUF-Preview-Checkpoint-1
- Research Preview adapter: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-Research
- Research Preview GGUF: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-GGUF-Research
- Moon-Beam 1 BF16: https://huggingface.co/tablinum/Moon-Beam-8B-A1B
- Moon-Beam 1 GGUF: https://huggingface.co/tablinum/Moon-Beam-8B-A1B-GGUF
- Modelo base Ling-3.0-tiny: https://huggingface.co/inclusionAI/Ling-3.0-tiny
- Dataset Tablinum-3: https://huggingface.co/datasets/tablinum/tablinum-3
- Runtime terrabeam: https://github.com/chadstthomas-svg/terrabeam
- Runtime llama.cpp mbloop-b2: https://github.com/chadstthomas-svg/llama.cpp/releases/tag/mbloop-b2
