# rob-x-ai/kai-decider-27b-qwen3.8-NVFP4

## Resumen

kai-decider-27b-qwen3.8 NVFP4 es la cuantizacion en NVFP4 del modelo de decision kai-decider-27b-qwen3.8, desarrollado por rob-x-ai sobre el modelo base de kroonen-ai. No es un modelo generativo al uso: lee un estado (texto libre o JSON estructurado) y un conjunto de preguntas tipadas (`choice`, `noul`, `score`) y devuelve una distribucion de probabilidad sobre cada opcion. Esta pensado para servir como capa de decision determinista dentro de pipelines de agentes y sistemas de enrutamiento.

La relevancia de esta version concreta es la eficiencia: cuantiza las capas lineales a 4 bits en formato NVFP4 (float de 4 bits con una escala FP8 por cada 16 valores), manteniendo embeddings, cabeza de salida y cache KV en bf16. El resultado ocupa 19,7 GB y esta optimizado para GPUs NVIDIA Blackwell, sirviendose mediante vLLM 0.35.0 o SGLang 1.0.0 a traves de un endpoint propio `POST /v1/systemone`.

El modelo base declara 27B en el nombre, pero los pesos safetensors reales suman 15.193.246.960 parametros (unos 15,2B), dato que conviene tener en cuenta frente a la nomenclatura comercial. La licencia es propietaria (muse-spark-open) y el unico idioma declarado es el ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia qwen3_5), adaptado a modelo de decision con cabecera de probabilidad por opcion |
| Parametros totales | 15.193.246.960 (segun safetensors; el nombre comercial indica 27B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (configurado en los ejemplos de despliegue con `--max-model-len 32768` y `--context-length 32768`) |
| Tipos de cuantizacion | NVFP4 (4 bits en capas lineales, escala FP8 cada 16 valores); embeddings, cabeza de salida y cache KV en bf16; existe una version GGUF aparte |
| Idiomas soportados | en (ingles) |
| Licencia | muse-spark-open (licencia propietaria, enlazada en el repo) |
| Formato de pesos | safetensors (repo de 19,8 GB); variante GGUF en repo separado |

## Arquitectura y entrenamiento

El modelo base es un transformer de la familia qwen3_5 reconvertido en modelo de decision: en lugar de generar texto, recibe un estado y preguntas tipadas y produce una probabilidad por opcion. Esta version NVFP4 se genero con NVIDIA ModelOpt 0.48.0 mediante post-training quantization (`hf_ptq.py --qformat nvfp4 --kv_cache_qformat none`), calibrada sobre 512 prompts del propio conjunto de entrenamiento del modelo (kroonen-ai/kai-decider-data). Solo se cuantizan las capas lineales; `hf_quant_config.json` lista los modulos que permanecen en bf16, incluida la cache KV.

Los detalles de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) no se detallan en la informacion disponible de esta ficha; la model card remite a la del modelo base. Si se documenta un control anti-contaminacion: antes del entrenamiento se comparo cada fila de entrenamiento contra todos los items de los benchmarks publicos (Typed Decisions, OpenDecisions, JevBench, DecisionPivot, BEV y el suite Decision Index 0.3) mediante hash exacto, MinHash de near-duplicates (5-gramas de caracteres, umbral 0,7) y coincidencia de secuencias de 13 palabras. Se descartaron 45.385 filas. Persiste solapamiento a nivel de fuente: el mix de entrenamiento incluye ejemplos de datasets publicos de los que derivan esos benchmarks (ARC, Aegis 2.0, Amazon ESCI, BANKING77, CLINC150, CUAD, Civil Comments, FOLIO, entre otros).

## Capacidades

