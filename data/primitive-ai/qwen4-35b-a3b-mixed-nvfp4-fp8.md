# primitive-ai/Qwen4-35B-A3B-mixed-NVFP4-FP8

## Resumen

Qwen4-35B-A3B-mixed-NVFP4-FP8 es una compilacion cuantizada del modelo Qwen4-35B-A3B de Qwen, publicada por primitive-ai. Se trata de un modelo de arquitectura MoE (mixture of experts) con 35.000 millones de parametros totales y 3.000 millones activos, disenado para tareas multimodales de imagen-texto a texto. La compilacion reduce el peso del checkpoint de 113,65 GB en BF16 a 53,98 GB mediante una mezcla de formatos: expertos enrutados en FP8 (capas 10-29) y NVFP4 (capas 0-9 y 30-39), manteniendo el resto de modulos en BF16.

La relevancia de esta version radica en que permite servir el modelo en una sola GPU de 96 GB (RTX PRO 6000 Blackwell) con una ventana de 32.768 tokens y una deriva de solo +11,37e-3 nats por token respecto al BF16 original, con una tasa de acuerdo top-1 del 95,1%. Ademas, mejora el throughput hasta 961 tok/s a concurrencia 32 y 157,6 tok/s en un solo flujo, frente a los 700 y 139,0 tok/s del BF16.

El modelo base incorpora 40 capas (30 de atencion lineal Gated DeltaNet y 10 de atencion dispersa), 256 expertos enrutados por capa con top-8, un experto compartido por capa, hiper-conexiones de 4 flujos, una tabla de embeddings n-gram de 20.000 millones de parametros y un codificador de vision de 27 bloques. Esta compilacion resulta adecuada para despliegues en produccion con vLLM donde el espacio de VRAM es limitado pero se requiere fidelidad cercana al BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer hibrido: 30 capas Gated DeltaNet (atencion lineal) + 10 capas de atencion dispersa; 256 expertos enrutados (top-8) + 1 compartido por capa; hiper-conexiones de 4 flujos; capa MTP; codificador de vision de 27 bloques |
| Parametros totales | 48.770.198.163 (segun safetensors); el modelo base declara 35B + 20B de tabla n-gram + 2B de capa MTP |
| Parametros activos | 3B (modelo base) |
| Longitud de contexto | 32.768 tokens en la configuracion de servicio medida |
| Tipos de cuantizacion | Mixta: FP8 W8A8 (expertos enrutados capas 10-29, escalas por canal, activaciones FP8 dinamicas por token); NVFP4 W4A16 (expertos enrutados capas 0-9 y 30-39, E2M1 con escala E4M3 por 16 valores y escala global FP32, activaciones BF16); tabla n-gram en FP8; resto BF16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE hibrida con 40 capas: 30 capas de atencion lineal Gated DeltaNet y 10 capas de atencion dispersa. Cada capa contiene 256 expertos enrutados con seleccion top-8 y un experto compartido. Incorpora hiper-conexiones de 4 flujos, una capa MTP (multi-token prediction) de 2.000 millones de parametros, una tabla de embeddings n-gram de 20.000 millones de parametros y un codificador de vision de 27 bloques para entrada imagen-texto.

Esta compilacion concreta no entrena el modelo: cuantiza los pesos del release original. Los expertos enrutados de las capas 10-29 se almacenan en FP8 con escalas por canal y activaciones FP8 dinamicas por token; los de las capas 0-9 y 30-39 se almacenan en NVFP4 con activaciones BF16. La tabla de embeddings n-gram se copia byte a byte desde Qwen4-35B-A3B-FP8 (en FP8). El resto de modulos (atencion, expertos compartidos, routers, hiper-conexiones, capa MTP, embeddings, LM head y codificador de vision) permanecen en BF16 e identicos al release. El checkpoint usa el formato compressed-tensors. No se dispone de informacion sobre el dataset de entrenamiento del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento con modo thinking activable (parser `qwen4` en vLLM).
- Procesamiento multimodal imagen-texto a texto mediante codificador de vision de 27 bloques.
- Tool calling y function calling con parser dedicado y auto-seleccion de herramientas.
- Razonamiento multi-paso y agentes, con soporte de decodificacion especulativa MTP (3 tokens draft).
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Generacion de codigo y matematicas: no se detalla en la informacion disponible, aunque la suite de conocimiento y la de tool calling sugieren competencia general.
- Servicio en vLLM con cache KV en NVFP4 y cache del indexer en FP8.

