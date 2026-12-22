# SZLHOLDINGS/SZL-Khipu-1.5B-abstain

## Resumen

SZL-Khipu-1.5B-abstain es un adaptador publicado por SZLHOLDINGS sobre el modelo base `unsloth/Qwen2.5-1.5B-Instruct-bnb-4bit`, orientado a tareas de generacion de texto con enfasis declarado en la abstención (el modelo debe reconocer cuando no puede responder) y en la validez de planes y el anclaje (grounding) de respuestas. El repositorio se distribuye con pesos en formato safetensors y GGUF y declara compatibilidad con llama.cpp, lo que facilita su ejecucion en entornos locales.

El modelo se presenta como una iteracion de la familia "Amawta · line C" (nombre quechua de visualizacion, solo a efectos de exhibicion) y su tarjeta incluye un andamiaje de evidencias propio ("evidence lattice") con recibos firmados de entrenamiento y evaluacion. No obstante, la propia tarjeta marca los benchmarks estandar como "NOT RUN" y el estado de publicacion como desconocido, por lo que las cifras disponibles proceden exclusivamente de evaluaciones internas del autor con muestras muy pequenas.

Su relevancia practica radica en que ejemplifica un patron creciente: adaptadores ligeros sobre modelos pequenos (1.5B) que anaden comportamientos especificos (abstención, validacion de planes) sin reentrenar el modelo completo, y que pueden desplegarse en hardware muy modesto mediante llama.cpp o GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada del base Qwen2.5-1.5B-Instruct); el repositorio contiene un adaptador, no pesos completos |
| Parametros totales | No disponible (el recuento de parametros del Hub no esta verificado; el nombre del repo indica 1.5B para el modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF (incluido en el repo); el base esta cuantizado en 4 bits (bnb-4bit) |
| Idiomas soportados | Ingles (`en` declarado en la tarjeta) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors y GGUF (adaptador + GGUF) |

## Arquitectura y entrenamiento

El modelo es un adaptador (`szl-kind:adapter`) construido sobre `unsloth/Qwen2.5-1.5B-Instruct-bnb-4bit`, es decir, sobre una version cuantizada en 4 bits del Qwen2.5-1.5B-Instruct. La arquitectura subyacente es la de un transformer decoder-only de la familia Qwen2.5, con 1.5B de parametros en el modelo base. El repositorio no describe en detalle la tecnica de adaptacion (LoRA, QLoRA u otra), ni el numero de tokens de entrenamiento, ni la composicion del dataset.

La tarjeta incluye recibos firmados (`training_receipt.signed.json`, `eval_receipt.signed.json`) con verificacion de firma contra una clave embebida, aunque la propia tarjeta advierte de que el `keyId` no se ha emparejado aun con un registro de claves publicado de SZL, por lo que la confianza en la cadena de custodia es parcial. No se documenta el uso de RLHF, DPO ni tecnicas de decodificacion especulativa. El enfasis declarado del adaptador es el comportamiento de abstención y la validacion de planes, evaluados con conjuntos internos muy pequenos (n entre 5 y 11).

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo base Qwen2.5-1.5B-Instruct.
- Abstención: el adaptador esta orientado a que el modelo reconozca cuando no dispone de informacion suficiente para responder, aunque la tasa declarada es del 50 % (3/6).
- Validacion de planes: capacidad evaluada con un conjunto interno de 11 casos, con tasa de acierto declarada del 100 % (11/11).
- Anclaje (grounding): capacidad evaluada con 5 casos, con tasa declarada del 80 % (4/5).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Filtrado de respuestas con abstención en asistentes de FAQ: el adaptador puede integrarse en un pipeline donde, ante preguntas fuera del dominio documentado, el modelo debe declinar responder en lugar de alucinar; es adecuado por su enfasis declarado en abstención, aunque la tasa medida (3/6) exige validacion adicional en produccion.
- Validacion de planes en orquestadores de agentes: dado un plan generado por otro modelo, este adaptador puede comprobar su validez estructural antes de ejecutarlo; los 11/11 declarados en el conjunto interno lo hacen candidato para una primera capa de verificacion, siempre con tests propios.
- Grounding de respuestas sobre contexto recuperado: en pipelines RAG de baja latencia, el modelo puede verificar que la respuesta generada esta respaldada por los fragmentos recuperados; su tasa declarada del 80 % en 5 casos es orientativa y requiere evaluacion con datos propios.
- Despliegue en entornos con recursos muy limitados: al ser un adaptador sobre un modelo de 1.5B en 4 bits con GGUF incluido, puede ejecutarse en CPU o en GPU de gama de entrada mediante llama.cpp, lo que lo hace util para prototipos locales y entornos sin GPU dedicada.
- Clasificacion y enrutado de consultas en ingles: el modelo base Qwen2.5-1.5B-Instruct es capaz de tareas de clasificacion sencilla; el adaptador puede usarse como componente de enrutado en un sistema mayor, con la ventaja de su bajo coste de inferencia.
- Evaluacion comparativa de tecnicas de abstención: para investigadores, el repositorio ofrece recibos firmados y conjuntos de evaluacion internos que sirven como referencia reproducible de un enfoque de abstención sobre un modelo pequeno, aunque con muestras demasiado pequenas para conclusiones estadisticas.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index de la tarjeta (no verificados, `verified: false`):

| Tarea | Conjunto | Metrica | Resultado |
|---|---|---|---|
| Plan valid | SZL plan valid (n=11) | pass_rate | 1.0 (11/11) |
| Grounding | SZL grounding (n=5) | pass_rate | 0.8 (4/5) |
| Abstention | SZL abstention (n=6) | pass_rate | 0.5 (3/6) |

La tarjeta indica explicitamente `standard_benchmarks: NOT_RUN`: no hay resultados de MMLU, HumanEval, GSM8K ni benchmarks estandar comparables. Los tamanos de muestra (5, 6 y 11 casos) son demasiado pequenos para extraer conclusiones robustas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. Como referencia, el modelo base Qwen2.5-1.5B en 4 bits ocupa del orden de 1-2 GB de pesos, pero el recuento de parametros del repositorio no esta verificado y la tarjeta advierte de no inferir VRAM a partir de el.
- GPU recomendadas: no disponibles en la informacion proporcionada; por el tamano del base, cabria esperar ejecucion en GPU de gama de entrada, pero no hay datos confirmados.
- Cabe en consumer GPU: probablemente si, dado el tamano del modelo base (1.5B en 4 bits), aunque no hay confirmacion en la informacion proporcionada.
- Opciones de despliegue: llama.cpp (libreria declarada y GGUF incluido), safetensors para carga con frameworks compatibles con el base; vLLM, Ollama o TGI no estan mencionados en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SZL-Khipu-1.5B-abstain | 1.5B (base, no verificado) | No disponible | Solo evaluaciones internas (n=5-11); benchmarks estandar NOT_RUN | Apache 2.0 | Hugging Face, publico |
| Qwen2.5-1.5B-Instruct | 1.5B | 32K (segun documentacion de Qwen2.5) | Benchmarks publicos de Qwen2.5 | Apache 2.0 | Hugging Face, publico |
| unsloth/Qwen2.5-1.5B-Instruct-bnb-4bit | 1.5B (4 bits) | Heredado de Qwen2.5-1.5B-Instruct | Benchmarks publicos del base | Apache 2.0 | Hugging Face, publico |

La comparativa se limita al modelo base y su version cuantizada de Unsloth, ya que no se han proporcionado datos de otros adaptadores comparables. El adaptador SZL no aporta cifras de benchmarks estandar que permitan comparar su rendimiento con el base.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion proporcionada; al derivar de Qwen2.5-1.5B-Instruct, hereda los sesgos del base, no evaluados en la tarjeta.
- Riesgo de alucinacion: el adaptador esta orientado precisamente a mitigarlo, pero la tasa de abstención declarada es solo del 50 % (3/6), insuficiente para confiar en produccion sin evaluacion propia.
- Limitaciones de contexto o idioma: solo ingles declarado; la longitud de contexto no esta documentada en la tarjeta.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la tarjeta marca el estado de publicacion como UNKNOWN y el modelo como "GATED" en su registro interno; conviene revisar el estado del repositorio antes de usarlo en produccion.
- Caveats para produccion: los benchmarks son internos, con muestras muy pequenas y no verificados (`verified: false`); los benchmarks estandar no se han ejecutado; la cadena de firmas de los recibos no esta emparejada con un registro de claves publicado; el repositorio contiene un adaptador, no pesos completos, por lo que requiere cargar el modelo base; el estado de la PR en el Hub es "UNMERGED" segun la tarjeta.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SZLHOLDINGS/SZL-Khipu-1.5B-abstain
- Revision citada en los recibos: https://huggingface.co/SZLHOLDINGS/SZL-Khipu-1.5B-abstain/tree/7d587d6875251a3cf206148d6197202dbe74d442
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-1.5B-Instruct-bnb-4bit
- Repositorio GitHub mencionado en la tarjeta (sin commit fijado): szl-holdings/szl-atelier (no se proporciona URL directa)
- Paper, blog o demo: no disponibles en la informacion proporcionada.
