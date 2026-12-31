# netprojects/nemotron-dory1.0-4b-mlx-bf16

## Resumen

Nemotron-Labs Dory 1.0 4B es un modelo de razonamiento de NVIDIA de 4.000 millones de parámetros con una arquitectura poco habitual: un bloque de capas compartido que se ejecuta entre 1 y 4 veces (2 por defecto), de modo que un mismo conjunto de pesos ofrece un dial entre velocidad y precisión. Esta ficha corresponde a la conversión a bf16 en formato MLX publicada por NetProjects (Internet Projects Ltd), no afiliada a NVIDIA, pensada para ejecución en Apple Silicon.

La relevancia de la ficha es de tipo práctico: permite ejecutar un modelo de razonamiento de 4B completamente en local sobre un Mac, con memoria de pico medida de 8,2 GB con prompt corto y 12,6 GB con prompts de hasta 32K tokens. El repo ocupa 8,0 GB y se distribuye sin cuantizar (bf16), con alternativas de 8 bits (4,2 GB) y NVFP4 (2,6 GB) del mismo autor.

No hay datos del entrenamiento original de NVIDIA en la información disponible; las cifras de calidad procedentes de la model card se limitan a perplejidad, acuerdo top-1 y KL frente a implementaciones de referencia, más mediciones de velocidad en un MacBook Pro con M5 Max y 128 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bloque de capas compartido ejecutado en bucle (looped language model), 1 a 4 pasadas, 2 por defecto; pesos con layout fusionado (QKV+gate y MLP gate+up) |
| Parametros totales | 4B (según el nombre del modelo; el recuento de parámetros no está verificado) |
| Parametros activos | No disponible (no es MoE; se desconoce cuántos parámetros participan por token) |
| Longitud de contexto | No disponible de forma explícita; la model card indica verificación con prompts de hasta 24K tokens y benchmarks con prompts de 32K |
| Tipos de cuantizacion | bf16 en esta build (sin cuantizar); el mismo autor publica builds de 8 bits y NVFP4 4 bits |
| Idiomas soportados | Inglés (en) |
| Licencia | openmdw-1.1 (etiqueta "other", fichero LICENSE) |
| Formato de pesos | safetensors (librería MLX; layout fusionado) |

## Arquitectura y entrenamiento

El modelo pertenece a la familia de "looped language models": en lugar de apilar decenas de capas distintas, emplea un bloque compartido que se aplica repetidamente, entre una y cuatro veces, con dos como valor recomendado. La conversión de NetProjects mantiene ese mecanismo y añade soporte mediante el paquete `dory-mlx`, que registra la arquitectura `dory` en MLX. Además, los pesos se reorganizan en un layout fusionado —query, key, value y gate en una sola matriz, y gate y up del MLP en otra— para acelerar la decodificación.

Los datos de entrenamiento de NVIDIA (tokens, composición del corpus, uso de RLHF o DPO) no están disponibles en la información proporcionada. La build de NetProjects no reentrena: es una conversión de precisión, validada contra una implementación independiente en PyTorch fp32 con acuerdo top-1 del 100 % y divergencia KL de 0,001 a 0,003 en 55 tokens con 2 loops. También se verificaron la coherencia de las cachés de ventana deslizante (acuerdo top-1 de al menos 98,7 %, KL máximo de 0,0006) y la degradación por bucle mediante perplejidad en WikiText-2 (12,17 con 1 loop, 11,76 con 2 y 11,69 con 4).

## Capacidades

- Generación de texto en inglés con cadena de razonamiento previa a la respuesta (uso de etiquetas think).
- Razonamiento aritmético básico y problemas de lógica; la model card muestra ejemplos como `17 * 23`.
- Mecanismo de "dial" de profundidad: más bucles reducen la perplejidad a costa de velocidad (amp / 1 a 4).
- Conversación multi-turno (pipeline `text-generation`, etiqueta `conversational`).
- Ejecución en Apple Silicon a través de MLX y de `dory-mlx`.
- Decodificación con cachés de ventana deslizante y prefill por bloques.
- Generación por lotes mediante el soporte propuesto para MLX-LM (PR 1988).
- No se documentan tool calling, function calling, uso de agentes, visión, audio ni capacidades multilingües más allá del inglés.

