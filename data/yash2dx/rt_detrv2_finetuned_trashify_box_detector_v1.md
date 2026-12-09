# Yash2dx/rt_detrv2_finetuned_trashify_box_detector_v1

## Resumen

rt_detrv2_finetuned_trashify_box_detector_v1 es un modelo de deteccion de objetos derivado de PekingU/rtdetr_v2_r50vd, publicado por el usuario Yash2dx en Hugging Face. Se trata de un fine-tuning del detector RT-DETRv2 con backbone ResNet-50, orientado a la deteccion de contenedores de basura y elementos asociados a la gestion de residuos (contenedores, manos, brazos de contenedor y objetos de desecho). El modelo resuelve una tarea de vision por computador muy concreta: localizar cajas delimitadoras de estos elementos en imagenes, presumiblemente para aplicaciones de reciclaje, limpieza urbana o supervision de puntos de recogida.

El modelo cuenta con 42.869.429 parametros totales, un repositorio de 0,9 GB en formato safetensors y licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales. La model card es escasa: fue generada automaticamente por el Trainer de Hugging Face y no documenta el dataset de entrenamiento, los usos previstos ni las limitaciones, mas alla de los hiperparametros y las metricas de evaluacion.

Su relevancia es acotada pero practica: ofrece un detector especializado y ligero con resultados de mAP@50 de 0,5913 y mAP global de 0,4566 en el conjunto de evaluacion, con buen rendimiento en las clases "bin" (contenedor) y "trash arm" (brazo de contenedor). Es un ejemplo tipico de modelo de nicho entrenado por un particular para una aplicacion de vision concreta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RT-DETRv2 (transformer de deteccion en tiempo real) con backbone ResNet-50 |
| Parametros totales | 42.869.429 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | PekingU/rtdetr_v2_r50vd |
| Pipeline | object-detection |
| Tamano del repositorio | 0,9 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura RT-DETRv2 del modelo base PekingU/rtdetr_v2_r50vd: un detector de objetos basado en transformer que combina un backbone convolucional ResNet-50 con un encoder y un decoder de transformer para la prediccion de cajas delimitadoras y clases en una sola pasada, sin necesidad de anchors ni de supresion no maxima (NMS) post-procesado. La variante v2 de RT-DETR introduce mejoras sobre la version original en cuanto a eficiencia de entrenamiento y flexibilidad del decoder.

El fine-tuning se realizo con el Trainer de Hugging Face durante 10 epocas, con un learning rate de 0,0001, batch size de 16, semilla 42, optimizador AdamW con betas (0,9; 0,999) y epsilon 1e-8, scheduler lineal con 50 pasos de calentamiento y precision mixta nativa AMP. El dataset de entrenamiento no esta documentado en la model card ("unknown dataset"), aunque las clases evaluadas sugieren imagenes de contenedores de basura y personas manipulando residuos. No se especifica el numero de tokens ni la composicion del dataset, ni si hubo tecnicas de aumento de datos o regularizacion adicionales.

## Capacidades

- Deteccion de objetos con cajas delimitadoras y etiquetas de clase en imagenes.
- Clases detectadas segun las metricas de evaluacion: "bin" (contenedor), "hand" (mano), "trash" (residuo), "trash arm" (brazo de contenedor), y clases negativas "not bin", "not hand", "not trash".
- Inferencia en tiempo real gracias a la arquitectura RT-DETR, disenada para deteccion sin NMS.
- Integracion con la libreria transformers y con el pipeline object-detection.
- Compatible con endpoints de Hugging Face (tag endpoints_compatible).
- No soporta generacion de texto, tool calling, agentes ni capacidades multilingues; es un modelo puramente visual.

## Casos de uso

- Supervision de puntos de recogida de residuos: el modelo puede detectar contenedores ("bin") y residuos depositados fuera de ellos ("trash") en imagenes de camaras urbanas, permitiendo alertar sobre vertidos incorrectos. Su mAP@50 de 0,59 en el conjunto de evaluacion es adecuado para tareas de triaje con revision humana.
- Automatizacion de inventario de contenedores: deteccion de contenedores en imagenes aereas o de satelite para censos de infraestructura de reciclaje, aprovechando la clase "bin" con mAP de 0,7899 y mAR@100 de 0,8855.
- Analisis de comportamiento en el reciclaje: la deteccion de manos ("hand") y brazos de contenedor ("trash arm") permite estudiar como los usuarios interactuan con los puntos de recogida, con mAP de 0,5442 para manos y 0,8504 para brazos.
- Control de calidad en plantas de tratamiento: deteccion de residuos ("trash", mAP 0,6885) en cintas transportadoras o zonas de almacenamiento para verificar la separacion de materiales.
- Preprocesado para sistemas de robotica de limpieza: el detector puede alimentar un pipeline de navegacion o manipulacion robotica que necesite localizar contenedores y residuos en el entorno.
- Etiquetado asistido de imagenes: uso del modelo como pre-anotador en herramientas de etiquetado para acelerar la creacion de nuevos datasets de gestion de residuos, dado su bajo coste computacional (43 millones de parametros).

