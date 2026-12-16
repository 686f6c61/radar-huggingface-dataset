# qmmughal/openscamdefense-model

## Resumen

OpenScamDefense Local ONNX Text MLP (`osd_text_mlp_v1.onnx`) es un clasificador de texto compacto desarrollado por qmmughal dentro del proyecto OpenScamDefense, orientado a la deteccion de phishing y fraudes (scam detection) en entornos de ciberseguridad. Se distribuye como un artefacto ONNX de apenas 525.352 bytes, disenado para ejecutarse exclusivamente en CPU sin dependencias de GPU.

El modelo implementa un perceptron multicapa (MLP) de tres capas con arquitectura `2048 -> 64 -> 1` que opera sobre n-gramas de palabras y caracteres hasheados de forma determinista mediante el modulo `text_featurizer.py`. No es un modelo de lenguaje generativo, sino un clasificador binario de texto con soporte para seis idiomas (ingles, espanol, frances, aleman, portugues e indonesio) bajo licencia Apache 2.0.

Su relevancia radica en su extrema ligereza y facilidad de despliegue: al ser un ONNX de medio megabyte entrenado sobre un corpus sintetico sin datos personales, puede integrarse en pipelines de deteccion de fraude en tiempo real, navegadores, pasarelas de mensajeria o sistemas de correo sin requerir infraestructura de aceleracion hardware.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP (perceptron multicapa) 2048 -> 64 -> 1 sobre n-gramas hasheados de palabras y caracteres |
| Parametros totales | no disponible (artefacto ONNX de 525.352 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (clasificador de texto, no generativo) |
| Tipos de cuantizacion | no disponible (artefacto ONNX ya compacto) |
| Idiomas soportados | en, es, fr, de, pt, id |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`osd_text_mlp_v1.onnx`) |

## Arquitectura y entrenamiento

El modelo es un MLP de tres capas (`2048 -> 64 -> 1`) que recibe como entrada una representacion vectorizada de 2048 dimensiones generada a partir de n-gramas de palabras y caracteres hasheados de forma determinista por `text_featurizer.py`. La capa oculta de 64 neuronas proyecta a una unica salida escalar, que el pipeline `DetectionPipeline` interpreta como un indice heuristico no calibrado en el rango 0-100.

El entrenamiento se realizo sobre 50 muestras sinteticas sin datos personales (`synthetic_train_v1.jsonl`), disjuntas del conjunto de evaluacion `OpenScamBench`. No se documenta el uso de RLHF, DPO ni tecnicas de ajuste por preferencias, lo cual es coherente con la naturaleza de clasificador supervisado del artefacto. La innovacion principal reside en la combinacion de un featurizer determinista de n-gramas hasheados con un MLP muy pequeno, lo que permite inferencia en CPU con huella minima y verificacion de integridad mediante SHA-256 (`56c93d1116732a5314b2cccdbd0ec2f4ed9abe4dbc38ff3204f4a5dff0f06d35`) en el `ModelRegistry`.

## Capacidades

- Clasificacion binaria de texto orientada a deteccion de phishing y fraudes (scam detection).
- Generacion de un indice heuristico de riesgo en rango 0-100 (no calibrado) cuando se combina con `DetectionPipeline`.
- Procesamiento multilingue en seis idiomas: ingles, espanol, frances, aleman, portugues e indonesio.
- Inferencia exclusivamente en CPU mediante runtime ONNX, sin requisitos de GPU.
- Integracion ligera en pipelines de ciberseguridad y sistemas de moderacion de contenido.
- No soporta tool calling, function calling, razonamiento multi-paso, agentes, vision, audio ni modo de pensamiento (etiquetas think): es un clasificador, no un modelo generativo.

## Casos de uso

