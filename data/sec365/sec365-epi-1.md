# Sec365/sec365-epi-1

## Resumen

Sec365/sec365-epi-1 es un modelo de deteccion de objetos especializado en equipos de proteccion individual (EPI, o PPE en ingles), desarrollado por Sec365 para aplicaciones de seguridad laboral. Se trata de un modelo derivado de la familia RF-DETR (Real-Time DETR), una arquitectura de deteccion basada en transformers con mecanismo de atencion, orientada a inferencia en tiempo real. El modelo se distribuye en formato ONNX y esta etiquetado como compatible con tareas de vision por computador aplicadas a entornos industriales.

Su relevancia radica en su especializacion: en lugar de un detector generico de objetos, esta entrenado y ajustado para reconocer categorias de EPI en imagenes de trabajo (cascos, chalecos, gafas, guantes, etc., segun las clases del dataset de entrenamiento). Esto lo hace directamente aplicable a sistemas de vigilancia de cumplimiento normativo en obra, planta industrial o almacenes, donde interesa detectar si un trabajador lleva la proteccion adecuada.

El modelo ocupa 0.2 GB en el repositorio y el acceso esta restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargarlo. La licencia CC BY-NC 4.0 limita el uso a fines no comerciales, lo cual condiciona su despliegue en produccion empresarial sin negociacion adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR (detector de objetos basado en transformer) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (distribucion en ONNX; cuantizaciones adicionales no indicadas) |
| Idiomas soportados | pt (etiquetas y dominio del dataset en portugues) |
| Licencia | CC BY-NC 4.0 (uso no comercial) |
| Formato de pesos | ONNX (tag onnx; tag pt indica pesos PyTorch en el repo) |

## Arquitectura y entrenamiento

El modelo se basa en RF-DETR, una familia de detectores de objetos derivada de DETR que emplea un backbone y un transformer de deteccion con consultas de objeto y emparejamiento bipartito para eliminar la necesidad de NMS. RF-DETR esta disenada para ofrecer precision competitiva con coste de inferencia bajo, adecuada para tiempo real en GPU de consumo.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo tecnicas de ajuste fino especificas (RLHF no aplica a tareas de vision). La model card asocia el entrenamiento al dataset `jhboyo/ppe-dataset`, un conjunto de imagenes para deteccion de equipos de proteccion individual. Las clases concretas, el numero de imagenes y los hiperparametros de entrenamiento no estan disponibles en la informacion proporcionada.

## Capacidades

- Deteccion de objetos en imagenes: identifica categorias de EPI (equipos de proteccion individual) en escenas laborales.
- Inferencia en tiempo real: la familia RF-DETR prioriza baja latencia, adecuada para video o streams de camara.
- Entrada de imagen con salida de bounding boxes y etiquetas de clase en pipeline `object-detection`.
- Exportacion ONNX: facilita despliegue en runtimes de inferencia optimizados (ONNX Runtime, TensorRT, etc.).
- Dominio especifico de seguridad laboral (tag seguranca-do-trabalho) con anotaciones en portugues.
- No es un modelo de lenguaje: no soporta tool calling, agentes, generacion de texto ni capacidades multilingues en el sentido textual.
- No consta soporte de vision-lenguaje (VLM) ni razonamiento textual.

## Casos de uso

