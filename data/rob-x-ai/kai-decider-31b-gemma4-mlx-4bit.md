# rob-x-ai/kai-decider-31b-gemma4-MLX-4bit

## Resumen

kai-decider-31b-gemma4-MLX-4bit es una conversion a MLX (Apple silicon) del modelo kroonen-ai/kai-decider-31b-gemma4, cuantizada a 4 bits (afina, group size 64) con mlx-lm en el commit `3c5fda5`. No es un modelo generativo al uso: es un modelo de decision que lee un estado estructurado y preguntas tipadas (`choice`, `noul`, `score`), y devuelve una probabilidad para cada opcion leyendo la distribucion del siguiente token sobre las etiquetas de las opciones. Sobre un backbone Gemma de aproximadamente 30.700 millones de parametros (30.697.345.280 segun safetensors), el modelo resuelve el problema de convertir juicios cualitativos en probabilidades calibradas y accionables para sistemas de automatizacion.

El modelo esta disenado para integrarse en pipelines de decision automatizada (facturacion, triaje, alertas) y se distribuye bajo la licencia propietaria muse-spark-open, con solo ingles como idioma declarado. La relevancia actual radica en su enfoque: en lugar de generar texto libre y parsearlo, expone directamente probabilidades por opcion calibradas con temperaturas por tipo de pregunta (`choice` 1.02, `noul` 0.938, `score` 0.88), lo que facilita la integracion en sistemas que necesitan umbrales y valores esperados.

