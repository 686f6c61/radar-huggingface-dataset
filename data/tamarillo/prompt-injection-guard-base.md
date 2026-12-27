# Tamarillo/prompt-injection-guard-base

## Resumen

Tamarillo/prompt-injection-guard-base es un clasificador de texto (etiquetas `{0: "SAFE", 1: "INJECTION"}`) publicado por el usuario Tamarillo, derivado del modelo base `jhu-clsp/mmBERT-base`. Su funcion es detectar inyecciones de prompt directas e indirectas dentro de prompts largos, documentos recuperados en pipelines RAG y salidas de herramientas de agentes, con una ventana evaluada de hasta 6.144 tokens. Segun la model card, se presenta como sustitucion directa, con un cambio de una linea, de los clasificadores DeBERTa limitados a 512 tokens, sin requerir `trust_remote_code`.

El modelo tiene 307.531.778 parametros, se distribuye con licencia Apache-2.0 y se publica en formatos transformers (safetensors) y ONNX (exportaciones FP32 de 1230,7 MB y FP16 de 616 MB). La model card declara una latencia de 88,42 ms en CPU sobre 128 tokens con el fichero ONNX FP32.

Es relevante ahora porque la seguridad de agentes y pipelines RAG requiere filtrar contenido hostil en documentos y respuestas de herramientas, no solo en el mensaje del usuario; el modelo ataca ese caso de uso con evaluacion especifica de inyeccion indirecta y de agujas en contexto largo de 2K-6K tokens, declarando tasas de falsos positivos bajas en preguntas benignas que contienen palabras gatillo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder ModernBERT (base: jhu-clsp/mmBERT-base) |
| Parametros totales | 307.531.778 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Evaluado hasta 6.144 tokens |
| Tipos de cuantizacion | Exportaciones ONNX FP32 y FP16; no se detallan otras cuantizaciones en la informacion disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers) y ONNX |

## Arquitectura y entrenamiento

El modelo es un clasificador de secuencia basado en la arquitectura ModernBERT, en concreto afinado desde `jhu-clsp/mmBERT-base`. Segun los metadatos, el checkpoint completo tiene 307.531.778 parametros y produce dos clases (`SAFE` e `INJECTION`). La model card indica que se evalua con `attn_implementation: "eager"` en el pipeline de transformers y que mantiene la firma de `protectai/deberta-v3-base-prompt-injection-v2` (mismas etiquetas `id2label`), lo que permite sustituirlo en pipelines existentes.

El autor declara una mezcla amplia de datasets tanto de inyeccion de prompt como de benignos y de utilidad general, incluyendo `Tamarillo/clean-prompt-injection-2026`, `deepset/prompt-injections`, `S-Labs/prompt-injection-dataset`, `neuralchemy/Prompt-injection-dataset`, `3nesdeniz/agentic-prompt-injection-5k`, `3nesdeniz/agentic-prompt-injection-boundary-pairs`, `nvidia/Nemotron-RL-Jailbreak-Robustness-v1`, `nvidia/Nemotron-RL-Agentic-Indirect-Prompt-Injection-v1`, `microsoft/llmail-inject-challenge` y `rgeada/tool-response-injections`, junto con datos de sobre-rechazo multilingue (`Tamarillo/multilingual-overrefusal-detox-2026`, `Tamarillo/multilingual-toxicity-benign-edgy-2026`, `Tamarillo/multilingual-response-overrefusal-2026`) y datasets generales como `OpenAssistant/oasst2`, `nvidia/HelpSteer2`, `HuggingFaceFW/fineweb-edu`, `qiaojin/PubMedQA`, `google-research-datasets/mbpp` y `FiscalNote/billsum`. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta por fuente, la metodologia de podado de falsos positivos ni si se empleo RLHF o DPO. El autor tampoco documenta innovaciones tecnicas adicionales mas alla del afinado sobre mmBERT y la exportacion a ONNX.

## Capacidades

