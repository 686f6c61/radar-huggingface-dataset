# tahadhiab/velopath-road-damage-yolo11

## Resumen

VeloPath / RoadGuard AI es un modelo de deteccion de objetos basado en YOLO11n, exportado a TFLite para inferencia en dispositivo (edge AI), desarrollado por Taha Mohammed Mohammed Saleh Dhiab (usuario `tahadhiab`). Esta especializado en la deteccion de cuatro clases de defectos viarios: fisura longitudinal (`D00`), fisura transversal (`D10`), fisura en piel de cocodrilo (`D20`) y bache (`D40`), segun la taxonomia del dataset RDD2022.

El modelo se distribuye en dos variantes cuantizadas (FP16 e INT8) con pesos de aproximadamente 3,2 MB y 3,1 MB respectivamente, lo que lo hace apto para ejecucion en Android via Flutter y en otros entornos moviles con recursos limitados. Su relevancia actual radica en que cubre un caso de uso concreto de vision por computador en el borde (mantenimiento predictivo de carreteras) con artefactos listos para produccion: modelos TFLite con hashes SHA-256 verificables, integracion movil y un registro OTA de ModelOps.

No obstante, la model card no publica metricas finales de evaluacion (remite a las notas de release del repositorio fuente), por lo que el rendimiento cuantitativo del modelo no puede verificarse directamente a partir de la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11n (Ultralytics), detector de objetos de una etapa |
| Parametros totales | No disponible (el tamano de los artefactos es 3.253.707 bytes en FP16 y 3.169.867 bytes en INT8) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision, no de lenguaje); resolucion de entrada 640x640 o 320x320 |
| Tipos de cuantizacion | FP16 e INT8 (dos artefactos TFLite) |
| Idiomas soportados | No aplica como modelo de vision; la model card declara `en` y `ar` como idiomas del proyecto |
| Licencia | AGPL-3.0 (`agpl-3.0`) |
| Formato de pesos | TFLite (`.tflite`); archivos `road_damage_yolo11n_float16.tflite` y `yolo11n_int8.tflite` |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura YOLO11n de Ultralytics, un detector de objetos de una etapa disenado para entornos con recursos limitados (la variante "n" es la mas pequena de la familia YOLO11). Sobre esa base se ha realizado un ajuste fino para 4 clases del dataset RDD2022. El resultado se ha exportado a TFLite en dos precisiones: FP16, orientada a un equilibrio entre precision y velocidad en Android, e INT8, orientada a menor consumo de memoria y menor latencia.

La model card no detalla el numero de imagenes de entrenamiento, la composicion exacta del dataset, el numero de epocas, el esquema de aumento de datos ni si se aplicaron tecnicas de regularizacion adicionales. Tampoco se documenta si se uso un proceso de post-entrenamiento especifico mas alla de la cuantizacion a FP16/INT8. La atribucion credita a Ultralytics por la arquitectura y a los autores de RDD2022 (Arya et al.) por el conjunto de datos, y a Taha Mohammed Mohammed Saleh Dhiab por el ajuste fino, la exportacion TFLite y la integracion en Flutter.

## Capacidades

- Deteccion de objetos en imagenes con 4 clases de defectos viarios: `D00` (fisura longitudinal), `D10` (fisura transversal), `D20` (fisura en piel de cocodrilo) y `D40` (bache).
- Inferencia en dispositivo (on-device) sobre Android, pensada para integrarse mediante Flutter.
- Soporte para dos resoluciones de entrada: 640x640 y 320x320.
- Dos variantes cuantizadas para adaptarse a distintas restricciones de memoria y latencia.
- Empaquetado y distribucion via un registro OTA de ModelOps (actualizacion remota de modelos).
- No es un modelo de lenguaje: no soporta generacion de texto, tool calling, agentes ni razonamiento multi-paso.
- No se documentan capacidades multimodales (audio, video, vision-lenguaje) ni modo de pensamiento.

## Casos de uso

- Inspeccion movil de carreteras desde vehiculos: el modelo puede ejecutarse en un dispositivo Android montado en un vehiculo para detectar baches y fisuras en tiempo real durante rutas de mantenimiento, usando la variante FP16 a 320x320 para reducir latencia.
- Aplicaciones ciudadanas de reporte de baches: una app Flutter con el modelo INT8 embebido permite al usuario fotografiar un defecto y clasificarlo localmente sin enviar imagenes a la nube, reduciendo coste y exposicion de datos.
- Priorizacion de mantenimiento vial en ayuntamientos: procesado por lotes de imagenes de inventario con la variante FP16 a 640x640 para obtener conteos de defectos por tipo y planificar reparaciones.
- Monitorizacion continua con actualizacion OTA: el registro OTA de ModelOps permite desplegar nuevas versiones del modelo en flotas de dispositivos sin publicar una nueva version de la app.
- Vision artificial en drones de bajo coste: la variante INT8 (3,1 MB) cabe en plataformas con memoria muy limitada para detectar baches en tramos rurales.
- Control de calidad de obra post-reparacion: ejecucion del modelo antes y despues de una reparacion para verificar que el defecto deja de detectarse.
- Investigacion y reproduccion en vision por computador: los artefactos TFLite con hashes SHA-256 y el repositorio fuente permiten reproducir la evaluacion sobre RDD2022.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una tabla de evaluacion sobre RDD2022 con columnas de Precision, Input, Classes, mAP@50 y mAP@50-95, pero los valores de mAP se dejan como "See repo release notes" y no se proporcionan cifras numericas. El autor remite explicitamente a las notas de release del repositorio fuente para los registros de validacion por clase y las curvas de entrenamiento, y pide evitar citar marcadores no verificados.

