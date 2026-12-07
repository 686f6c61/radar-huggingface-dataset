# primitive-ai/Qwen4-35B-A3B-NVFP4

## Resumen

Qwen4-35B-A3B-NVFP4 es una compilación cuantizada en NVFP4 del modelo Qwen4-35B-A3B de Qwen, publicada por primitive-ai. Se trata de un modelo MoE multimodal (image-text-to-text) de 35.000 millones de parámetros totales con 3.000 millones activos por token, al que se le añaden una tabla de embeddings n-gram de 20.000 millones de parámetros y una capa MTP de 2.000 millones. La compilación reduce el peso de 113,65 GB (BF16) a 46,88 GB manteniendo el resto de módulos en BF16 byte a byte idénticos al release original.

El objetivo de esta build es hacer viable el despliegue del modelo en una única GPU de 96 GB (RTX PRO 6000 Blackwell) con una ventana de contexto de 32.768 tokens y un pool de KV cache de 4.434.027 tokens, frente a los 1.331.415 que permite la versión BF16 en la misma tarjeta. La cuantización se aplica exclusivamente a los 256 expertos enrutados de cada una de las 40 capas, que almacenan pesos NVFP4 (E2M1, escala E4M3 por cada 16 valores, escala global FP32), mientras que las activaciones que entran en ellos se cuantizan a NVFP4 en tiempo de ejecución (W4A4).

La relevancia de esta ficha radica en que documenta con mediciones reales el compromiso entre ahorro de memoria, velocidad y degradación de calidad: la build logra 1.077 tok/s a concurrencia 32 frente a 700 del BF16, con una deriva de +35,61×10⁻³ nats por token y un 93,5 % de acuerdo top-1 respecto al modelo de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida: 30 capas Gated DeltaNet (linear attention) + 10 capas de sparse attention, 4-stream hyper-connections, capa MTP, encoder de visión de 27 bloques |
| Parametros totales | 56.823.261.843 (35B del modelo base + 20B de tabla n-gram + 2B de capa MTP) |
| Parametros activos | 3B (top-8 de 256 expertos enrutados + 1 experto compartido por capa) |
| Longitud de contexto | 32.768 tokens configurados en el comando de despliegue; pool KV de 4.434.027 tokens en una GPU de 96 GB |
| Tipos de cuantizacion | NVFP4 W4A4 en expertos enrutados (E2M1 con escala E4M3 por 16 valores y escala global FP32); tabla n-gram en FP8 (float8_e4m3fn); resto en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors con compressed-tensors; librería vLLM |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura híbrida de 40 capas: 30 capas de Gated DeltaNet con atención lineal y 10 capas de sparse attention. Cada capa contiene 256 expertos enrutados con enrutamiento top-8 más un experto compartido, e incorpora 4-stream hyper-connections. A esto se suman una tabla de embeddings n-gram de 20.000 millones de parámetros y una capa MTP (multi-token prediction) de 2.000 millones, además de un encoder de visión de 27 bloques que habilita la modalidad image-text-to-text.

Esta compilación concreta no reentrena el modelo: es una cuantización post-entrenamiento. Los expertos enrutados (proyecciones gate, up y down de las 40 capas) se almacenan en NVFP4 con una escala global compartida entre gate y up porque vLLM fusiona ambas proyecciones. La tabla n-gram se copia byte a byte desde Qwen4-35B-A3B-FP8, que la almacena en FP8, y el atributo `text_config.ple_embedding_dtype` se fija a `float8_e4m3fn` para que la imagen de vLLM cargue la tabla correctamente. Atención, expertos compartidos, routers, hyper-connections, capa MTP, embeddings, LM head y encoder de visión permanecen en BF16 e idénticos al release. No se dispone de información sobre el dataset de entrenamiento original ni sobre las fases de RLHF o DPO del modelo base.

## Capacidades

