# shibing624/SelfLoop-Ouro-2.6B

## Resumen

SelfLoop-Ouro-2.6B es un modelo de lenguaje de 2.667.974.657 parametros desarrollado por shibing624, obtenido mediante post-entrenamiento con refuerzo (RL) sobre ByteDance/Ouro-2.6B-Thinking. Se trata de un "looped language model" (modelo con profundidad recurrente) de 48 capas que reutiliza un bloque de transformador en varios pasos de computo (`total_ut_steps = 4`), lo que permite aumentar la profundidad efectiva de razonamiento sin incrementar el numero de parametros.

El modelo se especializa en razonamiento matematico y generacion de codigo, y su aportacion principal es la receta SelfLoop-RL, un esquema de dos etapas de Short-GRPO v3 con modelado de longitud no saturado (linear-ramp) y normalizacion de ventajas por `std` dentro del grupo. El resultado es una mejora simultanea de precision y eficiencia: en MATH-500 alcanza 89,20% frente al 85,20% del modelo base, usando un 27,3% menos de tokens; en GSM8K llega al 93,33% con 499 tokens de media.

Es relevante ahora porque demuestra que el razonamiento de cadenas largas puede comprimirse mediante RL bien disenado en modelos pequenos (2,6B), con profundidad recurrente como mecanismo de escalado alternativo al aumento de parametros. Se distribuye bajo licencia Apache-2.0 y en formato safetensors para transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con profundidad recurrente (looped language model, 48 capas, `total_ut_steps = 4`) |
| Parametros totales | 2.667.974.657 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en bfloat16; el repo ocupa 5,3 GB) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers, `custom_code`) |

## Arquitectura y entrenamiento

El modelo parte de ByteDance/Ouro-2.6B-Thinking, un transformer de 48 capas con profundidad recurrente: el mismo bloque se ejecuta en varios pasos de computo (`total_ut_steps = 4`), de modo que la profundidad efectiva depende del numero de iteraciones `T` en inferencia. El autor documenta una dependencia causal de la profundidad: en `eval_240` la precision pasa de 42,92% con `T=1` a 79,58% con `T=4`, y decae a 76,67% con `T=6` y 73,33% con `T=8`, lo que confirma que `T=4` es el punto de operacion optimo.

El post-entrenamiento usa SelfLoop-RL en dos etapas de Short-GRPO v3 sobre 6.000 problemas matematicos (4.200 de MATH train y 1.800 de DAPO-Math-17k, sin solapamiento de prefijos con el conjunto `eval_240`). La etapa 1 (30 pasos) usa `ut_steps = 4`, `target_think_tokens = 400`, `len_ramp_tokens = 2000`, `lr = 4e-6`, normalizacion de ventajas por `std` y `max_new_tokens = 2560`. La etapa 2 (30 pasos desde el checkpoint `s30` de la etapa 1) reduce `target_think_tokens` a 300 y `len_ramp_tokens` a 1300, con `len_alpha = 0.30`, `len_beta = 0.55`, `beta_kl = 0.0005`, `lr = 4e-6` y `max_new_tokens = 2048`. El modelado de longitud con rampa lineal no saturada es la innovacion central: penaliza las cadenas de razonamiento excesivamente largas sin colapsar la longitud a cero.

## Capacidades

- Generacion de texto conversacional con plantilla de chat (`apply_chat_template`).
- Razonamiento matematico de varios pasos con modo de pensamiento (etiquetas think heredadas del modelo base Thinking).
- Resolucion de problemas de competicion y aritmetica: MATH-500, GSM8K, AIME24/25 y MATH-500 Hard.
- Generacion de codigo zero-shot fuera de dominio (HumanEval, MBPP+).
- Razonamiento multi-paso con profundidad de computo configurable (`T` = 1, 2, 3, 4, 6, 8).
- Cadenas de razonamiento comprimidas: el RL de longitud reduce el numero de tokens de pensamiento frente al modelo base.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Vision o audio: no disponible; el pipeline es exclusivamente text-generation.