- Clasificacion y decision tipada: responde preguntas de tipo `choice` (seleccion entre criterios con descripcion), `noul` (si/no) y `score` (puntuacion), devolviendo probabilidad por opcion.
- Entrada de estado estructurado o libre: acepta texto plano o JSON con campos de cadena.
- Enrutamiento y triaje: asignacion de tickets, categorias o equipos a partir de la descripcion del caso.
- Extraccion de decisiones binarias: deteccion de intenciones como solicitud de reembolso, escalado o moderacion.
- Servicio via API dedicada: endpoint `POST /v1/systemone` en vLLM 0.35.0 y SGLang 1.0.0.
- Compatibilidad con transformers, llama.cpp y Ollama (estos dos ultimos a traves del repo GGUF).
- Modo thinking desactivable: los ejemplos de despliegue fijan `enable_thinking: false` en el chat template.
- No se documentan capacidades de vision, audio, tool calling generativo ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Triaje de tickets de soporte: el modelo recibe el texto del ticket como estado y preguntas `choice` para asignar equipo (facturacion, envios, tecnico) y `noul` para decidir si procede reembolso, tal como muestra el ejemplo de la model card. Es adecuado porque devuelve probabilidades calibradas por opcion en lugar de texto libre.
- Enrutamiento de intenciones en asistentes conversacionales: con preguntas `choice` sobre categorias predefinidas se obtiene una distribucion que permite umbrales de confianza y derivacion a humano cuando la probabilidad maxima es baja.
- Moderacion de contenido: preguntas `noul` o `score` sobre textos de usuario para clasificar toxicidad o gravedad, apoyandose en el entrenamiento sobre datasets como Civil Comments.
- Clasificacion documental y contractual: preguntas tipadas sobre clausulas o campos de contratos, con estados en JSON estructurado, aprovechando el contexto de 32.768 tokens para documentos largos.
- Control de calidad de etiquetas: uso como segundo clasificador que puntua (`score`) la coherencia de etiquetas existentes en un dataset, detectando posibles errores de anotacion.
- Decisiones binarias en pipelines de automocion: integrado como paso determinista dentro de un agente mayor, donde el LLM generativo redacta y este modelo decide la accion siguiente con una salida probabilistica consumible por codigo.
- Evaluacion A/B de politicas de decision: al devolver probabilidades por opcion, permite comparar el comportamiento del modelo entre versiones o prompts sin depender de la generacion de texto.

## Benchmarks y rendimiento

La model card proporciona resultados de acuerdo con la evaluacion del modelo bf16 en transformers, sobre el mismo conjunto de preguntas (40 OpenDecisions, 40 JevBench, 1.000 Typed Decisions), servido en una RTX PRO 6000 (Blackwell):

| Metrica | bf16 (referencia) | NVFP4 con vLLM 0.35.0 | NVFP4 con SGLang 1.0.0 |
|---|---|---|---|
| Acuerdo de opcion top en OpenDecisions | 100% | 100% | 100% |
| Acuerdo de opcion top en JevBench | 100% | 97,5% | 97,5% |
| Acuerdo de opcion top en Typed Decisions | 100% | 88,4% | 87,6% |
| Precision en Typed Decisions | 0,718 | 0,714 | 0,699 |

Ademas, los pesos bf16 servidos por los mismos motores coinciden con la evaluacion propia en el 89,9% (vLLM) y el 90,2% (SGLang) de las preguntas de Typed Decisions, por lo que la mayor parte de la diferencia se atribuye al prompt de decision que generan los motores, no a la cuantizacion NVFP4.

