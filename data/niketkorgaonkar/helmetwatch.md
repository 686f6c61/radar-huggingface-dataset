# niketKorgaonkar/helmetwatch

## Resumen

HelmetWatch YOLO26s es un detector de objetos especializado en seguridad laboral, desarrollado por niketKorgaonkar y publicado bajo licencia AGPL-3.0. El modelo identifica personas, cascos puestos y cabezas descubiertas en imagenes de 1280 px, y combina detecciones de cabeza y cuerpo para clasificar a los trabajadores. Se distribuye principalmente en formato ONNX (`best.onnx`) junto con un fichero de umbrales por clase (`class_thresholds.json`), y esta pensado para integrarse en aplicaciones de monitorizacion de cumplimiento de equipos de proteccion individual (EPI).

El modelo se construye sobre la arquitectura YOLO26 en su variante "s" (small) y se ha afinado con el dataset `hf-vision/hardhat`, segun los metadatos de la model card. No es un modelo generativo ni un LLM: es un detector de objetos de una sola etapa, por lo que sus capacidades se limitan a localizacion y clasificacion de instancias en imagenes o clips cortos.

Su relevancia practica reside en las metricas reportadas por el autor: 0.975 de mAP50 en cajas, 0.747 de mAP50-95 y un 90,68 % de recall en cabezas descubiertas sobre el conjunto de test Hard Hat Workers (1.057 imagenes y 955 etiquetas de cabeza descubierta). El repositorio de Hugging Face aparece vacio (0.0 GB) y sin descargas ni likes en el momento de la consulta, por lo que la disponibilidad efectiva de los pesos debe verificarse en el repositorio de GitHub del proyecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26 (variante small, "YOLO26s"), detector de objetos de una etapa |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (se distribuye ONNX; el autor no documenta variantes cuantizadas) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX (`best.onnx`) |
| Resolucion de entrada | 1280 px |
| Clases detectadas | person, helmet, no_helmet |
| Umbrales por clase | person 0.379, helmet 0.357, no_helmet 0.563 |
| Dataset de entrenamiento | `hf-vision/hardhat` (Hard Hat Workers) |
| Libreria declarada | yolov26 |
| Tamano del repositorio | 0.0 GB (vacio en la fecha de consulta) |

## Arquitectura y entrenamiento

La model card identifica el modelo como YOLO26s, es decir, la variante small de la familia YOLO26, un detector de objetos de una etapa basado en CNN con cabeza de prediccion densa. El pipeline declarado es `object-detection` y la resolucion de trabajo es 1280 px, lo que favorece la deteccion de objetos pequenos como cascos y cabezas en escenas de obra. El modelo no emplea mecanismos de atencion de contexto largo ni modulos multimodales: su salida son cajas delimitadoras con clase y puntuacion de confianza.

El entrenamiento se realizo sobre el dataset `hf-vision/hardhat`, correspondiente al benchmark Hard Hat Workers. El autor no detalla en la informacion disponible el numero de imagenes de entrenamiento, la composicion exacta del dataset, el numero de epocas ni si hubo aumento de datos o tecnicas de destilacion. Tampoco se documenta el uso de RLHF/DPO (no aplicable a un detector) ni innovaciones como atencion lineal o decodificacion especulativa. La innovacion funcional descrita es el emparejamiento de detecciones de cabeza y cuerpo para clasificar trabajadores, junto con la capacidad de seguir detecciones a lo largo de clips cortos mediante el componente de tracking de la aplicacion.

## Capacidades

- Deteccion de personas en imagenes a 1280 px.
- Deteccion de cascos de seguridad puestos (`helmet`).
- Deteccion de cabezas descubiertas (`no_helmet`).
- Clasificacion de trabajadores mediante emparejamiento de detecciones de cabeza y cuerpo.
- Tracking de detecciones a lo largo de clips cortos (segun la model card).
- Umbrales de confianza calibrados por clase para equilibrar precision y recall.
- Exportacion a ONNX para inferencia en entornos de produccion.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues, al no ser un modelo de lenguaje.
- No se documentan capacidades de vision mas alla de la deteccion de objetos (sin segmentacion, OCR ni captioning).

## Casos de uso