## Requisitos de hardware

- VRAM/almacenamiento: los artefactos pesan 3,25 MB (FP16) y 3,17 MB (INT8), por lo que cualquier dispositivo movil moderno puede alojarlos en memoria; el consumo de RAM en inferencia no esta documentado.
- GPU recomendadas: no se especifican. Por diseno, el modelo esta orientado a aceleradores moviles (NNAPI, GPU integrada de Android) y a CPU en edge.
- Cabe en GPU de consumo: si, pero no es el escenario objetivo; el modelo esta pensado para ejecucion en Android/edge y un portatil con GPU dedicada no es necesario.
- Opciones de despliegue: TFLite (biblioteca declarada), mediante Flutter en Android; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. La model card solo indica que la variante INT8 ofrece menor latencia y memoria, y la FP16 un equilibrio precision/velocidad en Android, sin cifras.

## Comparativa con modelos similares

No se dispone de datos cuantitativos de los modelos comparados en la informacion proporcionada; la comparativa es cualitativa.

| Modelo | Arquitectura | Clases | Contexto/resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| VeloPath YOLO11n (este modelo) | YOLO11n TFLite | 4 (D00, D10, D20, D40) | 640x640 / 320x320 | mAP no disponible | AGPL-3.0 | Hugging Face + repo GitHub |
| Ultralytics YOLO11n (base) | YOLO11n | 80 (COCO) | 640x640 | mAP publicada por Ultralytics | AGPL-3.0 | GitHub Ultralytics |
| Modelos RDD2022 publicos | variable (Faster R-CNN, YOLO, etc.) | 4-6 | variable | depende del trabajo | variable | Papers y repos academicos |
| YOLOv8n road-damage (comunidad) | YOLOv8n | 4 | 640x640 | no disponible | AGPL-3.0 | Hugging Face / GitHub |

La ventaja diferencial de este modelo frente a los YOLO base es que ya esta ajustado a las 4 clases de RDD2022 y exportado a TFLite, lo que evita al usuario realizar el ajuste fino y la conversion. La principal carencia frente a alternativas es la ausencia de metricas publicadas.

## Limitaciones y advertencias

- No se publican valores numericos de mAP@50 ni mAP@50-95; la evaluacion cuantitativa no puede verificarse directamente.
- La licencia AGPL-3.0 es copyleft fuerte: el uso en productos distribuidos o como servicio en red puede obligar a liberar el codigo fuente bajo la misma licencia. Conviene revisar los terminos con asesoria legal antes de un uso comercial.
- La licencia deriva de Ultralytics YOLO11, que tambien impone AGPL-3.0; no se ofrece una licencia comercial alternativa en esta ficha.
- Modelo de vision limitado a 4 clases y al dominio de defectos viarios del dataset RDD2022; no generaliza a otras tareas de deteccion.
- La model card declara los idiomas `en` y `ar` del proyecto, pero al ser un modelo de vision no existe procesamiento linguistico; esa declaracion se refiere a la documentacion/contexto del proyecto.
- Cuantizacion INT8 puede reducir la precision frente a FP16; no se aportan cifras comparativas de ambos artefactos.
- Riesgo de falsos positivos/negativos en condiciones de iluminacion adversa o angulos de camara no representados en el dataset de entrenamiento, aunque no esta cuantificado.
- El tamano del repositorio se indica como 0.0 GB en la ficha de Hugging Face; los modelos reales pesan unos 3 MB cada uno.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahadhiab/velopath-road-damage-yolo11
- Repositorio fuente: https://github.com/tahadeab-ai/ai-road-damage-detection
- Release con APK y modelos (v1.1.1): https://github.com/tahadeab-ai/ai-road-damage-detection/releases/tag/v1.1.1
- Registro OTA de ModelOps: https://github.com/tahadeab-ai/edge-modelops-registry
- Perfil de GitHub del autor: https://github.com/tahadeab-ai
- LinkedIn del autor: https://www.linkedin.com/in/taha-dhiab
- Ultralytics (arquitectura base): https://github.com/ultralytics/ultralytics