En el conjunto de test reservado, la puntuacion de decision del modelo bf16 es 84,68 frente a 76,69 de su modelo base. Los resultados por familia y los benchmarks publicos completos se remiten a la model card del modelo base. No se han publicado en la informacion disponible resultados de benchmarks generativos estandar (MMLU, HumanEval, GSM8K) para este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 20 GB para los pesos NVFP4 (repo de 19,8 GB); con cache KV en bf16 y contexto de 32.768 tokens, el consumo total sube en funcion del numero de secuencias concurrentes.
- GPU recomendadas: NVIDIA Blackwell, ya que NVFP4 esta optimizado para esa generacion. La model card cita una RTX PRO 6000 como plataforma de validacion.
- Cabe en GPU de consumo: si, en tarjetas Blackwell con 24 GB o mas (por ejemplo, RTX 5090), siempre que se ajusten el contexto y el numero de secuencias; en generaciones anteriores (Ada, Ampere) el soporte de NVFP4 es limitado y conviene usar la variante GGUF.
- Opciones de despliegue: vLLM 0.35.0 (con `--logprobs-mode raw_logprobs` obligatorio para el endpoint de decision), SGLang 1.0.0, transformers sobre el modelo base bf16, y llama.cpp u Ollama sobre el repo GGUF.
- Parametros de servicio sugeridos por el autor: `--max-num-seqs 256`, `--mem-fraction-static 0.85`, contexto de 32.768 tokens.
- Latencia y throughput: no se han publicado cifras concretas en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| kai-decider-27b-qwen3.8 NVFP4 (este) | 15,2B reales | 32.768 | safetensors NVFP4 | muse-spark-open (propietaria) | Decision tipada con probabilidades |
| kai-decider-27b-qwen3.8 (bf16, base) | 15,2B reales | 32.768 | safetensors bf16 | muse-spark-open (propietaria) | Decision tipada, mayor fidelidad de evaluacion |
| kai-decider-27b-qwen3.8 GGUF | 15,2B reales | no disponible | GGUF | muse-spark-open (propietaria) | Decision tipada en llama.cpp/Ollama |
| Modelos de clasificacion tipo encoder (BERT, DeBERTa) | 0,1B-0,4B | 512-4.096 | safetensors | variable (MIT, Apache) | Clasificacion supervisada por etiquetas fijas |

No se dispone de datos de benchmarks comparativos directos con alternativas de la misma categoria en la informacion proporcionada. La comparacion con encoders clasicos es estructural: este modelo admite preguntas y opciones definidas en tiempo de inferencia, mientras que un encoder requiere reentrenamiento por cada conjunto de etiquetas.

## Limitaciones y advertencias

- Solo ingles declarado: el rendimiento en castellano u otros idiomas no esta validado.
- Modelo de decision, no generativo: no produce texto libre; su salida es una distribucion de probabilidad sobre opciones predefinidas.
- Discrepancia de prompt en los motores: vLLM y SGLang construyen el prompt de decision desde el chat template, no desde `decision_template.jinja`, por lo que en aproximadamente una de cada diez preguntas de Typed Decisions la respuesta top difiere de la evaluacion propia del modelo, tambien en bf16. Para reproducir exactamente la evaluacion hay que usar transformers sobre el modelo base o la variante GGUF.
- Licencia propietaria muse-spark-open: es necesario revisar el texto de la licencia antes de cualquier uso comercial; no es una licencia open source estandar.
- Dependencia de hardware Blackwell para NVFP4: en GPUs anteriores el formato no se aprovecha y conviene la variante GGUF.
- Riesgo de alucinacion estructural: aunque la salida sea probabilistica, la interpretacion del estado y de las instrucciones puede ser erronea; conviene fijar umbrales de confianza y derivacion a revision humana.
- Sesgos: no se documentan analisis de sesgo especificos en la informacion disponible; el entrenamiento sobre datasets publicos (Civil Comments, Amazon reviews, entre otros) puede arrastrar sesgos de esas fuentes.
- Solapamiento a nivel de fuente con benchmarks: aunque se eliminaron las coincidencias exactas y near-duplicates, el mix de entrenamiento comparte datasets de origen con varios benchmarks publicos, lo que puede inflar ligeramente las metricas reportadas.
- Fecha de creacion del repo (diciembre de 2026) y bajo numero de descargas (28): ecosistema de validacion todavia reducido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rob-x-ai/kai-decider-27b-qwen3.8-NVFP4
- Modelo base (bf16): https://huggingface.co/kroonen-ai/kai-decider-27b-qwen3.8
- Variante GGUF: https://huggingface.co/rob-x-ai/kai-decider-27b-qwen3.8-GGUF
- Dataset de entrenamiento/calibracion: https://huggingface.co/datasets/kroonen-ai/kai-decider-data
- Licencia muse-spark-open: https://huggingface.co/rob-x-ai/kai-decider-27b-qwen3.8-NVFP4/blob/main/LICENSE-MUSE-SPARK-OPEN.md
- Resultados del modelo base: https://huggingface.co/kroonen-ai/kai-decider-27b-qwen3.8#results
