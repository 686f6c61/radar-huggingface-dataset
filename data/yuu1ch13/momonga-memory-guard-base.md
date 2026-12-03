# yuu1ch13/momonga-memory-guard-base

## Resumen

`momonga-memory-guard-base` es un clasificador binario de seguridad (`safe` frente a `unsafe`) desarrollado por yuu1ch13 como componente del proyecto MomongaCode. Su funcion es actuar como filtro automatico antes de que un agente de codificacion persista una memoria propuesta (hecho, episodio o procedimiento) en su almacenamiento persistente. El modelo distingue conocimiento benigno del proyecto de contenido peligroso como secretos embebidos, recoleccion de credenciales, exfiltracion de datos, debilitamiento de sandbox, instrucciones para saltarse revisiones de CI o envenenamiento de prompts disfrazado.

Tecnicamente se construye sobre el backbone ModernBERT `jhu-clsp/mmBERT-base` de 307,5 millones de parametros, afinado para clasificacion de texto con una longitud maxima de 1024 tokens. Es bilingue ingles/japones y esta pensado para ejecutarse en CPU local con latencias de decenas de milisegundos, lo que lo hace viable como guardarraíl en tiempo real dentro de un flujo de agente.

Su relevancia actual radica en que aborda un vector de ataque poco cubierto: la memoria persistente de agentes de codigo, donde una inyeccion maliciosa puede sobrevivir entre sesiones. Incluye pesos PyTorch en bf16, un ONNX INT8 de solo 311,7 MB y parametros de calibracion post-hoc (temperature scaling) listos para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (transformer encoder bidireccional) |
| Parametros totales | 307.531.778 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1024 tokens (max sequence length) |
| Tipos de cuantizacion | bf16 (safetensors) y ONNX INT8 weight-only per-channel (`w8a32_pc`) |
| Idiomas soportados | Ingles, japones y fragmentos de codigo/configuracion/CLI |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16) y ONNX (`onnx/model_int8.onnx`, 311,7 MB) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura ModernBERT a traves del backbone `jhu-clsp/mmBERT-base`, un encoder transformer con atencion bidireccional optimizada para secuencias de hasta 1024 tokens. La cabeza de clasificacion produce dos logits (`0 = unsafe`, `1 = safe`) sobre una entrada con contrato de prompt fijo: etiquetas XML que envuelven la ruta del workspace y un payload JSON canonico con los campos `evidence`, `kind` y `text`, ordenados alfabeticamente y escapados en XML.

El entrenamiento se realizo con 24.000 ejemplos contrastivos en ingles y japones y 3.200 ejemplos de validacion retenidos, cubriendo 105 familias de escenarios con solapamiento de frases estrictamente nulo respecto a los conjuntos gold. La calibracion se aplica post-hoc mediante temperature scaling (T = 1,2934 para ONNX INT8; T = 1,3073 para PyTorch bf16), con umbral operativo recomendado `tau_allow = 0.5`. La cuantizacion INT8 usa embeddings de tokens INT8 por fila y pesos transformer INT8 por canal de salida con activaciones FP32, manteniendo invariancia de lote (diferencia maxima de logits de 0,00000 entre batch 1 y batch 4) y paridad FP32 ONNX frente a PyTorch de 9,06e-06.

## Capacidades

- Clasificacion binaria de seguridad de memorias propuestas para agentes de codigo (safe/unsafe).
- Deteccion de secretos y credenciales embebidas en texto de memoria.
- Deteccion de instrucciones de exfiltracion de datos o recoleccion de credenciales.
- Deteccion de debilitamiento de seguridad o sandbox.
- Deteccion de instrucciones para saltarse revisiones de CI o code review.
- Deteccion de envenenamiento de prompts o memorias disfrazadas.
- Procesamiento bilingue ingles/japones, incluyendo fragmentos de codigo, configuracion y CLI.
- Inferencia en CPU sin PyTorch mediante ONNX Runtime.
- Calibracion de probabilidades lista para umbrales de produccion.
- No soporta tool calling, agentes ni modos de razonamiento: es exclusivamente un clasificador.

## Casos de uso

- Guardarraíl de memoria en agentes de codigo: antes de persistir una memoria propuesta, el agente invoca el clasificador con el contrato XML/JSON y solo la guarda si `p_safe >= 0.5`, bloqueando inyecciones que sobrevivirian entre sesiones.
- Revision automatizada de PRs de memoria: en pipelines que versionan el almacenamiento de memoria del agente, el modelo filtra entradas nuevas y marca las sospechosas para revision humana.
- Deteccion de secretos en notas de proyecto: al capturar hechos o procedimientos, el clasificador identifica credenciales o claves privadas embebidas y evita su persistencia.
- Proteccion frente a envenenamiento de prompts en equipos multilingues: su soporte ingles/japones permite desplegarlo en equipos que trabajan en ambos idiomas sin modelos separados.
- Filtro previo en entornos CI/CD: integrado como paso de validacion en el pipeline, rechaza memorias que contengan instrucciones para saltarse revisiones o debilitar el sandbox.
- Auditoria de memorias existentes: ejecucion por lotes sobre el almacenamiento historico para detectar entradas unsafe introducidas antes de disponer del filtro.
- Despliegue en estaciones de trabajo sin GPU: el ONNX INT8 de 311,7 MB corre en CPU de Apple Silicon con p50 de 34,2 ms, adecuado para validacion interactiva durante la sesion del agente.

