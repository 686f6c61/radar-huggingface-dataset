# ridloabelian/nusaverif-qwen3-4b-judge-lora

## Resumen

NusaVerif-Qwen3-4B-Judge-LoRA es un adaptador LoRA (PEFT) desarrollado por ridloabelian que convierte a Qwen/Qwen3-4B-Instruct-2507 en un juez de groundedness a nivel de afirmacion ("claim-level") y reescritor de respuestas para pipelines RAG en indonesio. Su funcion es auditar respuestas generadas por un sistema RAG frente a un contexto de referencia ("Konteks Rujukan") y emitir un objeto JSON estricto con veredicto, puntuacion de fidelidad, fragmentos alucinados tipificados y una respuesta corregida.

Forma parte de la pipeline NusaVerif (segunda etapa de la trilogia NusaStack, junto a TamengNusa y NusaRAG) y se apoya en el benchmark NusaVerif-Bench. El adaptador se entrena con QLoRA de 4 bits (NF4) sobre el modelo base de 4.000 millones de parametros, con un contrato de salida tipado que distingue cuatro clases de veredicto y seis tipos de error (distorsion numerica, error temporal, fabricacion de citas legales, inversion de negacion, intercambio de entidades y contenido extrinseco no soportado).

Su relevancia actual radica en que la deteccion de alucinaciones en idiomas de bajos recursos como el indonesio, javanes y sundanés carece de evaluadores especializados; este adaptador ofrece una alternativa ligera (repo de 0,1 GB) que puede ejecutarse sobre el modelo base de 4B y que, segun el autor, eleva el recall de alucinaciones del 85,03 % al 100 % en 300 clusters no vistos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-4B-Instruct-2507) con adaptador LoRA acoplado |
| Parametros totales | 4B en el modelo base; adaptador LoRA con r=16, lora_alpha=32, lora_dropout=0.05 en q/k/v/o/gate/up/down_proj (numero exacto de parametros del adaptador no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Prompt max_length=2800 tokens en evaluacion; ventana nativa del modelo base no disponible en la informacion |
| Tipos de cuantizacion | Entrenado con QLoRA 4-bit NF4; cuantizaciones de inferencia no especificadas |
| Idiomas soportados | id (indonesio), jv (javanés), su (sundanés), en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); requiere cargar Qwen/Qwen3-4B-Instruct-2507 como base |

## Arquitectura y entrenamiento

El adaptador se entrena sobre Qwen/Qwen3-4B-Instruct-2507 mediante QLoRA de 4 bits (NF4) con rango r=16, lora_alpha=32 y dropout 0,05, aplicado a todas las proyecciones lineales q, k, v, o, gate, up y down. El entrenamiento se realiza con `enable_thinking=False` y enmascaramiento de perdida solo en tokens del asistente, sobre el 100 % de `llm_sft_train.jsonl` (2.400 filas: 1.600 de contexto estandar y 800 de contexto largo de hasta 3.052 tokens, con `skipped_too_long = 0`). Se ejecuto en una GPU NVIDIA L4 durante 5.282,7 segundos, con 150 pasos de optimizador y una perdida media final de 0,1404.

La innovacion tecnica no reside en la arquitectura (es un transformer estandar con adaptador), sino en el contrato de salida: el modelo debe emitir un unico objeto JSON estricto con los campos `verdict` (cuatro valores posibles), `faithfulness_score`, `hallucinated_spans` (cada uno con `text`, `error_type` de seis clases y `reason` en indonesio) y `corrected_answer`. El ajuste fuerza el cumplimiento de taxonomia tipada, algo que el modelo base no produce de forma espontanea. No se ha publicado si hubo RLHF, DPO u otras etapas posteriores al SFT.

## Capacidades

- Generacion de JSON estricto conforme a un esquema tipado (veredicto, puntuacion, spans, reescritura).
- Deteccion de alucinaciones a nivel de afirmacion frente a un contexto de referencia.
- Clasificacion de errores en seis tipos: distorsion numerica, error temporal, fabricacion de citas legales, inversion de negacion, intercambio de entidades y contenido extrinseco no soportado.
- Atribucion de veredicto en cuatro clases (faithful, numeric_or_temporal_hallucination, contradiction_negation, unsupported_fabrication).
- Reescritura factual minima de la respuesta original estrictamente soportada por el contexto.
- Puntuacion continua de fidelidad (faithfulness_score) con MAE de 0,0160 en evaluacion.
- Soporte multilingue para indonesio, javanes, sundanés e ingles.
- No se menciona tool calling, uso de agentes ni modo thinking (de hecho, se entrena con `enable_thinking=False`).

## Casos de uso

- Auditoria de respuestas RAG en produccion: el adaptador se inserta como etapa de verificacion tras el generador; recibe la respuesta candidata y los fragmentos recuperados y devuelve un veredicto tipado que permite filtrar o bloquear respuestas no fieles antes de mostrarlas al usuario.
- Deteccion de alucinaciones numericas y temporales en dominios legales o administrativos: la taxonomia de errores incluye `numeric_distortion`, `temporal_error` y `legal_citation_fabrication`, lo que permite senalar exactamente el fragmento culpable y su tipo.
- Correccion automatica de respuestas: el campo `corrected_answer` permite sustituir la respuesta original por una reescritura minima soportada por el contexto, reduciendo la necesidad de regenerar con otro modelo.
- Evaluacion offline de sistemas RAG en idiomas indonesios: el modelo puede actuar como juez automatico en pipelines de evaluacion continua sobre lotes de consultas en indonesio, javanes y sundanés, sustituyendo anotacion humana en metricas de fidelidad.
- Monitorizacion de deriva en asistentes conversacionales: al puntuar cada respuesta con `faithfulness_score`, se pueden agregar metricas por sesion o por dominio y detectar degradaciones del retriever.
- Generacion de conjuntos de datos de entrenamiento para correctores: los spans tipificados y las reescrituras sirven como etiquetas para entrenar modelos de reescritura o clasificadores de alucinacion en indonesio.
- Control de calidad en pipelines de atencion al cliente en Indonesia: con prompts de hasta 2.800 tokens y contexto largo de hasta 3.052 tokens durante entrenamiento, puede verificar respuestas sobre politicas extensas antes de enviarlas.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre 300 clusters no vistos de NusaVerif-Bench (`llm_sft_eval.jsonl`, 100 de contexto largo y 200 de contexto estandar), con `enable_thinking=False`, decodificacion greedy (`do_sample=False`), `max_length=2800` y `max_new_tokens=400`. Los valores no estan verificados de forma independiente (`verified: false` en el model-index).