- Generación de texto y razonamiento con modo thinking activable, con parsers dedicados `qwen4` para razonamiento y tool calling en vLLM.
- Procesamiento multimodal image-text-to-text mediante un encoder de visión de 27 bloques.
- Tool calling y function calling, con soporte de `--enable-auto-tool-choice` y parser específico; la suite de 200 ítems de tool calling obtiene 81,9 puntos.
- Decodificación especulativa mediante MTP con 3 tokens draft, soportada en la imagen `vllm/vllm-openai:qwen4`.
- Razonamiento multi-step y comportamiento de abstención (puntuación de 65,0 en la suite de abstain).
- Capacidades multilingües: no disponible en la información proporcionada.
- Conocimiento general medido en 92,7 sobre una suite de 1.170 ítems.

## Casos de uso

- Despliegue en una única GPU de 96 GB: la build ocupa 46,88 GB y permite servir el modelo con contexto de 32.768 tokens en una RTX PRO 6000 Blackwell, algo inviable con el release BF16 si se necesita un pool KV amplio.
- Servicio de alto throughput: con 1.077 tok/s a concurrencia 32 y 148,1 tok/s en single-stream, es adecuada para APIs de generación con muchas peticiones concurrentes y presupuesto de latencia moderado.
- Asistentes con tool calling: el parser `qwen4` y `--enable-auto-tool-choice` permiten integrar el modelo en agentes que invocan funciones externas, con una puntuación de 81,9 en la suite de tool calling.
- Análisis de documentos con imagen: la modalidad image-text-to-text y el encoder de visión permiten procesar capturas, diagramas o documentos escaneados junto a texto en una misma conversación.
- Razonamiento con presupuesto de tokens controlado: el modo thinking con un budget de 16.384 tokens (usado en las mediciones) encaja en tareas de análisis que requieren cadena de razonamiento explícita.
- Abstención controlada en producción: la puntuación de 65,0 en abstain indica que el modelo rechaza responder cuando no tiene base suficiente, útil en dominios regulados donde una respuesta inventada es costosa.
- Prototipado e investigación en una sola tarjeta: al caber en una GPU consumer-profesional, facilita experimentación con modelos MoE multimodales sin clúster multi-GPU.

## Benchmarks y rendimiento

Mediciones sobre una RTX PRO 6000 Blackwell (96 GB), precisión de conocimiento sobre 1.170 ítems y tool calling sobre 200 ítems, con temperature 0.6, top_p 0.95, top_k 20, thinking activo, budget de 16.384 tokens y concurrencia 32. Throughput con 8K de entrada y 512 de salida, sin prefix cache.

| Build | Formato | Tamano | Deriva (×10⁻³ nats/token) | Acuerdo top-1 | Knowledge | Tool call | Abstain | Tok/s @1 | Tok/s @32 |
|---|---|---|---|---|---|---|---|---|---|
| Qwen4-35B-A3B BF16 (release) | BF16 | 113,65 GB | 0 (referencia) | 100 % | 92,1 | 83,1 | 66,7 | 139,0 | 700 |
| Qwen4-35B-A3B-NVFP4 (esta build) | NVFP4 W4A4 expertos, FP8 n-gram, resto BF16 | 46,88 GB | +35,61 | 93,5 % | 92,7 | 81,9 | 65,0 | 148,1 | 1.077 |
| Qwen4-35B-A3B-NVFP4A16 | NVFP4 W4A16 expertos, FP8 n-gram, resto BF16 | 46,87 GB | +20,49 | 94,5 % | 92,3 | 84,0 | 64,2 | 157,7 | 1.004 |
| Qwen4-35B-A3B-mixed-NVFP4-FP8 | FP8 W8A8 en capas 10-29, NVFP4 W4A16 en el resto | 53,98 GB | +11,37 | 95,1 % | 92,4 | 82,7 | 63,3 | 157,6 | 961 |

La deriva y el acuerdo top-1 se calculan sobre 400 trazas de razonamiento (142.894 tokens de completion), con error estándar de 2,11 por traza para esta build. El tool calling es la media de tres ejecuciones y la variación entre ejecuciones de una misma build puede llegar a 4,0 puntos en la puntuación agrupada. Knowledge es una única ejecución por build.

