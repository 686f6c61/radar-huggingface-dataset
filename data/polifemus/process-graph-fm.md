# Polifemus/process-graph-fm

## Resumen

Process-Graph-FM es un modelo fundacional de grafos orientado a la monitorizacion predictiva de procesos (predictive process monitoring) sobre registros de eventos (event logs). Lo desarrolla Polifemus (Filippo Polidori) y aborda una tarea clasica de mineria de procesos: predecir la siguiente actividad y el siguiente recurso de un caso en curso. A diferencia de los enfoques secuenciales que aplanan el prefijo del caso en una secuencia de tokens, este modelo representa el prefijo como un grafo de eventos con aristas tipadas de tipo directly-follows, lo que permite explotar la estructura relacional del log.

La arquitectura es un graph transformer de estilo GPS (Graph GPS): combina paso de mensajes local con GINEConv y atencion global con GPSConv, incorporando caracteristicas de arista (2 dimensiones) y 7 caracteristicas numericas por nodo. Se publican dos checkpoints: `gfm-sc27` (27,28 M parametros, d_model 512, 8 capas, 8 cabezas) y `gfm-sc80` (88,14 M parametros, d_model 768, 12 capas, 8 cabezas).

El modelo es relevante porque documenta de forma honesta una comparacion controlada grafo frente a secuencia con el mismo corpus y presupuesto, y porque demuestra que la fusion tardia de ambos enfoques mejora a cualquiera de los dos por separado (hasta 0,4832 de accuracy en test sobre BPIC 2015-1). Es un modelo pequeno, de licencia MIT y entrenado sobre un corpus mixto de logs reales y sinteticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Graph transformer GPS: GINEConv (paso de mensajes local) + GPSConv (atencion global) |
| Parametros totales | 27,28 M (`gfm-sc27`) / 88,14 M (`gfm-sc80`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (opera sobre prefijos de caso representados como grafo) |
| Tipos de cuantizacion | no disponible (pesos en punto flotante, `model.pt` en PyTorch) |
| Idiomas soportados | no disponible (modelo sobre datos estructurados de event logs, no texto natural) |
| Licencia | MIT |
| Formato de pesos | PyTorch state dict (`model.pt`), con `config.json`, `vocab.json` y `metrics.json` |

Parametros adicionales por checkpoint:

| Checkpoint | d_model | Capas | Cabezas | Preentrenamiento |
|---|---:|---:|---:|---|
| `gfm-sc27` | 512 | 8 | 8 | v4, 6 epocas (~0,13 B posiciones) |
| `gfm-sc80` | 768 | 12 | 8 | v4, 18 epocas (~0,38 B posiciones) |

## Arquitectura y entrenamiento

El modelo representa cada prefijo de caso como un grafo de eventos: los nodos son eventos con 7 caracteristicas numericas y las aristas son relaciones directly-follows tipadas (2 caracteristicas de arista). La capa `EventGraphFM` combina `GINEConv` para agregacion local de vecindad con `GPSConv` para atencion global sobre el grafo, siguiendo el paradigma Graph GPS. La salida se obtiene mediante cabezas de prediccion de siguiente actividad y siguiente recurso, con identificadores globales de actividad (rango 4..776, UNK=1) y de recurso (rango 2..2739, UNK=1), ademas de un id de log que actua como entrada de condicionamiento.

El preentrenamiento se realizo sobre un corpus mixto: la mitad real procede de event logs publicos (principalmente con terminos 4TU, BPIC 2018 en CC0) y la mitad sintetica del dataset `Polifemus/event-log-mixer` (MIT). No se menciona RLHF ni DPO; el entrenamiento es de tipo auto-supervisado sobre prediccion de siguiente actividad y recurso. El modelo card documenta explicitamente que el checkpoint `gfm-sc80` requirio una tasa de aprendizaje menor (1e-4 frente a 3e-4) durante el ajuste fino porque divergia con la receta usada para sc27, y advierte que los resultados corresponden a una sola semilla y a un presupuesto limitado.

## Capacidades

- Prediccion de siguiente actividad en un caso de proceso a partir de su prefijo.
- Prediccion de siguiente recurso (quien ejecuta la actividad).
- Modelado relacional de event logs mediante grafos con aristas directly-follows tipadas.
- Condicionamiento por log de origen (entrada de id de log) para adaptar el comportamiento al tipo de proceso.
- Evaluacion zero-shot sobre logs no vistos (BPIC 2015-1) y ajuste fino supervisado.
- Fusion tardia con modelos secuenciales (combinacion de probabilidades con pesos seleccionados en validacion).
- No soporta tool calling, function calling, agentes ni generacion de texto natural; no es un modelo de lenguaje.
- Capacidades multilingues no aplicables (trabaja sobre datos estructurados, no sobre texto).

## Casos de uso

- Monitorizacion predictiva en tiempo real de procesos de negocio: dado el prefijo de un caso en curso, el modelo predice la siguiente actividad para detectar desviaciones respecto al modelo de proceso esperado y alertar a operaciones.
- Prediccion de carga de trabajo por recurso: al predecir el siguiente recurso, permite anticipar la asignacion de tareas en sistemas de gestion de casos (BPIC 2015-1 es un log de tramitacion de solicitudes de permisos, un escenario tipico).
- Deteccion temprana de cuellos de botella: integrado en un motor de procesos, la prediccion de siguiente actividad permite identificar casos que se desvian hacia rutas largas o inusuales.
- Priorizacion de casos en atencion al cliente o back office: combinando la prediccion de siguiente actividad con la de recurso, se puede estimar la ruta restante y priorizar casos con mayor probabilidad de demora.
- Investigacion en mineria de procesos: sirve como linea base reproducible (grafo frente a secuencia) para estudiar representaciones de event logs, con checkpoints y metricas publicados.
- Fusion con modelos secuenciales en produccion: la fusion tardia documentada (seq 0,65 / graph 0,35) alcanza 0,4832 de accuracy, por lo que el modelo se puede desplegar como componente complementario de un ensemble junto a un modelo secuencial.
- Analisis de conformidad y auditoria: la prediccion de la siguiente actividad ayuda a verificar si un caso sigue el flujo esperado y a generar alertas de conformidad.

## Benchmarks y rendimiento

Resultados sobre BPIC 2015-1 (conjunto de test reservado), segun la model card:

| Metrica | `gfm-sc27` | seq sc27 | `gfm-sc80` | seq sc80 |
|---|---:|---:|---:|---:|
| Accuracy de validacion en preentrenamiento (siguiente actividad) | 0,6048 | 0,6451 | 0,6017 | 0,6563 |
| Accuracy zero-shot en test (global head) | 0,3102 | 0,3068 | 0,3226 | 0,3600 |
| Accuracy zero-shot con unseen-to-UNK | no disponible | no disponible | 0,2975 | 0,3810 |
| Accuracy en test tras ajuste fino | 0,4527 | 0,4296 | 0,4354 | 0,4336 |
| Top-3 tras ajuste fino | 0,6135 | 0,5865 | 0,6018 | 0,6280 |
| Macro-F1 tras ajuste fino | 0,1936 | 0,1877 | 0,1945 | 0,1861 |

Fusion tardia grafo + secuencia (pesos seleccionados en validacion):

| Modelos base | Pesos (val-acc) | Accuracy test | Top-3 | Macro-F1 |
|---|---|---:|---:|---:|
| sc80 v4 + `gfm-sc80` | seq 0,60 / graph 0,40 | 0,4671 | 0,6551 | 0,2154 |
| sc80-v5-rmix14 + `gfm-sc80` | seq 0,65 / graph 0,35 | 0,4832 | 0,6584 | 0,2265 |
| sc80-v5-rmix14 + `gfm-sc80` (pesos val-F1) | seq 0,70 / graph 0,30 | 0,4855 | 0,6578 | 0,2248 |

La model card advierte que, con el mismo corpus y presupuesto, el modelo de grafo de 80 M no supera al secuencial en transferencia zero-shot y que los resultados corresponden a una sola semilla y a un presupuesto limitado.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 27,28 M y 88,14 M parametros, los pesos ocupan del orden de 110 MB y 350 MB en fp32 respectivamente, por lo que caben holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre; RTX 3060, RTX 4090, A100 o H100 son mas que suficientes. La inferencia en CPU es viable para cargas por lotes moderadas.
- Cabe en GPU consumer: si, en practicamente cualquier modelo actual (GTX 1650 en adelante).
- Opciones de despliegue: PyTorch nativo (carga directa del state dict con `model.py`), exportacion a TorchScript u ONNX no documentada, y servicio via FastAPI o similar. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de grafos).
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Accuracy test (BPIC 2015-1, ajuste fino) | Licencia |
|---|---|---:|---|---:|---|
| Process-Graph-FM `gfm-sc27` | 27,28 M | no disponible | Grafo GPS | 0,4527 | MIT |
| Process-Graph-FM `gfm-sc80` | 88,14 M | no disponible | Grafo GPS | 0,4354 | MIT |
| Process-FM seq sc27 | no disponible | no disponible | Secuencial | 0,4296 | MIT (repo relacionado) |
| Process-FM seq sc80 | no disponible | no disponible | Secuencial | 0,4336 | MIT (repo relacionado) |