## Benchmarks y rendimiento

Resultados declarados por el autor en el conjunto de evaluacion (epoca 10, ultima registrada):

| Metrica | Valor |
|---|---|
| Loss | 9,2352 |
| mAP | 0,4566 |
| mAP@50 | 0,5913 |
| mAP@75 | 0,5256 |
| mAP small | 0,0348 |
| mAP medium | 0,2977 |
| mAP large | 0,466 |
| mAR@1 | 0,5318 |
| mAR@10 | 0,6809 |
| mAR@100 | 0,7093 |
| mAP bin | 0,7899 |
| mAR@100 bin | 0,8855 |
| mAP hand | 0,5442 |
| mAR@100 hand | 0,8263 |
| mAP not bin | 0,0885 |
| mAR@100 not bin | 0,4727 |
| mAP not hand | 0,0085 |
| mAR@100 not hand | 0,5 |
| mAP not trash | 0,2265 |
| mAR@100 not trash | 0,5746 |
| mAP trash | 0,6885 |
| mAR@100 trash | 0,8201 |
| mAP trash arm | 0,8504 |
| mAR@100 trash arm | 0,8857 |

No se han publicado resultados comparativos con otros modelos en la informacion disponible. Las clases negativas ("not bin", "not hand", "not trash") presentan un rendimiento muy bajo, con mAP de 0,0885, 0,0085 y 0,2265 respectivamente, lo que indica dificultades para discriminar estas categorias.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5-1 GB en precision FP32 para los 42,9 millones de parametros, mas el espacio de activaciones segun la resolucion de imagen de entrada.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; RTX 3060, RTX 4060, RTX 4090 o superiores. Tambien funciona en CPU para inferencia por lotes pequenos.
- Cabe en GPU consumer: si, con amplio margen, incluidas GPUs integradas con suficiente memoria compartida.
- Opciones de despliegue: transformers con pipeline object-detection, endpoints de Hugging Face (compatible), ONNX Runtime tras exportacion, o TorchScript. No se documenta soporte nativo para vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada; la arquitectura RT-DETR esta disenada para inferencia en tiempo real, pero no se aportan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | mAP@50 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rt_detrv2_finetuned_trashify_box_detector_v1 | 42,9 M | no aplica | 0,5913 (evaluacion propia) | Apache 2.0 | Hugging Face |
| PekingU/rtdetr_v2_r50vd (base) | ~42 M | no aplica | no disponible en esta ficha | Apache 2.0 | Hugging Face |
| YOLOv8n (referencia de deteccion ligera) | ~3,2 M | no aplica | no disponible en esta ficha | AGPL-3.0 | Ultralytics |
| DETR ResNet-50 (referencia) | ~41 M | no aplica | no disponible en esta ficha | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos directos en la informacion proporcionada; los valores de mAP de los modelos alternativos no deben interpretarse como comparables sin una evaluacion en el mismo dataset.

## Limitaciones y advertencias

- La model card no documenta el dataset de entrenamiento ni los usos previstos; se desconoce la distribucion de clases y el dominio de las imagenes.
- Rendimiento muy bajo en clases negativas ("not bin" mAP 0,0885, "not hand" mAP 0,0085), lo que puede generar falsos positivos en escenarios con objetos parecidos a las clases positivas.
- mAP para objetos pequenos de solo 0,0348, lo que limita su uso en imagenes de alta resolucion con residuos de tamano reducido.
- Riesgo de sobreajuste al dominio concreto del dataset de fine-tuning; no se garantiza generalizacion a otras condiciones de iluminacion, angulos o tipos de contenedor.
- No se han publicado evaluaciones de sesgos; al ser un modelo visual, puede heredar sesgos de los datos de entrenamiento (por ejemplo, sesgos geograficos o de apariencia de las personas).
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; el modelo se publica "tal cual".
- Solo 37 descargas y 0 likes en el momento de la consulta, lo que indica escasa validacion por parte de la comunidad.
- No apto para tareas fuera de la deteccion de objetos de gestion de residuos; no procesa texto ni lenguaje.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Yash2dx/rt_detrv2_finetuned_trashify_box_detector_v1
- Modelo base: https://huggingface.co/PekingU/rtdetr_v2_r50vd
- Repositorio oficial de RT-DETR (referencia de la arquitectura): no disponible en la informacion proporcionada
- Paper de RT-DETRv2: no disponible en la informacion proporcionada
- Demo o espacio de inferencia: no disponible en la informacion proporcionada