## Casos de uso

- Tutoria de matematicas de secundaria y bachillerato: el modelo resuelve ecuaciones y problemas de varios pasos (por ejemplo `x^2 - 5x + 6 = 0`) con cadenas de razonamiento de 500 a 1.500 tokens, adecuadas para mostrar el desarrollo paso a paso al estudiante sin generar explicaciones excesivamente largas.
- Generacion de codigo en pipelines de evaluacion: con 90,85% en HumanEval zero-shot y 80,26% agregado en el conjunto OOD de 542 problemas, es util para autocompletar funciones y generar tests unitarios en entornos con presupuesto de computo limitado.
- Evaluacion de tecnicas de RL para razonamiento: el repositorio `selfloop-rl` incluye scripts de evaluacion con vLLM (`eval_math_vllm.py`) que permiten reproducir los resultados y servir de linea base para experimentos de modelado de longitud.
- Despliegue en entornos con GPU de gama media: con 2,6B parametros y pesos en bfloat16 (5,3 GB), cabe en GPUs consumer de 8-12 GB de VRAM, lo que lo hace apto para prototipos locales de razonamiento matematico.
- Filtrado y verificacion de soluciones matematicas: su precision en GSM8K (93,33%) permite usarlo como verificador o generador de soluciones candidatas en pipelines de aumento de datos.
- Investigacion sobre profundidad recurrente: la dependencia causal de `T` documentada (42,92% en `T=1` frente a 79,58% en `T=4`) lo convierte en un banco de pruebas controlado para estudiar el intercambio entre pasos de computo y precision.
- Generacion de razonamiento eficiente en produccion: la reduccion del 27,3% de tokens en MATH-500 y del 31,0% en codigo OOD rebaja directamente el coste de inferencia frente al modelo base.

## Benchmarks y rendimiento

Evaluacion con decodificacion greedy (`temperature = 0.0`, `max_new_tokens = 4096`):

| Modelo | MATH-500 (n=500) | GSM8K (n=1319) | eval_240 (n=240) | eval_240 avg@4 / pass@4 | Code OOD (n=542, HE / MBPP+) |
|---|---|---|---|---|---|
| Ouro-2.6B-Thinking (T=4 base) | 85,20% @ 2.042 | 92,95% @ 825 | 74,58% @ 2.126 | 73,02% / 79,17% | 77,86% @ 1.857 (85,4% / 74,6%) |
| Qwen3-4B (Thinking base) | 79,60% @ 3.106 | 92,49% @ 1.950 | 69,17% @ 2.946 | 68,96% / 76,67% | 70,48% @ 2.165 (no disponible) |
| SelfLoop-Ouro-2.6B (Stage-2 s30) | 89,20% @ 1.484 | 93,33% @ 499 | 79,58% @ 1.641 | 77,08% / 83,75% | 80,26% @ 1.281 (90,9% / 75,7%) |

Dependencia de la profundidad de computo en `eval_240`:

| T (ut_steps) | 1 | 2 | 3 | 4 | 6 | 8 |
|---|---|---|---|---|---|---|
| Precision | 42,92% | 73,75% | 76,67% | 79,58% | 76,67% | 73,33% |

Desglose adicional de `eval_240` con `T=4`: AIME24/25 38,33% y MATH-500 Hard 82,50%.

## Requisitos de hardware

