# sv314/workpaper-slm-v0.5-nf4merge-GGUF

## Resumen

Workpaper-slm-v0.5-nf4merge-GGUF es una coleccion de builds GGUF derivados de un merge NF4 de un adaptador LoRA (`sv314/workpaper-slm-v0.5-lora`) sobre el modelo base Qwen/Qwen3-4B-Instruct-2507, publicado por el usuario sv314. Se trata de un modelo de lenguaje pequeno (SLM) de 4.022.468.096 parametros especializado en una unica tarea: sugerir la interpretacion de un mensaje o transcripcion en el contexto de evidencia de cumplimiento normativo TCPA, indicando si senala una revocacion de consentimiento, cual es su proposito, una cita textual de evidencia y una marca de revision.

El modelo no es de proposito general: la model card define explicitamente su uso previsto como asistente de un auditor que acepta o rechaza cada sugerencia. La salida se produce con decodificacion restringida por gramatica por defecto, lo que garantiza que las etiquetas, la cita de evidencia y la marca de revision cumplan un esquema fijo. Su relevancia practica reside en el caso de uso: automatizar la triage de mensajes de opt-out y clasificacion de proposito en flujos de cumplimiento TCPA, con un modelo de 4B que cabe en GPU de consumo.

La distribucion se ofrece en cuatro cuantizaciones GGUF (F16, Q8_0, Q5_K_M y Q4_K_M), con Q8_0 como fichero por defecto porque las cuantizaciones Q4_K_M y Q5_K_M no superaron la regla de validacion frente al build F16. La licencia es Apache-2.0 tanto para el modelo base como para los pesos fusionados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen/Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q5_K_M, Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B-Instruct-2507 (revision `cdbee75f17c01a7cc42f958dc650907174af0554`), un transformer denso de 4.022.468.096 parametros. Sobre esa base se entreno un adaptador LoRA (`sv314/workpaper-slm-v0.5-lora`, revision `794692d9cbe3ee5e4408d4a07940dee12d1c091b`) y se fusiono mediante un procedimiento especifico: cargar la base en NF4 (`load_in_4bit=true`, `bnb_4bit_quant_type=nf4`, `bnb_4bit_compute_dtype=bfloat16`), desquantizar los pesos `Linear4bit` a bf16 y fusionar el adaptador. La model card advierte explicitamente de que no se debe fusionar este adaptador sobre el checkpoint bf16 original, porque hacerlo degrada la precision.

El pipeline de conversion a GGUF se realizo con llama.cpp tag `b12657`, sobre torch 2.16.0+cu132, transformers 5.27.1, peft 0.22.0 y bitsandbytes 0.51.0. La innovacion tecnica destacable no esta en la arquitectura sino en el flujo de trabajo: el uso de decodificacion restringida por gramatica como modo por defecto, lo que fuerza al modelo a emitir salidas estructuradas validas (etiqueta, cita de evidencia y marca de revision) y reduce el riesgo de formatos invalidos. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Clasificacion de mensajes o transcripciones en etiquetas de revocacion y proposito, con cita textual de evidencia y marca de revision.
- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Decodificacion restringida por gramatica para garantizar salidas estructuradas y validas.
- Deteccion de senales de revocacion de consentimiento (recall 1.000 en el conjunto bloqueado de 100 casos).
- Clasificacion de proposito del mensaje (precision 0.970 en el conjunto bloqueado).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no disponible; el modelo base Qwen3-4B-Instruct-2507 no incluye vision ni audio segun la informacion disponible.

## Casos de uso

- Triage de opt-out en cumplimiento TCPA: el modelo recibe un mensaje o transcripcion y sugiere si senala revocacion de consentimiento, con una cita textual de evidencia y una marca de revision para que un auditor acepte o rechace. Es adecuado porque su salida esta restringida por gramatica y su recall de revocacion es 1.000 en el conjunto de evaluacion.
- Revision de proposito de mensajes entrantes: clasifica el proposito de un mensaje (servicio de cuenta, promocional, ambiguo, etc.) con una precision de 0.970 en el conjunto bloqueado, lo que permite priorizar la revision humana.
- Pre-filtrado en flujos de atencion al cliente: integrado en un pipeline de ingestion de mensajes, el modelo puede marcar candidatos a revision legal antes de que lleguen a un auditor, reduciendo el volumen de mensajes que requieren inspeccion manual.
- Generacion de expedientes de evidencia: la salida incluye una cita textual de evidencia, lo que facilita construir un registro auditable de por que un mensaje se clasifico de una determinada manera.
- Despliegue local en estaciones de auditoria: al ser un GGUF de 4B, puede ejecutarse con llama.cpp en un portatil o estacion de trabajo sin GPU dedicada, lo que encaja con entornos de auditoria con requisitos de privacidad.
- Prototipado de reglas de cumplimiento: permite experimentar con politicas de clasificacion de revocacion y proposito antes de escalar a un sistema de produccion, usando la decodificacion restringida para mantener salidas consistentes.
- Validacion de pipelines de datos: el modelo puede usarse como etiquetador de referencia en conjuntos de datos de mensajes para comparar contra anotaciones humanas.

