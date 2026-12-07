# nlpai-lab/LEAN-base

## Resumen

LEAN-base es un compresor de contexto extractivo de tipo sentence-level disenado para pipelines de generacion aumentada por recuperacion (RAG). Lo desarrolla el laboratorio nlpai-lab y se presenta en el paper "LEAN: Lightweight Evidence Extraction for Advanced Context Compression through Goal-aligned Training", aceptado en AAAI 2027. Su funcion es reducir el numero de frases que se envian al modelo lector sin perder la evidencia necesaria para responder la pregunta, de modo que el contexto comprimido sea siempre un subconjunto literal del texto recuperado original.

El modelo parte de un encoder ModernBERT-base y anade un pooling de atencion de 8 cabezas y una cabeza de decision keep/drop. Con 149 millones de parametros, procesa cada pasaje en una unica pasada del encoder y decide, frase a frase, si se conserva o se descarta. Segun la model card, comprime los 20 pasajes recuperados en unos 20 ms por consulta y alcanza un CES de 0,968, el mejor equilibrio calidad-compresion-latencia entre ocho compresores comparados, incluidos varios basados en LLM de 7B.

La relevancia actual esta en el coste del contexto en RAG: enviar 20 pasajes completos a un lector de 8B o mayor multiplica tokens, latencia y coste por consulta. LEAN-base ofrece una alternativa de 0,1B parametros que se ejecuta en CPU o GPU consumer y que, al ser extractiva, mantiene la trazabilidad de la evidencia conservada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder ModernBERT-base con pooling de atencion de 8 cabezas y cabeza de clasificacion keep/drop por frase |
| Parametros totales | 149.014.272 (0,1B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens por entrada (pregunta + pasaje) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; la model card no detalla cuantizaciones oficiales) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 0,6 GB) |

## Arquitectura y entrenamiento

LEAN-base es un transformer encoder basado en ModernBERT-base. Sobre el encoder se anaden dos componentes: un pooling de atencion de 8 cabezas que agrega las representaciones de tokens a nivel de frase, y una cabeza que emite una decision binaria keep/drop por frase. La entrada es un par (pregunta, pasaje) tokenizado hasta 512 tokens, con identificadores de frase que permiten al pooling agrupar tokens por oracion; todas las decisiones de una pasada salen de un unico forward pass por pasaje.

El entrenamiento tiene dos fases. Primero, un calentamiento supervisado sobre los hechos de soporte de HotpotQA. Despues, la politica se optimiza con RLOO (REINFORCE leave-one-out) contra un lector congelado Llama-3.1-8B-Instruct, con recompensa `EM + F1 - F1^2 * (frases conservadas / frases totales)`, que premia mantener la calidad de respuesta y penaliza conservar demasiado texto. Los datasets citados son HotpotQA y Natural Questions. El split de frases usado en el entrenamiento fue spaCy `en_core_web_sm`, con el titulo del pasaje plegado en la primera frase con el formato `"{title}\n{sentence}"`. La decodificacion en inferencia es greedy (argmax sobre la cabeza keep/drop).

## Capacidades

- Compresion extractiva de contexto a nivel de frase: conserva o descarta oraciones completas de los pasajes recuperados, sin reescribirlas.
- Decisiones keep/drop en una sola pasada del encoder por pasaje, lo que abarata el coste frente a compresores generativos.
- Integracion en pipelines RAG: la salida es texto plano con las frases conservadas en su orden original, listo para alimentar al lector.
- Soporte de lotes (batching) de pasajes en GPU con bfloat16 y FlashAttention 2 para mejorar el throughput.
- Entrenado contra un lector Llama-3.1-8B-Instruct, por lo que su politica esta alineada con las respuestas de ese lector.
- No incluye tool calling, function calling, capacidades de agente, vision ni audio: es un componente de compresion, no un modelo generativo.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Compresion de contexto en RAG de atencion al cliente: el modelo recibe la pregunta del usuario y los top-k pasajes recuperados, y descarta las frases irrelevantes antes de enviar el contexto al LLM generador, reduciendo tokens de entrada y coste por consulta.
- Reduccion de latencia en asistentes documentales: al comprimir 20 pasajes en unos 20 ms por consulta, el cuello de botella pasa al lector, no al preprocesado, lo que permite mantener respuestas interactivas con lectores de 8B.
- Preprocesado de pipelines de question answering sobre Natural Questions o HotpotQA: el modelo esta entrenado en esos dominios y puede actuar como etapa intermedia entre el retriever y el reader.
- Control de coste en despliegues con API de LLM de pago: al recortar el contexto, se factura menos por token de entrada sin reentrenar el lector.
- Investigacion en compresion de contexto: sirve como baseline extractivo ligero (0,1B) frente a compresores basados en LLM de 7B en experimentos de QCE y CES.
- Filtrado de evidencia trazable: al ser extractivo, cada frase conservada es literal del documento original, lo que facilita auditar que evidencia se uso para responder y citar la fuente.
- Despliegue en hardware modesto: con 149M parametros cabe en CPU y en GPU consumer, por lo que puede ejecutarse en el mismo nodo que el retriever sin GPU dedicada adicional.

