# omegalyss/ringzero-qwen3.5-2b-systemist

## Resumen

ringzero Qwen3.5-2B systemist es un ajuste fino mediante LoRA de Qwen/Qwen3.5-2B publicado por el usuario omegalyss. El modelo está diseñado específicamente como agente del sistema operativo experimental ringzero (versiones 0.1.3 y 0.2.0), un SO x86-64 en el que el modelo de lenguaje se ejecuta en ring 0. Su entrenamiento se centra en las llamadas a herramientas propias de ringzero: lectura de `/proc` y `/sys`, ficheros, ajustes, memoria, programas, energía, ediciones multi-paso y solicitud de aclaración al usuario cuando falta el objetivo o el valor de una petición.

El modelo se distribuye en dos formatos: los pesos fusionados en bf16 (con la torre de visión del modelo base sin cambios) y el adaptador LoRA en PEFT (rango 8, alpha 16). La versión que incluye la ISO de ringzero está convertida al formato Q8_0 propietario del motor (`systemist-2b-q8_0-v3.asmbin`). Es relevante porque muestra un caso extremo de especialización de un modelo de 2B parámetros para un dominio muy acotado (tool calling dentro de un SO), con métricas internas detalladas y una advertencia explícita del autor de que no debe usarse como function caller general fuera de ringzero.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen3.5-2B (incluye proyecciones DeltaNet y atención; torre de visión del base sin cambios) |
| Parámetros totales | no disponible (tamaño de repo: 4,6 GB) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | bf16 (pesos fusionados), Q8_0 (formato del motor ringzero), LoRA rango 8 / alpha 16 |
| Idiomas soportados | inglés e italiano (según los datos de entrenamiento; no se declaran idiomas en la ficha de HF) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (modelo fusionado) y adaptador PEFT en `lora/` |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B y se ajusta con LoRA de rango 8 y alpha 16 sobre las proyecciones de atención, DeltaNet y MLP de todos los bloques. El entrenamiento usa una tasa de aprendizaje de 5e-5, semilla 7, una época completa con planificador coseno (22.320 pasos) y pérdida calculada únicamente sobre los turnos del asistente (llamadas a herramientas y respuestas), tras el system prompt y la petición del usuario. El checkpoint publicado corresponde al paso 18.600, seleccionado por mejor exact match de validación en registros de ringzero y menor pérdida de validación.

Los datos de entrenamiento no están publicados. El autor indica que la época vio unos 42.000 registros distintos (60.000 con repeticiones), cada uno con una petición y sus turnos objetivo (llamadas con argumentos, preguntas al usuario o respuestas planas), en inglés e italiano. Se componen de TRAIN v2.4 (10.546 registros deduplicados, repetidos 3 veces), TRAIN v3 parte ringzero (unos 25.800 registros con cadenas multi-paso verificadas contra un disco simulado y ejecuciones reales en el SO) y TRAIN v3 parte externa (una muestra de unos 5.400 de 9.069 registros con otros conjuntos de herramientas). Todas las llamadas objetivo pasan el validador de herramientas y los registros se comprobaron contra los conjuntos de evaluación (6-gramas, entidades y comprobaciones exactas, 0 fugas duras).

## Capacidades

- Generación de texto conversacional en inglés e italiano.
- Llamada a herramientas (tool calling) con gramática específica de ringzero: lectura de `/proc`, `/sys`, ficheros, ajustes, memoria, programas y energía.
- Cadenas multi-paso con ediciones verificadas (escritura solo tras lectura, sin cambios fuera de la petición).
- Solicitud de aclaración al usuario cuando falta el objetivo o el valor de una petición.
- Rechazo de llamadas cuando la herramienta ofrecida no encaja o no se puede responder (alta tasa de no-llamada en casos de irrelevancia).
- Capacidad de visión heredada del modelo base (torre de visión sin cambios), aunque el pipeline declarado es text-generation.
- Soporte de etiquetas think heredado de la familia Qwen3.5 (no verificado en la información disponible).
- No soporta de forma fiable el uso como function caller general fuera de ringzero (ver limitaciones).

## Casos de uso