## Benchmarks y rendimiento

Resultados de evaluacion con decodificacion restringida por gramatica sobre Q8_0 en el conjunto bloqueado de 100 casos:

| Metrica | Resultado |
|---|---|
| Recall de revocacion | 50/50 = 1.000 |
| Precision de revocacion | 50/50 = 1.000 |
| Alcance de revocacion | 46/50 = 0.920 |
| Fallos criticos | 0 |
| Recall promocional | 12/12 = 1.000 |
| Precision de proposito | 32/33 = 0.970 |
| Salidas validas de revocacion / proposito | 67/67 y 33/33 |

Fallos conocidos en el conjunto bloqueado (solo etiquetas): `rev_031` con gold `INSUFFICIENT_CONTEXT` predicho como `NO_REVOCATION` (no critico); `pur_028` con gold `AMBIGUOUS` predicho como `ACCOUNT_SERVICING` (no critico).

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun el tamano de fichero GGUF: F16 ~8,05 GB, Q8_0 ~4,28 GB, Q5_K_M ~2,89 GB, Q4_K_M ~2,50 GB (mas overhead de contexto y KV cache).
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, el modelo cabe en GPU de consumo de 8 GB o mas en Q8_0 y en GPU de 6 GB o mas en Q4_K_M.
- Cabe en GPU de consumo: si, en tarjetas tipo RTX 3060 12 GB, RTX 4060 Ti 8/16 GB, RTX 4070 y superiores; en Q4_K_M tambien en tarjetas de 6-8 GB.
- Opciones de despliegue: llama.cpp (tag `b12657` usado para la conversion), Ollama, y cualquier runtime compatible con GGUF; el tag `endpoints_compatible` sugiere compatibilidad con endpoints de inferencia tipo OpenAI.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| workpaper-slm-v0.5-nf4merge-GGUF | 4,02B | no disponible | Recall revocacion 1.000; precision proposito 0.970 (conjunto bloqueado de 100 casos) | Apache-2.0 | GGUF en Hugging Face |
| Qwen/Qwen3-4B-Instruct-2507 | 4,02B | no disponible | no disponible en la informacion proporcionada | Apache-2.0 | Hugging Face |
| sv314/workpaper-slm-v0.5-lora | adaptador sobre 4,02B | no disponible | no disponible en la informacion proporcionada | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks de modelos comparables de la misma categoria en la informacion proporcionada. La comparativa con alternativas de proposito general (como el propio Qwen3-4B-Instruct-2507) no es directa porque este modelo esta especializado en una tarea concreta y su rendimiento solo se ha medido en el conjunto bloqueado de cumplimiento TCPA.

## Limitaciones y advertencias

- El adaptador depende de la base de entrenamiento NF4; fusionarlo sobre el checkpoint bf16 original degrada la precision. No se debe usar ese procedimiento de merge.
- El conjunto de evaluacion bloqueado tiene solo 100 casos, por lo que los intervalos de confianza de las metricas son amplios.
- El modelo puede pasar por alto lenguaje de opt-out indirecto u hostil.
- Puede clasificar como servicio de cuenta algunos casos de proposito ambiguo (ver `pur_028`).
- Cualquier salida invalida o incierta debe enviarse a revision de un auditor; el modelo no decide si una revocacion es legalmente efectiva, no determina exenciones ni aplicabilidad TCPA, no calcula plazos, no emite conclusiones y no responde preguntas fuera de la evidencia suministrada.
- Q4_K_M y Q5_K_M no superaron la regla de validacion frente al build F16; el fichero por defecto es Q8_0.
- Riesgo de alucinacion: la model card no documenta tasas de alucinacion; la decodificacion restringida por gramatica mitiga salidas mal formadas pero no garantiza la correccion de la interpretacion.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Restricciones de licencia para uso comercial: Apache-2.0, permite uso comercial con las obligaciones de atribucion y avisos correspondientes.
- El repositorio tiene 2 descargas y 0 likes en el momento de la consulta, lo que indica un modelo poco validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sv314/workpaper-slm-v0.5-nf4merge-GGUF
- Adaptador LoRA base: https://huggingface.co/sv314/workpaper-slm-v0.5-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio llama.cpp (tag b12657): https://github.com/ggml-org/llama.cpp
