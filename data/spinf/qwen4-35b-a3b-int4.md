# Spinf/qwen4-35b-a3b-int4

## Resumen
Spinf/qwen4-35b-a3b-int4 es una copia cuantizada del modelo Qwen4-35B-A3B (arquitectura MoE con 35.000 millones de parametros totales y 3.000 millones activos segun la nomenclatura del modelo base), preparada por Spinf para inferencia de decisiones: una lectura de entrada y cientos de preguntas puntuadas a partir de sus log-probabilidades. La cuantizacion aplica GPTQ int4 (grupo 64, simetrico, sin act-order) unicamente a los 256 expertos enrutados por capa, mantiene en int8 (grupo 128) las proyecciones densas (gated delta-net, atencion dispersa, experto compartido) y la tabla de embeddings n-gram (PLE) en fp8 e4m3 con una escala global.

El resultado ocupa unos 45 GB en disco (24 GB de transformador y 20,5 GB de tabla) frente a los 111 GB de la version bf16 original, de modo que el transformador cabe en una GPU de 24 GB y la tabla reside en RAM del host. Es relevante porque conserva la via densa en 8 bits, donde las copias publicas todo-int4 pierden unos tres puntos en benchmarks de decision, y ofrece un camino de servicio compatible con vLLM y con spinf-serve con decodificacion invariante a batch.

La copia se distribuye bajo licencia Apache 2.0, igual que el modelo original, y conserva el tokenizer, la plantilla de chat, la torre de vision en bf16 y la cabeza MTP (tambien bf16) sin cambios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion dispersa y gated delta-net (según model card); 256 expertos enrutados por capa y experto compartido |
| Parametros totales | No disponible como cifra desglosada en la informacion; la nomenclatura del modelo indica 35B totales (el recuento de parametros del repo no esta verificado) |
| Parametros activos | No disponible como cifra desglosada; la nomenclatura indica A3B (~3B activos) |
| Longitud de contexto | No disponible en la model card; el comando de ejemplo de vLLM usa --max-model-len 12288 |
| Tipos de cuantizacion | Expertos enrutados: GPTQ int4 (grupo 64, simetrico, sin act-order); proyecciones densas: int8 (grupo 128); tabla n-gram PLE: fp8 e4m3 con escala global; torre de vision y cabecera MTP en bf16 |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers; compatible con vLLM y spinf-serve) |

## Arquitectura y entrenamiento
El modelo base Qwen4-35B-A3B es un MoE con 256 expertos enrutados por capa, proyecciones densas de tipo gated delta-net, atencion dispersa y un experto compartido. La model card de esta copia menciona ademas conexiones hiper (hyper-connections) y una tabla de embeddings n-gram (PLE) de 160 millones de filas, asi como una cabeza MTP (multi-token prediction) conservada en bf16. La cuantizacion se realizo sobre la revision c93e56b88723044caa5fb44d752795e41f7a0cc8 el 22 de diciembre de 2026 en una H100 con GPTQModel 7.15.0 (transformers 5.27.1, torch 2.16.0), semilla 20261221, en unas 6 horas.

La calibracion empleo 512 muestras (518.000 tokens), 136 de ellas prompts de decision con encuadre de chat; GPTQ clasico sin tecnicas de compensacion de error, con respaldo round-to-nearest para los expertos que vieron menos de 256 tokens enrutados (1,4 %). La perdida de reconstruccion GPTQ tiene mediana de 4,7e-05 por matriz de experto y 2,6e-07 para atencion. La tabla PLE se paso a fp8 e4m3 con una unica escala global (vLLM la lee con `text_config.ple_embedding_dtype = "float8_e4m3fn"`), reduciendo su huella de 41 GB a 20,5 GB fijados en memoria. Los artefactos de procedencia (`spinf_quantize.json`, `quant_log.csv` con 30.970 filas, `recipe.yaml`) estan en el repositorio.