## Casos de uso

- Asistente de razonamiento local en macOS: la build bf16 cabe en un Mac de 16 GB o más, permitiendo respuestas razonadas mediante etiquetas think sin depender de la nube.
- Procesamiento de documentos largos con extracción razonada, hasta 24K-32K tokens, aprovechando la memoria de pico medida de 12,6 GB con anticipos de 32K y una velocidad de lectura de 2.161 a 3.270 tokens/s (según los bucles).
- Priorización de calidad frente a latencia en pipelines offline: con 4 loops se obtiene la perplejidad más baja (11,69 en WikiText-2) para tareas sin requisito de tiempo real.
- Ajuste de presupuesto de inferencia en producción: el dial de loops permite moderar el coste entre 1 loop (58 tokens/s & short prompt) y 4 loops (23 tokens/s) sin cambiar de modelo.
- Servicio concurrente en local con MLX-LM: con el soporte propuesto (PR 1988), aproximadamente 200 tokens/s agregados con 4 peticiones y 450 tokens/s con 16 (build de 8 bits, 2 loops).
- Prototipado de investigación sobre modelos en bucle: la arquitectura permite estudiar el efecto del número de repeticiones en la calidad y la latencia con un único checkpoint.
- Evaluación y fine-tuning ligero en Apple Silicon como alternativa a GPU CUDA, con fichero de conversión (`scripts/convert.py`) para reconstruir los pesos desde el original de NVIDIA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible para MMLU, HumanEval, GSM8K ni similares. Las métricas publicadas son de validación numérica y de eficiencia:

| Metrica | Resultado |
|---|---|
| Acuerdo top-1 frente a PyTorch fp32 (2 loops, 55 tokens) | 100 % |
| Divergencia KL frente a PyTorch fp32 | 0,001 a 0,003 |
| Acuerdo top-1 de la build 8 bits frente a esta bf16 | 98 % (KL 0,003) |
| Perplejidad WikiText-2, primeros 64K tokens, ventanas de 1.024 | 12,17 (1 loop) / 11,76 (2) / 11,69 (4) |
| Acuerdo top-1 de cachés de ventana deslizante (ventana 64) | ≥ 98,7 % (KL ≤ 0,0006) |

Rendimiento en MacBook Pro M5 Max (128 GB), bf16, mediciones del 20 de octubre de 2026:

| Loops | Generación, prompt corto | Generación tras prompt de 32K | Lectura de prompt de 32K | Memoria de pico, 32K |
|---|---|---|---|---|
| 1 | 58 tokens/s | 55 tokens/s | 3.270 tokens/s (10 s) | 11,3 GB |
| 2 | 39 tokens/s | 36 tokens/s | 2.180 tokens/s (15 s) | 12,6 GB |
| 4 | 23 tokens/s | 22 tokens/s | 1.270 tokens/s (26 s) | 15,1 GB |

Con MLX-LM (commit 208065f, 23 de octubre de 2026, bf16, 2 loops, decodificación voraz, límite de caché MLX de 1 GiB): 25 → 512 tokens a 308 tokens/s de lectura, 39,0 tokens/s de generación y 8,2 GB de pico; 32.768 → 192 tokens a 2.161 tokens/s de lectura, 36,0 tokens/s de generación y 12,6 GB de pico.

## Requisitos de hardware

- VRAM/ memoria unificada estimada: 8,2 GB de pico con prompt de 25 tokens y 12,6 GB con prompts de 4.096 a 32.768 tokens (bf16, 2 loops); hasta 15,1 GB con 4 loops y prompt de 32K.
- Hardware objetivo declarado: Apple Silicon; probado en un MacBook Pro M5 Max con 128 GB.
- Encaje por memoria según el propio autor: Mac de 8 GB con la build de 8 bits (4,2 GB) o la NVFP4 (2,6 GB); Mac de 16 GB o más para esta build bf16 de 8,0 GB.
- No hay datos de requisitos en GPU NVIDIA/AMD ni de soporte CUDA; el formato MLX es específico de Apple Silicon.
- Opciones de despliegue: paquete `dory-mlx` (CLI y API Python), y MLX-LM con el soporte propuesto en el PR 1988 del repositorio ml-explore/mlx-lm.
- Latencia y throughput medidos: entre 23 y 58 tokens/s de generación según bucles; lectura de prompts de 32K entre 1.270 y 3.270 tokens/s; agregado de aproximadamente 200 tokens/s con 4 peticiones y 450 tokens/s con 16 (8 bits, 2 loops, batched).
- La cuantización a 8 bits reduce el tamaño a la mitad con KL 0,003 y 98 % de acuerdo top-1; la NVFP4 es 1,4 veces más rápida que la de 8 bits según el autor.