## Requisitos de hardware

- VRAM estimada: 46,88 GB de pesos más overhead de KV cache y activaciones; el comando de referencia usa `--gpu-memory-utilization 0.92` sobre una GPU de 96 GB.
- GPU recomendada: una RTX PRO 6000 Blackwell (96 GB) es la plataforma validada. No se ha documentado funcionamiento en GPUs consumer de 24 GB o 48 GB.
- Cabe en consumer GPU: no disponible según la información proporcionada; el tamaño de pesos (46,88 GB) excede la VRAM de las RTX 4090 (24 GB) y queda al límite de una RTX 5090 (32 GB) sin margen para KV cache.
- Despliegue: imagen `vllm/vllm-openai:qwen4` con `--trust-remote-code`, `--kv-cache-dtype nvfp4`, `--attention-config.indexer_kv_dtype fp8`, `--reasoning-parser qwen4`, `--tool-call-parser qwen4` y `--speculative-config '{"method":"mtp","num_speculative_tokens":3}'`.
- Memoria host: la imagen mantiene la tabla n-gram en memoria del host por defecto (unos 20,5 GB), lo que hay que prever en el servidor.
- Throughput medido: 148,1 tok/s en single-stream y 1.077 tok/s a concurrencia 32 en una sola tarjeta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Deriva vs BF16 | Knowledge | Tool call | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-NVFP4 (esta build) | 56,8B totales / 3B activos | 32.768 tokens configurados | +35,61×10⁻³ nats/token | 92,7 | 81,9 | Apache-2.0 | Hugging Face, 414 descargas |
| Qwen4-35B-A3B-NVFP4A16 | 56,8B totales / 3B activos | no disponible | +20,49×10⁻³ nats/token | 92,3 | 84,0 | Apache-2.0 | Hugging Face |
| Qwen4-35B-A3B-mixed-NVFP4-FP8 | 56,8B totales / 3B activos | no disponible | +11,37×10⁻³ nats/token | 92,4 | 82,7 | Apache-2.0 | Hugging Face |
| Qwen4-35B-A3B BF16 (release) | 56,8B totales / 3B activos | no disponible | 0 (referencia) | 92,1 | 83,1 | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Deriva medible respecto al BF16: +35,61×10⁻³ nats por token y 93,5 % de acuerdo top-1, lo que implica que aproximadamente 1 de cada 15 predicciones top-1 difiere del modelo de referencia.
- La cuantización W4A4 de activaciones es más agresiva que W4A16; si la fidelidad es prioritaria, la build NVFP4A16 o la mixed NVFP4/FP8 presentan menor deriva a costa de tamaño y throughput.
- Variabilidad entre ejecuciones: el tool calling puede variar hasta 4,0 puntos entre ejecuciones de la misma build, por lo que las diferencias de 1-2 puntos frente a otras builds no son concluyentes.
- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: la puntuación de abstain baja de 66,7 (BF16) a 65,0, lo que indica una ligera menor tendencia a abstenerse.
- Idiomas soportados: no disponible; no se puede verificar cobertura multilingüe.
- Requiere la imagen de vLLM específica `qwen4` y `--trust-remote-code`; no es desplegable con llama.cpp, Ollama o TGI según la información disponible.
- La tabla n-gram reside en memoria host por defecto (unos 20,5 GB), lo que condiciona el dimensionamiento del servidor.
- Licencia Apache-2.0 heredada del modelo base, sin restricciones comerciales adicionales documentadas en esta build.

## Enlaces

- Hugging Face: https://huggingface.co/primitive-ai/Qwen4-35B-A3B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Release FP8 del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Build NVFP4A16: https://huggingface.co/primitive-ai/Qwen4-35B-A3B-NVFP4A16
- Build mixed NVFP4/FP8: https://huggingface.co/primitive-ai/Qwen4-35B-A3B-mixed-NVFP4-FP8
- Web del autor: https://primitive.com