## Capacidades
- Generacion de texto y conversacion multi-turno en formato chat con encuadre Qwen4.
- Puntuacion de decisiones por log-probabilidades: lectura unica de la entrada y evaluacion de cientos de opciones.
- Modalidad imagen y video: el pipeline es image-text-to-text y la torre de vision se mantiene en bf16.
- Modo base y modo asistente: fuera del encuadre de chat (sin tokens especiales) el modelo continua texto como el modelo base; dentro del encuadre responde como asistente, con log-probabilidades distintas para las mismas palabras.
- Razonamiento y capacidades generales del modelo base (no se detallan de forma especifica en la informacion disponible).
- Compatibilidad con vLLM (imagen `vllm/vllm-openai:qwen4`) y con spinf-serve 0.1.9 o posterior.
- En spinf-serve: opciones de puntuacion (`scoring.frame`: `auto`, `chat`, `none`), slots de extraccion, generacion con decodificacion invariante al batch y arranque con `--no-media` y `--token-budget`.

## Casos de uso
- Puntuacion de decisiones a gran escala: una lectura de entrada y cientos de preguntas evaluadas por log-probabilidad, con prompts sin etiquetas y encuadre Qwen4, ideal para tareas de eleccion multiple y evaluacion comparativa.
- Clasificacion y evaluacion de calidad de texto: uso de log-probabilidades (verificacion factual, NLI, empatia en respuesta, fidelidad a contexto) tal como demuestran los resultados en los once conjuntos publicados.
- Servicio en una unica GPU de 24 GB: despliegue en una RTX 4090 con el transformador en VRAM y la tabla PLE en RAM, aprovechando el ahorro de 111 GB a 45 GB frente a bf16.
- Arranque rapido de inferencia con vLLM: `vllm serve` con `--max-model-len 12288`, `--max-num-seqs 16`, `--max-num-batched-tokens 1024` y `--gpu-memory-utilization 0.98`, adecuado cuando ya se dispone de un entorno vLLM con soporte Qwen4.
- Evaluacion con prefijos compartidos: el modo de decision con cache de prefijos alcanza unos 48.000 tokens de prompt por segundo, util para bancos de preguntas repetidas con contextos comunes.
- Procesamiento con imagenes y video: el pipeline image-text-to-text permite alimentar contenido visual a las mismas tareas de decision o generacion (con la torre de vision en bf16).
- Extraccion estructurada: los slots de extraccion de spinf-serve permiten convertir la lectura del modelo en campos estructurados para pipelines documentales.

## Benchmarks y rendimiento
La model card reporta la media en once benchmarks publicos de decision (20.000 items de test, prompts sin etiquetas, log-probabilidades exactas en vLLM con el encuadre de chat Qwen4):

| Benchmark | Resultado |
|---|---|
| judgebench | 77,71 |
| circa | 77,60 |
| winogrande | 83,35 |
| fpb | 73,40 |
| bbh | 67,23 |
| jevbench | 80,18 |
| tabfact | 84,58 |
| contractnli | 81,30 |
| belebele | 96,67 |
| truthfulqa | 81,79 |
| ragtruth | 76,07 |
| Media | 79,99 |

Comparativas declaradas en la model card: 80,28 para la version bf16/FP8 servida en H100, 77,04 para una copia GPTQ publica todo-int4, y 79,89 con la tabla PLE en bf16 (diferencia dentro del ruido). Las perdidas frente a FP8 se concentran en fpb (-2,6) y ragtruth (-2,3). No se reportan resultados de benchmarks convencionales como MMLU, HumanEval o GSM8K en la informacion disponible. Rendimiento medido: 21-23k tokens/s de prompt en vLLM sobre una RTX 4090 con cache de prefijos; con spinf-serve en la misma tarjeta, unos 21,7k tokens/s (48k con prefijos compartidos) y una media de 80,54 en los once conjuntos.