## Comparativa con modelos similares

No hay datos de benchmarks del modelo original de NVIDIA ni de alternativas en la información disponible, por lo que la comparación se limita a las variantes publicadas por el mismo autor:

| Modelo | Precisión | Tamano | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Nemotron-Dory-1.0-4B-MLX-bf16 (esta ficha) | bf16 | 8,0 GB | Verificado hasta 24K; mediciones a 32K | 36-58 tokens/s; PPL WikiText-2 11,76 (2 loops) | openmdw-1.1 | Hugging Face (145 descargas) |
| Nemotron-Dory-1.0-4B-MLX-8bit | 8 bits | 4,2 GB | No disponible | PPL 11,77 (2 loops); KL 0,003 frente a bf16 | openmdw-1.1 | Hugging Face |
| Nemotron-Dory-1.0-4B-MLX-nvfp4 | 4 bits (NVFP4) | 2,6 GB | No disponible | Aprox. 1,4x más rápido que 8 bits; misma perplejidad que bf16 según el autor | openmdw-1.1 | Hugging Face |
| NVIDIA-Nemotron-Labs-Dory1.0-4B-BF16 | bf16 | No disponible | No disponible | No disponible | No disponible | Hugging Face (original de NVIDIA) |

## Limitaciones y advertencias

- Solo inglés: el modelo no está evaluado ni documentado en castellano ni en otros idiomas.
- Las respuestas incluyen la cadena de razonamiento completa (etiquetas think), por lo que son más largas y consumen más tokens de salida que las de un modelo de chat convencional.
- No hay resultados publicados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; la evaluación de calidad es indirecta y se limita a perplejidad.
- El recuento de parámetros de 4B no está verificado y no debe usarse para inferir el tamaño de los pesos.
- La licencia openmdw-1.1 debe revisarse antes de uso comercial; la build está publicada por NetProjects, sin afiliación con NVIDIA, por lo que los términos del modelo original pueden aplicar en cascada.
- Restricción de plataforma: al ser pesos MLX, la ejecución sin conversión adicional queda limitada a Apple Silicon; no se documenta despliegue en CUDA, vLLM, TGI o llama.cpp.
- Verificación de contexto: probado con prompts de hasta 24K tokens; las mediciones a 32K son de rendimiento, no de calidad.
- Dependencia de un paquete de terceros (dory-mlx) y de un PR no fusionado de MLX-LM (PR 1988) para el uso con esa librería.
- La variación entre ejecuciones se declara en torno al 2 %, y el límite de caché de 1 GiB de MLX reduce un 5-7 % la velocidad de lectura de prompt.
- Riesgo de alucinación no cuantificado; el modelo es de 4B y su precisión fáctica no está documentada.

## Enlaces

- Hugging Face (esta build): https://huggingface.co/netprojects/Nemotron-Dory-1.0-4B-MLX-bf16
- Modelo base de NVIDIA: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory1.0-4B-BF16
- Build NVFP4 4 bits: https://huggingface.co/netprojects/Nemotron-Dory-1.0-4B-MLX-nvfp4
- Build de 8 bits: https://huggingface.co/netprojects/Nemotron-Dory-1.0-4B-MLX-8bit
- Repositorio dory-mlx: https://github.com/internet-projects/dory-mlx
- MLX: https://github.com/ml-explore/mlx
- PR de MLX-LM con soporte Dory: https://github.com/ml-explore/mlx-lm/pull/1988
- Organización NetProjects en Hugging Face: https://huggingface.co/netprojects
- Artículo relacionado (H2O-Lightning-4B en Apple Silicon): https://netprojects.com/insights/h2o-lightning-4b-on-apple-si
