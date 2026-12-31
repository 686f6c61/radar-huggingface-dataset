# soumandal/part2027-p2-qwen3-4b-lora-v4.0

## Resumen

`soumandal/part2027-p2-qwen3-4b-lora-v4.0` es un adaptador LoRA sobre el modelo base Qwen/Qwen3-4B-Instruct-2507, desarrollado por el equipo SampleSizeOne (run `samplesizeone_1`) para la tarea PART 2027 (Parameterized Argumentative Reasoning Task, ArgMining 2027) en sus dos subtareas, binaria y multi-etiqueta. En lugar de resolver el problema de razonamiento argumentativo de extremo a extremo, el adaptador lee el documento completo y escribe su grafo de ataques linea a linea; un solver simbolico externo (semantica fundamentada de Dung) se encarga de la respuesta final.

El modelo tiene 4.022B parametros base y 66.1M parametros entrenables en el adaptador (4.089B en total), con un contexto que hereda del base Qwen3-4B-Instruct-2507 (no disponible en la informacion proporcionada). Se entreno en BF16 sobre 24.700 documentos (media de 1.178 tokens, maximo 9.424) durante 1 epoca y 1.966 pasos, con 3,19 horas de computo en una A100 80GB. La relevancia practica reside en su enfoque neuro-simbolico: el adaptador extrae la estructura del grafo de ataques y el solver garantiza coherencia logica, lo que explica los resultados casi perfectos en los conjuntos de test oficiales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-4B-Instruct-2507) con adaptador LoRA (r=32, alpha=64) |
| Parametros totales | 4.089B (4.022B base + 66.1M entrenables) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en BF16/safetensors; el modelo base soporta las cuantizaciones de Qwen3-4B) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (PEFT/LoRA) |
| Modulos objetivo del LoRA | `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj` |
| Tamano del repositorio | 0.3 GB |
| Motor de inferencia recomendado | vLLM (BF16, decodificacion greedy) |

## Arquitectura y entrenamiento

El adaptador es un LoRA aplicado al modelo Qwen3-4B-Instruct-2507 con rango 32, alpha 64 y dropout 0.05 sobre los siete modulos lineales del transformer. El entrenamiento uso BF16, AdamW (lr 2e-4, betas 0.9/0.99, sin weight decay), calentamiento de 20 pasos, decaimiento coseno, grad clip 1.0, batching por presupuesto de tokens y perdida calculada solo sobre tokens de respuesta, durante 1 epoca (1.966 pasos). Se uso una unica NVIDIA A100 80GB en 3,19 horas.

Los datos de entrenamiento suman 24.700 documentos (media 1.178 tokens, maximo 9.424): 5.700 del conjunto de entrenamiento del organizador, 5.000 puzzles sinteticos en formato PART, 3.000 con formulaciones de ataque generadas con plantillas de Qwen2.5-7B-Instruct, y 11.000 de dos generadores adicionales (declaraciones de apoyo/neutrales, ataques negados y multiobjetivo, layouts adicionales, hasta 220 testigos). No se usaron APIs cerradas ni comerciales.

La innovacion clave es el diseno neuro-simbolico: el adaptador no responde directamente a las preguntas, sino que emite una representacion estructurada (`Speaker>Target` o `Speaker=CLAIM` por linea, mas una linea `ASSERTERS:`). Sobre esa salida se aplican un parser regex, comprobaciones de validez sin etiquetas, agrupacion por nombre (name grounding), votacion ponderada y reintentos por trozos, y finalmente un solver de semantica fundamentada de Dung resuelve ambas subtareas.

## Capacidades

- Extraccion de grafos de ataques argumentativos de documentos completos, emitiendo una linea por declaracion en el orden original.
- Salida estructurada con esquema fijo (`Speaker>Target1,Target2`, `Speaker=CLAIM`, `ASSERTERS: name1, name2`), parseable con regex.
- Ataques multiobjetivo (`Speaker>Target1,Target2`) y declaraciones de apoyo/neutrales (`Speaker=CLAIM`).
- Razonamiento multi-paso mediante integracion con un solver simbolico externo (semantica de Dung), no de forma autonoma.
- Soporte de documentos largos: hasta 9.424 tokens en entrenamiento y 200-500 declaraciones en los conjuntos de test.
- Generacion de texto con decodificacion greedy determinista.
- Capacidades de tool calling, function calling, agentes y vision: no disponibles en la informacion proporcionada.
- Modo thinking desactivado explicitamente en el ejemplo de uso (`enable_thinking=False`, etiquetas think deshabilitadas).

## Casos de uso

- Investigacion en argumentacion computacional: evaluar el rendimiento de sistemas neuro-simbolicos en tareas PART 2027 reproduciendo el pipeline completo (adaptador + parser regex + validez + votacion + solver de Dung).
- Extraccion de grafos de ataques para analisis de debates: procesar transcripciones parlamentarias o debates publicos donde cada intervencion se modela como un nodo con aristas de ataque hacia otros participantes.
- Analisis de credibilidad de testigos: el campo `ASSERTERS` y las comprobaciones de validez permiten identificar que declaraciones respaldan exactamente una afirmacion y filtrar contradicciones.
- Linea base para comparativas: sirve como referencia de extraccion estructurada frente a enfoques end-to-end en tareas de razonamiento argumentativo parametrizado.
- Generacion de datos sinteticos de grafos de ataque: el esquema de salida controlado y el determinismo del greedy facilitan producir etiquetas estructuradas verificables.
- Prototipos de sistemas de razonamiento verificable: integrando el adaptador en un pipeline con solver simbolico se obtienen respuestas auditables, util en dominios donde la trazabilidad logica importa.