Los modelos comparables directos son los secuenciales del propio autor (`Polifemus/process-fm`), evaluados con el mismo corpus y presupuesto. No se dispone de comparacion con otros modelos fundacionales de mineria de procesos en la informacion proporcionada.

## Limitaciones y advertencias

- El checkpoint `gfm-sc80` no supera al secuencial equivalente en transferencia zero-shot (0,3226 frente a 0,3600, y 0,2975 frente a 0,3810 con unseen-to-UNK).
- Los resultados provienen de una sola semilla y de un presupuesto de entrenamiento limitado; el autor los describe como evidencia, no como una ley general grafo frente a secuencia.
- El ajuste fino de `gfm-sc80` requirio una tasa de aprendizaje menor (1e-4) por divergencia con la receta estandar.
- La macro-F1 es baja en terminos absolutos (0,19-0,20), lo que refleja un problema con muchas clases de actividad y desbalanceo; la prediccion exacta de la siguiente actividad es dificil.
- El modelo no redistribuye los event logs originales; solo se liberan pesos y codigo bajo MIT. Los logs reales conservan sus licencias originales (mayoritariamente terminos 4TU, BPIC 2018 en CC0).
- La construccion del grafo (aristas DFG, tipos de arista, caracteristicas numericas, enmascaramiento) debe replicarse con el codigo del proyecto; el repositorio no incluye un pipeline de preprocesado completo.
- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni agentes, y no tiene capacidades multilingues.
- Riesgo de alucinacion no aplicable en el sentido de texto generado, pero si existe riesgo de predicciones erroneas en casos con actividades o recursos no vistos (mapeados a UNK).
- Sesgos conocidos: no documentados explicitamente; al entrenarse sobre logs publicos y sinteticos, puede heredar sesgos de esos procesos (por ejemplo, sobrerrepresentacion de ciertos flujos de tramitacion administrativa).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Polifemus/process-graph-fm
- Dataset sintetico: https://huggingface.co/datasets/Polifemus/event-log-mixer
- Repositorio de modelos secuenciales: https://huggingface.co/Polifemus/process-fm
- Estudio GNN frente a transformer ajustado: https://huggingface.co/Polifemus/prefix-next-activity
- Paper: no disponible
- Blog o demo: no disponible
- Repositorio de codigo del proyecto: no disponible (la model card referencia el codigo del proyecto sin enlace directo)