## Casos de uso

- Atencion al cliente automatizada: con 32.768 tokens de contexto y tool calling, el modelo puede gestionar conversaciones multi-turno, consultar sistemas externos y mantener el hilo sin perder informacion previa.
- Asistentes con vision: al ser image-text-to-text, puede procesar capturas, documentos escaneados o imagenes junto con texto para tareas de extraccion y respuesta.
- Agentes multi-paso en produccion: la capa MTP con 3 tokens especulativos y el parser de tool calls permiten pipelines agenticos con latencia reducida en una sola GPU de 96 GB.
- Razonamiento con thinking mode: util para tareas que requieren cadena de razonamiento verificable, con presupuesto de 16.384 tokens y temperatura recomendada de 1.0.
- Despliegue en hardware limitado: al ocupar 53,98 GB, cabe en una RTX PRO 6000 Blackwell de 96 GB dejando espacio para cache KV de hasta 3.933.884 tokens con ventana de 32.768.
- Sustitucion de BF16 en inferencia de alta concurrencia: con 961 tok/s a concurrencia 32, es adecuado para servicios con muchas peticiones simultaneas donde el BF16 no cabria o rendiria menos.
- Evaluacion de fidelidad de cuantizacion: util como referencia para comparar deriva y acuerdo top-1 frente a otras compilaciones (NVFP4, NVFP4A16) del mismo modelo base.

## Benchmarks y rendimiento

Mediciones sobre una RTX PRO 6000 Blackwell (96 GB), 8K entrada / 512 salida, sin prefix cache, dos semillas por celda. Precision de la suite de conocimiento (1.170 items) y tool calling (200 items) a temperatura 0.6, top_p 0.95, top_k 20, thinking activo, presupuesto 16.384 tokens y concurrencia 32.

| Build | Formato | Tamano | Deriva (x10-3 nats/token) | Acuerdo top-1 | Conocimiento | Tool call | Abstain | Finished | tok/s @1 | tok/s @32 |
|---|---|---|---|---|---|---|---|---|---|---|
| Qwen4-35B-A3B BF16 | BF16 | 113,65 GB | 0 (referencia) | 100% | 92,1 | 83,1 | 66,7 | 99,6% | 139,0 | 700 |
| NVFP4 | NVFP4 W4A4 expertos, tabla n-gram FP8, resto BF16 | 46,88 GB | +35,61 | 93,5% | 92,7 | 81,9 | 65,0 | 99,6% | 148,1 | 1.077 |
| NVFP4A16 | NVFP4 W4A16 expertos, tabla n-gram FP8, resto BF16 | 46,87 GB | +20,49 | 94,5% | 92,3 | 84,0 | 64,2 | 99,7% | 157,7 | 1.004 |
| Este repo | FP8 W8A8 capas 10-29, NVFP4 W4A16 resto, tabla n-gram FP8 | 53,98 GB | +11,37 | 95,1% | 92,4 | 82,7 | 63,3 | 99,8% | 157,6 | 961 |

La deriva y el acuerdo se calculan sobre 400 trazas (142.894 tokens de completado); el error estandar por traza es 1,32 para esta compilacion. El tool calling es la media de tres ejecuciones (variacion de hasta 4,0 puntos entre ejecuciones). El conocimiento es una ejecucion por build.

## Requisitos de hardware

