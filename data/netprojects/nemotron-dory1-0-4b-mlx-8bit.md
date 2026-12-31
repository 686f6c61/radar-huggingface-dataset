# netprojects/nemotron-dory1.0-4b-mlx-8bit

## Resumen

Dory 1.0 4B es un modelo de razonamiento de NVIDIA Labs basado en una arquitectura "looped" (bloques compartidos que se ejecutan varias veces). Esta ficha cubre la conversión a 8 bits en formato MLX para Apple Silicon, publicada por NetProjects (Internet Projects Ltd) el 17 de octubre de 2026, a partir del checkpoint original en BF16 de NVIDIA. El modelo tiene 4.000 millones de parámetros, idioma inglés y una característica diferencial: un "dial" de 1 a 4 pasadas sobre las mismas capas (2 por defecto) que permite intercambiar velocidad por precisión sin cambiar de pesos.

Es relevante porque demuestra cómo un modelo razonador de 4B puede ejecutarse íntegramente en un Mac con 8 GB de memoria unificada, algo impracticable con modelos de razonamiento de tamaño similar en formato BF16. El repo pesa 4,2 GB y se ejecuta con la librería MLX a través del paquete `dory-mlx`. La versión publicada obtiene una perplejidad en WikiText-2 de 11,77 (con 2 pasadas) frente a 11,76 del build BF16, con una coincidencia top-1 del 98 % y KL 0,003 respecto a BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer "looped" (bloques de capas compartidos, ejecutados 1 a 4 veces; 2 por defecto) |
| Parametros totales | 4B (según el nombre del repo; el recuento de parámetros no está verificado) |
| Parametros activos | No es MoE; no disponible |
| Longitud de contexto | No disponible de forma explícita; verificado con prompts de hasta 24K tokens y probado hasta 32K tokens |
| Tipos de cuantizacion | 8 bits, cuantización afín con group size 64 (existe también un build NVFP4 de 4 bits) |
| Idiomas soportados | Inglés |
| Licencia | OpenMDW-1.1 (etiquetada como "other") |
| Formato de pesos | safetensors MLX (layout fusionado: QKV+gate y MLP gate+up en matrices únicas) |

## Arquitectura y entrenamiento

Dory es un modelo de lenguaje de tipo transformer con una innovación estructural: en lugar de apilar decenas de capas distintas, utiliza un bloque compartido que se aplica entre 1 y 4 veces por token. Esto significa que los mismos pesos se reutilizan en varias pasadas, de modo que el número efectivo de pasadas actúa como un parámetro de inferencia que ajusta la relación velocidad/precisión. Los datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada.

La conversión MLX de NetProjects cambia el layout de los pesos a matrices fusionadas (query, key, value y gate en una sola; gate y up del MLP en otra) para acelerar la decodificación. Incluye además soporte de cachés de ventana deslizante por pasada (per-loop cache) y fue validada contra una implementación independiente en PyTorch fp32 (coincidencia top-1 del 100 %, deriva KL de 0,001 a 0,003). Existe una propuesta de soporte nativo en MLX-LM (PR 1988).

## Capacidades

- Generación de texto en inglés con cadena de razonamiento previa: el modelo emite etiquetas think antes de responder, por lo que las respuestas son más largas que las de un chat plano.
- Razonamiento de múltiples pasos configurable: el usuario elige entre 1 y 4 pasadas sobre las capas compartidas.
- Razonamiento matemático básico (ejemplo de la model card: multiplicar 17 por 23).
- Conversación multiturno mediante la función `dory_mlx.chat`.
- Decodificación de streaming token a token.
- Procesamiento de prompts largos: verificado hasta 24K tokens y medido hasta 32K tokens.
- Generación por lotes (batch) mediante la integración con MLX-LM (unos 200 tokens/s para 4 peticiones y 450 tokens/s para 16 en el build 8-bit con 2 pasadas).
- No se documentan tool calling, function calling, capacidades de agente, visión, audio ni capacidades bilingües en la información disponible.

## Casos de uso

