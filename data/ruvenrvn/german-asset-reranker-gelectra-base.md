# RuvenRVN/german-asset-reranker-gelectra-base

## Resumen

El german-asset-reranker-gelectra-base es un cross-encoder de relevancia en aleman desarrollado por RuvenRVN, pensado para ordenar candidatos de material audiovisual (imagenes B-roll, graficos y clips) contra frases de una locucion en aleman. Se construye sobre deepset/gelectra-base y se distribuye como un unico `model.onnx` en FP32 de 419,5 MB, ejecutable integramente en CPU mediante `onnxruntime`, sin GPU, servidor LLM ni API en la nube.

El problema que resuelve es concreto: los sistemas de busqueda por palabras clave fallan ante trampas literales del aleman, como que la expresion idiomatica "Kopf-an-Kopf-Rennen" haga coincidir una imagen de una cabeza de lama en lugar del concepto correcto. Al formular la tarea como clasificacion de pares (consulta, descripcion del activo), el modelo aprende a puntuar relevancia semantica en lugar de solapamiento lexico.

Es relevante ahora por su perfil de despliegue: un reranker pequeno, determinista y local que se puede insertar como segunda etapa de un pipeline de recuperacion en produccion de edicion de video automatizada. La arquitectura es un transformer encoder bidireccional (Electra) con contexto maximo de 192 tokens por par, licencia MIT y un unico idioma soportado, el aleman.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder bidireccional (Electra, cross-encoder de pares) |
| Parametros totales | no disponible (modelo base deepset/gelectra-base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 192 tokens por par (consulta, texto del activo) |
| Tipos de cuantizacion | FP32 lossless en ONNX; no se documentan otras variantes |
| Idiomas soportados | Aleman (de) |
| Licencia | MIT |
| Formato de pesos | ONNX (`model.onnx`, 419,5 MB), tokenizer de transformers |

## Arquitectura y entrenamiento

El modelo es un cross-encoder: recibe el par formateado como `[CLS] consulta [SEP] descripcion_activo [SEP]` y produce dos logits, correspondientes al esquema de etiquetas `0: NO_MATCH` y `1: MATCH`. La puntuacion de relevancia se obtiene aplicando softmax sobre los logits y tomando la probabilidad de la clase 1. La separacion de los dos textos dentro de una misma secuencia permite atencion cruzada completa entre consulta y activo, lo que explica su capacidad para desactivar coincidencias lexicas espurias.

El punto de partida es deepset/gelectra-base, un Electra preentrenado en aleman con objetivo de deteccion de tokens reemplazados. El autor declara el uso de los datasets `emilpartow/german-parliament-speeches` y `HuggingFaceFW/fineweb-2` como fuentes de datos, aunque no se detalla el numero de tokens de entrenamiento, la composicion exacta del conjunto ni si hubo una fase de RLHF o DPO. La innovacion destacable no esta en la arquitectura sino en la ingenieria de despliegue: la exportacion a ONNX en FP32 se valido con una concordancia de argmax del 1,0 (100 %) y una diferencia maxima de logits de 7,15e-7 frente a PyTorch, es decir, una conversion sin perdida practica.

## Capacidades

- Puntuacion de relevancia binaria entre una frase hablada en aleman y la descripcion de un activo visual, con salida continua en [0, 1].
- Reranking de listas de candidatos: ordena un conjunto de activos por probabilidad de coincidencia.
- Resolucion de trampas idiomaticas y literales en aleman, con rechazo explicito de coincidencias superficiales de palabras.
- Procesamiento de descripciones estructuradas con el formato `[Coleccion] Nombre del activo | Descripcion | Aktion: ... | Stimmung: ...`.
- Inferencia local en CPU sin dependencia de GPU, servicios externos ni claves de API.
- Ejecucion determinista y de baja latencia gracias al grafo ONNX optimizado.
- No soporta tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido; es exclusivamente un clasificador de pares.
- Capacidad multilingue limitada al aleman.

## Casos de uso

- Edicion de video automatizada: dado un guion de locucion en aleman, el modelo puntua cada imagen o clip del banco de recursos y selecciona el B-roll mas relevante para cada frase, sustituyendo la busqueda por palabras clave.
- Segunda etapa de un pipeline RAG visual: tras una recuperacion amplia por embeddings o BM25, el cross-encoder reordena los 20-50 candidatos mas prometedores con una puntuacion semantica precisa.
- Filtrado de falsos positivos idiomaticos: en sistemas de subtitulado o doblaje, evita que expresiones figuradas generen recursos literales incorrectos, aprovechando su tasa de rechazo de trampas idiomaticas del 94,04 %.
- Generacion de storyboards asistida: alinea cada parrafo de un guion con material grafico y produce una propuesta de secuencia visual revisable por un editor humano.
- Despliegue en entornos sin GPU: estudios de edicion o estaciones de trabajo modestas pueden ejecutar el modelo en CPU con `onnxruntime`, sin infraestructura de servidor.
- Moderacion de bibliotecas de recursos: puntuar la coherencia entre metadatos y contenido descrito para detectar activos mal etiquetados.
- Investigacion en recuperacion multilingue: servir como referencia de cross-encoder aleman ligero y de bajo coste para experimentos de reranking.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo, no verificados de forma independiente.

| Metrica | Valor |
|---|---|
| Validation ROC-AUC (split asset-disjoint) | 0,9803 |
| Validation F1 (split asset-disjoint) | 0,9202 |
| Validation Accuracy (split asset-disjoint) | 0,9207 |
| ROC-AUC (split de proyecto de video real) | 0,8826 |
| F1 (split de proyecto de video real) | 0,8056 |
| Recall en positivos idiomaticos contrastivos | 0,9536 (288/302) |
| Tasa de rechazo de trampas idiomaticas | 0,9404 (284/302; 18/302 falsos positivos) |

Ejemplos de holdout con el `model.onnx` en CPU:

| Consulta hablada (aleman) | Activo candidato | P(MATCH) |
|---|---|---|
| "Es ist ein Kopf-an-Kopf-Rennen zwischen ihr und Singularity" | `[Fortnite] Singularity Outfit \| ...` | 0,9788 |
| "Es ist ein Kopf-an-Kopf-Rennen zwischen ihr und Singularity" | `[Fortnite] Lama Kopf Charakter \| ...` | 0,0302 |
| "Bei den amerikanischen Staatsanleihen sind das nicht einfach nur Zahlen auf einem Papier." | `[Finance] US Treasury Bond Chart \| ...` | 0,9796 |
| "Bei den amerikanischen Staatsanleihen sind das nicht einfach nur Zahlen auf einem Papier." | `[Finance] Papier Notizblock \| ...` | 0,0213 |
| "Die CS2 Skins droppen aktuell komplett im Preis, wie die AK-47 Gold Arabesque." | `[CS2] AK-47 Gold Arabesque \| ...` | 0,9792 |
| "Die CS2 Skins droppen aktuell komplett im Preis, wie die AK-47 Gold Arabesque." | `[Fortnite] Pumpgun \| ...` | 0,0248 |

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB; el modelo esta disenado para CPU.
- Memoria RAM estimada: en torno a 0,5-1 GB para el grafo ONNX FP32 y el tokenizer, mas el espacio de trabajo de `onnxruntime`.
- GPU recomendadas: no requeridas; opcionalmente cualquier GPU compatible con `onnxruntime` (CUDA o TensorRT) si se necesita mayor throughput.
- Cabe en cualquier GPU de consumo, pero su nicho es la ejecucion sin GPU.
- Opciones de despliegue: `onnxruntime` (CPUExecutionProvider), integrable en servicios Python; no se documentan artefactos para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo.
- Latencia y throughput: no disponibles en la informacion proporcionada; la model card solo afirma que se ejecuta al 100 % en local en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Notas |
|---|---|---|---|---|---|
| german-asset-reranker-gelectra-base | no disponible (base gelectra-base) | 192 tokens por par | Cross-encoder ONNX, aleman | MIT | Especializado en reranking de activos visuales; ROC-AUC 0,9803 en validacion propia |
| deepset/gelectra-base | no disponible | 512 tokens | Encoder Electra, aleman | MIT | Modelo base; requiere cabecera y ajuste para reranking |
| BAAI/bge-reranker-base | no disponible | 512 tokens | Cross-encoder multilingue | MIT | Multilingue; no especializado en trampas idiomaticas alemanas |
| cross-encoder/ms-marco-MiniLM-L-6-v2 | no disponible | 512 tokens | Cross-encoder, ingles | Apache 2.0 | Referencia de reranking en ingles; no cubre aleman |

Los datos de parametros y rendimiento de los modelos alternativos no se detallan en la informacion disponible; la comparacion se limita a categoria, contexto y licencia.

## Limitaciones y advertencias

- Solo soporta aleman; cualquier consulta o descripcion en otro idioma degradara la puntuacion sin aviso.
- Contexto maximo de 192 tokens por par: descripciones de activos o frases largas se truncan y pueden perder informacion relevante.
- Es un clasificador de relevancia, no un generador: no produce texto, no razona de forma multi-paso y no admite tool calling.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de calibracion: las probabilidades son salidas de softmax y no deben interpretarse como certeza absoluta.
- Los benchmarks son declarados por el autor y no estan verificados de forma independiente; el rendimiento en dominios distintos al de entrenamiento (finanzas, videojuegos) puede diferir del reportado.
- La caida de ROC-AUC de 0,9803 en validacion asset-disjoint a 0,8826 en el split de proyecto de video real sugiere una brecha de generalizacion que conviene validar con datos propios.
- Sesgos conocidos: no documentados en la model card; al derivar de corpus parlamentarios y web, puede heredar sesgos de esos datos.
- Licencia MIT: permite uso comercial y no comercial, pero el autor no ofrece garantias sobre el rendimiento en produccion.
- Dependencia del formato de entrada: el rendimiento depende de que las descripciones de activos sigan la plantilla documentada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RuvenRVN/german-asset-reranker-gelectra-base
- Modelo base: https://huggingface.co/deepset/gelectra-base
- Dataset de discursos parlamentarios: https://huggingface.co/datasets/emilpartow/german-parliament-speeches
- Dataset FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Documentacion de ONNX Runtime: https://onnxruntime.ai/docs/
- Repositorio de transformers: https://github.com/huggingface/transformers
