# tahadhiab/velopath-road-damage-yolo11

## Resumen

VeloPath / RoadGuard AI es un modelo de deteccion de objetos basado en YOLO11n, desarrollado por Taha Dhiab (usuario tahadhiab), especializado en la identificacion de defectos en la carretera. Concretamente, detecta cuatro clases del dataset RDD2022: grieta longitudinal (D00), grieta transversal (D10), grieta en mapa o piel de cocodrilo (D20) y bache (D40). El modelo se distribuye exclusivamente en formato TFLite, en variantes FP16 e INT8, lo que indica que su proposito es la inferencia en dispositivos moviles y entornos edge.

La relevancia del modelo radica en su enfoque de despliegue: no se plantea como un detector de proposito general, sino como un componente embebido en una aplicacion Flutter/Android (VeloPath) con capacidad de actualizacion OTA de modelos (ModelOps). El repositorio ocupa 0,0 GB y los ficheros pesan aproximadamente 3,2 MB cada uno, lo que confirma su orientacion a dispositivos con recursos limitados.

La informacion publicada es escasa: no se detallan hiperparametros de entrenamiento, numero de epocas, composicion exacta del dataset ni metricas de evaluacion. La ficha se completa indicando explicitamente los datos no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11n (Ultralytics), red neuronal convolucional de deteccion de objetos en una etapa |
| Parametros totales | no disponible (variante "n" de YOLO11; no se publica el recuento exacto) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | FP16 e INT8 (ambas en formato TFLite) |
| Idiomas soportados | en, ar (etiquetas de la model card; las clases del detector estan en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | TFLite (`road_damage_yolo11n_float16.tflite` y `yolo11n_int8.tflite`) |
| Tamano de los ficheros | 3.253.707 bytes (FP16) y 3.169.867 bytes (INT8) |
| Tarea | Deteccion de objetos (pipeline: object-detection) |
| Clases detectadas | D00 grieta longitudinal, D10 grieta transversal, D20 grieta en mapa, D40 bache |
| Dataset de entrenamiento | RDD2022 (Arya et al.) |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura YOLO11n de Ultralytics, una red de deteccion en una etapa con backbone y cabeza de deteccion, en su variante "n" (nano), la mas ligera de la familia. No se proporciona informacion sobre el numero de capas, canales, ni sobre si se aplicaron modificaciones a la arquitectura base.

El entrenamiento se realizo mediante fine-tuning sobre el dataset RDD2022, un conjunto multinacional de imagenes de carreteras con defectos anotados en cuatro categorias. No se especifican el numero de imagenes, la resolucion de entrada, el numero de epocas, la funcion de perdida, ni si se aplicaron tecnicas de aumento de datos o destilacion. Tampoco se documenta el proceso de exportacion a TFLite mas alla de la mencion a FP16 e INT8. La model card atribuye el fine-tuning, la exportacion y el empaquetado ModelOps a Taha Dhiab, y la arquitectura base a Ultralytics.

## Capacidades

- Deteccion de objetos en imagenes de carretera con cuatro clases de defectos: D00, D10, D20 y D40.
- Inferencia en dispositivo (on-device) mediante TFLite, disenada para Android y Flutter.
- Ejecucion con dos niveles de precision: FP16 (mayor fidelidad) e INT8 (menor huella y mayor velocidad en hardware con aceleracion entera).
- Integracion con un flujo de actualizacion OTA de modelos (ModelOps Registry) para desplegar nuevas versiones sin actualizar la aplicacion.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision generativa, tool calling ni agentes; es un detector puro.
- No se documenta modo de razonamiento ni etiquetas think.
- Soporte multilingue limitado a las etiquetas de la model card (en, ar); las clases del detector estan en ingles.

## Casos de uso

- Inspeccion de carreteras desde vehiculo: el modelo se ejecuta en un telefono o dispositivo montado en un vehiculo y clasifica fotogramas de la calzada en tiempo real, marcando baches y grietas para generar un inventario georreferenciado de defectos.
- Aplicacion ciudadana de reporte de baches: integrado en la app Flutter VeloPath, el usuario fotografia un defecto y el modelo lo clasifica localmente sin enviar la imagen a la nube, reduciendo coste y preservando privacidad.
- Mantenimiento predictivo de infraestructura vial: los registros de detecciones acumulados por tramo permiten priorizar reparaciones segun la frecuencia y gravedad de las clases D00-D40.
- Auditoria de calidad de obra: comparar detecciones antes y despues de una reparacion para verificar que el defecto ha desaparecido.
- Despliegue en zonas sin conectividad: al ejecutarse en TFLite sobre el dispositivo, el modelo funciona sin red, lo que resulta adecuado para carreteras rurales o paises con cobertura limitada.
- Prototipado rapido de sistemas de vision vial: el reducido tamano (aproximadamente 3,2 MB) y la licencia Apache 2.0 permiten incorporarlo en pruebas de concepto y proyectos de investigacion sin coste de licencia.
- Actualizacion remota de modelos en flota: el registro ModelOps permite distribuir versiones mejoradas del detector a dispositivos ya desplegados mediante OTA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas como mAP, precision, recall, latencia ni comparaciones con otros detectores.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano de los ficheros (aproximadamente 3,2 MB), la huella en memoria es muy reducida y cabe en la memoria de un telefono movil.
- GPU recomendadas: no se especifican; el formato TFLite apunta a aceleracion en Android (GPU delegate, NNAPI) y a CPU en dispositivos sin acelerador.
- Cabe en GPU de consumo: si, cualquier GPU consumer puede ejecutar la variante TFLite, aunque el objetivo declarado es el dispositivo movil.
- Opciones de despliegue: TFLite Runtime, TFLite GPU delegate, NNAPI en Android, integracion via Flutter; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector TFLite).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo, por lo que la comparativa se limita a caracteristicas estructurales frente a alternativas habituales de deteccion de danos viales.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VeloPath YOLO11n (este) | no disponible (variante nano) | no aplica | no disponible | Apache 2.0 | Hugging Face, TFLite FP16/INT8 |
| YOLOv8n (Ultralytics) | no disponible en esta ficha | no aplica | no disponible | AGPL-3.0 / comercial | Ultralytics |
| Detectores RDD2022 de referencia (Arya et al.) | no disponible | no aplica | no disponible | segun publicacion | articulos y repositorios del dataset |

