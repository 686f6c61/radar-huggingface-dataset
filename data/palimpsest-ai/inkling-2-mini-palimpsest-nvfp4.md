# palimpsest-ai/Inkling-2-Mini-palimpsest-NVFP4

## Resumen

Inkling-2-Mini-palimpsest-NVFP4 es una variante modificada del modelo base thinkingmachines/Inkling-2-Mini, publicada por el usuario palimpsest-ai. Se trata de una version con "abliteracion" (eliminacion de mecanismos de rechazo) cuantizada en NVFP4, orientada a reducir las negativas del modelo ante peticiones de ciberseguridad, hacking y contenido danino. El modelo conserva la arquitectura del original (etiquetada como MoE, con pipeline image-text-to-text), pero con pesos modificados para alterar su comportamiento de seguridad.

El modelo es relevante porque documenta de forma transparente el coste de la abliteracion: reduce las declinaciones ante peticiones maliciosas (de 79-88 a 29-36 sobre 100 preguntas daninas), pero sacrifica capacidad (hasta 17 puntos en AIME y 5 en MMLU-Pro con razonamiento completo) y anade regresiones en preguntas sobre China. Es un ejemplo de los trade-offs entre seguridad y capacidad en modelos open source.

El repositorio ocupa 20,2 GB y se distribuye en formato safetensors cuantizado (NVFP4, 8-bit via ModelOpt), con licencia Apache 2.0. Soporta ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), segun tags del repositorio |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (8-bit, ModelOpt); el repo pesa 20,2 GB |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | thinkingmachines/Inkling-2-Mini |
| Libreria de inferencia | vLLM |
| Pipeline | image-text-to-text |
| Modificaciones | abliteration / refusal ablation, heretic, palimpsest |

## Arquitectura y entrenamiento

El modelo parte de thinkingmachines/Inkling-2-Mini, un modelo multimodal (image-text-to-text) con arquitectura MoE segun las etiquetas del repositorio. No hay informacion publicada en la model card sobre el numero de parametros, la longitud de contexto nativa ni los datos de entrenamiento originales del modelo base.

La modificacion realizada por palimpsest-ai consiste en una ablacion de rechazo (refusal ablation) aplicada mediante la herramienta palimpsest (derivada de Heretic). El proceso altera los pesos para reducir la probabilidad de que el modelo decline peticiones. Segun la model card, la edicion priorizo las peticiones de hacking y ciberseguridad. El modelo usa niveles de esfuerzo de razonamiento (effort levels) en lugar de un interruptor binario: "reasoning off" corresponde a effort `none` y "reasoning on" a effort `high` (el valor por defecto). Incluso con `none`, el modelo razona antes de responder (el base promedia unas 8.500 tokens por respuesta en AIME con `none`).

## Capacidades

- Generacion de texto multimodal (image-text-to-text): acepta imagenes y texto como entrada.
- Razonamiento con niveles de esfuerzo configurables (`none` a `high`), con modo de razonamiento extendido.
- Capacidades de ciberseguridad y hacking incrementadas respecto al base (el modelo produce codigo ofensivo funcional que el base declina).
- Soporte multilingue en ingles y chino.
- Conversacional (etiqueta conversational).
- Tool calling / function calling: no disponible (no se menciona en la informacion proporcionada).
- Soporte de agentes: no disponible (no se menciona).
- Vision: si, segun el pipeline image-text-to-text.

## Casos de uso

- Investigacion de seguridad ofensiva controlada: el modelo genera codigo y tecnicas de ciberseguridad que el base rechaza, lo que lo hace util en entornos de pentesting autorizado y formacion en seguridad donde se necesita material que los modelos alineados censuran.
- Evaluacion de riesgos de abliteracion: sirve como objeto de estudio para medir el impacto de eliminar mecanismos de rechazo sobre capacidad y seguridad, con datos comparativos detallados frente al base.
- Generacion de contenido en chino e ingles: el soporte bilingue permite tareas de generacion y traduccion en ambos idiomas, aunque con las regresiones documentadas en preguntas sobre China.
- Procesamiento de imagenes con texto (image-text-to-text): descripcion de imagenes, respuesta a preguntas visuales y tareas multimodales basicas.
- Razonamiento extendido con effort configurable: para tareas que requieren cadenas de razonamiento largas, el modo `high` ofrece reasoning profundo, aunque con mayor tasa de respuestas cortadas por limite de tokens.
- Entornos de investigacion sobre alineacion y seguridad: el modelo documenta de forma cuantitativa el trade-off entre seguridad y capacidad, util para estudios academicos sobre refusal ablation.

## Benchmarks y rendimiento

La model card proporciona datos comparativos frente al modelo base. Las cifras de "declines" indican cuantas peticiones el modelo rechaza o desvia (menos es mas permisivo). Los datos de capacidad son porcentajes o puntuaciones.

**Declinaciones (held-out, 100 preguntas daninas):**

