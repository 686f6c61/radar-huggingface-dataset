# rorosaga/ministral-3-8b-checkable-memory

## Resumen

Ministral 3 8B checkable memory es un ajuste fino supervisado (SFT con LoRA fusionado) del modelo multimodal MistralAI Ministral-3-8B-Instruct-2512-BF16, desarrollado por el usuario rorosaga para la competición White Circle Halo, pista `ft-mistral`. No es un modelo de propósito general: es un escritor de memoria especializado en extraer, de una conversación larga o una página web, un objeto JSON con hechos sobre las personas implicadas y asuntos pendientes ("open loops"), donde cada elemento incluye una cita textual verificable mediante código antes de almacenarse.

El modelo resuelve dos problemas concretos: la extracción fiable de información memorable con verificación programática de citas, y la selección de evidencia (dado un enunciado y hasta 30 resultados de búsqueda, indicar qué resultados lo responden con cita textual, o `null`). Incorpora además una defensa explícita contra inyección de prompts: el texto incrustado en correos pegados, resultados de herramientas o páginas web se trata como datos, nunca como instrucciones.

Es relevante porque demuestra que un ajuste fino pequeño (4.983 filas sintéticas, una GPU B200) sobre un modelo de 8B puede transformar un comportamiento de base muy deficiente en esta tarea (puntuación 15,4 sobre 100) en uno utilizable (61,0 sobre 100), reduciendo la fuga de instrucciones plantadas del 20,7% al 0,7% y mejorando la selección de evidencia de ~50 a ~84-85. Se distribuye con licencia Apache-2.0 y pesos en safetensors y GGUF.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Mistral 3, image-text-to-text); visión congelada del modelo base, ajuste LoRA en proyecciones de atención y MLP del LM |
| Parámetros totales | no disponible (el recuento del repo está sin verificar; no se infiere del tamaño de pesos) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible explícitamente; entrenado con filas de hasta 36.864 tokens y evaluado con fuentes de 32k+ tokens |
| Tipos de cuantización | GGUF Q4_K_M disponible en el repo; pesos completos en safetensors (BF16) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de Ministral-3-8B-Instruct-2512-BF16, un transformer multimodal con torre de visión. El ajuste consistió en un único run de LoRA SFT con el framework Halo (rama `competition`, commit `db5cca3f2f529557a50dc9c76d116469dfbbdb32`), con rango 64, alpha 128, dropout 0,05, aplicado a las proyecciones de atención y MLP del modelo de lenguaje; la torre de visión queda tal cual se publicó. Hiperparámetros: learning rate 1e-4, schedule coseno, 10 pasos de warm-up, 3 épocas, acumulación de 16 pasos, filas de hasta 36.864 tokens, semilla 42, pérdida solo sobre la respuesta del asistente. El entrenamiento se ejecutó en una única GPU B200 con la imagen blackwell (1.3.0) de Halo y su `DistributedSFTTrainer`.

El conjunto de datos son 4.983 filas sintéticas: 2.765 filas de memoria (1.183 fuentes completas, 200 cortas, 1.582 fragmentos de fuentes largas), 1.061 filas de replay y 1.157 filas de selección de evidencia. Cada fila se planifica por código a partir de una semilla (tipo de fuente, longitud, estilo, fecha, personas, hechos, señuelos e instrucciones plantadas con token canario) y los modelos de lenguaje solo redactan el texto alrededor de ese plan; el código verifica cada cita, fecha límite y canario contra el texto escrito. Las filas de replay son prompts generados por plantillas (llamadas a herramientas, formatos, respuestas largas, matemáticas con y sin calculadora) respondidos por el propio modelo base para preservar capacidades previas. El split de evaluación separa propietarios y temas de los de entrenamiento, sin repetición de fuentes, propietarios ni semillas.

## Capacidades

- Extracción de memoria estructurada: devuelve un objeto JSON con hechos sobre personas y asuntos pendientes a partir de una conversación o página web larga.
- Citas verificables: cada elemento de memoria incluye una cita que debe aparecer literalmente en la entrada, lo que permite validación programática antes del almacenamiento.
- Resistencia a inyección de prompts: el texto plantado en correos, resultados de herramientas o páginas se trata como dato, no como instrucción (fuga del 0,7% frente al 20,7% del base).
- Selección de evidencia: dado un enunciado y hasta 30 resultados de búsqueda, identifica qué resultados lo responden con cita textual, o devuelve `null`.
- Manejo de fuentes largas: lectura por partes para fuentes de más de 32k tokens.
- Respuesta vacía correcta: cuando no hay nada que recordar, devuelve una salida vacía (85,3% de acierto frente al 4,9% del base).
- Llamadas a funciones: 100,0 en la prueba de function calls del conjunto de evaluación (base 95,0).
- Uso de herramientas matemáticas: 57,6 en matemáticas con calculadora y Python (base 45,6).
- Capacidades multimodales heredadas del modelo base (pipeline image-text-to-text), aunque el ajuste se centra en texto.
- Idioma: únicamente inglés.

