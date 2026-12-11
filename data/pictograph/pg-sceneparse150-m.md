# pictograph/pg-sceneparse150-m

## Resumen

PG-SceneParse150-M es un modelo de segmentación de instancias desarrollado por Pictograph Research, un fine-tuning del detector RF-DETR Seg Medium de Roboflow sobre el conjunto de datos ADE-20K. Resuelve la tarea de segmentación semántica y de instancias de escenas interiores y exteriores con 150 clases (pared, suelo, cielo, árbol, persona, coche, muebles, etc.), cubriendo el vocabulario del benchmark SceneParse150. Es relevante para pipelines de visión por computador que necesitan un modelo ONNX ligero, ejecutable en CPU o GPU, con preprocesado y postprocesado estandarizados mediante el SDK de Pictograph.

El modelo se distribuye exclusivamente en formato ONNX (FP32) con un fichero `config.json` asociado, ocupa aproximadamente 0,1 GB en el repositorio y espera entradas de 432x432 píxeles. Su licencia es no comercial, derivada de las restricciones de ADE-20K (imágenes bajo permiso de MIT CSAIL para investigación y educación), lo que limita su uso en producción comercial sin autorización expresa.

Con un mAP de 26,4 % y un mAP@50 de 41,4 % sobre ADE-20K, es un modelo de gama media orientado a prototipado, investigación y tareas de parsing de escena donde la cobertura de 150 clases importa más que la precisión absoluta por clase.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR Seg Medium (transformer detector con cabecera de segmentación) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen 432x432) |
| Tipos de cuantizacion | no disponible (pesos publicados en FP32) |
| Idiomas soportados | no aplica (modelo de visión, sin capacidades lingüísticas) |
| Licencia | Custom License, solo uso no comercial |
| Formato de pesos | ONNX (`pictograph-sceneparse150-m.onnx`) + `config.json` |
| Tamano del repositorio | 0,1 GB |
| Resolucion de entrada | 432x432 |
| Numero de clases | 150 (SceneParse150 / ADE-20K) |
| Tarea | Segmentación de instancias (`image-segmentation`) |

## Arquitectura y entrenamiento

El modelo parte de RF-DETR Seg Medium, un detector basado en transformer (familia DETR) con cabecera de segmentación de instancias, y se ha fine-tuneado sobre ADE-20K. El entrenamiento se realizó durante 12 épocas, con tamaño de lote 4, tasa de aprendizaje 0,0002 y precisión FP32, sobre 22.207 imágenes de ADE-20K redimensionadas a 432x432. La versión publicada es la 1.0.0.

La innovación práctica del modelo no está en la arquitectura, sino en el empaquetado: los pesos se exportan a ONNX con un `config.json` que codifica el preprocesado exacto (normalización, tamaño de entrada) y el postprocesado específico de la arquitectura, de modo que el SDK de Pictograph puede decodificar las máscaras y polígonos sin que el usuario tenga que reimplementar la lógica del detector. No se han publicado detalles sobre composición del dataset de entrenamiento más allá de ADE-20K, ni sobre técnicas de aumento de datos o regularización.

## Capacidades

- Segmentación de instancias de escenas con 150 clases del vocabulario ADE-20K/SceneParse150 (interiores y exteriores: pared, suelo, cielo, árbol, persona, coche, muebles, electrodomésticos, elementos urbanos, etc.).
- Salida de máscaras poligonizadas con caja delimitadora, nombre de clase y puntuación de confianza por instancia.
- Inferencia en FP32 sobre CPU (ONNX Runtime con `CPUExecutionProvider`) o GPU, sin requisitos de hardware especializados.
- Preprocesado y postprocesado estandarizados vía SDK de Pictograph (`load_model`, `model.predict`), que devuelve un `InstanceSegmentationResult` con polígonos.
- Despliegue en navegador, API alojada o endpoint dedicado a través de la plataforma Pictograph.
- Sin capacidades de texto, tool calling, agentes, multilingüismo, visión general o audio: es exclusivamente un modelo de visión para segmentación.

## Casos de uso

