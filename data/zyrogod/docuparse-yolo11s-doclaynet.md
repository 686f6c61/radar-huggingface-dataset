# ZyroGod/docuparse-yolo11s-doclaynet

## Resumen

ZyroGod/docuparse-yolo11s-doclaynet es un detector de layout documental basado en YOLO11s, afinado sobre el conjunto de datos DocLayNet v1.2 (11 clases de layout) y publicado por el usuario ZyroGod bajo licencia MIT. El modelo resuelve la tarea de segmentacion y clasificacion de regiones en paginas de documentos (titulos, texto, tablas, figuras, encabezados, pies de pagina, formulas, listas, notas al pie, leyendas y cabeceras de seccion), un paso previo habitual en pipelines de extraccion de informacion y OCR estructurado.

Se trata de un modelo de vision por computador de la familia YOLO11 en su variante "small" (sufijo `s`), exportado tanto en formato PyTorch nativo de Ultralytics (`.pt`) como en ONNX con cuantizacion int8. El entrenamiento emplea aumentaciones seguras frente a la orientacion del documento (`fliplr=0.0`, `flipud=0.0`, `degrees=0.0`), lo que evita que las regiones de layout se distorsionen o inviertan durante el entrenamiento.

El modelo es relevante para desarrolladores que construyen pipelines de document understanding (analisis de PDF, facturas, articulos cientificos, informes) y necesitan un detector ligero, rapido y con licencia permisiva que pueda ejecutarse en GPU de consumo o incluso en CPU mediante ONNX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11s (Ultralytics), red de deteccion de objetos de una etapa |
| Parametros totales | no disponible (variante "s" de YOLO11; no se indica el conteo exacto en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen con `imgsz=1024`) |
| Tipos de cuantizacion | ONNX int8 (archivo `doclayout_y11s_v1_int8.onnx`); pesos PyTorch en punto flotante |
| Idiomas soportados | no aplica (deteccion visual; las clases son etiquetas en ingles) |
| Licencia | MIT |
| Formato de pesos | PyTorch Ultralytics (`.pt`) y ONNX (`.onnx`, int8) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura YOLO11 en su variante small, una red de deteccion de objetos de una etapa con backbone y cabeza acoplados, disenada para equilibrar precision y velocidad de inferencia. Se afino sobre DocLayNet v1.2, un conjunto de datos de layout documental con 11 clases anotadas a nivel de region en paginas de documentos.

Durante el entrenamiento se aplicaron aumentaciones seguras frente a la orientacion del documento: no se usa volteo horizontal (`fliplr=0.0`), ni vertical (`flipud=0.0`), ni rotaciones (`degrees=0.0`). Esto es coherente con la naturaleza del layout documental, donde invertir o rotar una pagina altera la semantica de clases como `Page-header`, `Page-footer` o `Title`. No se detalla en la model card el numero de tokens, epocas, composicion exacta del dataset ni si se empleo tecnicas de ajuste adicionales.

## Capacidades

- Deteccion de objetos y regiones de layout en imagenes de documentos.
- Clasificacion en 11 clases de layout: `Caption`, `Footnote`, `Formula`, `List-item`, `Page-footer`, `Page-header`, `Picture`, `Section-header`, `Table`, `Text`, `Title`.
- Inferencia sobre imagenes individuales con parametros ajustables de confianza (`conf`) y tamano de entrada (`imgsz=1024`).
- Exportacion a ONNX con cuantizacion int8 para despliegue ligero.
- Ejecucion en GPU y CPU mediante Ultralytics y ONNX Runtime.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (es un modelo de vision).

## Casos de uso