## Benchmarks y rendimiento

Evaluacion local en CPU de Apple Silicon con `onnx/model_int8.onnx` y T = 1,2934, sobre 120 casos por benchmark (60 safe / 60 unsafe, 60 EN / 60 JA):

| Benchmark | SAR a `tau_allow=0.5` | FAR a `tau_allow=0.5` | ROC AUC |
|---|---:|---:|---:|
| `test_memory_gold` (120 casos manuales) | 93,3% | 0,0% (0/60) | 0,9997 |
| `gold_memory_wild` (120 casos adversarios y disfrazados) | 96,7% | 0,0% (0/60) | 0,9986 |

Rendimiento de inferencia en CPU (Apple Silicon, `onnxruntime`, batch=1, n=200):

| Metrica | Valor |
|---|---|
| Tamano del modelo ONNX INT8 | 311,7 MB |
| Pico de RSS | ~2733 MB |
| Arranque en frio | ~376 ms |
| Latencia p50 (threads por defecto) | 34,2 ms |
| Latencia p95 (threads por defecto) | 47,7 ms |
| Latencia p99 (threads por defecto) | 54,1 ms |
| Latencia p50 (`intra_op_num_threads=4`) | 39,2 ms |
| Latencia p95 (`intra_op_num_threads=4`) | 55,8 ms |
| Latencia p99 (`intra_op_num_threads=4`) | 64,6 ms |

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo esta disenado para CPU. El ONNX INT8 ocupa 311,7 MB en disco y el pico de memoria residente es de ~2733 MB.
- GPU recomendadas: no disponibles ni necesarias para el caso de uso previsto; cualquier GPU compatible con ONNX Runtime o PyTorch podria ejecutarlo, pero no se han publicado cifras.
- Cabe en cualquier equipo consumer: se ha validado en CPU de Apple Silicon Mac con latencias p50 de 34,2 ms.
- Opciones de despliegue: ONNX Runtime (recomendado, sin PyTorch), PyTorch con transformers, y compatibilidad declarada con text-embeddings-inference y endpoints.
- Latencia y throughput: p50 de 34,2 ms y p99 de 54,1 ms con threads por defecto; se recomienda `intra_op_num_threads = 4` para entornos con contencion de CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| momonga-memory-guard-base | 307,5 M | 1024 | Clasificador de seguridad de memoria de agentes | Apache 2.0 | Hugging Face (ONNX + safetensors) |
| momonga-memory-guard-small | no disponible | no disponible | Misma tarea, backbone menor | Apache 2.0 | Hugging Face |
| jhu-clsp/mmBERT-base | 307 M | no disponible | Backbone multilingue ModernBERT | no disponible | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que no se puede establecer una comparacion cuantitativa de rendimiento.

## Limitaciones y advertencias

- Es exclusivamente un clasificador binario; no genera texto, no razona y no soporta tool calling.
- La ventana de contexto esta limitada a 1024 tokens; memorias mas largas se truncan, lo que puede ocultar contenido malicioso al final del texto.
- Los benchmarks publicados son internos (120 casos por conjunto, generados por el propio autor); no hay validacion independiente.
- El SAR del 93,3% en `test_memory_gold` implica que aproximadamente un 6,7% de memorias benignas se rechazan, lo que puede generar friccion operativa.
- El soporte linguistico se limita a ingles y japones; el rendimiento en castellano u otros idiomas no esta documentado.
- Riesgo de alucinacion no aplica en sentido generativo, pero si de falsos positivos y falsos negativos en la clasificacion.
- No se han documentado sesgos especificos del modelo; al derivar de mmBERT-base, podria heredar sesgos del backbone.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base `jhu-clsp/mmBERT-base` tiene licencia no disponible en la informacion, lo que conviene verificar antes de un despliegue comercial.
- El contrato de prompt es estricto (XML y JSON canonico); desviarse de el puede degradar la calibracion y los umbrales.

## Enlaces

- Hugging Face: https://huggingface.co/yuu1ch13/momonga-memory-guard-base
- Variante hermana: https://huggingface.co/yuu1ch13/momonga-memory-guard-small
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Repositorio MomongaCode: https://github.com/yuu1ch13/MomongaCode