## Benchmarks y rendimiento

Los resultados oficiales corresponden al pipeline completo, no al adaptador aislado.

| Split | Binary Macro-F1 | Binary Acc. | Multi-Label Strict Exact Match | Multi-Label Mean F1 |
|---|---|---|---|---|
| Test Set 1 (n=1.000) | 1.000 | 1.000 | 1.000 | 1.000 |
| Test Set 2 (n=1.000) | 1.000 | 1.000 | 1.000 | 1.000 |
| Test Set 3 (n=1.000; 200-500 declaraciones, layouts desplazados) | 0.967 | 0.975 | 0.934 | 0.982 |

El equipo quedo segundo en ambas subtareas del leaderboard de Test Set 3.

Ablacion (ejecutada tras el plazo, con las etiquetas liberadas), solo adaptador + solver, sin parser regex, comprobaciones de validez, name grounding, votacion ni reintentos por trozos:

| Split | Binary Macro-F1 | Multi-Label Strict Exact Match |
|---|---|---|
| Test Set 2 | 0.954 | 0.835 |
| Test Set 3 | 0.795 | 0.464 |

## Requisitos de hardware

- Inferencia en BF16: aproximadamente 8-9 GB de VRAM para el modelo base (4.022B parametros) mas el adaptador (66.1M, ~0.13 GB), mas overhead de activacion; el ejemplo de uso emplea `device_map="auto"` y bfloat16.
- Cuantizacion a 4 bits (via base Qwen3-4B): en torno a 3-4 GB de VRAM, aunque la cuantizacion no se documento para el adaptador.
- GPU recomendadas: NVIDIA A100 80GB para el pipeline oficial (usada en entrenamiento, 3,19 horas); el ejemplo de inferencia es compatible con cualquier GPU con memoria suficiente para el modelo base en BF16.
- Cabe en GPU de consumo (p. ej. RTX 4090, 24 GB VRAM) en BF16 o cuantizado; la informacion no da cifras especificas de VRAM por cuantizacion.
- Despliegue: vLLM (BF16, greedy, configuracion oficial); el codigo de uso usa `peft` + `transformers` con `PeftModel`. No se documenta soporte con llama.cpp, Ollama o TGI.
- Presupuesto de generacion: `max_new_tokens` de aproximadamente 11 tokens por declaracion mas 40; en el conjunto de Test Set 3 (200-500 declaraciones) esto supone hasta unos 5.540 tokens de salida.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No hay modelos comparables publicados en la informacion proporcionada. El adaptador es especifico de la tarea PART 2027 (ArgMining 2027) y se evalua como parte de un pipeline neuro-simbolico propio; no se dispone de cifras de otros participantes ni de adaptadores equivalentes.

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| part2027-p2-qwen3-4b-lora-v4.0 (este) | 4.089B (66.1M LoRA) | No disponible | LoRA + solver simbolico de Dung | Apache-2.0 | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Fuerte degradacion en distribuciones desplazadas: en Test Set 3 con 200-500 declaraciones y layouts distintos, el pipeline baja a 0.934 de exact match estricto, y sin el pipeline completo (solo adaptador + solver) cae a 0.464.
- El rendimiento depende criticamente de los componentes externos (parser regex, comprobaciones de validez, name grounding, votacion, reintentos por trozos) que no estan incluidos en el repositorio; el adaptador aislado no reproduce los resultados oficiales.
- Solo soporta ingles y la tarea PART 2027; no es un modelo de proposito general.
- Requiere que el mensaje del usuario empiece exactamente con la instruccion de extraccion usada en entrenamiento, seguida del texto del puzzle; desviaciones pueden degradar la salida.
- Riesgo de alucinacion en la lista `ASSERTERS` y en aristas de ataque si el documento tiene formatos no vistos en entrenamiento.
- El modo thinking debe desactivarse (`enable_thinking=False`) segun el ejemplo de uso; las etiquetas think no forman parte de la salida esperada.
- Licencia Apache-2.0 en adaptador y modelo base, sin restricciones conocidas para uso comercial, pero el modelo base Qwen3-4B-Instruct-2507 debe respetar su propia licencia Apache-2.0.
- No hay resultados de benchmarks del adaptador aislado en condiciones de produccion; la ablacion se ejecuto tras el plazo sobre etiquetas liberadas.
- Sin datos sobre sesgos, cuantizacion soportada ni latencia.

## Enlaces

- Hugging Face: https://huggingface.co/soumandal/part2027-p2-qwen3-4b-lora-v4.0
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset argpart: https://huggingface.co/datasets/michiel/argpart
- Dataset attack-graph-train: https://huggingface.co/datasets/soumandal/part2027-attack-graph-train
- Tarea PART 2027 (ArgMining 2027): no disponible enlace directo en la informacion proporcionada
