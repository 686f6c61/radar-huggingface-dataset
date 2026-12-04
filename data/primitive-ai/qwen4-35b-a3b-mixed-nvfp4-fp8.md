# primitive-ai/Qwen4-35B-A3B-mixed-NVFP4-FP8

## Resumen

Qwen4-35B-A3B-mixed-NVFP4-FP8 es una cuantizacion mixta del modelo base Qwen/Qwen4-35B-A3B, publicada por primitive-ai. El modelo base es un transformer MoE multimodal (image-text-to-text) de Qwen que combina 35.000 millones de parametros con 3.000 millones activos por token, una tabla de embeddings n-gram de 20.000 millones de parametros y una capa MTP (multi-token prediction) de 2.000 millones. La cuantizacion reduce el checkpoint de 113,65 GB en BF16 a 45,6 GB, lo que permite servirlo en una unica GPU de 96 GB con una ventana de 32.768 tokens.

La innovacion de esta build es el esquema mixto: los 256 expertos enrutados de cada una de las 40 capas almacenan pesos NVFP4 (E2M1 con escala E4M3 por cada 16 valores y escala global FP32) con activaciones tambien NVFP4, mientras que las proyecciones de atencion (q/k/v/o en las 10 capas de atencion dispersa, y in_proj_qkv, in_proj_z y out_proj en las 30 capas Gated DeltaNet) usan FP8 con pesos por canal y activaciones dinamicas por token. El resto de modulos (expertos compartidos, routers, hiperconexiones, capa MTP, embeddings, LM head y codificador de vision) permanece en BF16 byte a byte identico al release original.

Es relevante porque demuestra que un MoE hibrido de atencion lineal con vision y contexto largo puede desplegarse en hardware de una sola tarjeta profesional (RTX PRO 6000 Blackwell) manteniendo una fidelidad alta respecto a BF16: deriva de +44,57e-3 nats por token y acuerdo top-1 del 92,9%. La licencia Apache 2.0 facilita su adopcion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido: 30 capas Gated DeltaNet (atencion lineal) + 10 capas de atencion dispersa; 4-stream hyper-connections; capa MTP |
| Parametros totales | 40.717.134.483 (~40,7 B, incluye tabla n-gram de 20 B y capa MTP de 2 B) |
| Parametros activos | 3 B (35 B en el modelo base; top-8 de 256 expertos enrutados por capa mas 1 experto compartido) |
| Longitud de contexto | 32.768 tokens en la configuracion medida (ventana configurable via `--max-model-len`) |
| Tipos de cuantizacion | NVFP4 W4A4 en expertos enrutados; FP8 per-channel/dynamic en proyecciones de atencion; FP8 en tabla n-gram; BF16 en el resto; KV cache NVFP4 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors), compatible con vLLM |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE hibrida poco convencional: 40 capas en total, de las cuales 30 son capas Gated DeltaNet (atencion lineal con estado recurrente) y 10 son capas de atencion dispersa. Cada capa contiene 256 expertos enrutados con enrutamiento top-8 y un experto compartido, ademas de 4-stream hyper-connections. Incluye un codificador de vision de 27 bloques, lo que habilita la modalidad image-text-to-text, y una capa MTP para decodificacion especulativa. La tabla de embeddings n-gram de 20.000 millones de parametros es una innovacion propia del modelo base que amplia la capacidad de modelado de secuencias.

Sobre el entrenamiento del modelo base no se proporciona informacion en la documentacion disponible (numero de tokens, composicion del dataset, uso de RLHF o DPO): no disponible. La contribucion de esta build es exclusivamente de cuantizacion. Los expertos enrutados usan NVFP4 con pesos E2M1, una escala E4M3 compartida por cada 16 valores y una escala global FP32; las proyecciones gate y up de cada experto comparten escala global porque vLLM las fusiona. Las proyecciones de atencion usan FP8 con pesos por canal y activaciones dinamicas por token. La tabla n-gram se copia byte a byte desde Qwen/Qwen4-35B-A3B-FP8 en FP8, y `text_config.ple_embedding_dtype` se fija a `float8_e4m3fn`. El resto de modulos es BF16 byte identico al release original.

## Capacidades