La comparativa cuantitativa no es posible con la informacion disponible.

## Limitaciones y advertencias

- No se publican metricas de evaluacion (mAP, precision, recall), por lo que no es posible verificar la calidad del detector.
- No se documenta el proceso de entrenamiento (epocas, resolucion, aumentos de datos), lo que dificulta reproducir o auditar el modelo.
- El modelo solo detecta cuatro clases de defectos del dataset RDD2022; no cubre otros tipos de dano vial ni condiciones de imagen fuera de la distribucion de entrenamiento.
- El riesgo de falsos positivos y falsos negativos en condiciones de iluminacion adversa, lluvia, sombras o baja resolucion no esta cuantificado.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base YOLO11 de Ultralytics tiene su propia licencia (AGPL-3.0 o comercial); conviene verificar la compatibilidad antes de un despliegue comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- No se documenta el soporte de idiomas mas alla de las etiquetas de la model card; las clases del detector estan en ingles.
- No se especifica la compatibilidad con versiones concretas de TFLite Runtime ni con aceleradores NNAPI/GPU delegate, lo que puede afectar al despliegue en dispositivos reales.

## Enlaces

- Hugging Face: https://huggingface.co/tahadhiab/velopath-road-damage-yolo11
- Repositorio fuente: https://github.com/tahadeab-ai/ai-road-damage-detection
- Release v1.1.1 (APK y modelos): https://github.com/tahadeab-ai/ai-road-damage-detection/releases/tag/v1.1.1
- Registro OTA ModelOps: https://github.com/tahadeab-ai/edge-modelops-registry
- Ultralytics (arquitectura YOLO11): https://github.com/ultralytics/ultralytics
- Contacto del autor: tahadeab60@gmail.com