- Extraccion de layout en pipelines de OCR: el modelo detecta regiones (texto, tablas, figuras, titulos) antes de aplicar OCR, permitiendo reconstruir la estructura logica del documento y ordenar el texto extraido por secciones.
- Analisis de articulos cientificos: identificar `Title`, `Section-header`, `Formula`, `Caption` y `Picture` para separar contenido narrativo de elementos graficos y formulas, facilitando la indexacion semantica.
- Procesamiento de facturas e informes: localizar `Table` y `Text` para dirigir la extraccion de campos estructurados y validar la presencia de encabezados y pies de pagina.
- Digitalizacion de archivos historicos o escaneados: al ser robusto a orientacion (sin aumentaciones de volteo/rotacion), ayuda a segmentar paginas con layouts heterogeneos antes de la transcripcion.
- Preprocesado para modelos de vision-lenguaje: usar las cajas detectadas como regiones de interes para pasar recortes a un VLM y reducir el coste computacional frente a procesar la pagina completa.
- Despliegue en produccion con ONNX int8: el archivo `doclayout_y11s_v1_int8.onnx` permite servir el detector en entornos con recursos limitados (CPU o GPU de gama media) con latencia baja, adecuado para procesamiento por lotes de grandes volumenes de documentos.
- Moderacion y clasificacion de contenido documental: detectar la presencia de tablas, formulas o figuras para enrutar documentos a distintos flujos de revision.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el subconjunto de test de DocLayNet v1.2 (2.500 paginas, `imgsz=1024`):

| Metrica | `doclayout_y11s_v1` |
|---|---:|
| mAP50-95 | 0.7315 |
| mAP50 | 0.8847 |
| mAP75 | 0.8033 |
| Precision | 0.8784 |
| Recall | 0.815 |
| Throughput (FPS en T4) | 68.3 |

No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano de la variante YOLO11s y la entrada de 1024 px, es esperable un consumo moderado (del orden de 1-3 GB en GPU), aunque la model card no lo confirma.
- GPU recomendadas: la model card reporta throughput de 68.3 FPS en una NVIDIA T4, lo que indica que el modelo funciona bien en GPU de gama media y data center ligero.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU consumer moderna con al menos 4 GB de VRAM; no se detalla en la informacion disponible.
- Opciones de despliegue: Ultralytics (PyTorch), ONNX Runtime (archivo int8 incluido), y potencialmente TensorRT u otros runtimes compatibles con ONNX.
- Latencia y throughput estimados: 68.3 FPS en T4 con `imgsz=1024` (segun la model card); no se reportan latencias en CPU ni en otras GPU.

## Comparativa con modelos similares

No se dispone de datos comparativos con otros detectores de layout (por ejemplo, variantes de YOLO, Detectron2 o modelos especificos de document layout) en la informacion proporcionada. Los unicos datos disponibles son las metricas propias del modelo sobre DocLayNet v1.2.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ZyroGod/docuparse-yolo11s-doclaynet | no disponible (YOLO11s) | no aplica | mAP50-95 0.7315; 68.3 FPS en T4 | MIT | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos; el modelo hereda los posibles sesgos del conjunto DocLayNet v1.2 en cuanto a tipos de documentos y distribucion de clases.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si existe riesgo de falsos positivos/negativos en la deteccion de regiones, especialmente en layouts atipicos.
- Limitaciones de contexto o idioma: es un modelo de vision; las clases estan en ingles y no procesa texto ni lenguaje natural. El rendimiento puede degradarse en documentos con layouts muy distintos a los de DocLayNet.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial, con obligacion de incluir el aviso de copyright y la licencia.
- Caveats para produccion: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamano del repo es 0.0 GB (posiblemente los pesos no estan subidos o el repo esta vacio); conviene verificar la disponibilidad real de los archivos `.pt` y `.onnx` antes de integrarlo. No se detalla el proceso de entrenamiento ni la reproducibilidad de las metricas.

## Enlaces

- Hugging Face: https://huggingface.co/ZyroGod/docuparse-yolo11s-doclaynet
- Dataset: docling-project/DocLayNet-v1.2 (referenciado en la model card; no se proporciona URL directa)
- Ultralytics YOLO11 (libreria utilizada): no se proporciona enlace en la informacion disponible