- **Prototipado de parsing de escena en investigación**: evaluar rápidamente la cobertura de 150 clases sobre imágenes de interiores y exteriores antes de invertir en un modelo mayor, gracias a su tamaño reducido (0,1 GB) y a la inferencia ONNX en CPU.
- **Anotación asistida de datasets**: generar máscaras preliminares sobre imágenes nuevas para que anotadores humanos las corrijan, aprovechando la salida poligonizada con confianza por instancia del SDK.
- **Análisis de imágenes de interior para estudios de accesibilidad o ergonomía**: detectar muebles, puertas, ventanas y superficies para calcular áreas o inventariar elementos en entornos controlados de investigación.
- **Segmentación de escenas urbanas y paisajes**: identificar carreteras, aceras, edificios, árboles, cielo y agua en imágenes de exterior para experimentos de análisis geoespacial o de movilidad.
- **Pipelines de visión en entornos con recursos limitados**: desplegar el modelo en un servidor sin GPU mediante ONNX Runtime en CPU, o en el navegador a través de la plataforma Pictograph, para demos y validaciones tempranas.
- **Comparación de arquitecturas DETR**: usar el modelo como referencia de fine-tuning de RF-DETR Seg Medium sobre ADE-20K en estudios comparativos de detectores-segmentadores.
- **Generación de máscaras para edición o composición de imágenes**: extraer polígonos de objetos (sofá, mesa, ventana) como paso previo a tareas de inpainting o segmentación interactiva en un contexto de investigación.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente), sobre ADE-20K:

| Metrica | Valor |
|---|---:|
| mAP | 26,39 % |
| mAP@50 | 41,41 % |

No se han publicado en la información disponible resultados comparativos con otros modelos sobre el mismo dataset ni desgloses por clase.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con pesos FP32 en un repositorio de 0,1 GB, la huella en memoria es del orden de cientos de MB, apta para GPU de gama baja.
- GPU recomendadas: no especificadas por el autor; cualquier GPU con soporte de ONNX Runtime (por ejemplo, RTX 3060 o superior) es suficiente para inferencia interactiva.
- Cabe en GPU de consumo: sí, por el tamaño reducido del modelo (0,1 GB) y la resolución de entrada de 432x432.
- Opciones de despliegue: ONNX Runtime (CPU o GPU), SDK de Pictograph (`pip install "pictograph[inference]"`), API alojada de Pictograph y endpoint dedicado en la plataforma.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la información proporcionada para modelos de segmentación de instancias sobre ADE-20K con 150 clases. Como referencia estructural, el modelo se basa en RF-DETR Seg Medium (Roboflow, licencia Apache 2.0), del que hereda la arquitectura, pero no se han facilitado métricas del modelo base sobre este mismo dataset para establecer una comparación cuantitativa.

| Modelo | Parametros | Contexto/entrada | mAP (ADE-20K) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PG-SceneParse150-M | no disponible | 432x432 | 26,39 % | Custom (no comercial) | ONNX en Hugging Face |
| RF-DETR Seg Medium (base) | no disponible | no disponible | no disponible | Apache 2.0 | Roboflow |
| Alternativas sobre ADE-20K | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- **Licencia no comercial**: el modelo solo puede usarse para fines no comerciales. Las imágenes de ADE-20K están licenciadas por MIT CSAIL exclusivamente para investigación y educación; el uso comercial requiere permiso expreso de MIT CSAIL. Las anotaciones son BSD-3-Clause (Copyright 2019 MIT CSAIL).
- **Precisión moderada**: un mAP de 26,39 % sobre 150 clases indica un rendimiento limitado, especialmente en clases poco frecuentes o de pequeño tamaño; no es adecuado para producción que exija alta precisión sin un postprocesado o verificación adicional.
- **Resolución fija de 432x432**: objetos pequeños o detalles finos pueden perderse por la baja resolución de entrada.
- **Sesgos del dataset**: ADE-20K está compuesto por imágenes de escenas interiores y exteriores con una distribución concreta; el modelo puede degradarse en dominios visuales alejados de esa distribución (imágenes médicas, satelitales, industriales, etc.).
- **Riesgo de falsos positivos y clases confundidas**: como todo detector-segmentador, puede confundir clases visualmente próximas (por ejemplo, silla/butaca, mesa/escritorio) y producir máscaras incompletas.
- **Dependencia del SDK para el postprocesado**: el uso directo de ONNX Runtime requiere reimplementar la decodificación específica de la arquitectura; el SDK de Pictograph resuelve esto, pero introduce una dependencia de terceros.
- **Sin soporte lingüístico ni multimodal**: no debe emplearse para tareas de texto, razonamiento o diálogo.
- **Datos de benchmarks no verificados**: las métricas proceden de la model card del autor y no han sido validadas de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pictograph/pg-sceneparse150-m
- Página del modelo en Pictograph: https://pictograph.io/models/pictograph-research/pictograph-sceneparse150-m
- Organización Pictograph Research: https://pictograph.io/org/pictograph-research
- Documentación del SDK y guía de inferencia local: https://pictograph.io/docs/local-inference
- Documentación general del SDK: https://pictograph.io/docs
- Dataset ADE-20K: https://huggingface.co/datasets/pictograph/ade-20k
- Modelo base RF-DETR Seg Medium: https://huggingface.co/Roboflow/rf-detr-seg-medium
- Paper de referencia (arXiv:2511.09554): https://arxiv.org/abs/2511.09554
