# RolandFlyBoy/piccolo-1

## Resumen

Piccolo 1 es un modelo de lenguaje conversacional de tamano extremadamente reducido (41.952.768 parametros, aproximadamente 42 millones) desarrollado por Roland Selmer (usuario RolandFlyBoy en Hugging Face). A diferencia de la mayoria de modelos publicados, no es un ajuste fino de un modelo existente: fue construido desde cero, incluido su propio tokenizer con un vocabulario de 32.768 tokens entrenado sobre un corpus propio. La arquitectura es un transformer denso basado en Qwen3ForCausalLM, con 8 capas, dimension oculta de 512 y 8 cabezas de atencion (4 cabezas KV), con embeddings atados.

El modelo esta disenado para ejecutarse en practicamente cualquier portatil o telefono, lo que lo situa en la categoria de los llamados SLM (small language models) ultracompactos. Su ventana de contexto es de solo 2.048 tokens y esta entrenado exclusivamente en ingles. El autor lo presenta explicitamente como un experimento sobre hasta donde puede llegar un modelo de este tamano y como ejemplo reproducible de construccion de un modelo de lenguaje de principio a fin, no como un asistente util para produccion.

La relevancia de Piccolo 1 es principalmente metodologica y educativa: documenta de forma inusualmente detallada todo el pipeline de entrenamiento (pretraining, mid-training, SFT, warm-up de formato y RL con GRPO/CISPO), las fuentes de datos con sus licencias y los resultados de evaluacion, incluidos los malos. Es un caso de estudio util para investigadores interesados en el entrenamiento de modelos pequenos y en las tecnicas de alineacion aplicadas a escala minima.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer denso) |
| Parametros totales | 41.952.768 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | no disponible (el repo incluye safetensors y GGUF; no se detallan variantes) |
| Idiomas soportados | ingles (en) |
| Licencia | Gemma Terms of Use (incluye Gemma Prohibited Use Policy) |
| Formato de pesos | safetensors, GGUF, MLX |
| Capas / dimension oculta / cabezas | 8 / 512 / 8 (4 cabezas KV) |
| Vocabulario | 32.768 tokens (tokenizer propio) |
| Embeddings atados | si |
| Checkpoint publicado | 20261205-110107-grpo/final |
| Tamano del repositorio | 0,6 GB |

## Arquitectura y entrenamiento

Piccolo 1 es un transformer denso decoder-only con la configuracion Qwen3ForCausalLM: 8 capas, dimension oculta de 512, 8 cabezas de atencion con 4 cabezas KV (GQA) y embeddings atados entre entrada y salida. El tokenizer, con vocabulario de 32.768 tokens, fue entrenado especificamente para este modelo sobre su propio corpus, lo que lo diferencia de los modelos que reutilizan tokenizers de terceros.

El entrenamiento se realizo en cinco etapas documentadas: pretraining sobre 850.132.992 tokens (fineweb-edu, dclm-baseline, cosmopedia-v2, finemath-4plus, python-edu y Wikipedia en ingles), mid-training sobre 127.401.984 tokens (texto sintetico tipo libro de texto generado con gemma-3-12b y phi-4), SFT sobre 740.294.656 tokens, un warm-up de formato adicional de 3.473.408 tokens y una fase final de RL con GRPO (variante CISPO) sobre 25.600 respuestas. Los datos de chat incluyen conversaciones escritas por gemma-3-12b y tareas generadas por el propio modelo. La innovacion destacable no es arquitectonica sino de proceso: la trazabilidad completa de etapas, fuentes de datos y licencias por fichero, inusual en modelos de este tamano.

## Capacidades

- Generacion de texto conversacional en ingles, con formato de chat multi-turno.
- Razonamiento aritmetico basico y conversion de unidades en tareas con plantilla de respuesta (con errores frecuentes fuera de ese formato).
- Generacion de JSON y respuestas con restricciones de formato (listas con vinetas, limite de palabras) gracias al warm-up de formato y al RL.
- Seguimiento parcial de instrucciones (IFEval prompt strict de 0,124, muy bajo).
- Manejo de preguntas de identidad y de preguntas sin respuesta (conversaciones de identidad y de "preguntas incognoscibles" en el SFT).
- Capacidades de codigo muy limitadas: el corpus incluye python-edu, pero no se documentan resultados de HumanEval ni similares.
- No soporta tool calling ni function calling documentado.
- No soporta razonamiento agente multi-paso de forma fiable.
- No dispone de modo thinking, vision ni audio.
- Multilingue: no; solo ingles.

## Casos de uso