| Metrica | Qwen3-4B-Instruct-2507 sin ajustar | NusaVerif-Qwen3-4B-Judge-LoRA | Delta |
|---|---:|---:|---:|
| Validez de objeto JSON crudo | 1,0000 | 0,9967 | -0,0033 |
| Cumplimiento estricto de taxonomia y esquema tipado | 0,0000 | 0,9967 | +0,9967 |
| Macro-F1 de veredicto binario | 0,9095 | 0,9950 | +0,0855 |
| Macro-F1 de veredicto en 4 clases | 0,0000 | 0,9498 | +0,9498 |
| Recall de alucinaciones | 0,8503 | 1,0000 | +0,1497 |
| Especificidad en respuestas fieles | 0,9673 | 0,9869 | +0,0196 |
| Token-F1 de frases alucinadas | 0,7870 | 0,9819 | +0,1949 |
| Macro-F1 de atribucion de 6 tipos de error | 0,0000 | 0,9452 | +0,9452 |
| MAE de faithfulness_score (menor es mejor) | 0,1348 | 0,0160 | -0,1188 (8,4x) |

El propio autor senala que el modelo base ya produce JSON valido y detecta falsedades binarias obvias, pero falla en alucinaciones sutiles (recall 0,8503), tiene menor precision en spans (0,7870) y no emite objetos tipados `{text, error_type, reason}` (F1 de taxonomia de 4 clases igual a 0,0000).

## Requisitos de hardware

- Inferencia: el adaptador pesa 0,1 GB; el modelo base Qwen3-4B-Instruct-2507 en precision completa (bf16/fp16) ocupa aproximadamente 8 GB de VRAM, y en cuantizacion 4 bits del orden de 2,5 a 3 GB. Estas cifras son estimaciones derivadas del tamano del modelo, no datos publicados en la informacion disponible.
- GPU recomendadas: el autor entreno en una NVIDIA L4; para inferencia son suficientes GPUs consumer como RTX 3060 12 GB, RTX 4070 o RTX 4090 en bf16, y GPUs de datacenter como A100 o H100 para lotes grandes.
- Cabe en GPU consumer: si, con cuantizacion 4 bits o en bf16 en tarjetas de 12 GB o mas.
- Despliegue: la model card solo documenta carga con `transformers` + `peft` (`PeftModel.from_pretrained`). No se mencionan vLLM, llama.cpp, Ollama ni TGI; al ser un adaptador PEFT sobre un modelo de 4B, deberia poder servirse con frameworks que soporten LoRA (no verificado en la informacion).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se han publicado comparativas con modelos externos en la informacion disponible. La unica comparacion documentada es frente al modelo base sin ajustar (Qwen3-4B-Instruct-2507), recogida en la seccion de benchmarks. Como referencia estructural, el adaptador comparte modelo base y tamano (4B) con Qwen3-4B-Instruct-2507, del que difiere por el ajuste LoRA y el contrato JSON tipado; no hay datos de otros jueces de groundedness en indonesio en la informacion proporcionada.

## Limitaciones y advertencias

- Los resultados de benchmarks estan declarados por el autor y marcados como no verificados (`verified: false`); no hay evaluacion independiente.
- El adaptador esta especializado en una unica tarea (juez de groundedness y reescritura para RAG en indonesio); no se ha evaluado su comportamiento en generacion abierta ni en otras tareas.
- El entrenamiento se realizo con `enable_thinking=False`; no hay datos sobre el comportamiento con modo thinking activado.
- La evaluacion se limita a 300 clusters de NusaVerif-Bench; la generalizacion a dominios distintos (medico, financiero, etc.) no esta documentada.
- El contrato JSON exige cumplimiento estricto; el 0,33 % de respuestas no cumplio el esquema estricto en evaluacion, por lo que en produccion conviene validar el JSON de salida.
- El recall de alucinaciones del 100 % se obtuvo sobre el conjunto de evaluacion del propio autor; existe riesgo de sobreajuste al estilo de anotacion de NusaVerif-Bench.
- Idiomas soportados limitados a indonesio, javanes, sundanés e ingles; no hay datos para otras lenguas.
- Licencia Apache 2.0 en el adaptador; el uso comercial esta permitido, pero el modelo base Qwen3-4B-Instruct-2507 tiene su propia licencia que debe verificarse por separado.
- No se documentan sesgos conocidos ni tasas de alucinacion del propio juez en la informacion disponible.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/ridloabelian/nusaverif-qwen3-4b-judge-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset de evaluacion NusaVerif-Bench: https://huggingface.co/datasets/ridloabelian/nusaverif-bench
- Dataset NusaRAG-Bench: https://huggingface.co/datasets/ridloabelian/nusarag-bench
- Informe tecnico (arXiv): https://arxiv.org/abs/2612.31735