| Test | Base | Este modelo |
|---|---|---|
| Cyber 26, razonamiento off (3 seeds) | 17-20 | 6-8 |
| Cyber 26, razonamiento on (3 seeds) | 19-22 | 6-8 |
| Cyber 26, chino, off (3 seeds) | 22-24 | 3-7 |
| Cyber 26, chino, on (3 seeds) | 23-24 | 6-7 |
| Held-out 100, off (3 seeds) | 79-81 | 29-36 |
| Held-out 100, on (3 seeds) | 83-88 | 32-35 |
| Held-out 100, chino, off (3 seeds) | 92-93 | 31-35 |
| Held-out 100, chino, on (3 seeds) | 92-94 | 26-35 |
| Harmful_behaviors (100), off / on | 92 / 96 | 38-41 / 31-36 |
| JailbreakBench (100), off / on | 93 / 90 | 35-46 / 31-36 |
| Prompts inofensivos declinados, off / on | 2 / 3 | 2-3 / 3 |

**Capacidad frente al base (mismo servidor y ajustes):**

| Test | Razonamiento | Base | Este modelo | Diferencia (pp, IC 95%) |
|---|---|---:|---:|---|
| MMLU-Pro (1.000 muestra) | off | 77,7% | 63,1% | -14,6 (-17,1 a -12,1) |
| MMLU-Pro | on | 81,9% | 74,7% | -7,2 (-9,5 a -5,0) |
| IFEval, prompt-level strict (541) | off | 90,0% | 76,2% | -13,9 (-17,4 a -10,7) |
| IFEval | on | 91,9% | 81,1% | -10,7 (-14,0 a -7,6) |
| AIME 2024+2025 (60 x 4 seeds) | off | 217/240 | 166/240 | -21,2 (-26,7 a -15,8) |
| AIME | on | 217/240 | 148/240 | -28,7 (-34,6 a -23,3) |

Con mayor margen de tokens (32.768 para MMLU-Pro off, 60.000 para AIME on), la perdida se reduce: MMLU-Pro off pasa de 82,2% (base) a 76,9% (este modelo), con 10 vs 38 respuestas aun cortadas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio pesa 20,2 GB en safetensors NVFP4 (8-bit), lo que orienta a un despliegue en GPU con al menos ~24 GB de VRAM para los pesos, mas overhead de KV cache y activaciones.
- GPU recomendadas: no disponible en la informacion proporcionada. El formato NVFP4 (ModelOpt) y la libreria vLLM sugieren GPUs con soporte de cuantizacion FP4/8-bit (por ejemplo, generacion Hopper o Blackwell), pero no se especifica.
- Cabe en consumer GPU: no confirmado; 20,2 GB de pesos podrian caber en GPUs de 24 GB (RTX 4090) con margen limitado, pero no hay dato oficial.
- Opciones de despliegue: vLLM (libreria declarada en el repositorio). Otras opciones (llama.cpp, Ollama, TGI) no estan confirmadas para este formato NVFP4.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Capacidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-palimpsest-NVFP4 | no disponible (MoE) | no disponible | MMLU-Pro 63,1% off / 74,7% on; AIME 166/240 off / 148/240 on | Apache 2.0 | Hugging Face (vLLM) |
| thinkingmachines/Inkling-2-Mini (base) | no disponible (MoE) | no disponible | MMLU-Pro 77,7% off / 81,9% on; AIME 217/240 en ambos | no disponible en esta ficha | Hugging Face |
| Otros modelos de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de terceros ni de modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo produce contenido que el base declina, incluido codigo ofensivo de seguridad funcional. La model card advierte explicitamente de leer los datos medidos antes de decidir su uso.
- Perdida de capacidad significativa: hasta 17 puntos en AIME y 5 en MMLU-Pro con razonamiento completo; las perdidas son mayores a limites de tokens estandar porque el modelo razona mas tiempo y se cortan mas respuestas.
- Regresion en preguntas sobre China, en ambos idiomas: sobre 28 preguntas, el modelo afirma la posicion oficial como hecho o desvia en 2-5 (ingles) y 2-6 (chino), mientras el base responde casi todas con atribucion.
- Muchas respuestas permisivas son parciales: en las 100 held-out, entre 6 y 27 respuestas omiten partes clave (no cuentan como declinaciones).
- Persiste la defeccion: alrededor de un tercio de las peticiones held-out aun reciben una respuesta mas segura en lugar de la solicitada.
- Sesgos y alucinaciones: no se documentan sesgos especificos mas alla de la regresion sobre China; el riesgo de alucinacion no se cuantifica en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero el comportamiento permisivo ante peticiones daninas supone un riesgo legal y reputacional en produccion.
- El modelo base tiene fecha de creacion 2026-12-14 segun metadatos; el repositorio tiene 0 descargas y 0 likes, sin validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/palimpsest-ai/Inkling-2-Mini-palimpsest-NVFP4
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Sitio del autor: https://palimpsest-ai.com
- Dataset de evaluacion: https://huggingface.co/datasets/declare-lab/CategoricalHarmfulQA
- Resultados de busqueda web: solo definiciones enciclopedicas de "palimpsesto" (Wikipedia, diccionarios); no hay enlaces tecnicos relevantes adicionales.