- Docencia y divulgacion sobre entrenamiento de LLM: el modelo sirve como ejemplo completo y reproducible de pipeline (pretraining, SFT, RL) para cursos y talleres, ya que el autor documenta etapas, runs y fuentes de datos con sus licencias.
- Experimentacion en dispositivos de borde: con 42 millones de parametros cabe en cualquier portatil o telefono; util para probar integraciones de inferencia local (llama.cpp, MLX) sin requisitos de hardware.
- Pruebas de pipelines de evaluacion: sus resultados publicados (CORE 0,088, hellaswag 0,283, IFEval 0,124) permiten validar arneses de evaluacion y comparar metricas en modelos minimos.
- Generacion de texto de relleno o sintetico en entornos de prueba: para tests de UI, demos de chat o simulaciones donde la calidad factual no importa y el coste computacional debe ser minimo.
- Investigacion en alineacion a escala minima: la fase GRPO/CISPO sobre 25.600 respuestas es un caso de estudio para estudiar el efecto del RL en modelos de muy pocos parametros.
- Prototipado de formatos estructurados: para experimentar con salidas JSON y respuestas con restricciones de formato antes de escalar a modelos mayores.
- No es adecuado para atencion al cliente, generacion de codigo en produccion, tareas factuales, salud, derecho ni ningun uso donde la precision importe.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---:|
| Validation bits per byte (base) | 1,068 |
| CORE (base) | 0,088 |
| hellaswag (base) | 0,283 |
| arc_easy (base) | 0,449 |
| sciq (base) | 0,597 |
| piqa (base) | 0,581 |
| blimp (base) | 0,734 |
| lambada_openai (base) | 0,225 |
| IFEval prompt strict | 0,124 |
| Clean stops | 0,930 |
| Identity | 0,500 |
| Preferencia sobre el anterior campeon de chat | 0,595 ±0,058 |
| Task suite, greedy pass@1 (media) | 0,52 |

Las puntuaciones de chat corresponden al run 20261205-135347-eval-20261205-110107-grpo-final. No se han publicado comparaciones directas con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp16 (42 millones de parametros), y del orden de 100-200 MB en cuantizaciones de 4 bits; el repo completo ocupa 0,6 GB.
- GPU recomendadas: ninguna en particular; el modelo cabe en cualquier GPU consumer, incluida una GTX 1050 o integradas modernas.
- Cabe en GPU consumer: si, en todas; tambien en CPU y en telefonos.
- Opciones de despliegue: transformers (libreria nativa), llama.cpp y Ollama mediante los pesos GGUF del repo, MLX para Apple Silicon, y text-generation-inference (el modelo declara endpoints_compatible).
- Latencia y throughput estimados: no disponibles; por tamano, la inferencia en CPU deberia ser interactiva, pero no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---:|---:|---|---|
| Piccolo 1 | 41,9 M | 2.048 | Gemma Terms of Use | Entrenado desde cero, tokenizer propio, solo ingles |
| SmolLM2-135M | 135 M | 8.192 | Apache 2.0 | Ajuste de un modelo mayor; mas capacidad y contexto |
| Qwen2.5-0.5B | 494 M | 32.768 | Apache 2.0 | Un orden de magnitud mas grande; multilingue |
| TinyLlama-1.1B | 1.100 M | 2.048 | Apache 2.0 | Mayor calidad, mayor coste de inferencia |

No se dispone de comparaciones de rendimiento directas entre Piccolo 1 y estos modelos en la informacion proporcionada; la tabla contrasta solo especificaciones publicas.

## Limitaciones y advertencias

- El propio autor advierte de que gran parte de lo que escribe es poco fiable: afirma hechos falsos con seguridad y puede derivar en texto incoherente.
- Riesgo alto de alucinacion y de perdida de coherencia en conversaciones largas; puede repetirse y olvidar turnos anteriores.
- Contexto muy limitado (2.048 tokens), insuficiente para documentos largos o dialogos extensos.
- Solo ingles; no conoce nada posterior a la recoleccion de sus datos de entrenamiento.
- Responde a algunas preguntas numericas que no son tareas con la plantilla de tarea ("Answer: 160"), errata documentada como E-168.
- Licencia Gemma Terms of Use: el uso comercial esta sujeto a esas condiciones y a la Gemma Prohibited Use Policy, aunque el modelo no sea de Google.
- El autor lo define explicitamente como "no un asistente util"; no debe usarse para hechos, noticias, salud, derecho ni decisiones que importen.
- Resultados de evaluacion muy bajos (CORE 0,088, IFEval 0,124) que confirman su falta de fiabilidad en tareas de conocimiento e instrucciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RolandFlyBoy/piccolo-1
- Licencia Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Dataset fineweb-edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset dclm-baseline 1.0: https://huggingface.co/datasets/mlfoundations/dclm-baseline-1.0-parquet
- Dataset SmolLM-Corpus (cosmopedia-v2, python-edu): https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
- Dataset finemath: https://huggingface.co/datasets/HuggingFaceTB/finemath
- Dataset smol-smoltalk: https://huggingface.co/datasets/HuggingFaceTB/smol-smoltalk
- Dataset Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