- Agente del SO ringzero en su edición 2B: el modelo ejecuta las llamadas a herramientas del sistema operativo (lectura de `/proc` y `/sys`, gestión de ficheros, ajustes, memoria y energía) dentro del propio kernel, con la gramática y el system prompt de ringzero. Es el caso de uso previsto y el único recomendado por el autor.
- Automatización de tareas administrativas multi-paso en ringzero: peticiones encadenadas como "lee X y escríbelo en Y" o ediciones de varios ficheros, verificadas contra el estado final del disco (15 de 16 tareas encadenadas resueltas en la evaluación interna).
- Asistente con confirmación explícita antes de acciones destructivas: el modelo pregunta al usuario cuando la petición es ambigua o falta un valor, con 15 de 16 aciertos en las tareas que requieren pregunta en TASKBENCH.
- Investigación sobre especialización de modelos pequeños para tool calling: el repositorio incluye métricas detalladas (When2Call, BFCL v4, TASKBENCH, drift KLD) que permiten estudiar el compromiso entre especialización y capacidad general.
- Evaluación de despliegue en formatos cuantizados propietarios: el modelo se exporta a Q8_0 con `tools/export_weights.py` de ringzero y se compara contra el base en bf16 con métricas de drift (KLD 0.0646, acuerdo top-1 88,42%).
- Estudio de adaptadores LoRA de bajo rango (r=8, alpha=16) sobre modelos de 2B: el repositorio separa pesos fusionados y adaptador PEFT, lo que permite reproducir la fusión exacta y analizar el efecto del ajuste.
- No se recomienda su uso en atención al cliente, generación de código en producción ni pipelines de CI/CD: el autor advierte explícitamente de que no debe emplearse como function caller general.

## Benchmarks y rendimiento

Evaluación sellada de ringzero (722 peticiones en 27 clases, temperatura 0, gramática y comprobación de confianza activadas, ejecutada dentro del SO):

| 722 ítems sellados | Qwen3.5-2B base q8 | systemist 0.1.2 q8 | este modelo q8 |
|---|---:|---:|---:|
| Resultado del turno | 73,1% [69,8; 76,2] | 88,5% [86,0; 90,6] | 94,5% [92,5; 95,9] |
| Primera llamada correcta | 73,0% [69,6; 76,1] | 89,3% [86,9; 91,4] | 94,7% [92,9; 96,1] |
| Totalmente correcto | 67,9% [64,4; 71,2] | 88,4% [85,8; 90,5] | 94,0% [92,1; 95,5] |
| Argumentos exactos | 93,4% (299/320) | 99,0% (382/386) | 99,0% (386/390) |
| Escrituras no solicitadas (de 464 ítems sin cambios) | 26 | 20 | 13 |
| Crashes / manejo incorrecto de y/N | 0 / 0 | 0 / 0 | 0 / 0 |

Comparación emparejada frente a 0.1.2: +6,0 puntos [+3,9; +8,0], 52 ítems ganados y 9 perdidos; frente al base, +21,3 puntos. Peticiones encadenadas: 15 de 16 (0.1.2: 7). Sobre los 122 ítems escritos a mano: 91,0% (0.1.2: 87,7%).

TASKBENCH (84 tareas multi-paso retenidas, juzgadas por el estado final del disco, dentro del SO): 54 completadas frente a 30 de 0.1.2; crédito parcial 78,0% frente a 54,5%; 4 tareas con acción no solicitada o destructiva frente a 11; preguntó primero en 15 de 16 tareas que requieren pregunta (0.1.2: 11).

Evaluación con herramientas externas (bf16, herramientas y prompt propios de cada benchmark):

| | Qwen3.5-2B base | systemist 0.1.2 | este modelo |
|---|---:|---:|---:|
| When2Call, debe llamar: herramienta correcta (426) | 92,5% | 94,4% | 78,9% |
| When2Call, debe preguntar: sin llamada (357) | 19,9% | 7,3% | 54,1% |
| When2Call, no puede responder: sin llamada (417) | 57,1% | 31,7% | 83,9% |
| BFCL v4 live_simple (258) | 71,3% | 74,4% | 58,9% |
| BFCL v4 simple_python (400) | 76,5% | 80,0% | 77,8% |
| BFCL v4 parallel (200) | 55,5% | 68,5% | 78,5% |
| BFCL v4 irrelevance (240) | 79,2% | 71,7% | 95,0% |
| BFCL v4 live_irrelevance (884) | 69,8% | 44,1% | 91,5% |