- Generacion de texto y razonamiento con modo thinking (recomendado: temperature 1.0, top_p 0.95, top_k 20) y modo sin thinking (temperature 0.7, top_p 0.8, top_k 20, presence_penalty 1.5).
- Comprension de imagenes y texto (pipeline image-text-to-text) gracias al codificador de vision de 27 bloques.
- Tool calling y function calling: el recetario de Qwen para vLLM incluye `--reasoning-parser qwen4 --tool-call-parser qwen4 --enable-auto-tool-choice`.
- Razonamiento multi-paso y uso como agente, con decodificacion especulativa opcional mediante la capa MTP (`--speculative-config '{"method":"mtp","num_speculative_tokens":3}'`).
- Contexto largo de hasta 32.768 tokens en la configuracion medida, con una KV pool de 4.519.397 tokens en una tarjeta de 96 GB.
- Capacidades multilingues: no disponible (no se detallan idiomas en la informacion proporcionada).
- Capacidad de abstenerse ante preguntas sin respuesta (metrica `abstain` de 61,7 en la suite de evaluacion).

## Casos de uso

- Atencion al cliente automatizada: con 32.768 tokens de contexto y una KV pool de millones de tokens en una sola GPU, el modelo puede mantener conversaciones multi-turno largas y recuperar historial de cliente sin reentrenar ni fragmentar sesiones.
- Agentes con tool calling en produccion: el parser `qwen4` de vLLM y el modo auto-tool-choice permiten integrar el modelo en orquestadores de agentes que invocan APIs, bases de datos o sistemas internos, con decodificacion especulativa MTP para reducir latencia.
- Analisis de documentos con imagenes: al ser image-text-to-text, sirve para extraer informacion de facturas, capturas, diagramas o formularios escaneados combinando vision y razonamiento textual.
- Asistente de codigo en IDE o CI/CD: el modelo puede generar y revisar codigo, y su soporte de tool calling permite conectarlo a linters, compiladores o runners de tests dentro de pipelines automatizados.
- Razonamiento con cadena de pensamiento en entornos de investigacion: el modo thinking con presupuesto de 16.384 tokens y la metrica de conocimiento de 92,1 (referencia BF16) lo hacen adecuado para tareas de QA complejo y sintesis de literatura tecnica.
- Despliegue en una sola GPU profesional: con 45,6 GB de checkpoint y 96 GB de VRAM, encaja en una RTX PRO 6000 Blackwell para prototipado, demos internas o servicios de baja concurrencia sin necesidad de un cluster multi-GPU.
- Procesamiento de imagenes medicas o tecnicas en local: al caber en una tarjeta unica y tener licencia Apache 2.0, permite escenarios con requisitos de soberania de datos donde no se puede enviar informacion a APIs externas.

## Benchmarks y rendimiento

Resultados medidos por el autor en una RTX PRO 6000 Blackwell (96 GB), con thinking activado, presupuesto de 16.384 tokens y concurrencia 32. La suite de conocimiento tiene 1.170 items y la de tool calling 200 items; la deriva se calcula sobre 400 trazas de razonamiento (142.894 tokens de completion).

| Build | Formato | Tamano | Deriva (x10^-3 nats/token) | Acuerdo top-1 | Conocimiento | Tool calling | Abstain | Finished | tok/s @1 | tok/s @32 |
|---|---|---|---|---|---|---|---|---|---|---|
| Qwen4-35B-A3B BF16 (release Qwen) | BF16 | 113,65 GB | 0 (referencia) | 100% | 92,1 | 83,1 | 66,7 | 99,6% | 139,0 | 700 |
| NVFP4 | NVFP4 W4A4 expertos, tabla n-gram FP8, resto BF16 | 46,88 GB | +38,38 | 93,2% | 93,0 | 80,6 | 63,3 | 99,7% | pendiente | pendiente |
| NVFP4A16 | NVFP4 W4A16 expertos, tabla n-gram FP8, resto BF16 | pendiente | pendiente | pendiente | pendiente | pendiente | pendiente | pendiente | pendiente | pendiente |
| Esta build (mixed NVFP4-FP8) | NVFP4 W4A4 expertos, FP8 proyecciones de atencion y tabla n-gram | 45,60 GB | +44,57 | 92,9% | pendiente | 78,1 | 61,7 | pendiente | pendiente | pendiente |

