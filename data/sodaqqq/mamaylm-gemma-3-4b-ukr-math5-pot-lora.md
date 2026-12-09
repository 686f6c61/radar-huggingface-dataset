# sodaqqq/mamaylm-gemma-3-4b-ukr-math5-pot-lora

## Resumen

El modelo `sodaqqq/mamaylm-gemma-3-4b-ukr-math5-pot-lora` es un adaptador LoRA (entrenado con QLoRA de 4 bits) sobre el modelo base `INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0`, una variante de Gemma 3 de 4.000 millones de parametros adaptada al ucraniano por INSAIT. El adaptador lo publica el usuario sodaqqq en el contexto del curso UCU Artificial Intelligence 2026 (Homework 4) y su unico proposito es resolver problemas de matematicas de quinto de primaria en ucraniano mediante la tecnica Program-of-Thought: el modelo razona en ucraniano, genera un bloque de codigo Python ejecutable y el resultado se calcula fuera del modelo.

La innovacion principal no esta en el modelo sino en el pipeline de generacion de datos: se usa `Qwen/Qwen3-4B` como profesor para generar soluciones verificadas por ejecucion en sandbox AST-restricto y rechazo de soluciones con respuestas hardcodeadas, logrando 1215 ejemplos validos de 1220 (99,59%). El adaptador resultante alcanza un 98,37% de exactitud en el conjunto de validacion fijo de 306 problemas, frente al 84,64% del modelo base sin adaptar.

Es relevante como ejemplo reproducible de destilacion de capacidades de razonamiento matematico y tool use en un modelo pequeno (4B) y en un idioma de bajos recursos como el ucraniano, con un coste de entrenamiento de 2659,9 segundos en una unica NVIDIA T4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (QLoRA) sobre transformer decoder-only Gemma 3 (multimodal, vision tower congelado) |
| Parametros totales | 2.520.025.456 en el modelo base; adaptador con 29.802.496 parametros entrenables (1,1826%) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Base en 4-bit NF4 con doble cuantizacion y `bnb_4bit_compute_dtype=torch.float32`; adaptador en safetensors fp32 |
| Idiomas soportados | ucraniano (uk) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); el modelo base se descarga aparte |
| Tamano del repo | 0,2 GB |
| Libreria | peft |
| Modelo base | INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0 |
| Descargas / likes | 0 / 0 |
| Fecha de creacion | 2026-12-09 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre las proyecciones lineales del `language_model` del modelo base (`q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj`), dejando el vision tower congelado y sin tocar. La configuracion LoRA es `r=16`, `alpha=32`, `dropout=0.05`, con atencion `eager` para evitar desbordamientos NaN en fp16 de Gemma 3 sobre T4. El entrenamiento usa 1,0 epoca (60 pasos de optimizador), batch efectivo 16, `paged_adamw_8bit` con schedule coseno (`lr=0.0002`, warmup 6%) y enmascaramiento de perdida solo en la completion (tokens de prompt a `-100`). La perdida media final de entrenamiento es 0,22258 y el tiempo total 2659,9 segundos en una T4.

Los datos de entrenamiento provienen de un split estratificado fijo 80/20 del `train.csv` de la competicion (1220 entrenamiento / 306 validacion, estratificado por `(skill, answer_type)` con `seed=42`). Para cada problema, `Qwen/Qwen3-4B` genera un plan de solucion en ucraniano seguido de un bloque Python que usa `Decimal`, `Fraction`, `gcd`, `lcm`, `isqrt` y `round_half_up`. Cada solucion se ejecuta en un sandbox Python restringido por AST y se conserva solo si la ejecucion coincide exactamente con la respuesta de referencia, la verificacion AST confirma computo real (sin literales de respuesta hardcodeados) y no hay meta-leakage. Una segunda pasada re-muestrea los fallos con pistas de `train_fold` y tipo de respuesta esperado, dando `{'pass_1': 1119, 'pass_2': 96, 'pass_3': 0}`.

## Capacidades

- Razonamiento matematico en ucraniano para problemas de quinto de primaria: aritmetica, decimales, fracciones, MCD/mcm, redondeo, ecuaciones, conversiones de unidades, geometria, porcentajes, medias y problemas de una y dos etapas.
- Program-of-Thought: genera un plan de solucion en ucraniano y un bloque de codigo Python ejecutable que calcula la respuesta de forma exacta.
- Tool use / ejecucion de codigo: el modelo esta entrenado para invocar herramientas Python (`Decimal`, `Fraction`, `gcd`, `lcm`, `isqrt`, `round_half_up`) y devolver el resultado de la ejecucion.
- Cobertura de 29 habilidades curriculares segun la model card.
- Capacidad multilingue limitada al ucraniano en esta especializacion (el modelo base es de INSAIT, orientado a bulgaro e idiomas de la region, pero el adaptador solo se entrena en ucraniano).
- No se documentan capacidades de vision, audio, agentes multi-paso genericos ni thinking mode explicito; el vision tower queda congelado y sin entrenar.

## Casos de uso