- Filtrado de correos de phishing en pasarelas de correo: el clasificador puede evaluar el cuerpo del mensaje en milisegundos en CPU y asignar un indice de riesgo 0-100 que dispare cuarentena o revision humana.
- Moderacion de mensajes en plataformas de mensajeria: al soportar seis idiomas y ejecutarse en ONNX sin GPU, puede desplegarse en el cliente o en el servidor para marcar conversaciones sospechosas en tiempo real.
- Deteccion de fraude en formularios web y chats de atencion al cliente: el modelo puntua el texto entrante y puede integrarse en un pipeline de decision que bloquee o escale solicitudes con patrones de estafa.
- Analisis de reseñas y publicaciones en redes sociales: permite priorizar contenido potencialmente fraudulento en comunidades multilingues antes de la revision manual.
- Seguridad en navegadores y extensiones: su tamano de 525 KB y su ejecucion en CPU lo hacen viable para clasificar texto de paginas o formularios localmente sin enviar datos a la nube.
- Enriquecimiento de alertas en SIEM/SOAR: el indice heuristico puede anadirse como senal adicional en flujos automatizados de respuesta a incidentes relacionados con ingenieria social.
- Investigacion en deteccion de scam: sirve como linea base reproducible (SHA-256 verificado, corpus sintetico sin PII) para comparar tecnicas de featurizacion o modelos mas grandes en `OpenScamBench`.

## Benchmarks y rendimiento

Resultados observados en `OpenScamBench` (emparejado con `DetectionPipeline`):

| Conjunto de evaluacion | Muestras | Accuracy | Precision | Recall | F1 | FPR |
|---|---|---|---|---|---|---|
| `synthetic_eval_v1.jsonl` | 64 | 0.9844 | 0.9778 | 1.0000 | 0.9888 | 0.0500 |
| `synthetic_eval_v2.jsonl` (multimodal) | 40 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 0.0000 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, lo cual es esperable al tratarse de un clasificador y no de un modelo generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB (ejecucion exclusiva en CPU via ONNX Runtime).
- GPU recomendadas: no aplica; no requiere GPU.
- Cabe en cualquier CPU consumer, Raspberry Pi o entorno embebido: el artefacto pesa 525.352 bytes y la arquitectura `2048 -> 64 -> 1` implica un coste computacional minimo por inferencia.
- Opciones de despliegue: ONNX Runtime (Python, C++, JavaScript, etc.); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo generativo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por la arquitectura y el tamano, se espera latencia de milisegundos por muestra en CPU, aunque no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenScamDefense Local ONNX Text MLP | MLP clasificador sobre n-gramas hasheados | no disponible (ONNX de 525 KB) | no aplica | Apache 2.0 | Hugging Face (repo `qmmughal/openscamdefense-model`) |
| Clasificadores de spam/phishing tipo Naive Bayes o regresion logistica | Clasico | no disponible | no aplica | variable | Bibliotecas como scikit-learn |
| Modelos transformer pequenos para clasificacion de texto (p. ej. DistilBERT) | Transformer encoder | ~66 M | 512 tokens | variable | Hugging Face |

No se dispone de datos comparativos de rendimiento con alternativas en la informacion proporcionada; la comparativa anterior es cualitativa y se basa en categorias conocidas, no en mediciones cotejadas.

## Limitaciones y advertencias

- Entrenado sobre un corpus sintetico compacto de 50 muestras sin PII; la generalizacion a trafico real de phishing no esta garantizada.
- El indice 0-100 es una heuristica no calibrada y de caracter advisory: un riesgo bajo nunca es garantia de seguridad.
- Riesgo de falsos positivos (FPR de 0.0500 en `synthetic_eval_v1.jsonl`) y de sesgo hacia los patrones presentes en el corpus sintetico.
- Cobertura limitada a seis idiomas; textos en otros idiomas o con mezcla de codigos pueden degradar el rendimiento.
- No es un modelo generativo: no puede explicar sus decisiones ni generar justificaciones, solo devolver una puntuacion.
- Aunque la licencia Apache 2.0 permite uso comercial, el autor recomienda tratar la salida como senal auxiliar y no como unico criterio de bloqueo en produccion.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion externa por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/qmmughal/openscamdefense-model
- Repositorio GitHub del proyecto: https://github.com/qmmughal/OpenScamDefense
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada.
