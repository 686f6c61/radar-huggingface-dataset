# trvorth/fieldatlas-reader-qwen3-4b

## Resumen

Field Atlas reader Qwen3-4B es un ajuste fino (fine-tune) del modelo Qwen/Qwen3-4B de Alibaba, publicado por el usuario trvorth. Su proposito es muy concreto: actuar como "lector" dentro del benchmark de lectura offline Field Atlas, es decir, responder preguntas utilizando exclusivamente una serie de pasajes numerados que se le proporcionan en el contexto, citar el pasaje empleado con la marca `[S#]` y declarar de forma explicita cuando las fuentes guardadas no contienen la respuesta. No es un modelo de proposito general, sino una especializacion orientada a la fidelidad documental y a la reduccion de alucinaciones en tareas de lectura extractiva.

El modelo parte de la arquitectura Qwen3 de 4.022 millones de parametros (4B) y se distribuye unicamente en formato GGUF cuantizado Q4_K_M, con un tamano de 2,3 GB, pensado para ejecutarse en llama.cpp incluso en hardware movil (el autor cita un telefono Android con 6 GB de RAM). La relevancia actual radica en que demuestra como un ajuste LoRA de rango muy bajo (0,182% de parametros entrenables) puede triplicar el rendimiento de un baseline en una tarea de lectura con citas, manteniendo la licencia Apache-2.0 del modelo base.

El ajuste se realizo con MLX LoRA sobre las respuestas de referencia del conjunto de desarrollo publico del repositorio Field Atlas, con aumentacion basada en permutacion del orden de pasajes y remapeo de las etiquetas `[S#]`. El resultado publicado es un 81,7% de acierto y un 93,3% de recall de hechos clave en un conjunto de 60 items, frente al 36,7% y 76,2% del baseline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), ajuste fino con LoRA |
| Parametros totales | 4.022.468.096 (4,02B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (4,95 BPW, 398 tensores); exportacion intermedia a fp16 GGUF |
| Idiomas soportados | no disponible (el modelo base Qwen3 es multilingue, pero la model card no lo detalla) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (unico archivo publicado: `reader-qwen3-4b-Q4_K_M.gguf`) |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura del Qwen3-4B original, un transformer decoder-only denso de 4.022 millones de parametros. Sobre esa base se aplico un ajuste fino con MLX LoRA de rango 8 y 16 capas, con 7.340.182 parametros entrenables (el 0,182% del total). El entrenamiento consistio en 200 iteraciones con batch efectivo de 4, tasa de aprendizaje 1e-4 y optimizador Adam. Posteriormente el adaptador se fusiono en el modelo base, se exporto a GGUF en fp16 y se cuantizo a Q4_K_M con `llama-quantize`.

Los datos de entrenamiento son las respuestas de referencia publicas del archivo `dev.jsonl` del repositorio Field Atlas, con aumentacion mediante permutacion del orden de los pasajes y remapeo de las etiquetas de cita `[S#]`. No se menciona uso de RLHF ni DPO. La innovacion tecnica destacable no esta en la arquitectura sino en el pipeline: un adaptador de rango minimo, un template ChatML limpio sin bloques think y un conjunto de artefactos de verificacion (predicciones crudas y salida del evaluador) que permiten reproducir la puntuacion.

## Capacidades

- Generacion de texto conversacional en formato ChatML, con plantilla limpia sin etiquetas think.
- Lectura extractiva sobre pasajes numerados: responde preguntas apoyandose solo en las fuentes proporcionadas.
- Citacion de la fuente empleada mediante la marca `[S#]`, lo que permite auditar la respuesta.
- Abstención explicita: declara cuando los pasajes guardados no contienen la respuesta, en lugar de inventarla.
- Razonamiento de un solo paso orientado a la tarea de lectura; no se documenta modo thinking ni razonamiento multi-paso.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no documentadas en la model card; hereda lo que ofrezca el modelo base Qwen3-4B.
- Vision y audio: no disponibles.

## Casos de uso

- Lectura aumentada sobre documentacion tecnica: dado un conjunto de fragmentos de manuales o RFCs numerados, el modelo responde preguntas concretas citando el fragmento exacto, lo que facilita la verificacion por parte del desarrollador.
- Asistente de consulta sobre base documental offline: integrado en un lector tipo Field Atlas, permite consultar articulos o notas guardadas sin conexion y con trazabilidad de la fuente citada.
- Atencion al cliente con corpus cerrado: al limitarse a los pasajes proporcionados y abstenerse cuando no hay respuesta, reduce el riesgo de respuestas inventadas en consultas sobre politicas o productos.
- Verificacion de contratos y normativa: el modelo puede localizar la clausula relevante dentro de un conjunto de fragmentos legales numerados y citarla, apoyando revisiones humanas posteriores.
- Despliegue en dispositivos con recursos limitados: con 2,3 GB en Q4_K_M y ejecucion en llama.cpp, cabe en telefonos Android de 6 GB o en mini-PC, habilitando asistentes de lectura sin conexion.
- Evaluacion y benchmarking de pipelines RAG: sirve como componente de referencia para medir fidelidad de citas y recall de hechos clave en sistemas de recuperacion aumentada.
- Generacion de respuestas con abstención controlada: en entornos donde una respuesta incorrecta es costosa, el comportamiento de "no lo se" explicito es preferible a una respuesta plausible pero falsa.

## Benchmarks y rendimiento

Los unicos datos publicados son los del conjunto de desarrollo publico de 60 items del benchmark Field Atlas, evaluados con `tools/evaluation/reader_bench.py` y thinking desactivado.

| Modelo | Correct (60 items) | Recall de hechos clave |
|---|---|---|
| Field Atlas baseline (Qwen3.5 2B) | 36,7% | 76,2% |
| Field Atlas reader Qwen3-4B (este modelo) | 81,7% | 93,3% |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5-3 GB con la cuantizacion Q4_K_M publicada; el autor indica ejecucion en un telefono Android con 6 GB de RAM.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (por ejemplo, RTX 3050, RTX 4060, RTX 4090); en GPU de datacenter como A100 o H100 el modelo es sobredimensionado para su tamano, aunque puede ejecutarse sin problema.
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas con 4 GB o mas; tambien en CPU y en dispositivos moviles.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), llama-server para el evaluador del benchmark, y cualquier runtime compatible con GGUF como Ollama o LM Studio. No se publican pesos en safetensors, por lo que vLLM o TGI requeririan reconvertir o disponer del adaptador original.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento Field Atlas | Licencia | Formato |
|---|---|---|---|---|---|
| Field Atlas reader Qwen3-4B | 4,02B | no disponible | 81,7% correcto / 93,3% recall | Apache-2.0 | GGUF Q4_K_M |
| Field Atlas baseline (Qwen3.5 2B) | 2B (aprox.) | no disponible | 36,7% correcto / 76,2% recall | no disponible | no disponible |
| Qwen/Qwen3-4B (base) | 4,02B | no disponible | no evaluado en Field Atlas | Apache-2.0 | safetensors, GGUF |