Notas del autor: el error estandar de la deriva sobre trazas es de 2,47 para esta build; las mediciones de tool calling son tres ejecuciones por build y las de conocimiento una sola. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 45,6 GB; con KV cache NVFP4 y `--gpu-memory-utilization 0.92` cabe en una GPU de 96 GB. La imagen de vLLM mantiene la tabla n-gram en memoria de host por defecto (~20,5 GB), por lo que se recomienda al menos 32 GB de RAM del sistema ademas de la VRAM.
- GPU recomendadas: RTX PRO 6000 Blackwell (96 GB) es la tarjeta validada por el autor. No se documenta soporte en otras GPU; no disponible.
- Cabe en consumer GPU: no disponible; el tamano del checkpoint (45,6 GB) mas el overhead de KV cache y tabla n-gram hace improbable su ajuste en GPUs de consumo de 24-32 GB sin cuantizacion adicional no documentada.
- Opciones de despliegue: imagen oficial `vllm/vllm-openai:qwen4` con `--trust-remote-code`, `--max-model-len 32768`, `--max-num-seqs 64`, `--gpu-memory-utilization 0.92`, `--kv-cache-dtype nvfp4` y `--attention-config.indexer_kv_dtype fp8`.
- Latencia y throughput: no se publican cifras para esta build (pendientes). La referencia BF16 alcanza 139,0 tok/s a concurrencia 1 y 700 tok/s a concurrencia 32 con 8K de entrada y 512 de salida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Deriva vs BF16 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Esta build (mixed NVFP4-FP8) | 40,7 B totales / 3 B activos | 32.768 tokens (medido) | NVFP4 + FP8 + BF16 | +44,57e-3 nats/token | Apache 2.0 | Hugging Face, 0 descargas |
| primitive-ai/Qwen4-35B-A3B-NVFP4 | 40,7 B totales / 3 B activos | no disponible | NVFP4 W4A4 + FP8 + BF16 | +38,38e-3 nats/token | Apache 2.0 | Hugging Face |
| primitive-ai/Qwen4-35B-A3B-NVFP4A16 | 40,7 B totales / 3 B activos | no disponible | NVFP4 W4A16 + FP8 + BF16 | pendiente | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (BF16) | 40,7 B totales / 3 B activos | no disponible | BF16 | 0 (referencia) | Apache 2.0 | Hugging Face |

La variante NVFP4 pura obtiene mejor fidelidad (+38,38e-3 frente a +44,57e-3) a costa de 1,28 GB mas de checkpoint y peor puntuacion en tool calling (80,6 frente a 78,1). La build NVFP4A16 no tiene mediciones publicadas. El release BF16 es la referencia de calidad pero ocupa 113,65 GB y requiere hardware de mayor capacidad.

## Limitaciones y advertencias

- La deriva de +44,57e-3 nats/token y el acuerdo top-1 del 92,9% implican que aproximadamente 1 de cada 14 predicciones de siguiente token difiere del modelo BF16; en tareas sensibles a precision puede ser insuficiente.
- La puntuacion de tool calling cae de 83,1 (BF16) a 78,1, y la de abstain de 66,7 a 61,7; el autor advierte que ejecuciones repetidas de la misma build varian hasta 3,0 puntos en la puntuacion agrupada, por lo que las diferencias pequenas no son concluyentes.
- Las metricas de conocimiento y throughput de esta build estan pendientes; no hay datos publicados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar.
- La tabla n-gram de 20,5 GB se mantiene en memoria de host por defecto en la imagen de vLLM, lo que anade requisitos de RAM y puede afectar al rendimiento en servidores con poca memoria.
- No se detallan los idiomas soportados ni sesgos conocidos del modelo base en la informacion disponible.
- Requiere la imagen especifica `vllm/vllm-openai:qwen4` y `--trust-remote-code`; no se documenta compatibilidad con llama.cpp, Ollama, TGI u otros motores.
- Aunque la licencia es Apache 2.0 y permite uso comercial, la build tiene 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de validacion independiente por terceros.
- El modelo base Qwen4-35B-A3B es multimodal y arrastra los riesgos habituales de alucinacion en vision (descripcion erronea de imagenes) y en generacion de texto; el modo thinking con presupuesto de 16.384 tokens incrementa el coste por consulta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/primitive-ai/Qwen4-35B-A3B-mixed-NVFP4-FP8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Release FP8 del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Variante NVFP4: https://huggingface.co/primitive-ai/Qwen4-35B-A3B-NVFP4
- Variante NVFP4A16: https://huggingface.co/primitive-ai/Qwen4-35B-A3B-NVFP4A16
- Sitio web del autor: https://primitive.com
- Imagen de vLLM para Qwen4: `vllm/vllm-openai:qwen4` (recetario de vLLM de Qwen; no se proporciona URL directa en la informacion disponible)