- VRAM estimada: 53,98 GB de pesos; en una GPU de 96 GB con ventana de 32.768 tokens la cache KV admite 3.933.884 tokens.
- GPU recomendada: RTX PRO 6000 Blackwell (96 GB) validada; el BF16 de referencia tambien cabe en la misma tarjeta.
- GPU de consumo: no disponible; el tamano de 54 GB excede la VRAM de tarjetas consumer habituales (RTX 4090 de 24 GB, RTX 5090 de 32 GB), por lo que no cabe en una sola consumer GPU.
- Despliegue: imagen `vllm/vllm-openai:qwen4` con `--trust-remote-code`, `--max-model-len 32768`, `--max-num-seqs 64`, `--gpu-memory-utilization 0.92`, `--kv-cache-dtype nvfp4`, `--attention-config.indexer_kv_dtype fp8`, parsers `qwen4` y configuracion especulativa MTP con 3 tokens.
- La imagen mantiene la tabla n-gram en memoria host por defecto (unos 20,5 GB).
- Throughput medido: 157,6 tok/s en un flujo y 961 tok/s a concurrencia 32 en una RTX PRO 6000 Blackwell.
- Parametros de muestreo recomendados: thinking activo con temperatura 1.0, top_p 0.95, top_k 20; thinking desactivado con temperatura 0.7, top_p 0.8, top_k 20, presence_penalty 1.5.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Deriva vs BF16 | Conocimiento | Tool call | Licencia | Tamano |
|---|---|---|---|---|---|---|---|
| Este repo (mixed NVFP4-FP8) | 35B totales / 3B activos | 32.768 | +11,37e-3 | 92,4 | 82,7 | apache-2.0 | 53,98 GB |
| primitive-ai/Qwen4-35B-A3B-NVFP4 | 35B / 3B | 32.768 | +35,61e-3 | 92,7 | 81,9 | apache-2.0 | 46,88 GB |
| primitive-ai/Qwen4-35B-A3B-NVFP4A16 | 35B / 3B | 32.768 | +20,49e-3 | 92,3 | 84,0 | apache-2.0 | 46,87 GB |
| Qwen/Qwen4-35B-A3B (BF16) | 35B / 3B | 32.768 | 0 (referencia) | 92,1 | 83,1 | apache-2.0 | 113,65 GB |

## Limitaciones y advertencias

- La cuantizacion introduce deriva de +11,37e-3 nats por token respecto al BF16 y un acuerdo top-1 del 95,1%, es decir, un 4,9% de discrepancias en el siguiente token mas probable.
- La puntuacion de abstain (63,3) es inferior a la del BF16 (66,7), lo que sugiere mayor tendencia a responder en casos donde deberia abstenerse.
- El tool calling muestra variacion de hasta 4,0 puntos entre ejecuciones de la misma compilacion; no debe interpretarse una unica medida como definitiva.
- La tabla n-gram de 20.000 millones de parametros se mantiene en memoria host por defecto (unos 20,5 GB), lo que exige RAM adicional al margen de la VRAM.
- Requiere la imagen especifica `vllm/vllm-openai:qwen4` y `--trust-remote-code`; no es compatible con despliegues vLLM genericos sin soporte de compressed-tensors y NVFP4.
- No cabe en GPUs consumer de 24-32 GB; el despliegue esta limitado a GPUs de 96 GB o configuraciones multi-GPU.
- No se dispone de informacion sobre sesgos, composicion del dataset de entrenamiento ni idiomas soportados del modelo base.
- Licencia apache-2.0 permite uso comercial, pero debe verificarse el cumplimiento de la licencia del modelo base Qwen4-35B-A3B.

## Enlaces

- Hugging Face: https://huggingface.co/primitive-ai/Qwen4-35B-A3B-mixed-NVFP4-FP8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Version FP8 del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Compilacion NVFP4: https://huggingface.co/primitive-ai/Qwen4-35B-A3B-NVFP4
- Compilacion NVFP4A16: https://huggingface.co/primitive-ai/Qwen4-35B-A3B-NVFP4A16
- Web del autor: https://primitive.com
