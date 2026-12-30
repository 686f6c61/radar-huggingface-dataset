# StatsGary/grounding-dino-tiny-rdd2022-potholes

## Resumen

StatsGary/grounding-dino-tiny-rdd2022-potholes es un detector de objetos de tipo texto-prompted obtenido por ajuste fino de IDEA-Research/grounding-dino-tiny sobre imagenes de carretera del conjunto RDD2022, con enfasis en la clase pothole (baches). Lo publica el usuario StatsGary como material didactico dentro de la serie de cuadernos hug-and-tune (cuaderno 22). El modelo mantiene la interfaz original de Grounding DINO: se le pasa una imagen y una cadena de texto (por ejemplo, "pothole.") y devuelve cajas delimitadoras con puntuaciones, de modo que la clase objetivo se define por el prompt y no por un cabezal cerrado.

La relevancia practica esta en que el ajuste fino eleva la precision media en la clase pothole de 0,069 a 0,391 AP@50 respecto al mismo modelo sin ajustar, con un coste de olvido de 0,526 a 0,351 AP@50 medio en diez clases de COCO. El autor lo presenta explicitamente como modelo de ensenanza y no como sistema de seguridad vial: no supera al mejor modelo supervisado publicado en el Hub para este mismo split (dronefreak/rdd2022-rfdetr-medium, 0,747 mAP@50 declarado; dronefreak/rdd2022-yolov8m, 0,719 AP@50 re-medido).

El repositorio ocupa 0,3 GB en safetensors y los metadatos del Hub declaran 172.250.626 parametros totales en los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Grounding DINO tiny: backbone de imagen Swin-T y encoder de texto BERT con fusión multimodal y capa de detección; detector de objetos guiado por texto |
| Parametros totales | 172.250.626 (metadatos del Hub) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de contexto textual; la entrada es imagen mas prompt de texto con clases separadas por puntos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible como modelo de lenguaje; los prompts de clase se prueban en inglés ("pothole.") |
| Licencia | CC BY-SA 4.0 (heredada del conjunto RDD2022) |
| Formato de pesos | safetensors |
| Pipeline | zero-shot-object-detection |
| Entrada | imagenes de 640 a 1024 pixeles (rango de entrenamiento) mas prompt de texto |
| Tamano del repositorio | 0,3 GB |

## Arquitectura y entrenamiento

El modelo parte de Grounding DINO (IDEA Research, licencia Apache 2.0), un detector abierto de cajas delimitadoras que combina un backbone de vision Swin-T, un encoder de texto BERT y capas de fusión multimodal que alinean la representacion visual con las etiquetas textuales. Durante el ajuste fino se congelaron tanto el backbone de imagen como el encoder de texto y solo se entrenaron las capas de fusión y de detección, con el objetivo de preservar la capacidad general de respuesta a prompts mientras se especializa en baches.

El entrenamiento se hizo sobre 6.038 fotos del conjunto dronefreak/RDD2022 (1.194 sin baches), con volteo horizontal aleatorio, AdamW a learning rate 0,0001, weight decay 1e-4, planificador coseno, recorte de gradiente 0,1, batch efectivo de 4 × 2 con acumulacion, fp16 y 4 epocas. La mejor epoca se eligio por AP@50 de validacion, con historial 0,494, 0,434, 0,544 y 0,527. Las fotos de validacion se reservaron en bloques de 20 fotogramas consecutivos por país. El entrenamiento completo tardo 84 minutos en una NVIDIA L4.

## Capacidades

- Deteccion de objetos guiada por texto: la clase se especifica en el prompt (por ejemplo, "pothole."), y se pueden pasar varias clases separadas por puntos.
- Deteccion con umbrales ajustables en post-procesado (threshold y text_threshold, 0,3 en el ejemplo de la model card).
- Salida de cajas delimitadoras con puntuaciones de confianza por deteccion.
- Capacidad zero-shot sobre clases no vistas, decreciente tras el ajuste fino (olvido medido en COCO).
- Funcionamiento sobre imagenes de carretera de 640 a 1024 pixeles, con deteccion de baches de distintos tamaños.
- Integracion directa con la libreria transformers mediante AutoProcessor y AutoModelForZeroShotObjectDetection.
- No dispone de tool calling, modo de razonamiento, vision generalista ni capacidades multilingues en el sentido de modelos de lenguaje.