## Benchmarks y rendimiento

La model card reporta la evaluacion sobre NQ, TriviaQA, HotpotQA, 2WikiMultihopQA y MuSiQue. QCE es la media armonica de retencion de calidad y tasa de compresion; CES anade la latencia de compresion como tercer termino. Ambos se promedian macro sobre los cinco benchmarks y valores mas altos son mejores. La latencia es el tiempo de pared del compresor por consulta.

| Modelo | Parametros | Latencia (ms) | QCE (EM) | QCE (F1) | CES (EM) | CES (F1) |
|---|---|---|---|---|---|---|
| CompAct (top-5) | 7B | 3.106 | 0,939 | 0,940 | 0,481 | 0,481 |
| Refiner (top-5) | 7B | 3.698 | 0,910 | 0,918 | 0,447 | 0,448 |
| LEAN-base (top-20) | 0,1B | ~20 | no disponible en el extracto | no disponible en el extracto | 0,968 | no disponible en el extracto |

Nota: el extracto de la model card disponible solo incluye las filas de CompAct y Refiner en top-5 y el valor CES (EM) de 0,968 para LEAN-base; el resto de celdas de la tabla original no estan disponibles en la informacion proporcionada. No se han publicado en esta ficha cifras de MMLU, HumanEval o GSM8K porque el modelo no es generativo y la model card no las reporta.

## Requisitos de hardware

- VRAM estimada: menos de 1 GB en bfloat16 para los 149M parametros (unos 0,3 GB de pesos mas activaciones); en float32, alrededor de 0,6 GB.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; funciona bien en RTX 3060, RTX 4060, RTX 4090, A100 y H100, aunque para este tamano la GPU no es imprescindible.
- Cabe en GPU consumer y en CPU: al ser un encoder de 0,1B, puede ejecutarse en CPU con latencias de decenas de milisegundos por pasaje.
- Opciones de despliegue: el modelo no usa la clase estandar de `transformers`; requiere el repositorio LEAN (`src.models.compressor.SentenceCompressor`) con PyTorch y `transformers`. Para throughput, la model card recomienda cargar con `torch_dtype=torch.bfloat16` y `attn_implementation="flash_attention_2"` en GPU y agrupar pasajes en lotes. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: unos 20 ms por consulta al comprimir los top-20 pasajes, segun la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo de compresion | Latencia (ms) | QCE (EM) | CES (EM) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| LEAN-base | 0,1B | Extractiva, sentence-level | ~20 | no disponible | 0,968 | MIT | Hugging Face + GitHub |
| CompAct | 7B | LLM-based | 3.106 | 0,939 | 0,481 | no disponible | no disponible |
| Refiner | 7B | LLM-based | 3.698 | 0,910 | 0,447 | no disponible | no disponible |

La comparativa se limita a los dos baselines que aparecen en el extracto de la model card. LEAN-base es dos ordenes de magnitud mas pequeno y unas 150 veces mas rapido que los compresores de 7B citados, con un CES (EM) superior segun los datos disponibles. No se dispone de informacion sobre otros compresores extractivos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo ingles: el modelo esta entrenado y evaluado en ingles; su uso en castellano u otros idiomas no esta validado.
- Ventana de 512 tokens por par (pregunta, pasaje): pasajes mas largos deben truncarse o dividirse, lo que puede perder evidencia al final del texto.
- Es extractivo: no reescribe ni sintetiza; si la evidencia relevante esta repartida en frases que el modelo descarta, el lector no podra recuperarla.
- Dependencia del lector: la politica se optimizo contra Llama-3.1-8B-Instruct; con otros lectores el equilibrio calidad-compresion puede degradarse.
- Riesgo de descartar evidencia en preguntas multihop o con contexto ambiguo; la model card no reporta tasas de error por tipo de pregunta.
- No es un modelo generativo: no responde preguntas por si mismo, no soporta tool calling ni agentes.
- Requiere codigo externo: la clase `SentenceCompressor` vive en el repositorio GitHub, no en `transformers`, lo que anade dependencia de mantenimiento del repo.
- Licencia MIT: permite uso comercial, pero conviene revisar las licencias de los datasets de entrenamiento (HotpotQA y Natural Questions) si se redistribuye el modelo en productos derivados.
- No se han publicado datos de sesgo, robustez ante dominios fuera de NQ/HotpotQA ni comportamiento con texto adversarial en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nlpai-lab/LEAN-base
- Repositorio GitHub: https://github.com/dltmddbs100/LEAN
- Paper (arXiv): https://arxiv.org/abs/2612.03679
- Conferencia AAAI 2027: https://aaai.org/conference/aaai/aaai-27/
- Modelo base ModernBERT-base: https://huggingface.co/answerdotai/ModernBERT-base
- Dataset HotpotQA: https://huggingface.co/datasets/hotpotqa/hotpot_qa
- Dataset Natural Questions: https://huggingface.co/datasets/google-research-datasets/natural_questions