- Vigilancia de cumplimiento EPI en obra: integracion del modelo ONNX en un pipeline de camaras IP que detecta en tiempo real si los trabajadores llevan casco o chaleco; la baja latencia de RF-DETR permite procesar video a frame rate util.
- Analisis post-hoc de grabaciones: procesado por lotes de videos de planta para generar informes de incidencias de seguridad y metricas de cumplimiento por turno.
- Alertas en tiempo real en entornos industriales: el detector dispara eventos cuando no se detecta un EPI obligatorio en zonas restringidas, conectado a sistemas de alarma o de gestion de incidentes.
- Auditoria de imagenes de inspeccion: revision automatica de fotos tomadas por inspectores para clasificar el estado de proteccion de los trabajadores y priorizar revisiones manuales.
- Despliegue en dispositivos perimetrales: el formato ONNX permite ejecutar el modelo en Jetson o mini-PCs industriales con ONNX Runtime, sin depender de la nube.
- Investigacion en vision aplicada a seguridad: base para fine-tuning adicional sobre datasets propios de EPI, gracias a la arquitectura DETR y a un checkpoint ya especializado en el dominio.
- Control de acceso a zonas peligrosas: combinacion con deteccion de personas para verificar requisitos de proteccion antes de autorizar entrada a areas de riesgo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El repositorio ocupa 0.2 GB, lo que sugiere un modelo ligero de deteccion; en FP32/FP16 el peso en memoria seria del orden de cientos de MB, pero no se confirma el tamano exacto del backbone.
- GPU recomendadas: no indicadas. Por la naturaleza de RF-DETR, es esperable que funcione en GPUs de consumo (RTX 3060/4070/4090) y en aceleradores de borde (Jetson Orin), pero no hay datos oficiales.
- Compatibilidad con GPU de consumo: probable, dado el tamano del artefacto (0.2 GB) y la orientacion de RF-DETR a tiempo real; no confirmado en la informacion disponible.
- Opciones de despliegue: ONNX Runtime (formato ONNX incluido); TensorRT como via de optimizacion adicional; no se menciona soporte directo en vLLM, llama.cpp ni Ollama (no aplican a deteccion de objetos).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tarea | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sec365/sec365-epi-1 | Deteccion de EPI (RF-DETR/ONNX) | no disponible | no aplica | CC BY-NC 4.0 | Hugging Face, acceso restringido |
| RF-DETR (modelo base) | Deteccion generica | no disponible en esta ficha | no aplica | no disponible en esta ficha | Repositorio publico de Roboflow (no verificable aqui) |
| YOLO (familia) | Deteccion generica/ajustable a EPI | varia por version | no aplica | varía (AGPL/GPL en algunas versiones) | Amplia disponibilidad |
| DETR original | Deteccion generica | no disponible en esta ficha | no aplica | Apache 2.0 en versiones oficiales | Disponible |

Nota: los datos de los modelos comparables no provienen de la informacion suministrada y deben verificarse antes de usarse en una decision tecnica. No se dispone de cifras de rendimiento comparativas publicadas para este checkpoint.

## Limitaciones y advertencias

- Licencia CC BY-NC 4.0: prohibido el uso comercial sin autorizacion expresa; esto invalida su uso directo en productos o servicios de pago o en operaciones empresariales con animo de lucro.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que anade friccion al despliegue automatizado y a pipelines de CI.
- Dominio acotado: entrenado sobre `jhboyo/ppe-dataset` con anotaciones en portugues; la generalizacion a otros entornos, iluminaciones o tipos de EPI no esta documentada.
- Riesgo de falsos positivos/negativos: sin benchmarks publicados no se puede estimar la precision (mAP) ni la tasa de error por clase, lo que impide validar su idoneidad en un contexto de seguridad critico sin pruebas propias.
- Sin informacion sobre sesgos: no hay documentacion sobre sesgos por tono de piel, genero o condiciones de iluminacion, relevantes en sistemas de vigilancia laboral.
- Idiomas: las etiquetas estan en portugues; si se integra en entornos en castellano habra que mapear clases.
- Modelo de vision puro: no admite prompts textuales ni razonamiento; las capacidades se limitan a deteccion.
- Sin fecha de entrenamiento ni versionado transparente mas alla de la fecha de creacion (2026-12-06) y actualizacion (2026-12-30).
- No se han publicado metricas de latencia, throughput ni consumo de VRAM, por lo que la planificacion de infraestructura requiere mediciones propias.

## Enlaces

- Hugging Face: https://huggingface.co/Sec365/sec365-epi-1
- Dataset asociado: https://huggingface.co/datasets/jhboyo/ppe-dataset
- DOI: 10.57967/hf/12944