## Casos de uso

- Inventario de baches en tramos de carretera: recorrer imagenes o fotogramas de vehiculo con cámara y pasar el prompt "pothole." para obtener cajas y puntuaciones, y luego agregar las detecciones por kilometraje para estimar densidad de deterioro por tramo.
- Priorizacion de mantenimiento en inspecciones periodicas: usar el modelo como filtro previo sobre grandes volumenes de fotos y revisar manualmente solo las imagenes con detecciones por encima de un umbral de confianza, reduciendo el coste de etiquetado humano.
- Prototipado academico y docencia: reproducir el cuaderno hug-and-tune (cuaderno 22) para mostrar un flujo completo de ajuste fino de deteccion guiada por texto con evaluacion COCO y intervalos de confianza por bootstrap.
- Investigacion con conjuntos propios: reutilizar la receta (encoders congelados, fusion entrenada) sobre otro conjunto de imagenes de carretera y comparar contra el modelo base cero-shot con la misma metodologia de evaluacion.
- Documentacion y auditoria de calidad de datos: ejecutar el detector sobre el split de test de RDD2022 para cuantificar diferencias por país (0,487 en China, 0,148 en India, 0,515 en Japon en AP@50), lo que sirve para decidir donde priorizar etiquetado adicional.
- Demostracion de despliegue en entornos de recursos limitados: el modelo de 172 millones de parametros y 0,3 GB en safetensors permite ejecutar inferencia en una GPU de consumo y servir una API de demostracion sobre imagenes fijas.
- Filtrado previo en pipelines de video de bajo coste: muestrear fotogramas a una tasa baja y aplicar el detector con prompt textual para marcar candidatos, dado que los baches pequeños y lejanos son los mas habitualmente omitidos.

## Benchmarks y rendimiento

Evaluacion propia del autor sobre el split de test fijo del conjunto (5.758 fotos, 1.587 cajas de pothole), con AP calculado al estilo COCO (interpolacion de 101 puntos, maximo 100 detecciones por foto), verificada contra la evaluacion oficial de COCO e intervalos de confianza del 95% obtenidos por bootstrap sobre fotos:

| Detector | AP@50 | IC 95% | AP@[.5:.95] |
|---|---|---|---|
| Grounding DINO tiny, cero-shot | 0,069 | 0,054 a 0,080 | 0,039 |
| OWLv2 base, cero-shot | 0,084 | 0,070 a 0,099 | 0,036 |
| Grounding DINO base, cero-shot | 0,112 | 0,096 a 0,135 | 0,062 |
| Grounding DINO tiny ajustado (este modelo) | 0,391 | 0,367 a 0,420 | 0,217 |
| dronefreak/rdd2022-yolov8m (supervisado) | 0,719 | 0,694 a 0,744 | 0,426 |

Diferencias declaradas: -0,329 (IC 95% de -0,350 a -0,303) frente a dronefreak/rdd2022-yolov8m re-medido, y +0,322 (IC 95% de +0,302 a +0,351) frente al mismo modelo sin ajustar. Frente a dronefreak/rdd2022-rfdetr-medium, que declara 0,747 mAP@50 en el mismo split con su propia evaluacion, el autor indica que el intervalo del 95% de este modelo queda por debajo y que no lo supera.

Desglose por país (AP@50, este modelo frente a YOLOv8m):

| País | Fotos | Baches | Este modelo | YOLOv8m |
|---|---|---|---|---|
| China | 682 | 168 | 0,487 | 0,802 |
| India | 1.166 | 201 | 0,148 | 0,307 |
| Japon | 1.524 | 1.218 | 0,515 | 0,769 |

Olvido: AP@50 medio en diez clases de COCO sobre 500 fotos de validacion de COCO, 0,526 antes del ajuste fino y 0,351 despues. No se han publicado resultados de benchmarks en la informacion disponible mas alla de estos datos.

## Requisitos de hardware