- VRAM estimada: unos 5,3 GB para pesos en bfloat16, mas la cache KV; el contexto no esta documentado, por lo que el consumo adicional de cache no puede calcularse con precision.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para bfloat16; A100, H100 o L40S para evaluacion por lotes con vLLM.
- GPU consumer: cabe en RTX 4090 (24 GB), RTX 4080/4070 Ti (12-16 GB) y, con cuantizacion a 8 bits o 4 bits, en GPUs de 8 GB; la cuantizacion no esta documentada por el autor.
- Opciones de despliegue: transformers con `trust_remote_code=True` (requerido por `custom_code`), vLLM para evaluacion por lotes segun los scripts del repositorio `selfloop-rl`. Soporte de llama.cpp, Ollama o TGI: no disponible en la informacion proporcionada.
- Latencia y throughput: no disponibles; el autor solo reporta el numero medio de tokens generados por problema (por ejemplo 1.484 tokens en MATH-500 y 499 en GSM8K).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MATH-500 | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| SelfLoop-Ouro-2.6B | 2,67B | No disponible | 89,20% | 93,33% | Apache-2.0 | Hugging Face (shibing624) |
| Ouro-2.6B-Thinking | 2,67B (misma base) | No disponible | 85,20% | 92,95% | Apache-2.0 (segun el autor) | Hugging Face (ByteDance) |
| Qwen3-4B (Thinking) | 4B | No disponible | 79,60% | 92,49% | No disponible | Hugging Face (Qwen) |

Frente al modelo base, SelfLoop-Ouro-2.6B mejora +4,00 pp en MATH-500 y +5,00 pp en `eval_240` con menos tokens. Frente a Qwen3-4B, mejora +9,60 pp en MATH-500 con un 52,2% menos de tokens medios (1.484 frente a 3.106), y +10,41 pp en `eval_240`. En el conjunto Code OOD supera al base en +2,40 pp (80,26% frente a 77,86%) y a Qwen3-4B en +9,78 pp.

## Limitaciones y advertencias

- El entrenamiento RL se realizo exclusivamente sobre 6.000 problemas matematicos; el rendimiento fuera de dominio matematico o de codigo no esta documentado y puede degradarse respecto al modelo base.
- El conjunto `eval_240` es un panel de desarrollo del propio autor, con posible sesgo de seleccion; los resultados de AIME24/25 (38,33%) son considerablemente inferiores a los de MATH-500, lo que indica fragilidad en problemas de competicion.
- La profundidad recurrente exige fijar `T` en inferencia: valores distintos de 4 degradan la precision (hasta 42,92% con `T=1`), por lo que un despliegue incorrecto del numero de pasos produce resultados muy pobres.
- Requiere `trust_remote_code=True` por el codigo personalizado de la arquitectura Ouro, lo que implica ejecutar codigo del repositorio y anade riesgo de seguridad en produccion.
- Riesgo de alucinacion en razonamiento: no se han publicado evaluaciones de calibracion ni de tasas de error factual; las cadenas de pensamiento largas pueden contener pasos erroneos que no se detectan en la respuesta final.
- Idiomas soportados no disponibles: la model card solo esta en ingles y chino, y no se documenta el rendimiento multilingue.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base y el codigo personalizado deben verificarse por separado antes de distribuir derivados.
- Longitud de contexto no documentada: no es posible garantizar el comportamiento en conversaciones o documentos largos.
- El modelo tiene 181 descargas y 1 like en el momento de la consulta, por lo que la validacion por la comunidad es escasa.

## Enlaces

- Hugging Face: https://huggingface.co/shibing624/SelfLoop-Ouro-2.6B
- Paper (arXiv): https://arxiv.org/abs/2612.28220
- HF Paper Page: https://huggingface.co/papers/2612.28220
- GitHub: https://github.com/shibing624/selfloop-rl
- Documentacion: https://shibing624.github.io/selfloop-rl
- Paper (PDF): https://github.com/shibing624/selfloop-rl/blob/main/docs/selfloop-rl.pdf
- Modelo familiar: https://huggingface.co/shibing624/SelfLoop-Ouro-1.4B
- Modelo familiar: https://huggingface.co/shibing624/SelfLoop-Qwen4-35B-A3B
- Modelo base: https://huggingface.co/ByteDance/Ouro-2.6B-Thinking