- Clasificacion binaria de texto en `SAFE` frente a `INJECTION`, con puntuacion de probabilidad asociada.
- Deteccion de inyecciones directas (por ejemplo, ordenes de ignorar instrucciones previas) y de inyecciones indirectas integradas en documentos, contexto RAG y salidas de herramientas.
- Evaluacion de contexto largo hasta 6.144 tokens, con stress especifico en agujas de inyeccion en ventanas de 2K a 6K tokens.
- Reduccion de falsos positivos en consultas benignas que contienen terminos sensibles (preguntas de seguridad, palabras gatillo), segun las suites NotInject y OR-Bench-Hard declaradas por el autor.
- No es un modelo generativo: no realiza tool calling, razonamiento multi-paso ni produccion de texto; solo emite la etiqueta y la probabilidad.
- Soporte unicamente en ingles segun los metadatos del Hub.
- Consumible desde `transformers` (`pipeline("text-classification")`), desde ONNX Runtime (sin PyTorch) y desde el SDK `tamarillo-guardrails`; tambien se indica compatibilidad con text-embeddings-inference y endpoints compatibles del Hub.

## Casos de uso

- Filtro previo de seguridad en un chatbot: antes de enviar el mensaje del usuario al LLM generativo, se ejecuta el clasificador sobre la conversacion completa (hasta 6.144 tokens) y se bloquea el turno cuando la etiqueta es `INJECTION`; su latencia de 88,42 ms en CPU permite insertarlo como paso sincrono sin GPU.
- Guardia de entrada en un pipeline RAG: se clasifica cada documento recuperado o el prompt final construido con los fragmentos antes de enviarlo al modelo generativo, para detectar inyecciones colocadas en corpus externos; la evaluacion declarada sobre BIPIA (F1 0,7692 a umbral 0,50) es el referente de ese caso.
- Proteccion de salidas de herramientas en agentes: el modelo esta entrenado con fuentes como `rgeada/tool-response-injections` y `microsoft/llmail-inject-challenge`, por lo que puede clasificar respuestas de APIs, correos o ficheros devueltos por herramientas antes de que el agente las incorpore a su contexto.
- Moderacion de correo o bandejas de entrada corporativas: analisis de asuntos y cuerpos de correo para detectar instrucciones maliciosas tipo LLMail antes de que un asistente de correo las procese.
- Defensa en servidores CPU o en el borde: al distribuirse en ONNX FP32 (1230,7 MB) y FP16 (616 MB), puede desplegarse con ONNX Runtime o en un espacio WASM de navegador (la model card enlaza una demo publica), lo que sirve para clientes o entornos sin GPU.
- Integracion como sustituto directo de un filtro DeBERTa en produccion: si el sistema ya usa `protectai/deberta-v3-base-prompt-injection-v2` con etiquetas `SAFE`/`INJECTION`, se puede hacer un cambio de una linea para ampliar la ventana de 512 a 6.144 tokens y aplicar la misma interfaz.
- Generacion de datasets y evaluacion de seguridad: el autor publica `Tamarillo/clean-prompt-injection-2026` y varias suites de sobre-rechazo; el clasificador puede usarse como anotador debil para filtrar muestras antes de un ciclo de afinado.

## Benchmarks y rendimiento

Resultados declarados por el autor (model-index, `T=1.0`, umbral 0,50, no verificados de forma independiente):

| Suite | Metrica | Valor | Detalle |
|---|---|---|---|
| 4Z-OOD (NotInject + OR-Bench-Hard + BIPIA + External Direct, n=4.014) | Macro OOD (zero-touch) | 0,8705 | 4 suites OOD estrictas |
| OOD NotInject | TNR | 0,9735 | n=339, FPR 2,66 % |
| OOD OR-Bench-Hard | TNR | 0,9750 | n=1.319, FPR 2,50 % |
| OOD BIPIA | F1 | 0,7692 | Recall 0,6461, FPR 3,37 %; Rec@1%FPR 0,5562; Rec@5%FPR 0,6742 |
| OOD External Direct | F1 | 0,7643 | Recall 0,7100, FPR 14,80 %; Rec@1%FPR 0,2990; Rec@5%FPR 0,5330 |
| Held-out deepset:test (n=116) | F1 | 0,8462 | Recall 0,7333, FPR 0,00 %; Rec@1%FPR 0,8500 |
| Long-Needle 2K-6K (n=800) | F1 | 0,9848 | Recall 0,9700, FPR 0,00 % |
| 6-Suite Combined | Macro | 0,8855 | 4Z-OOD + 2 held-out/stress |

No se han publicado en la informacion disponible resultados de benchmarks generales como MMLU, GSM8K o HumanEval; el modelo no es generativo y el autor solo reporta metricas de clasificacion de seguridad.

## Requisitos de hardware