- Aproximadamente 0,7 GB en fp32 para 172 millones de parametros, y del orden de 0,35 GB en fp16; a ello se suma el pico de memoria de activaciones segun la resolucion de imagen (el rango de entrenamiento fue 640 a 1024 pixeles).
- Cabe con holgura en cualquier GPU de consumo actual (por ejemplo, RTX 3060, RTX 4070 o RTX 4090) y tambien en GPU professional como NVIDIA L4, A100 o H100; la L4 es la referencia declarada para el entrenamiento, que requirio 84 minutos.
- Despliegue via transformers con AutoProcessor y AutoModelForZeroShotObjectDetection, tal como muestra la model card; el tag endpoints_compatible indica compatibilidad con el servicio de inferencia del Hub.
- Otros motores de servicio y formato (vLLM, llama.cpp, Ollama, TGI, GGUF) no estan documentados para este modelo; la informacion disponible solo cubre el formato safetensors.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Prompt textual | AP@50 pothole | Licencia |
|---|---|---|---|---|---|
| StatsGary/grounding-dino-tiny-rdd2022-potholes | Detector ajustado, tiny | 172.250.626 | Si | 0,391 | CC BY-SA 4.0 |
| IDEA-Research/grounding-dino-tiny (sin ajustar) | Detector cero-shot | no disponible en la ficha fuente | Si | 0,069 | Apache 2.0 |
| Grounding DINO base (cero-shot) | Detector cero-shot | no disponible en la ficha fuente | Si | 0,112 | Apache 2.0 |
| OWLv2 base (cero-shot) | Detector cero-shot | no disponible en la ficha fuente | Si | 0,084 | no disponible en la ficha fuente |
| dronefreak/rdd2022-yolov8m | Detector supervisado | no disponible en la ficha fuente | No, clases fijas | 0,719 | no disponible en la ficha fuente |
| dronefreak/rdd2022-rfdetr-medium | Detector supervisado | no disponible en la ficha fuente | No, clases fijas | 0,747 (declarado por el autor, no re-medido) | no disponible en la ficha fuente |

La diferencia clave frente a los modelos supervisados es la interfaz por prompt: el modelo de este repositorio permite cambiar la clase objetivo sin reentrenar, pero paga por ello una precision notablemente inferior en la clase pothole.

## Limitaciones y advertencias

- Modelo de ensenanza: el propio autor advierte de que no es un sistema de seguridad vial, que se le escapan baches y que no se ha probado con otras camaras ni en otros países fuera del conjunto de origen.
- Duplicados cercanos: el 3,9% de las fotos de test tienen una imagen casi identica en el conjunto de entrenamiento (diferencia de hash a 4 bits), lo que puede inflar la puntuacion; el split de RDD2022 no se hizo por localizacion y esto afecta a todos los modelos evaluados sobre el mismo split.
- Desplazamiento por país: la precision varia fuertemente (0,487 en China, 0,148 en India, 0,515 en Japon), de modo que el rendimiento no es transferible a nuevas geografias sin validacion.
- Resolucion: entrenado entre 640 y 1024 pixeles; los baches pequeños y lejanos son los mas frecuentemente omitidos.
- Olvido de la capacidad cero-shot: el AP@50 medio en diez clases de COCO baja de 0,526 a 0,351 tras el ajuste fino, aunque los encoders de imagen y texto se mantuvieron congelados.
- Licencia: CC BY-SA 4.0 heredada de RDD2022, lo que impone obligaciones de atribucion y de compartir bajo la misma licencia las obras derivadas; revisar el encaje legal antes de uso comercial.
- Con 0 descargas y 0 likes en el Hub, no hay evidencia comunitaria sobre robustez en produccion.
- Riesgo de alucinacion en el sentido de detecciones falsas con puntuaciones moderadas: el ejemplo de la model card aplica threshold y text_threshold de 0,3, por debajo de los cuales el filtrado cambia drasticamente el numero de cajas devueltas.

## Enlaces

- Hugging Face: https://huggingface.co/StatsGary/grounding-dino-tiny-rdd2022-potholes
- Modelo base: https://huggingface.co/IDEA-Research/grounding-dino-tiny
- Serie de cuadernos hug-and-tune: https://github.com/StatsGary/hug-and-tune
- Conjunto de datos en el Hub: https://huggingface.co/datasets/dronefreak/RDD2022
- Modelo de comparacion supervisado: https://huggingface.co/dronefreak/rdd2022-yolov8m
- Modelo de comparacion supervisado (RF-DETR): https://huggingface.co/dronefreak/rdd2022-rfdetr-medium
- Referencia del conjunto: D. Arya et al., "RDD2022: A multi-national image dataset for automatic road damage detection", 2022
