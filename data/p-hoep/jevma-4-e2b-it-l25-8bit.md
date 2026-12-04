# p-hoep/jevma-4-E2B-it-L25-8bit

## Resumen

Jevma-4-E2B-it-L25-8bit es una cuantización INT8 mediante `bitsandbytes` del modelo `p-hoep/jevma-4-E2B-it-L25`, un modelo de decisión probabilística de un solo paso (denominado "Jev" o "System 1" por el autor) construido podando el modelo multimodal `google/gemma-4-E2B-it` hasta un decoder `Gemma4TextModel` de solo texto y añadiendo una cabeza de decisión MLP de dos capas (`1536 → 512 → 10`) en `float32` que se preserva sin cuantizar. El resultado no es un modelo generativo conversacional, sino un clasificador de decisiones: recibe un contexto y una lista de entre 2 y 10 opciones, y devuelve una elección con distribución de probabilidad.

La relevancia del modelo reside en su enfoque de baja latencia: en su variante `bf16` sobre RTX 5090 reporta 18,1 ms de latencia p50 en la tarea `original` de JevBench, con una tasa de acierto del 80,56 % en esa misma tarea y del 100 % en la tarea `easy`. Esta versión de 8 bits busca reducir el peso en disco (5,4 GB de repositorio, frente a 6,19 GB del `bf16`) manteniendo la cabeza de decisión en precisión completa para no degradar la calibración.