La comparativa se limita a estos tres porque la model card solo aporta datos frente al baseline del benchmark. No se dispone de resultados de otros lectores especializados en la misma tarea.

## Limitaciones y advertencias

- Especializacion estrecha: el modelo esta entrenado para la tarea de lectura con pasajes numerados del benchmark Field Atlas; su rendimiento en tareas generales de generacion o razonamiento no esta documentado y podria degradarse respecto al Qwen3-4B original.
- Riesgo de alucinacion: aunque el entrenamiento busca la abstención explicita, no hay garantia de que el modelo no genere citas incorrectas o respuestas no sustentadas en los pasajes, especialmente fuera del dominio de entrenamiento.
- Sesgos: no se documentan analisis de sesgo; al heredar el modelo base Qwen3-4B, arrastra los sesgos de sus datos de preentrenamiento y de las respuestas de referencia del conjunto `dev.jsonl`.
- Limitaciones de contexto e idioma: la longitud de contexto no se especifica y los idiomas soportados no estan documentados; la evaluacion se realizo en el idioma del benchmark, presumiblemente ingles.
- Sobreajuste al formato: el modelo espera un template ChatML concreto y la marca `[S#]`; usarlo con otras plantillas o convenciones de citacion puede degradar los resultados.
- Licencia: Apache-2.0 permite uso comercial, pero el autor adjunta evidencias de licencia del modelo base y de los datos de entrenamiento; conviene revisar `LICENSE-EVIDENCE.md` antes de un despliegue en produccion.
- Verificacion limitada: la puntuacion publicada procede de un unico conjunto de desarrollo de 60 items; no se aportan resultados en conjuntos de test independientes.
- Distribucion unicamente en GGUF Q4_K_M: no se publican pesos en precision completa ni el adaptador LoRA, lo que limita la reutilizacion o el reajuste por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/trvorth/fieldatlas-reader-qwen3-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Repositorio Field Atlas: https://github.com/0x94t3z/fieldatlas
- Bounty de Poidh (mainnet bounty #45): no disponible como URL directa en la informacion proporcionada.