## Requisitos de hardware
- Huella en disco: 45,0 GB (24 GB de transformador y 20,5 GB de tabla PLE).
- VRAM: el transformador cuantizado esta disenado para caber en una GPU de 24 GB; la tabla n-gram en fp8 (20,5 GB fijados) reside en RAM del host.
- GPU recomendadas: RTX 4090 (mediciones reportadas en esta tarjeta); H100 para la cuantizacion y como referencia de la version FP8.
- Opciones de despliegue: vLLM (build con soporte Qwen4) o spinf-serve 0.1.9 o posterior; este ultimo exige una GPU de 24 GB y aplica kernels propios (puntos int32 exactos sobre int4, int8 con escala por bloques).
- Comando de ejemplo con vLLM: `vllm serve Spinf/qwen4-35b-a3b-int4 --served-model-name qwen4-35b-a3b-int4 --max-model-len 12288 --max-num-seqs 16 --max-num-batched-tokens 1024 --gpu-memory-utilization 0.98`.
- Comando de ejemplo con spinf-serve: `spinf-serve serve spinf/qwen4-35b-a3b-int4 --token-budget 8192 --no-media`.
- Throughput estimado: 21-23k tokens/s de prompt con cache de prefijos en RTX 4090 (vLLM); 21,7k tokens/s en prompts de decision y 48k con prefijos compartidos en spinf-serve, 1,5x la tasa de computo de vLLM en la misma tarjeta.

## Comparativa con modelos similares

| Modelo | Formato/cuantizacion | Media en los once conjuntos de decision | Licencia | Notas |
|---|---|---|---|---|
| Spinf/qwen4-35b-a3b-int4 | MoE: expertos GPTQ int4, denso int8, tabla PLE fp8 | 79,99 | Apache 2.0 | 45 GB en disco; transformador en 24 GB |
| Qwen/Qwen4-35B-A3B (bf16/FP8) | bf16 / FP8 | 80,28 (H100) | Apache 2.0 | 111 GB en bf16; modelo base de referencia |
| Copia GPTQ publica todo-int4 | Todos los pesos en int4 | 77,04 | No disponible | Cuantiza tambien atencion y expertos compartidos |
| Spinf/qwen4-35b-a3b-int4 con tabla PLE en bf16 | Mixta, tabla en bf16 | 79,89 | Apache 2.0 | Diferencia dentro del ruido frente a la version fp8 |

No se dispone de comparaciones con otros modelos de la misma categoria o tamano en la informacion proporcionada.

## Limitaciones y advertencias
- La precision int4 en los expertos enrutados penaliza tareas concretas: la model card senala perdidas de -2,6 en fpb y -2,3 en ragtruth frente a FP8.
- El 1,4 % de las matrices de experto cayeron a round-to-nearest por falta de tokens de calibracion, lo que puede introducir mayor degradacion en esos casos.
- Doble modo de lectura: dentro y fuera del encuadre de chat el modelo da log-probabilidades distintas a las mismas palabras; es imprescindible fijar `scoring.frame` de forma coherente o los resultados no son comparables.
- Diferencia frente a la version original de entorno a un punto de media en los benchmarks de decision; no se han evaluado aqui benchmarks generales (MMLU, HumanEval, GSM8K).
- Idiomas soportados no declarados en la model card; la evaluacion multilingue se limita a belebele (96,67).
- Licencia Apache 2.0 con enlace a license_link, sin restricciones comerciales adicionales indicadas.
- Requiere vLLM con soporte Qwen4 o spinf-serve 0.1.9 o posterior; versiones anteriores de spinf-serve presentan problemas descritos (0.1.6 exige el encuadre en la peticion, 0.1.7 tokeniza los tokens especiales como texto).
- La tabla PLE en fp8 ocupa 20,5 GB de RAM del host; el despliegue necesita memoria host suficiente ademas de la VRAM.
- No es un fine-tune: tokenizer, plantilla de chat y cabeza MTP son los originales (MTP en bf16).

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Spinf/qwen4-35b-a3b-int4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio spinf-serve: https://github.com/spinfinc/spinf-serve
- Documento de mediciones de esta copia: https://github.com/spinfinc/spinf-serve/blob/main/docs/qwen4-35b-a3b.md
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