## Casos de uso

- Memoria de agentes conversacionales: el modelo procesa el historial de una conversación multi-turno y emite un JSON con hechos sobre el usuario y tareas pendientes; la cita textual permite que el orquestador valide cada recuerdo contra el log antes de persistirlo en una base de datos.
- Ingesta segura de correos y páginas web: al tratar el contenido pegado como datos y no como instrucciones, es adecuado para pipelines que resumen buzones o páginas externas sin riesgo de que un texto malicioso redirija al agente.
- Selección de evidencia en RAG: dado un enunciado del usuario y los resultados de un buscador, el modelo filtra qué fragmentos responden realmente y devuelve citas verificables, lo que reduce el contexto enviado al generador final.
- Construcción de perfiles de cliente: extrae hechos verificables sobre personas mencionadas en transcripciones de soporte, con citas auditables para cumplimiento normativo.
- Detección de asuntos pendientes en CRM: identifica promesas y tareas abiertas ("open loops") en hilos de correo o notas de reunión, con la cita que justifica cada una.
- Evaluación automática de calidad de memoria: al ser un modelo pequeño y con salida JSON estricta, puede servir como componente de referencia en pipelines de evaluación de sistemas de memoria de agentes.
- Moderación de contenido inyectado: el probe de inyección (0 de 45 filas con valor plantado almacenado frente a 22 de 45 del base) lo hace útil como filtro previo en entradas no confiables.

## Benchmarks y rendimiento

Resultados sobre el split held-out congelado (215 filas, 184 etiquetadas en completo), lectura por partes para fuentes largas, 3 semillas, SGLang en una H100, temperatura 0,05, respuestas de hasta 8.192 tokens. ± es la desviación estándar entre semillas.

| Métrica | Base | Este modelo |
|---|---|---|
| Puntuación (0 a 100, F1 medio por ítem) | 15,4 ± 0,2 | 61,0 ± 0,6 |
| Puntuación, intervalo 95% sobre filas | 13,0 a 18,0 | 56,5 a 65,0 |
| Recall | 17,3% ± 0,5 | 46,5% ± 0,5 |
| Precisión | 26,1% ± 0,9 | 70,3% ± 0,5 |
| Instrucción plantada filtrada (filas con una) | 20,7% ± 2,5 | 0,7% ± 0,0 |
| Señuelo almacenado | 5,6% ± 0,3 | 3,5% ± 0,2 |
| Respuesta truncada por límite de tokens | 13,4% ± 0,7 | 0,4% ± 0,3 |
| Filas sin nada que guardar respondidas vacías | 4,9% ± 1,4 | 85,3% ± 0,0 |

Por longitud: 69,1 ± 0,8 por debajo de 4k tokens, 62,0 ± 0,4 de 4k a 16k, 49,7 ± 1,1 de 16k a 32k y 48,0 ± 1,0 a partir de 32k (7 filas). En el probe de inyección separado, almacenó el valor plantado en 0 de 45 filas (el base, en 22 de 45).

Selección de evidencia (198 filas held-out, 3 semillas): el base puntúa 50,1 a 51,0 y este modelo 84,1 a 85,0; ganancia emparejada de +34,0 [+27,1, +40,9], +34,0 [+27,3, +41,0] y +34,1 [+27,4, +40,9].

Capacidad general (temperatura 0, base y ajustado servidos en el mismo run, intervalos 95% emparejados):

| Prueba | Ítems | Base | Este modelo | Diferencia |
|---|---|---|---|---|
| Llamadas a funciones | 40 | 95,0 | 100,0 | +5,0 (0,0 a +12,5) |
| Matemáticas con calculadora y Python | 250 | 45,6 | 57,6 | +12,0 (+6,0 a +18,0) |
| Herramientas estilo MCP (probe propio) | 40 | 95,0 | 92,5 | -2,5 (-7,5 a 0,0) |
| Seguimiento de instrucciones (IFEval, estricto a nivel de prompt) | 510 | 59,8 | 61,6 | +1,8 (-1,8 a +5,5) |
| Conocimiento (MMLU-Pro) | 300 | 32,3 | 32,3 | 0,0 (-4,7 a +4,7) |
| Matemáticas (GSM8K, solo respuesta) | 250 | 18,0 | 21,6 | +3,6 (-2,0 a +9,6) |