- Asistente local de razonamiento en Mac: con el build 8-bit (4,2 GB) se puede ejecutar en un MacBook de 8 GB de memoria unificada, generando 69 tokens/s con prompt corto y 54 tokens/s tras un prompt de 32K tokens (M5 Max, 2 pasadas), lo que permite ofrecer un chat razonador sin conexión a modelos remotos.
- Análisis de documentos largos: con capacidad verificada de 24K tokens y rendimiento medido de lectura de prompts de 32K tokens de 1.980 tokens/s (17 s) con 2 pasadas, es adecuado para resumir o interrogar informes extensos en una sola ventana.
- Generación de código y matemáticas con cadena de razonamiento visible: al emitir la cadena de razonamiento dentro de etiquetas think, resulta útil para depurarlo o mostrar el proceso de resolución a usuarios técnicos.
- Prototipado de agentes locales con presupuesto de latencia ajustable: el dial de 1 a 4 pasadas permite pasar de 101 tokens/s (1 pasada) a 39 tokens/s (4 pasadas) en M5 Max, intercambiando calidad de perplejidad (12,18 → 11,70 en WikiText-2) por velocidad según el caso.
- Servidor de chat por lotes en local: con el soporte de MLX-LM (PR 1988) y 4 peticiones simultáneas se obtienen unos 200 tokens/s totales en build 8-bit con 2 pasadas, suficiente para equipos pequeños que necesitan privacidad total.
- Uso en portátiles Apple modestos: en un MacBook Pro M1 Pro de 16 GB con el build 4-bit NVFP4 se midieron de forma independiente 27,9 tokens/s con contexto de 1K y 19,3 tokens/s con 32K, lo que lo hace viable para tareas interactivas en hardware de hace varios años.
- Evaluación académica de arquitecturas "looped": el modelo permite estudiar el efecto del número de pasadas sobre la calidad (perplejidad y coincidencia top-1) con pesos idénticos, cosa que no ofrecen los transformers apilados convencionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de NVIDIA (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los datos cuantitativos publicados son de verificación de la conversión y de rendimiento:

| Metrica | Resultado |
|---|---|
| Logits vs implementación PyTorch fp32 (2 pasadas, 55 tokens) | Coincidencia top-1 100 %, KL 0,001 a 0,003 |
| 8-bit vs build MLX bf16 (5 textos, 2 pasadas) | Coincidencia top-1 98 %, KL 0,003, loss 1,278 vs 1,271 |
| Perplejidad WikiText-2 (1K ventanas, primeros 64K tokens), pasadas 1 / 2 / 4 | 12,18 / 11,77 / 11,70 (bf16: 12,17 / 11,76 / 11,69) |
| Cachés de ventana deslizante vs pasada completa | Coincidencia top-1 ≥ 98,7 %, KL ≤ 0,0006 |

Rendimiento en MacBook Pro M5 Max (128 GB), build 8-bit, mediado el 20 de octubre de 2026:

| Pasadas | Generación, prompt corto | Generación tras prompt de 32K | Lectura de prompt de 32K | Memoria pico con 32K |
|---|---|---|---|---|
| 1 | 101 tokens/s | 82 tokens/s | 3.200 tokens/s (10 s) | 7,7 GB |
| 2 | 69 tokens/s | 54 tokens/s | 1.980 tokens/s (17 s) | 9,0 GB |
| 4 | 39 tokens/s | 31 tokens/s | 1.070 tokens/s (31 s) | 11,5 GB |

Con MLX-LM directamente (PR 1988, 8-bit, 2 pasadas, decodificación greedy, límite de caché MLX de 1 GiB):

| Prompt → respuesta | Lectura del prompt | Generación | Memoria pico |
|---|---|---|---|
| 25 → 505 tokens | 402 tokens/s | 68,0 tokens/s | 4,39 GB |
| 4.096 → 192 tokens | 2.198 tokens/s (1,9 s) | 64,4 tokens/s | 8,97 GB |
| 16.384 → 192 tokens | 2.101 tokens/s (7,8 s) | 59,6 tokens/s | 8,97 GB |
| 32.768 → 192 tokens | 1.874 tokens/s (17,5 s) | 53,0 tokens/s | 8,97 GB |

## Requisitos de hardware

- Memoria: el repo pesa 4,2 GB; el autor recomienda que la descarga represente como máximo el 60 % de la memoria del equipo, por lo que el build 8-bit está indicado para Macs de 8 GB. La memoria pico medida con un prompt de 32K tokens va de 7,7 GB (1 pasada) a 11,5 GB (4 pasadas) en M5 Max.
- Hardware objetivo: Apple Silicon exclusivamente (MLX). El autor lo probó en un MacBook Pro M5 Max de 128 GB; hay una medición independiente en un MacBook Pro M1 Pro de 16 GB (27,9 tokens/s con 1K y 19,3 tokens/s con 32K en 4-bit, 2 pasadas).
- GPU NVIDIA: no es el objetivo de este build; para GPUs NVIDIA existen otros formatos no documentados aquí.
- Alternativas de cuantización: build NVFP4 de 4 bits (2,6 GB, aproximadamente 1,4 veces más rápido que el 8-bit, misma perplejidad que bf16) y build bf16 (8,0 GB, recomendado para 16 GB o más).
- Despliegue: `dory-mlx` (instalación por pip desde GitHub) y MLX-LM con el PR 1988. No hay soporte documentado en vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: ver la tabla de benchmarks (69 tokens/s con prompt corto y 54 tokens/s tras 32K en M5 Max con 2 pasadas; 27,9 tokens/s en M1 Pro con 4-bit).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron Dory 1.0 4B MLX 8-bit (esta ficha) | 4B | Verificado hasta 24K; probado a 32K | MLX safetensors 8 bits (4,2 GB) | OpenMDW-1.1 | Hugging Face |
| Nemotron Dory 1.0 4B MLX NVFP4 | 4B | Ídem | MLX 4 bits (2,6 GB) | OpenMDW-1.1 | Hugging Face |
| Nemotron Dory 1.0 4B MLX bf16 | 4B | Ídem | MLX bf16 (8,0 GB) | OpenMDW-1.1 | Hugging Face |
| NVIDIA Nemotron-Labs Dory 1.0 4B BF16 | 4B | Ídem | BF16 (checkpoint original) | OpenMDW-1.1 | Hugging Face |

No se ha proporcionado información sobre modelos comparables de otros autores (tamaño, contexto, benchmarks), por lo que no se puede establecer una comparativa con alternativas externas.

## Limitaciones y advertencias

- Solo inglés: la model card indica explícitamente "English text in, text out"; el resto de idiomas no están soportados.
- Las respuestas incluyen la cadena de razonamiento dentro de etiquetas think, por lo que son mucho más largas que las de un chat plano y consumen más tokens.
- Es un modelo de 4B: su conocimiento factual y su rendimiento en tareas complejas son limitados, y el riesgo de alucinación en razonamientos largos con múltiples pasadas no está cuantificado.
- Licencia OpenMDW-1.1 ("other"): es necesario revisar el fichero LICENSE antes de un uso comercial; no se aportan restricciones concretas en la información disponible.
- No es un modelo oficial de NVIDIA: la conversión la publica NetProjects (Internet Projects Ltd), que declara no tener afiliación con NVIDIA.
- El recuento de parámetros del repo no está verificado; el tamaño del repo (4,2 GB) no debe usarse para inferir VRAM en hardware NVIDIA, donde este formato MLX no se ejecuta.
- Dependencia del ecosistema MLX y de Apple Silicon; fuera de Mac no hay soporte documentado.
- El layout fusionado de pesos dificulta la interoperabilidad con otras herramientas que esperen los pesos originales; hay que reconstruirlos con `scripts/convert.py` de `dory-mlx`.
- Las mediciones de rendimiento son de un único hardware (M5 Max) y las de 4-bit provienen de un tercero independiente (Kapitsa), por lo que la variabilidad entre máquinas puede ser alta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/nemotron-dory1.0-4b-mlx-8bit
- Modelo base (NVIDIA): https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory1.0-4B-BF16
- Build NVFP4 4-bit: https://huggingface.co/netprojects/Nemotron-Dory-1.0-4B-MLX-nvfp4
- Build bf16: https://huggingface.co/netprojects/Nemotron-Dory-1.0-4B-MLX-bf16
- Repositorio `dory-mlx`: https://github.com/internet-projects/dory-mlx
- MLX: https://github.com/ml-explore/mlx
- PR de MLX-LM para Dory (1988): https://github.com/ml-explore/mlx-lm/pull/1988
- Medición independiente en M1 Pro (Kapitsa): https://github.com/nace-ai/kapitsa/issues/296
- Sitio del publicador: https://netprojects.com
- Perfil del publicador en Hugging Face (selector por Mac): https://huggingface.co/netprojects