- Evaluacion academica automatizada de problemas de matematicas de quinto de primaria en ucraniano: el modelo genera un plan y un bloque Python, se ejecuta en sandbox y se compara con la respuesta esperada; util para corregir tareas de forma exacta sin depender de la aritmetica del propio LLM.
- Tutor educativo con verificacion: en una plataforma de aprendizaje, el modelo explica el plan de solucion en ucraniano y el sistema ejecuta el codigo para mostrar el resultado exacto, reduciendo errores de calculo.
- Generacion de datos sinteticos para matematicas en ucraniano: el pipeline de rejection sampling con verificacion AST sirve como receta para crear datasets de entrenamiento de alta calidad en idiomas de bajos recursos.
- Investigacion en destilacion con profesor abierto: como caso reproducible de destilacion de `Qwen/Qwen3-4B` a un modelo de 4B con LoRA, con coste de entrenamiento inferior a una hora en T4.
- Base para adaptadores de matematicas en otros idiomas o niveles: la receta (QLoRA 4-bit + verificacion por ejecucion + rechazo de hardcoding) es portable a otros curriculos y lenguas.
- Benchmark interno de Program-of-Thought: sirve como referencia de exactitud (98,37% en 306 problemas) frente a prompting con tool use y majority voting sobre el modelo base.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el `val_fold.csv` fijo de 306 problemas:

| Modelo y metodo | Exactitud de validacion | Tool exec OK |
|---|---|---|
| MamayLM-Gemma-3-4B-IT-v1.0 (tool use, greedy k=1) | 84,64% | 98,0% |
| `google/gemma-3-4b-it` (tool use + Maj@5) | 94,44% | 99,0% |
| Este adaptador LoRA SFT (tool use, greedy k=1) | 98,37% (301/306) | 100,0% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el modelo base en 4-bit NF4 ocupa aproximadamente 2-3 GB de pesos; con overhead de activaciones y contexto, se puede ejecutar en GPUs consumer de 8-12 GB. En fp16 completo, el modelo base de 2.520 millones de parametros requiere aproximadamente 5-6 GB de pesos mas overhead.
- GPU recomendadas: NVIDIA T4 (usada en el entrenamiento), RTX 3060 12 GB, RTX 4070, RTX 4090, A100 y H100 para mayor throughput.
- Cabe en GPU consumer: si, en RTX 3060 12 GB o superiores con cuantizacion 4-bit.
- Opciones de despliegue: `transformers` + `peft` (combinacion documentada en la model card), vLLM con soporte de adaptadores LoRA, TGI y llama.cpp/Ollama si se convierte el modelo fusionado a GGUF (no documentado por el autor).
- Latencia y throughput: no disponibles. El entrenamiento completo tardo 2659,9 segundos en una T4 con 60 pasos de optimizador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (sobre MamayLM-Gemma-3-4B-IT) | 2,52B base + 29,8M adaptador | no disponible | 98,37% (306 problemas) | gemma | Hugging Face, 0 descargas |
| MamayLM-Gemma-3-4B-IT-v1.0 (base) | 2,52B | no disponible | 84,64% (tool use greedy) | gemma | Hugging Face (INSAIT) |
| `google/gemma-3-4b-it` (tool use + Maj@5) | 4B aprox. | no disponible | 94,44% | gemma | Hugging Face |
| `Qwen/Qwen3-4B` (profesor usado para generar datos) | 4B aprox. | no disponible | no evaluado en esta tarea | Apache 2.0 (segun el modelo original) | Hugging Face |

La comparativa se limita a los modelos reportados en la model card; no hay datos publicados de otros adaptadores ucranianos de matematicas para contrastar.

## Limitaciones y advertencias

- Especializacion muy estrecha: solo problemas de matematicas de quinto de primaria en ucraniano; el rendimiento fuera de ese dominio no esta evaluado y probablemente sea deficiente.
- Dependencia de ejecucion de codigo: la exactitud del 98,37% se mide con tool use y ejecucion en sandbox; sin ejecutar el codigo generado, el modelo no produce la respuesta final por si mismo.
- Riesgo de alucinacion en el plan de solucion: aunque el codigo se verifica en entrenamiento, en inferencia el modelo puede generar codigo invalido o con logica incorrecta; se recomienda sandbox y validacion AST en produccion.
- Sesgos: no documentados por el autor; al entrenarse solo con problemas de un curriculo ucraniano concreto, puede fallar en variantes regionales o terminologia no vista.
- Limitacion de idioma: solo ucraniano; no se garantiza calidad en russo, bulgaro ni otros idiomas.
- Licencia Gemma: el uso comercial esta sujeto a los Gemma Terms of Use, que imponen restricciones de uso aceptable y obligaciones de atribucion; revisar antes de desplegar en produccion.
- Datos de validacion: el 98,37% se mide sobre un split fijo de 306 problemas del propio dataset de la competicion; no hay evaluacion en un conjunto externo independiente.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso en produccion ni de validacion por terceros.
- No se documenta la longitud de contexto soportada ni el comportamiento con prompts largos.

## Enlaces

- Hugging Face: https://huggingface.co/sodaqqq/mamaylm-gemma-3-4b-ukr-math5-pot-lora
- Modelo base: https://huggingface.co/INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0
- Modelo profesor: https://huggingface.co/Qwen/Qwen3-4B
- Gemma 3 4B IT: https://huggingface.co/google/gemma-3-4b-it
- Terminos de licencia Gemma: https://ai.google.dev/gemma/terms
- Curso UCU Artificial Intelligence 2026: no disponible
