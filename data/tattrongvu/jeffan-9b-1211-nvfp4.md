# tattrongvu/Jeffan-9B-1211-NVFP4

## Resumen
Jeffan-9B-1211-NVFP4 es una versión cuantizada en NVFP4 del modelo Jeffan-9B-1211, desarrollado por el usuario tattrongvu. No es un modelo generativo al uso: responde preguntas de decisión estructuradas (un estado y una pregunta de opción múltiple como entrada, una probabilidad por cada opción como salida, leída en un único forward pass sin generar texto). Está construido sobre Qwen3.5-9B y hereda la arquitectura híbrida de este último, con capas de atención clásica y capas Gated DeltaNet.

La relevancia de esta variante es puramente de eficiencia: reduce los pesos de 16,7 GiB a 7,5 GiB y multiplica por 2,6 el throughput en una única GPU RTX PRO 6000 Blackwell, a cambio de una pérdida de 1,95 puntos en el índice público de evaluación (Jev Decision Index 0.3) respecto al modelo base en la misma ruta de vLLM. Con 8.953.803.264 parámetros totales, es un modelo de ~9B pensado exclusivamente para servir decisiones de opción múltiple en producción sobre hardware Blackwell con tensor cores FP4.

El modelo solo se ejecuta en vLLM (el checkpoint está en formato NVFP4 de ModelOpt y transformers no lo carga), requiere un plugin específico para exponer los endpoints `/v1/systemone` y `/v1/decisions`, y no soporta generación de texto libre ni tool calling en el sentido habitual. Su licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido basado en Qwen3.5-9B, con capas de atención clásica y capas Gated DeltaNet (arquitectura `qwen3_5_text`) |
| Parametros totales | 8.953.803.264 |
| Parametros activos | no disponible (no es un modelo MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 W4A4 (valores FP4 E2M1 en bloques de 16, escalas de bloque FP8 E4M3 y escala global FP32 por tensor); solo esta variante cuantizada |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato NVFP4 de NVIDIA ModelOpt; librería de inferencia vLLM |

## Arquitectura y entrenamiento
El modelo base Jeffan-9B-1211 se construye sobre Qwen/Qwen3.5-9B y conserva su arquitectura híbrida: capas de atención estándar combinadas con capas Gated DeltaNet (con proyecciones `in_proj_qkv`, `in_proj_z`, `in_proj_a/b`, `conv1d` y `out_proj`). La variante NVFP4 cuantiza las 200 proyecciones del decodificador (atención `q/k/v/o_proj`, Gated DeltaNet `in_proj_qkv`, `in_proj_z`, `out_proj` y MLP `gate/up/down_proj`), mientras mantiene en BF16 el `lm_head` (del que se leen las probabilidades de las opciones), los embeddings, `in_proj_a/b`, `conv1d` y las normas. La cuantización se realizó con NVIDIA Model Optimizer 0.48.0, usando escalas de peso Local-Hessian (cada escala de bloque se elige para minimizar el error de salida de la capa), calibración por capas con batch size 1 y 512 prompts de decisión en el formato de prompt propio del modelo.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base. La innovación técnica destacable es doble: por un lado, el esquema de cuantización NVFP4 con escalas Local-Hessian, que limita la degradación a 1,95 puntos de índice; por otro, el mecanismo de inferencia, que lee las respuestas directamente de los logits del `lm_head` en un único forward pass (1 pasada del bucle de capas en vLLM), sin decodificación autoregresiva. El modelo base publica su resultado con 2 pasadas del bucle de capas, pero solo su código de transformers y el motor del Decision Index ejecutan esa configuración; vLLM sirve siempre 1 pasada.

## Capacidades
- Respuesta a preguntas de decisión estructuradas: recibe un estado y una pregunta de opción múltiple (hasta 255 opciones con códigos `A`, `B`, …) y devuelve una probabilidad por opción leída de un único forward pass.
- Clasificación de texto en sentido amplio (pipeline `text-classification`), orientada a selección entre alternativas.
- Soporte de dos formatos de API servidos por vLLM: `/v1/systemone` (formato System One con preguntas de tipo `choice`, `noul` y `score`) y `/v1/decisions` (OpenAI Decisions API, accesible con `client.decisions.create` del SDK de OpenAI).
- Razonamiento de decisión en áreas evaluadas por el Jev Decision Index: Knowledge, Language, Retrieval, Tools y Arts.
- No genera texto libre de forma nativa: la salida es una distribución de probabilidad sobre opciones.
- Soporte de tool calling / function calling: no disponible como capacidad generativa; la categoría "Tools" del índice evalúa decisiones sobre herramientas, no invocación directa.
- Capacidades multilingües: no disponible.
- Modo thinking, visión o audio: no disponible.

## Casos de uso
- Enrutamiento de decisiones en pipelines de producción: dado un estado del sistema y un conjunto de acciones posibles, el modelo devuelve la probabilidad de cada acción en una sola pasada, lo que permite umbrales de confianza y lógica de fallback. Es adecuado porque la latencia mediana es de 25 ms por petición en una RTX PRO 6000 Blackwell.
- Clasificación de tickets o consultas con múltiples categorías candidatas: se formula cada categoría como una opción y se lee la probabilidad directamente, sin generación, lo que evita alucinaciones de texto y facilita la calibración.
- Selección de herramienta en agentes: el endpoint `/v1/decisions` permite integrar la elección entre herramientas registradas como una pregunta de opción múltiple, con la ventaja de que la salida es una distribución normalizada sobre las opciones.
- Evaluación automática de respuestas de opción múltiple en pipelines de benchmarking: el modelo puede actuar como clasificador de referencia sobre preguntas tipo test, con throughput de hasta 41 peticiones por segundo en una sola GPU.
- Servicio de decisión de alto volumen con restricciones de memoria: al ocupar 7,5 GiB de pesos, deja margen en GPUs de 96 GB para lotes grandes y captura de CUDA graphs, lo que permite atender hasta 128 peticiones en vuelo.
- Triage en sistemas de recomendación o moderación: formular la decisión como una elección entre políticas o niveles (por ejemplo, permitir, revisar, bloquear) y usar las probabilidades para priorizar la revisión humana.
- Despliegue en clústeres con GPUs Blackwell: la cuantización NVFP4 aprovecha los tensor cores FP4 de estas GPUs, por lo que encaja en infraestructuras que ya dispongan de RTX PRO 6000 o equivalentes.

## Benchmarks y rendimiento
Resultados del Jev Decision Index 0.3, suite pública completa de 140.620 peticiones puntuadas, con el código de puntuación del propio kit. Todas las ejecuciones de vLLM usaron las mismas peticiones, ajustes de servidor y cliente, con una RTX PRO 6000 por shard.

| Modelo | Pasadas del bucle | Índice público | Cambio | Raw | Knowledge | Language | Retrieval | Tools | Arts |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Jeffan-9B-1211, publicado (motor Decision Index) | 2 | 70,55 | — | 77,58 | 56,82 | 72,70 | 74,29 | 88,61 | 59,95 |
| Jeffan-9B-1211, vLLM (RTX PRO 6000) | 1 | 67,27 | −4,65% | 75,47 | 51,90 | 70,13 | 68,81 | 87,39 | 59,76 |
| Jeffan-9B-1211-NVFP4, vLLM (RTX PRO 6000) | 1 | 65,32 | −7,41% | 74,06 | 49,63 | 67,97 | 67,11 | 85,75 | 58,09 |

La cuantización por sí sola (NVFP4 frente al modelo base en la misma ruta de vLLM) cuesta 1,95 puntos de índice público (−2,90%; intervalo del 95% de −2,34 a −1,51 puntos, bootstrap pareado sobre los casos de la suite, 200 remuestreos). Por áreas, la cuantización cuesta entre 1,6 y 2,3 puntos: Knowledge −2,27, Language −2,16, Retrieval −1,70, Arts −1,67, Tools −1,64. La mayor parte de la brecha frente al resultado publicado se debe a la pasada del bucle de capas: en la muestra fija del kit, el modelo base puntúa 66,9 con 1 pasada y 69,8 con 2 pasadas. No es un resultado oficial de leaderboard.

Rendimiento en una RTX PRO 6000 Blackwell (vLLM 0.33.0, `--max-cudagraph-capture-size 2048`, NVFP4 con `--gpu-memory-utilization 0.85`, a través de `/v1/systemone`, mezcla de 710 peticiones de decisión, bucle cerrado de 1 a 128 peticiones en vuelo):

| Métrica | Jeffan-9B-1211 (BF16) | Jeffan-9B-1211-NVFP4 |
|---|---:|---:|
| Peticiones/s en pico | 15,6 | 41,0 |
| Latencia mediana, una petición a la vez | 34 ms | 25 ms |
| Pesos en GPU | 16,7 GiB | 7,5 GiB |

En una comprobación con vLLM 0.33.0 sobre 630 preguntas reservadas, el modelo eligió la misma opción que en su ejecución con la build main de vLLM en el 96,51% de los casos, tanto por `/v1/systemone` como por `/v1/decisions`.

## Requisitos de hardware
- VRAM estimada para inferencia: 7,5 GiB de pesos en NVFP4; con `--gpu-memory-utilization 0.85` en una GPU de 96 GB se reservan aproximadamente 81,6 GiB para pesos, caché KV y captura de CUDA graphs.
- GPU recomendadas: NVIDIA Blackwell con tensor cores FP4. La medición oficial se hizo en una NVIDIA RTX PRO 6000 Blackwell Server Edition de 96 GB.
- No cabe ni funciona en GPUs consumer sin tensor cores FP4: el checkpoint en formato NVFP4 de ModelOpt no se ejecuta en transformers y requiere las instrucciones FP4 de Blackwell.
- Opciones de despliegue: exclusivamente vLLM (probado con vLLM 0.33.0 y una build main en el commit `2e9a6ad8`), con el plugin `jeffan_vdec` del directorio `inference/vllm_decisions/` (dos archivos Python, Apache 2.0) para habilitar los endpoints `/v1/systemone` y `/v1/decisions`. vLLM estándar devuelve HTTP 501 para esta arquitectura sin el plugin.
- Latencia y throughput: 25 ms de latencia mediana con una petición a la vez y 41,0 peticiones/s en pico en una RTX PRO 6000 Blackwell, frente a 34 ms y 15,6 peticiones/s del modelo base en BF16.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Índice público (Jev 0.3) | Pesos en GPU | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| Jeffan-9B-1211-NVFP4 | 8,95B | no disponible | 65,32 (vLLM, 1 pasada) | 7,5 GiB | Apache 2.0 | Hugging Face, solo vLLM |
| Jeffan-9B-1211 (BF16) | 8,95B | no disponible | 67,27 (vLLM, 1 pasada); 70,55 publicado (2 pasadas) | 16,7 GiB | Apache 2.0 | Hugging Face, vLLM y transformers |
| Jeffan-9B-1211-FP8 | 8,95B | no disponible | no disponible | no disponible (tamaño FP8) | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de otros modelos comparables de la misma categoría (clasificadores de decisión de opción múltiple) en la información proporcionada.

## Limitaciones y advertencias
- No es un modelo generativo: no produce texto libre, no soporta conversación multi-turno ni tool calling generativo. Su única salida es una distribución de probabilidad sobre opciones predefinidas.
- Solo se ejecuta en vLLM con el plugin `jeffan_vdec`; transformers no carga el checkpoint NVFP4. vLLM estándar devuelve HTTP 501 sin el plugin.
- Requiere hardware NVIDIA Blackwell con tensor cores FP4; no es desplegable en GPUs Ampere, Ada ni consumer sin FP4.
- La cuantización introduce una degradación medible de 1,95 puntos de índice público frente al modelo base en la misma ruta de vLLM, con pérdidas en todas las áreas evaluadas (Knowledge −2,27, Language −2,16, Retrieval −1,70, Arts −1,67, Tools −1,64).
- El resultado publicado de 70,55 corresponde a 2 pasadas del bucle de capas con el motor del Decision Index; en vLLM (1 pasada) el modelo base ya baja a 67,27, por lo que comparar directamente con la cifra publicada sobreestima la calidad real en producción.
- No hay información sobre sesgos, idiomas soportados, longitud de contexto ni composición del dataset de entrenamiento, lo que dificulta evaluar riesgos de sesgo o alucinación en dominios específicos.
- Las cifras de rendimiento proceden de una única configuración de servidor (RTX PRO 6000 Blackwell, vLLM 0.33.0, ajustes concretos de CUDA graphs y memoria); el throughput y la latencia pueden variar con otra carga o configuración.
- La reproducibilidad entre builds de vLLM no es total: en la comprobación con 630 preguntas reservadas, el modelo coincidió con su ejecución en la build main en el 96,51% de los casos.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base Qwen3.5-9B y del propio Jeffan-9B-1211 antes de un uso comercial.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/tattrongvu/Jeffan-9B-1211-NVFP4
- Modelo base Jeffan-9B-1211: https://huggingface.co/tattrongvu/Jeffan-9B-1211
- Variante FP8: https://huggingface.co/tattrongvu/Jeffan-9B-1211-FP8
- Modelo original Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- NVIDIA Model Optimizer: https://github.com/NVIDIA/Model-Optimizer
