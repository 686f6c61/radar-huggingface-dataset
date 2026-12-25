# Sec365/sec365-epi-1

## Resumen

Sec365 EPI-1 es un detector de objetos especializado en equipos de protección individual (EPI), desarrollado por SEC365 Tecnología en Ciberseguridad Ltda. junto con investigadores de la Universidade Federal do Pará y la Universidade Federal Rural da Amazônia. Resuelve la detección de tres clases concretas —casco, cabeza sin casco y chaleco— en imágenes y vídeo de planta industrial, almacén y línea de producción, con documentación íntegra en portugués de Brasil.

El modelo parte de la arquitectura RF-DETR en su variante "nano" y se entrena sobre el dataset público `jhboyo/ppe-dataset` (15.500 imágenes, 60.991 objetos anotados). El resultado es un ONNX de 108 MB en FP32 que reporta mAP50 de 0,938 y mAP50:95 de 0,677 en el split de validación. Su relevancia inmediata es doble: publica métricas de validación (algo que buena parte de los detectores de EPI populares no hace) y se distribuye en un formato desplegable sin dependencias de entrenamiento.

Conviene señalar una discrepancia documental: la model card declara licencia Apache-2.0 para el artefacto y para la arquitectura base, mientras que los metadatos de Hugging Face del repositorio indican `cc-by-nc-4.0`. Esa contradicción condiciona cualquier uso comercial y debe resolverse con el autor antes de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR (variante nano), transformer de detección de objetos |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | FP32 (ONNX); no se documentan otras precisiones |
| Idiomas soportados | portugués (etiquetas de clase y documentación en PT-BR); los textos de escena no se procesan |
| Licencia | Apache-2.0 según la model card; `cc-by-nc-4.0` según los metadatos del repositorio (discrepancia sin resolver) |
| Formato de pesos | ONNX (`epi-1.onnx`, 108 MB, FP32) |

## Arquitectura y entrenamiento

RF-DETR es un detector basado en transformer con codificador DETR y atención sobre tokens de imagen, del que Sec365 toma la variante "nano". El pipeline de entrenamiento está publicado en la model card: descarga del dataset `jhboyo/ppe-dataset` (15.500 imágenes, 60.991 objetos), conversión de anotaciones YOLO a formato COCO con `yolo_to_coco.py`, entrenamiento de 20 épocas con `train.py --size nano` y exportación a ONNX mediante `export_onnx.py`. El entrenamiento se realizó en una RTX 3060 de 12 GB y consumió aproximadamente 3 horas y 30 minutos.

El dataset cubre tres clases: `capacete`, `sem_capacete` y `colete`. No se documenta composición por escena, resolución original, balance de clases ni si hubo aumentos de datos o ajuste fino adicional. Tampoco se indica ningún proceso de ajuste por retroalimentación humana: es un detector visual supervisado, sin etapa de RLHF ni DPO. La innovación práctica del artefacto no es arquitectónica, sino de empaquetado: exportación ONNX autónoma, script de inferencia incluido y licencia base permisiva frente al AGPL-3.0 dominante en los detectores YOLO de la misma categoría.

## Capacidades

- Detección de objetos en imagen fija con tres clases: casco puesto, cabeza sin casco y chaleco.
- Procesamiento de vídeo, con visualización de resultados (verde para EPI detectado, rojo para persona sin casco).
- Inferencia en local mediante ONNX, sin necesidad de GPU ni de framework de entrenamiento.
- Ejecución autónoma con scripts incluidos (`infer.py`, `download_dataset.py`, `yolo_to_coco.py`, `train.py`, `export_onnx.py`).
- No soporta tool calling, function calling ni razonamiento multi-paso: no es un modelo de lenguaje.
- No dispone de capacidades multimodales de texto ni de audio; la entrada es únicamente visual.
- No detecta guantes, botas ni gafas en esta versión (v1).

## Casos de uso

- Monitorización de línea de producción: análisis cuadro a cuadro de vídeo de cámara fija para marcar operarios sin casco o sin chaleco, con alerta al supervisor. El modelo está entrenado específicamente para escenas de fábrica y almacén, no para obra civil.
- Control de acceso a zonas de riesgo: integración en el pipeline de una cámara de entrada que verifica el EPI básico antes de habilitar el torniquete o la puerta.
- Auditoría retrospectiva de grabaciones: procesado por lotes de vídeo almacenado para cuantificar la tasa de cumplimiento por turno, sección y hora, aprovechando la inferencia ONNX en CPU o GPU.
- Generación de evidencias documentales: exportación de capturas anotadas con las marcas verde/rojo que produce `infer.py`, útiles como soporte de informes internos de seguridad.
- Prototipado y validación de software de seguridad: base para equipos que necesitan un detector con métricas publicadas y licencia permisiva antes de invertir en un modelo propio.
- Reentrenamiento y ajuste al dominio del cliente: los scripts de conversión COCO y entrenamiento permiten adaptar el detector a las imágenes reales de una planta concreta, algo que la propia model card recomienda explícitamente.
- Integración en sistemas de visión embebida: el ONNX de 108 MB en FP32 es exportable a formatos de runtime de borde, aunque el autor no documenta conversiones a INT8 ni a TensorRT.

## Benchmarks y rendimiento

Métricas reportadas por el autor en el split de validación del dataset `jhboyo/ppe-dataset`:

| Métrica | Valor |
|---|---|
| mAP50 | 0,938 |
| mAP50:95 | 0,677 |
| Precisión | 0,912 |
| Recall | 0,888 |
| Tamaño del artefacto | 108 MB (ONNX, FP32) |
| Hardware de entrenamiento | RTX 3060 12 GB, ~3 h 30 min, 20 épocas |

Comparativa publicada por el autor frente a detectores de EPI populares en Hugging Face (cifras tomadas de sus propias model cards):

| Modelo | mAP50 | Precisión | Recall | Licencia |
|---|---|---|---|---|
| Hansung-Cho/yolov8-ppe-detection | 0,744 | 0,831 | 0,685 | AGPL-3.0 |
| killuminati1/construction-ppe-yolov8 | ~0,76 | ~0,81 | ~0,72 | AGPL-3.0 |
| Hexmon/vyra-yolo-ppe-detection | no publicada | no disponible | no disponible | AGPL-3.0 |
| melihuzunoglu/ppe-detection | no publicada | no disponible | no disponible | AGPL-3.0 |
| Sec365 EPI-1 | 0,938 | 0,912 | 0,888 | Apache-2.0 (según model card) |

El propio autor advierte de que la comparación no es homogénea: los modelos rivales se entrenaron sobre datasets más difíciles y con 10–19 clases, mientras que EPI-1 resuelve tres clases, lo que facilita las métricas altas. No hay datos de latencia ni de throughput publicados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con un ONNX FP32 de 108 MB y una variante "nano" de RF-DETR, el peso en memoria es de unos pocos cientos de MB, pero el autor no publica la cifra.
- GPU de entrenamiento de referencia: una RTX 3060 de 12 GB completó 20 épocas en aproximadamente 3 horas y 30 minutos.
- GPU recomendadas: no disponibles; no se documentan pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, el entrenamiento se realizó en una RTX 3060 de 12 GB; la inferencia en GPUs de gama media o inferior no está documentada.
- Opciones de despliegue: ejecución directa con ONNX Runtime mediante el script `infer.py` incluido; no se documentan integraciones con vLLM, TGI, Ollama ni llama.cpp (no aplican a un detector visual).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Aspecto | Sec365 EPI-1 | Hansung-Cho/yolov8-ppe-detection | killuminati1/construction-ppe-yolov8 | Hexmon/vyra-yolo-ppe-detection |
|---|---|---|---|---|
| Arquitectura | RF-DETR nano | YOLOv8 | YOLOv8 | YOLO |
| Clases | 3 (casco, sin casco, chaleco) | 10–19 según card | 10–19 según card | no detallado |
| mAP50 | 0,938 | 0,744 | ~0,76 | no publicada |
| Licencia | Apache-2.0 (card) / CC-BY-NC-4.0 (metadatos) | AGPL-3.0 | AGPL-3.0 | AGPL-3.0 |
| Documentación | PT-BR | EN | EN | no disponible |
| Formato | ONNX | pesos YOLO / PyTorch | pesos YOLO / PyTorch | pesos YOLO |
| Descargas | 0 | líder de la categoría | no disponible | no disponible |

La ventaja declarada de EPI-1 es la licencia sin copyleft y las métricas publicadas; su desventaja es la cobertura de clases, limitada a casco y chaleco frente a los modelos YOLO de la competencia.

## Limitaciones y advertencias

- Es un detector visual de presencia de EPI: no certifica cumplimiento normativo NR ni sustituye una evaluación de seguridad.
- Riesgo de falsos positivos y negativos documentado por el autor: los ~11 % de casos no detectados corresponden típicamente a personas pequeñas en el fondo del encuadre o parcialmente ocultas.
- Distancia máxima fiable: las personas deben ocupar al menos aproximadamente un 3 % de la altura del encuadre.
- No detecta guantes, botas ni gafas; para ello el autor remite a Sec365 EPI-2.
- Entrenado con imágenes públicas de internet: la model card recomienda validar sobre el vídeo del cliente antes de confiar en el modelo.
- Conflicto de licencias sin resolver: la model card indica Apache-2.0, los metadatos de Hugging Face indican `cc-by-nc-4.0`. Hasta que el autor aclare cuál prevalece, el uso comercial en producción no está garantizado.
- Sesgos conocidos: no se publica análisis de sesgo por tono de piel, género, iluminación, ángulo de cámara ni condiciones de poca luz.
- Idiomas: la documentación y las etiquetas están en portugués de Brasil; no se han validado escenas de otros países ni convenciones de EPI distintas.
- Repositorio recién creado, con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sec365/sec365-epi-1
- Dataset de entrenamiento: https://huggingface.co/datasets/jhboyo/ppe-dataset
- Modelo complementario (guantes, botas, gafas): https://huggingface.co/Sec365/sec365-epi-2
- DOI del artefacto: https://doi.org/10.57967/hf/12684
- ORCID de Delvek da Silva Venceslau de Sousa: https://orcid.org/0000-0002-4542-3926
- ORCID de Allan Douglas Bento da Costa: https://orcid.org/0000-0002-7068-8889
- ORCID de Kalleb Guimarães Ferreira: https://orcid.org/0009-0006-6665-536X
- Repositorio del modelo rival con más descargas (referencia de comparativa): https://huggingface.co/Hansung-Cho/yolov8-ppe-detection