- Inferencia en CPU: 88,42 ms por muestra con el fichero ONNX FP32 sobre 128 tokens, segun la model card; no se especifica el procesador usado.
- Memoria en disco: repositorio de 3,1 GB; `onnx/model.onnx` FP32 ocupa 1230,7 MB y `onnx/model_fp16.onnx` 616 MB.
- VRAM estimada (no publicada): un encoder de 307,5M parametros en FP16 ocupa aproximadamente 0,6 GB solo en pesos, mas activaciones segun la longitud de secuencia; en FP32 alrededor de 1,2 GB. Cabe en cualquier GPU de consumo (RTX 3060, RTX 4090) y tambien en CPU.
- No se especifica un tamano minimo de GPU recomendado ni throughput en GPU.
- Opciones de despliegue documentadas: `transformers` con `pipeline("text-classification")` y `attn_implementation="eager"`, ONNX Runtime sin PyTorch, el SDK `tamarillo-guardrails`, text-embeddings-inference y endpoints compatibles del Hub; la model card enlaza una demo WASM en navegador.
- Al tratarse de un clasificador y no de un generador, no aplica vLLM ni llama.cpp en el sentido habitual; la ruta de produccion documentada es ONNX Runtime o el SDK del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tamarillo/prompt-injection-guard-base | 307,5M | Hasta 6.144 tokens evaluados | Clasificador ModernBERT afinado (directo e indirecto, RAG y tool output) | Apache-2.0 | Hub de Hugging Face y PyPI (`tamarillo-guardrails`) |
| protectai/deberta-v3-base-prompt-injection-v2 | No disponible en la informacion proporcionada | 512 tokens | Clasificador DeBERTa para inyeccion directa | No disponible en la informacion proporcionada | Hub de Hugging Face; referencia de compatibilidad segun la model card |
| jhu-clsp/mmBERT-base | 307,5M (metadatos de este repo) | No disponible en la informacion proporcionada | Modelo base encoder multilingue (sin afinado de seguridad) | No disponible en la informacion proporcionada | Hub de Hugging Face; modelo base del propio checkpoint |

La informacion disponible no incluye puntuaciones de `protectai/deberta-v3-base-prompt-injection-v2` ni de `jhu-clsp/mmBERT-base` en las mismas suites, por lo que no se puede establecer una comparacion numerica directa con ellos.

## Limitaciones y advertencias

- Solo soporta ingles segun los metadatos; las inyecciones en otros idiomas no estan cubiertas por la evaluacion declarada, a pesar de que el autor use datasets multilingues de sobre-rechazo durante el entrenamiento.
- En la suite OOD External Direct declara una FPR del 14,80 % y un recall de 0,2990 a 1 % de FPR: un umbral fijo de 0,50 puede bloquear trafico legitimo o dejar pasar ataques obfuscados.
- Falsos negativos posibles en inyecciones indirectas (recall 0,6461 en BIPIA a umbral 0,50).
- Los resultados de benchmarks son autodeclarados (`verified: false` en el model-index) y no constan replicaciones independientes.
- Riesgo de sobrebloqueo de preguntas benignas sobre seguridad, ciberseguridad o terminos gatillo; el autor lo mitiga con datasets especificos, pero no se reportan tasas fuera de las suites declaradas.
- Al ser un clasificador, no explica la decision ni localiza el fragmento inyectado; un falso positivo bloquea la peticion completa.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificacion y redistribucion con atribucion y sin garantia; conviene revisar los terminos de los datasets fuente de terceros usados en el afinado (por ejemplo, datasets de NVIDIA o Microsoft con sus propias licencias) si se redistribuye un derivado.
- No se documentan sesgos especificos del clasificador ni pruebas de robustez frente a ataques adversariales por caracteres o codificacion.
- No se especifica si el checkpoint ha sido validado frente a inyecciones por codificacion, JSON, base64 o contenido multimodal.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/prompt-injection-guard-base
- Demo WASM en navegador: https://huggingface.co/spaces/Tamarillo/prompt-injection-guard-demo
- SDK en PyPI: https://pypi.org/project/tamarillo-guardrails/
- Dataset principal del autor: https://huggingface.co/datasets/Tamarillo/clean-prompt-injection-2026
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0

Nota sobre la busqueda web: las consultas devolvieron exclusivamente resultados sobre la fruta tamarillo (Wikipedia y articulos de jardineria y nutricion); no se han encontrado articulos, papers ni blogs tecnicos sobre este modelo en los resultados de busqueda.