Drift sobre un corpus fijo de texto (16 x 512 y 2 x 4096 tokens), Q8_0 frente al base bf16: KLD 0,0646, acuerdo top-1 88,42%, perplejidad de 10,07 a 10,50. El autor indica que este resultado no supera la puerta de drift que sí pasaron los modelos 0.1.2 (KLD ≤ 0,04, top-1 ≥ 92%) y que se descartó por elección.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 4,6 GB en bf16 (pesos fusionados más adaptador), por lo que la inferencia en bf16 requiere aproximadamente ese orden de VRAM más overhead de contexto.
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; un modelo de 2B en bf16 (≈4 GB) es en principio desplegable en GPUs de consumo con 8 GB o más, pero el dato no está verificado en la información disponible.
- Opciones de despliegue: la ficha declara `transformers` y compatibilidad con endpoints; el autor menciona la conversión al formato Q8_0 propietario del motor ringzero (`systemist-2b-q8_0-v3.asmbin`) y el script `tools/export_weights.py`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Resultado turno (eval ringzero) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ringzero Qwen3.5-2B systemist (este) | 2B (base) | no disponible | 94,5% | Apache 2.0 | Hugging Face (omegalyss) |
| ringzero systemist 0.1.2 | 2B (base) | no disponible | 88,5% | Apache 2.0 | Historial del mismo repositorio |
| Qwen/Qwen3.5-2B (base) | 2B | no disponible | 73,1% | Apache 2.0 | Hugging Face (Qwen) |

Frente a modelos de tool calling generalistas de tamaño similar, no se han publicado comparativas en la información disponible. El autor advierte de que en BFCL v4 live_simple este modelo (58,9%) queda por debajo tanto del base (71,3%) como de 0.1.2 (74,4%), por lo que no es un sustituto directo de un function caller general.

## Limitaciones y advertencias

- Uso fuera de ringzero desaconsejado: el autor indica explícitamente que no debe usarse como function caller general; con herramientas y prompts externos a menudo rechaza o pregunta cuando la herramienta ofrecida sí encaja (When2Call herramienta correcta: 78,9% frente a 92,5% del base).
- Sesgo de dominio: el modelo está entrenado con el system prompt, la lista de herramientas y la gramática de ringzero; parte de los registros de entrenamiento provienen de las mismas familias que los ítems de irrelevancia de When2Call y BFCL, por lo que las ganancias de contención son in-distribution y las pérdidas en live_simple y herramienta correcta son la señal más fiable.
- Drift elevado: KLD 0,0646 y acuerdo top-1 88,42% frente al base bf16, por encima de la puerta de drift que pasaron los modelos 0.1.2 (KLD ≤ 0,04, top-1 ≥ 92%); el autor lo aceptó deliberadamente.
- Idiomas: solo inglés e italiano según los datos de entrenamiento; no se declaran idiomas soportados en la ficha de HF.
- Datos de entrenamiento no publicados: no es posible auditar la composición exacta del dataset.
- Riesgo de alucinación en llamadas a herramientas: no se han publicado métricas específicas de alucinación fuera del dominio; en el dominio ringzero, las escrituras no solicitadas son 13 de 464 ítems sin cambios.
- Licencia Apache 2.0: permite uso comercial, pero el autor restringe el uso recomendado a ringzero; el uso comercial fuera de ese contexto no está validado.
- Longitud de contexto no disponible: no se puede confirmar el soporte de conversaciones largas.
- El modelo base Qwen3.5-2B y la torre de visión no se han validado de forma independiente en esta ficha; los datos de visión son heredados y no se han evaluado.

## Enlaces

- Hugging Face: https://huggingface.co/omegalyss/ringzero-qwen3.5-2b-systemist
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Repositorio ringzero: https://github.com/tcsenpai/ringzero
- Pesos Q8_0 del motor: https://huggingface.co/Pleistocene/ringzero