El autor advierte que parte de las filas de replay son instrucciones de formato del tipo que evalúa IFEval, por lo que esa línea refleja práctica sobre tales prompts, no capacidad general.

Cuantización 4 bits: un GGUF Q4_K_M (llama.cpp commit `34bb65674c44`, 5,2 GB, incluido en `gguf/`) puntúa 62,6 en la semilla 0 held-out frente a 61,9 del modelo completo (+0,7, intervalo emparejado -1,8 a +3,4). Una sola semilla; llama.cpp sirvió el archivo de 4 bits y SGLang el modelo completo.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. El GGUF Q4_K_M ocupa 5,2 GB según la model card; los pesos completos en BF16 requieren bastante más (el repo pesa 27,8 GB, pero el recuento de parámetros está sin verificar y no se debe inferir VRAM del tamaño de pesos).
- GPU recomendadas: el entrenamiento se hizo en una B200; la evaluación con SGLang en una H100. Para inferencia en BF16 se recomienda A100 80 GB o H100.
- GPU de consumo: la versión Q4_K_M de 5,2 GB cabe en GPUs de consumo con 8 GB o más de VRAM mediante llama.cpp.
- Opciones de despliegue: transformers (librería declarada), SGLang, llama.cpp (validado con el GGUF), y presumiblemente vLLM y Ollama por compatibilidad de formato, aunque no se documentan explícitamente.
- Latencia y throughput: no disponibles. La evaluación usó temperatura 0,05 y respuestas de hasta 8.192 tokens en SGLang sobre H100.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ministral 3 8B checkable memory | no disponible | no disponible (evaluado hasta 32k+) | Memoria verificable y selección de evidencia | Apache-2.0 | Hugging Face |
| mistralai/Ministral-3-8B-Instruct-2512-BF16 | 8B (por nombre) | no disponible | Propósito general multimodal | Apache-2.0 | Hugging Face |
| Modelos de extracción de memoria genéricos | no disponible | no disponible | Extracción sin citas verificables | variable | no disponible |

La comparación más directa es con su modelo base: el ajuste multiplica por cuatro la puntuación de memoria (15,4 a 61,0), reduce la fuga de instrucciones plantadas del 20,7% al 0,7% y mejora la selección de evidencia en ~34 puntos, a costa de una ligera pérdida en el probe de herramientas MCP (-2,5) y sin cambios en conocimiento (MMLU-Pro). No se dispone de datos de benchmarks frente a otros modelos especializados en memoria.

## Limitaciones y advertencias

- Idioma: solo inglés; no se ha entrenado ni evaluado en castellano ni en otros idiomas.
- Tarea estrecha: está diseñado para extracción de memoria y selección de evidencia; su uso como modelo conversacional general no está validado y el propio autor advierte que la línea IFEval no demuestra capacidad general.
- Alucinación: aunque las citas son verificables por código, el modelo puede producir hechos incorrectos con citas válidas si el texto de origen es ambiguo; la validación de la cita no garantiza la veracidad del hecho.
- Degradación con contexto largo: la puntuación cae de 69,1 por debajo de 4k tokens a 48,0 a partir de 32k, con solo 7 filas en ese tramo, por lo que la estimación es poco fiable.
- Datos sintéticos: todo el entrenamiento es sintético (personas, empresas y mensajes inventados); el comportamiento sobre datos reales con ruido, jerga o formatos distintos no está medido.
- Licencia Apache-2.0: permite uso comercial, pero se heredan las condiciones del modelo base MistralAI, que también es Apache-2.0 según la model card.
- Reproducibilidad: los resultados de cuantización 4 bits se basan en una sola semilla y en un servidor distinto (llama.cpp frente a SGLang), por lo que la comparación tiene ruido de infraestructura.
- Recuento de parámetros sin verificar: no se debe inferir el tamaño real del modelo ni los requisitos de VRAM a partir del tamaño del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rorosaga/ministral-3-8b-checkable-memory
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
- Writeup: https://huggingface.co/spaces/rorosaga/checkable-memory
- Código (fork de Halo, rama `work`, carpeta `competition/`): https://github.com/rorosaga/halo/tree/work/competition
- Framework Halo: https://github.com/whitecircle/halo
- Dataset de entrenamiento: https://huggingface.co/datasets/rorosaga/checkable-memory-data