- Monitorizacion de EPI en obra: el modelo detecta en tiempo real si los trabajadores llevan casco y senala cabezas descubiertas, usando los umbrales calibrados (0.357 para casco, 0.563 para cabeza descubierta) para reducir falsos positivos en produccion.
- Auditoria de imagenes de CCTV: procesamiento por lotes de capturas de camaras fijas a 1280 px para generar informes de cumplimiento por turno y zona.
- Alertas en directo en accesos a zona de riesgo: integracion del ONNX en un servicio de inferencia que dispara avisos cuando se detecta una cabeza descubierta en areas restringidas.
- Analisis de clips cortos con tracking: seguimiento de un mismo trabajador a lo largo de varios fotogramas para evitar alertas duplicadas y medir la duracion de la exposicion sin casco.
- Revision humana asistida: uso del recall del 90,68 % en cabezas descubiertas como primera pasada, derivando los casos dudosos a revision manual, especialmente en condiciones de baja luminosidad donde el recall cae al 42,86 %.
- Investigacion y evaluacion de modelos de deteccion: reproduccion de las metricas del autor sobre el split de test Hard Hat Workers (1.057 imagenes) con los comandos de evaluacion publicados en el repositorio de GitHub.
- Despliegue en dispositivos con ONNX Runtime: al distribuirse como `best.onnx`, puede ejecutarse en CPU o GPU con ONNX Runtime, TensorRT o similares, sin depender del framework de entrenamiento.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto de evaluacion |
|---|---|---|
| Box mAP50 | 0.975 | Hard Hat Workers test (1.057 imagenes) |
| Box mAP50-95 | 0.747 | Hard Hat Workers test (1.057 imagenes) |
| Recall de cabeza descubierta | 90.68 % | Hard Hat Workers test, umbrales seleccionados |
| Recall de cabeza descubierta | 79.89 % | Conjunto de casos dificiles etiquetados (56 imagenes) |
| Recall de cabeza descubierta | 42.86 % | Subconjunto de baja luminosidad |

No se han publicado en la informacion disponible resultados comparativos con otros detectores (por ejemplo, variantes de YOLOv8 o YOLO11) bajo el mismo protocolo de evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia orientativa, un detector YOLO de variante small a 1280 px suele requerir menos de 2 GB de VRAM en FP16, pero el autor no publica esta cifra.
- GPU recomendadas: no disponibles. Al ejecutarse via ONNX Runtime, es compatible con GPUs NVIDIA (CUDA) y con aceleracion TensorRT, aunque no se detallan modelos concretos.
- Cabe en GPU de consumo: probablemente si, dado el tamano reducido de la variante small y el formato ONNX, pero no confirmado por el autor.
- Opciones de despliegue: ONNX Runtime (CPU/GPU), TensorRT, y el codigo de aplicacion del repositorio de GitHub del proyecto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la informacion proporcionada. Como alternativas de la misma categoria (deteccion de EPI con cascos) podrian considerarse detectores YOLO genericos afinados sobre Hard Hat Workers, pero no se han encontrado en la busqueda web metricas equivalentes para establecer una comparacion rigurosa.

| Modelo | Parametros | Contexto | mAP50 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HelmetWatch YOLO26s | no disponible | no aplica | 0.975 (test propio) | AGPL-3.0 | Repo HF vacio; codigo en GitHub |
| Alternativas comparables | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El recall de cabeza descubierta cae al 42,86 % en condiciones de baja luminosidad, lo que hace arriesgado su uso como unico sistema de alerta en turnos nocturnos o zonas mal iluminadas.
- En el conjunto de casos dificiles (56 imagenes) el recall baja al 79,89 %, por lo que persisten fallos en escenarios no triviales.
- Las metricas son de evaluacion del detector; el propio autor advierte de que los resultados inciertos o criticos para la seguridad deben revisarse por una persona.
- Riesgo de falsos negativos en seguridad laboral: un fallo de deteccion puede implicar que no se alerte de un trabajador sin casco, con consecuencias legales y de seguridad.
- Sesgos conocidos: no documentados. El dataset Hard Hat Workers puede no representar la diversidad de tonos de piel, generos, equipos de proteccion o condiciones de iluminacion de todos los entornos reales.
- Licencia AGPL-3.0: el uso comercial en un servicio de red obliga a liberar el codigo fuente derivado bajo la misma licencia, lo que puede ser incompatible con productos propietarios.
- El repositorio de Hugging Face aparece con 0.0 GB, sin descargas ni likes, por lo que la disponibilidad y la integridad de los pesos no estan garantizadas en la fecha de consulta.
- No se documentan versiones cuantizadas ni requisitos de hardware, lo que dificulta planificar el despliegue en dispositivos de borde.
- No apto para tareas fuera de la deteccion de personas, cascos y cabezas descubiertas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/niketKorgaonkar/helmetwatch
- Repositorio del proyecto en GitHub: https://github.com/NiKeT972/helmetwatch
- Dataset de entrenamiento: https://huggingface.co/datasets/hf-vision/hardhat