El modelo tiene 3.304.504.601 parámetros totales según los safetensors, está pensado exclusivamente para inglés, se distribuye bajo licencia Apache 2.0 y se apoya en el corpus de destilación `SargeDev/jev-distill-corpus-v3`. Su pipeline declarado es `text-classification`, aunque su uso real requiere el loader propio del autor (`jevmma.py`) o el microservicio `serve.py`, no el pipeline genérico de transformers.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder `Gemma4TextModel` podado (25 capas) con cabeza MLP `DecisionHead` (1536 → 512 → 10) en float32 |
| Parámetros totales | 3.304.504.601 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | INT8 vía `bitsandbytes` (CUDA); la familia incluye además MLX 3/4/6/8-bit y ONNX Q4 |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con `decision_head.safetensors` separado en float32) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E2B-it`, del que se elimina la parte multimodal para conservar únicamente el decoder de texto. Sobre ese backbone podado a 25 capas se acopla una cabeza de decisión MLP de dos capas (`1536 → 512 → 10`) que se mantiene en `float32` incluso en esta versión cuantizada, con enmascaramiento dinámico de logits para manejar entre 2 y 10 opciones por consulta. La inferencia es de un solo paso (sin generación autoregresiva ni cadena de razonamiento explícita), lo que explica la latencia reportada de 18,1 ms p50 en la variante `bf16` sobre RTX 5090.

El entrenamiento se realizó sobre el corpus de destilación `SargeDev/jev-distill-corpus-v3`, orientado a producir un modelo de decisión calibrado más que un modelo de lenguaje general. La metodología de cabeza MLP de decisión de un solo paso está inspirada, según el autor, en `AnkitNayak-dev/QJev-1.5B`. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron fases de RLHF o DPO. La cuantización INT8 se aplica solo al backbone, preservando la cabeza en precisión completa para mantener la calibración probabilística.

## Capacidades

- Toma de decisiones probabilística de un solo paso entre 2 y 10 opciones dadas, con distribución de probabilidad sobre las alternativas.
- Clasificación de texto orientada a decisión (pipeline declarado `text-classification`).
- Razonamiento probabilístico calibrado: el autor reporta métricas de calibración (ECE, Brier) en JevBench.
- Enmascaramiento dinámico de logits para adaptarse a un número variable de opciones por consulta.
- Baja latencia: 18,1 ms p50 en `bf16` sobre RTX 5090 en la tarea `original` de JevBench.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (el diseño es explícitamente de un solo paso).
- Capacidades multilingües: no, solo inglés.
- Capacidades especiales: modo "thinking", visión o audio no disponibles; el modelo es de solo texto y sin generación libre.

## Casos de uso

- Enrutamiento de decisiones operativas en producción: dado un contexto de incidencia (por ejemplo, CPU al 100 % y pool de conexiones agotado) y una lista de acciones posibles, el modelo devuelve la opción más probable con su distribución, adecuado por su latencia de milisegundos y su calibración.
- Triaje automático de alertas: clasificar alertas entrantes en un conjunto acotado de severidades o acciones (escalar, silenciar, reiniciar) usando el contexto textual de la alerta como entrada.
- Selección de siguiente acción en pipelines de automatización: elegir entre un conjunto fijo de pasos (reintentar, hacer failover, notificar) en función del estado del sistema, integrándolo como microservicio FastAPI vía `serve.py`.
- Clasificación de intenciones en atención al cliente: mapear un mensaje de usuario a una de hasta 10 intenciones predefinidas, con probabilidades para umbralizar derivaciones a humano.
- Decisión en sistemas de recomendación de bajo coste: elegir entre un conjunto acotado de categorías o acciones de recomendación a partir de un contexto textual, donde la latencia importa más que la generación libre.
- Evaluación comparativa de calibración: usar el modelo como referencia en experimentos de calibración probabilística (ECE, Brier) sobre JevBench, dado que el autor publica métricas por variante.
- Despliegue en el navegador o en Apple Silicon: aunque esta variante es CUDA INT8, la familia incluye `L25-ONNX-Q4` (1,96 GB, WebGPU) y `L25-MLX-4bit` (1,76 GB), útiles para prototipos en cliente o en portátiles.

## Benchmarks y rendimiento

Resultados oficiales de JevBench reportados por el autor para la familia L25 (25 capas), 231 tareas públicas (`easy` 48, `original` 72, `hard` 111), 0 fallos y 100 % de validez estricta de esquema. No se publican en la información disponible resultados específicos de esta variante `8bit` de CUDA; la tabla recoge las variantes con datos.

| Variante / hardware | Disco GB | `easy` acc | `easy` ECE | `original` acc | `original` ECE | `original` paráfrasis | `hard` acc | `hard` Brier (↓) | `original` p50 ms |
|---|---|---|---|---|---|---|---|---|---|
| L25 bf16 (RTX 5090) | 6,19 | 100,00 % | 0,0221 | 80,56 % | 0,0428 | — | 44,14 % | — | 18,1 |
| L25-MLX-4bit (Apple M2) | 1,76 | 100,00 % | 0,0423 | 80,56 % | 0,0723 | 88,9 % | 44,14 % | 0,6905 | 301,7 |
| L25-ONNX-Q4 (WebGPU / ORT) | 1,96 | 100,00 % | 0,0413 | 79,17 % | 0,0463 | 86,1 % | 42,34 % | 0,7108 | 209,0 (CUDA) |
| L25-MLX-6bit (Apple M2) | 2,53 | 100,00 % | 0,0220 | 80,56 % | 0,0596 | 83,3 % | 41,44 % | 0,7670 | 320,5 |
| L25-MLX-8bit (Apple M2) | 3,30 | 100,00 % | 0,0224 | 80,56 % | 0,0444 | 83,3 % | 41,44 % | 0,7861 | 453,1 |
| L25-MLX-3bit (Apple M2) | 1,38 | 97,92 % | 0,1598 | 72,22 % | 0,1888 | 77,8 % | 36,04 % | 0,6868 | 284,5 |

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 5,4 GB; en INT8 con `bitsandbytes` se requiere una GPU CUDA con al menos ~6 GB de VRAM para cargar pesos y activaciones del backbone, más el espacio de la cabeza en float32.
- GPU recomendadas: el autor reporta 18,1 ms p50 en `bf16` sobre RTX 5090; para esta variante INT8 se espera un rendimiento similar o ligeramente superior en GPUs CUDA modernas (RTX 4090, RTX 5090, A100, H100). No se publican cifras específicas de throughput para la variante 8bit.
- Cabe en GPU de consumo: sí, en GPUs con 6-8 GB o más de VRAM (RTX 3060 8 GB, RTX 4060, RTX 4070, etc.), siempre que se disponga de CUDA y `bitsandbytes`.
- Opciones de despliegue: `bitsandbytes` + `transformers` con el loader propio `jevmma.py`, o el microservicio FastAPI `serve.py` (con soporte nativo de `/v1/systemone` para JevBench). No se recomienda el pipeline genérico `text-classification` de transformers por la cabeza de decisión personalizada.
- Latencia y throughput: latencia p50 de 18,1 ms en `original` sobre RTX 5090 en `bf16`; no se dispone de cifras de throughput (peticiones/segundo) para esta variante.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jevma-4-E2B-it-L25-8bit (este) | 3,30 B | no disponible | Decisión probabilística de un paso, solo texto, INT8 | Apache 2.0 | Hugging Face |
| Jevma-4-E2B-it-L25 (bf16) | ~3,3 B | no disponible | Misma arquitectura, precisión completa | Apache 2.0 | Hugging Face |
| Jevma-4-E2B-it-L25-MLX-4bit | ~3,3 B | no disponible | Misma arquitectura, cuantización MLX 4-bit para Apple Silicon | Apache 2.0 | Hugging Face |
| google/gemma-4-E2B-it | no disponible | no disponible | Modelo base multimodal generativo | Apache 2.0 | Hugging Face |

No se dispone en la información proporcionada de modelos comparables de otros autores con la misma tarea (decisión probabilística de un paso) y métricas publicadas en JevBench.

## Limitaciones y advertencias

- El modelo no es generativo: no produce texto libre ni mantiene conversaciones; solo elige entre opciones predefinidas.
- Solo soporta inglés; no se ha validado su comportamiento en castellano ni en otros idiomas.
- La longitud de contexto no está documentada, lo que dificulta dimensionar entradas largas en producción.
- Riesgo de alucinación: aunque el espacio de salida está restringido a las opciones dadas, la distribución de probabilidad puede estar mal calibrada en dominios alejados del corpus de entrenamiento; el autor reporta ECE y Brier, pero no cobertura fuera de JevBench.
- Sesgos: no se documentan análisis de sesgo; el corpus de destilación es de un único autor (`SargeDev/jev-distill-corpus-v3`) y puede arrastrar sesgos de su generación.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base `google/gemma-4-E2B-it` (también Apache 2.0 según el autor).
- Requiere el loader propio (`jevmma.py`) o `serve.py`; el pipeline genérico de transformers no gestiona correctamente la cabeza de decisión.
- La variante 8bit de CUDA no tiene métricas propias publicadas en la información disponible; las cifras de la familia corresponden a otras variantes (bf16, MLX, ONNX).
- La cuantización INT8 puede degradar ligeramente la calibración respecto a `bf16`; el autor preserva la cabeza en float32 precisamente para mitigarlo, pero no se aportan datos comparativos directos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/p-hoep/jevma-4-E2B-it-L25-8bit
- Modelo base (bf16): https://huggingface.co/p-hoep/jevma-4-E2B-it-L25
- Modelo original L35: https://huggingface.co/p-hoep/jevma-4-E2B-it
- Variante MLX 4-bit: https://huggingface.co/p-hoep/jevma-4-E2B-it-L25-MLX-4bit
- Variante MLX 6-bit: https://huggingface.co/p-hoep/jevma-4-E2B-it-L25-MLX-6bit
- Variante MLX 8-bit: https://huggingface.co/p-hoep/jevma-4-E2B-it-L25-MLX-8bit
- Variante MLX 3-bit: https://huggingface.co/p-hoep/jevma-4-E2B-it-L25-MLX-3bit
- Variante ONNX Q4: https://huggingface.co/p-hoep/jevma-4-E2B-it-L25-ONNX-Q4
- Repositorio GitHub: https://github.com/P-Hoep/Jevmma-2b
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/p-hoep/jevma-playground
- Demo en Cloudflare: https://jevma-playground.pages.dev
- Listado de todos los modelos Jevma: https://huggingface.co/p-hoep
- Modelo base de Google: https://huggingface.co/google/gemma-4-E2B-it
- Dataset de destilación: https://huggingface.co/datasets/SargeDev/jev-distill-corpus-v3
- Benchmark JevBench: https://github.com/fstandhartinger/jevbench
- Metodología inspiradora (QJev): https://github.com/AnkitNayak-dev/QJev-1.5B