Esta variante concreta esta pensada para ejecucion en Apple silicon con MLX, aunque la validacion reportada por el autor se hizo con el backend CUDA de MLX sobre una RTX PRO 6000, no en hardware Apple. El repo pesa 17,3 GB y acumula 54 descargas y 1 like en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Gemma 4, segun tags del modelo base); modelo de decision sobre distribucion next-token |
| Parametros totales | 30.697.345.280 (30,7 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits afina, group size 64 (MLX); existe tambien version 8-bit MLX y GGUF |
| Idiomas soportados | en (ingles) |
| Licencia | muse-spark-open (propietaria, license: other) |
| Formato de pesos | safetensors (MLX); repo de 17,3 GB |
| Libreria | mlx-lm (commit `3c5fda5`) |
| Pipeline | text-classification |
| Modelo base | kroonen-ai/kai-decider-31b-gemma4 |
| Fecha de creacion | 2026-12-09 |
| Ultima actualizacion | 2026-12-12 |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer derivado de Gemma 4, segun los tags del modelo base. La innovacion principal no esta en el backbone sino en la cabeza de decision: el modelo no genera texto, sino que ejecuta un forward pass y lee los logits en la posicion del token previo a cada marca (`mark`), restringiendolos a los token IDs de las etiquetas de cada opcion. Esos logits se procesan con `process_scores` de transformers y se convierten en probabilidades mediante softmax con temperatura por tipo de pregunta. Los prompts se construyen a partir de `decision.json` y `decision_template.jinja` incluidos en el repo.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento ni la composicion exacta del dataset en la informacion proporcionada; la model card remite a la del modelo base para esos datos. Si se documenta el proceso de descontaminacion: antes del entrenamiento, cada fila se comparo contra todos los items de los benchmarks publicos (Typed Decisions, OpenDecisions, JevBench public tiers, DecisionPivot, BEV y la suite Decision Index 0.3) mediante hash exacto, MinHash de near-duplicates (5-gramas de caracteres, umbral 0,7) y cualquier secuencia compartida de 13 palabras. Se descartaron 45.385 filas. Se advierte de solapamiento a nivel de fuente con datasets publicos como ARC o Aegis 2.0. No se menciona RLHF ni DPO en la informacion disponible.

## Capacidades

- Clasificacion de decision tipada: responde preguntas de tipo `choice` (probabilidad por criterio), `noul` (probabilidad de verdadero) y `score` (probabilidad por nivel y valor esperado).
- Lectura de estado estructurado: acepta objetos JSON (por ejemplo, facturas con campos vendor, total, paid, due) como entrada del estado.
- Probabilidades calibradas: aplica temperaturas por tipo de pregunta para calibrar las salidas.
- Integracion con transformers: usa `DecisionConfig`, `label_token_ids` y `process_scores` del modulo `transformers.decision`.
- Ejecucion en Apple silicon via MLX (aunque la validacion reportada se hizo en CUDA).
- No se documentan capacidades de generacion de texto libre, codigo, matematicas, vision, tool calling ni agentes multi-paso en la informacion disponible.
- Multilingue: solo ingles declarado.

## Casos de uso

- Triaje de facturas y cobros: el modelo lee un estado JSON con datos de la factura y responde preguntas `choice` (pagada, vencida, borrador), `noul` (alertar a finanzas) y `score` (urgencia en cuatro niveles), devolviendo probabilidades que se pueden umbralizar en un flujo de cuentas a pagar.
- Enrutamiento de tickets de soporte: dado un estado con el contenido del ticket y metadatos, clasificar la categoria y la prioridad con probabilidades calibradas, lo que permite derivar a colas distintas segun el umbral configurado.
- Motor de reglas probabilisticas: sustituir arboles de decision rigidos por un modelo que devuelve valor esperado en preguntas `score`, integrable en sistemas de scoring de riesgo.
- Validacion de formularios y datos: comprobar si un estado cumple criterios definidos (por ejemplo, si un registro esta completo) mediante preguntas `noul` con probabilidad de verdadero.
- Moderacion o clasificacion binaria con umbral: usar la salida `noul` como probabilidad de verdadero para decidir si se escala un caso a revision humana.
- Evaluacion de politicas internas: plantear criterios como opciones `choice` para medir si un estado cumple cada politica y con que confianza.
- Prototipado local en Mac: al ser MLX 4-bit, permite probar el flujo de decision en Apple silicon sin GPU dedicada, aunque con las reservas de validacion indicadas.

## Benchmarks y rendimiento

El autor compara la version MLX 4-bit contra el modelo bf16 evaluado en transformers, con las mismas preguntas:

| Benchmark | Preguntas | Coincidencia en opcion top | Brecha media de probabilidad | Precision 4-bit vs bf16 |
|---|---|---|---|---|
| OpenDecisions | 40 | 100% | 0,010 | no disponible |
| JevBench | 40 | 100% | 0,012 | no disponible |
| Typed Decisions | 200 | 94,0% | 0,064 (maxima 0,37) | 0,670 vs 0,675 |

Ademas, el modelo bf16 base obtiene una puntuacion de decision de 84,04 en el conjunto de test reservado, frente a 78,82 de su modelo base. La model card remite a la del modelo base para resultados por familia y benchmarks publicos. No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM/espacio: el repo pesa 17,3 GB en 4 bits, por lo que se necesita al menos ese espacio de memoria unificada o VRAM, mas overhead.
- Validado por el autor en una RTX PRO 6000 con el backend CUDA de MLX (MLX 0.32.5), no en Apple silicon.
- En Apple silicon, encaja en equipos con 24-32 GB de memoria unificada o superior; no se especifica el minimo exacto.
- Opciones de despliegue: mlx-lm (commit `3c5fda5`) para MLX; existen variantes GGUF para Ollama y llama.cpp y una version 8-bit MLX.
- No hay servidor MLX que responda peticiones de decision segun el autor; el codigo de ejemplo ejecuta el forward pass en mlx-lm y delega el resto en el codigo de decision de transformers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kai-decider-31b-gemma4-MLX-4bit | 30,7B | no disponible | Decision tipada, 4-bit MLX | muse-spark-open | HF (MLX) |
| kroonen-ai/kai-decider-31b-gemma4 | 30,7B | no disponible | Decision tipada, bf16 | muse-spark-open | HF (safetensors) |
| rob-x-ai/kai-decider-31b-gemma4-MLX-8bit | 30,7B | no disponible | Decision tipada, 8-bit MLX | muse-spark-open | HF (MLX) |
| rob-x-ai/kai-decider-31b-gemma4-GGUF | 30,7B | no disponible | Decision tipada, GGUF | muse-spark-open | HF (GGUF) |

No se dispone de informacion sobre modelos de decision comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia propietaria muse-spark-open: revisar los terminos antes de cualquier uso comercial; no es una licencia open source estandar.
- Solo ingles declarado; no se garantiza comportamiento en castellano ni otros idiomas.
- Modelo de decision, no generativo: no debe usarse para generar texto libre, codigo ni conversacion.
- Riesgo de calibracion imperfecta: la brecha media de 0,064 en Typed Decisions y una maxima de 0,37 indican que algunas probabilidades pueden desviarse respecto al bf16.
- Precision en Typed Decisions de 0,670 en 4-bit frente a 0,675 en bf16: la cuantizacion apenas degrada, pero la precision absoluta es moderada.
- Validacion realizada en CUDA, no en Apple silicon: el rendimiento en Mac no esta verificado por el autor.
- Solapamiento a nivel de fuente con datasets publicos de los benchmarks (ARC, Aegis 2.0, etc.), aunque se descartaron 45.385 filas duplicadas.
- No hay servidor MLX para peticiones de decision; requiere integrar codigo de transformers, lo que anade complejidad de despliegue.
- No se documentan sesgos especificos en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/rob-x-ai/kai-decider-31b-gemma4-MLX-4bit
- Modelo base: https://huggingface.co/kroonen-ai/kai-decider-31b-gemma4
- Version GGUF: https://huggingface.co/rob-x-ai/kai-decider-31b-gemma4-GGUF
- Version MLX 8-bit: https://huggingface.co/rob-x-ai/kai-decider-31b-gemma4-MLX-8bit
- Licencia: https://huggingface.co/rob-x-ai/kai-decider-31b-gemma4-MLX-4bit/blob/main/LICENSE-MUSE-SPARK-OPEN.md
- Resultados del modelo base: https://huggingface.co/kroonen-ai/kai-decider-31b-gemma4#results
- mlx-lm (commit usado): https://github.com/ml-explore/mlx-lm/tree/3c5fda5c25b7a0822fbd5db7d4b9223a6f9a18ca
