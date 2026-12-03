# SafeVixAI/pothole-detector-yolov8n

## Resumen

SafeVixAI pothole-detector-yolov8n es un modelo de deteccion de objetos basado en la arquitectura YOLOv8 nano de Ultralytics, desarrollado por SafeVixAI para la plataforma civica de seguridad vial del mismo nombre, en el marco del IIT Madras Road Safety Hackathon 2026. El modelo detecta tres clases de dano en la calzada: baches (pothole), grietas (crack) y tapas de alcantarilla (manhole). Resuelve el problema de la triaje automatico de imagenes ciudadanas de carretera, permitiendo prefiltrar fotos enviadas por ciudadanos antes de que lleguen a revision humana o a un backend secundario.

Se trata de un modelo compacto derivado de yolov8n.pt (Ultralytics 8.4.37), con 3 clases de salida y una resolucion de entrada de 640x640. Se distribuye en dos artefactos: pesos PyTorch (pothole.pt, aproximadamente 6,2 MB) y un grafo ONNX (pothole.onnx, aproximadamente 12,3 MB, opset 12, simplificado) pensado para inferencia en navegador y en el borde. Su relevancia actual radica en que permite desplegar deteccion de dano vial en dispositivos de bajos recursos y en aplicaciones web progresivas sin infraestructura GPU dedicada.

El entrenamiento se realizo sobre un conjunto fusionado de 2.009 imagenes provenientes de un dataset de Roboflow (Pothole Dataset v3) y de Kaggle RDD2022, con etiquetas armonizadas. El modelo se publica bajo licencia MIT, aunque conviene revisar la nota del autor sobre la licencia AGPL-3.0 del framework Ultralytics subyacente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8 nano (Ultralytics 8.4.37), detector de objetos de una etapa |
| Parametros totales | no disponible (yolov8n tiene aproximadamente 3,2 M de parametros segun Ultralytics; el autor no lo indica) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, sin contexto textual) |
| Tipos de cuantizacion | no disponible (se distribuyen pesos float32 en PyTorch y ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | MIT (artefactos); el framework Ultralytics se rige por AGPL-3.0 |
| Formato de pesos | PyTorch (`pothole.pt`, ~6,2 MB) y ONNX (`pothole.onnx`, ~12,3 MB, opset 12, simplify=True) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLOv8 nano, un detector de objetos de una sola etapa con backbone convolucional, cuello de tipo PAN-FPN y cabeza de deteccion anclada libre (anchor-free) con asignacion dinamica de etiquetas. La variante nano es la mas pequena de la familia YOLOv8, disenada para inferencia de baja latencia en CPU y dispositivos de borde. La entrada ONNX es un tensor `images` de tipo float32 con forma `[1, 3, 640, 640]` en RGB escalado a `[0, 1]`, y la salida es `output0` con forma `[1, 7, 8400]` que contiene `[cx, cy, w, h, cls0, cls1, cls2]` por ancla, sin NMS incorporado (nms=False), por lo que el posprocesado debe aplicarse externamente.

El entrenamiento se realizo durante 50 epocas con imgsz=640 y batch=16, sobre 2.009 imagenes fusionadas de un dataset propio de Roboflow (Pothole Dataset v3) y de Kaggle RDD2022. Las etiquetas originales de RDD2022 se armonizaron: D00, D10 y D20 se mapearon a `crack`, D40 a `pothole`, y se anadieron anotaciones de `manhole`. El autor advierte explicitamente que la validacion del cuaderno de entrenamiento apunto al split de entrenamiento por rapidez de iteracion del hackathon, lo que invalida las metricas de validacion como estimacion de generalizacion. No se documenta uso de RLHF, DPO ni tecnicas de decodificacion especulativa, al no tratarse de un modelo generativo.

## Capacidades

- Deteccion de objetos en imagenes de carretera en tres clases: bache, grieta y tapa de alcantarilla.
- Inferencia en dos formatos: PyTorch via Ultralytics y ONNX via onnxruntime, lo que habilita despliegue en servidor, borde y navegador.
- Entrada de imagen RGB de 640x640 con normalizacion a `[0, 1]`.
- Salida de cajas delimitadoras en formato centro-ancho-alto mas tres puntuaciones de clase, sin NMS integrado.
- Ejecucion en CPU sin GPU dedicada gracias al tamano nano del modelo.
- Integracion con el pipeline de prevalidacion `PotholeValidator` de la plataforma SafeVixAI.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues, al ser un modelo puramente de vision.

## Casos de uso

- Triaje de fotos ciudadanas: el modelo preclasifica imagenes enviadas por ciudadanos para decidir cuales contienen dano vial y priorizar su revision; su tamano reducido permite procesar lotes en CPU.
- Inferencia en navegador mediante ONNX: la aplicacion web progresiva de SafeVixAI puede ejecutar el modelo en el cliente, reduciendo costes de servidor y mejorando la privacidad al no subir la imagen original.
- Despliegue en dispositivos de borde: en vehiculos o unidades moviles con recursos limitados, el modelo puede detectar baches en tiempo casi real a partir de camaras de bajo coste.
- Mantenimiento predictivo de infraestructura: alimentar un sistema de inventario de danos viales a partir de imagenes georreferenciadas, agregando detecciones por tramo de calzada.
- Prefiltrado en pipelines de anotacion: usar el modelo como paso previo para sugerir cajas a anotadores humanos y acelerar la construccion de datasets de dano vial.
- Demostraciones y prototipos de hackathon: el artefacto ONNX simplificado permite integrar una demo interactiva en pocas lineas de codigo, como muestra el Space publico del autor.
- Analisis de imagenes satelitales o de dron de baja altitud: con la debida validacion, el modelo puede aplicarse a la deteccion de grietas y baches en imagenes aereas de calzada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor no reporta mAP, precision, recall ni latencia, y advierte que la validacion del cuaderno apunto al split de entrenamiento, por lo que cualquier metrica derivada de esa configuracion no seria representativa.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; por el tamano del modelo (yolov8n, ~3,2 M de parametros y ~6,2 MB en PyTorch), la huella de memoria es inferior a 1 GB en FP32 con batch 1.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 3060, RTX 4060 o superior ofrece margen amplio. En GPU de datacenter, A100 o H100 no aportan ventaja significativa por el cuello de botella del modelo.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 2 GB o mas de VRAM, e incluso en CPU.
- Opciones de despliegue: Ultralytics (PyTorch), onnxruntime (CPU, GPU o Web), y exportaciones adicionales de Ultralytics a TensorRT, OpenVINO o CoreML si se requieren.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Por la arquitectura nano, se espera latencia de decenas de milisegundos en CPU moderna y de pocos milisegundos en GPU, pero son estimaciones no verificadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Clases | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SafeVixAI pothole-detector-yolov8n | no disponible (~3,2 M estimado) | Imagen 640x640 | 3 (pothole, crack, manhole) | MIT (artefactos), AGPL-3.0 (framework) | Hugging Face, ONNX y PyTorch |
| YOLOv8n base (Ultralytics) | ~3,2 M | Imagen 640x640 | 80 (COCO) | AGPL-3.0 | Ultralytics, Hugging Face |
| YOLOv8s base (Ultralytics) | ~11,2 M | Imagen 640x640 | 80 (COCO) | AGPL-3.0 | Ultralytics, Hugging Face |
| RDD2022 baseline (varios) | no disponible | Imagen variable | Danos viales (D00, D10, D20, D40) | variable segun implementacion | Kaggle, papers |

La comparativa con modelos especificos de deteccion de baches queda limitada porque el autor no publica metricas que permitan una comparacion cuantitativa. Frente a los modelos base de Ultralytics, la diferencia principal es la especializacion en tres clases de dano vial y la exportacion ONNX lista para navegador, a costa de perder las 80 clases de COCO.

## Limitaciones y advertencias

- La validacion del entrenamiento apunto al split de entrenamiento, por lo que las puntuaciones de confianza no deben interpretarse como medida de generalizacion; el autor recomienda revision humana o de backend secundario en produccion.
- El conjunto de entrenamiento es pequeno (2.009 imagenes) y puede no cubrir condiciones de iluminacion, clima, angulo de camara o tipos de asfalto diversos.
- Riesgo de falsos positivos y falsos negativos en condiciones no vistas; no se documentan curvas de precision-recall ni umbrales calibrados.
- La salida ONNX no incluye NMS, por lo que el posprocesado debe implementarse correctamente para evitar cajas duplicadas.
- No es un modelo generativo ni linguistico: no soporta razonamiento, texto, tool calling ni agentes.
- Restriccion de licencia: los artefactos se publican bajo MIT, pero el framework Ultralytics subyacente se rige por AGPL-3.0; el uso comercial del pipeline completo debe revisarse con atencion.
- No se documentan sesgos especificos, pero el dataset de origen (RDD2022 y Roboflow) puede estar geograficamente sesgado hacia ciertas regiones y condiciones de carretera.
- El repositorio tiene un tamano de 0.0 GB reportado y 44 descargas, lo que sugiere poca validacion externa por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SafeVixAI/pothole-detector-yolov8n
- Dataset Hub: https://huggingface.co/datasets/SafeVixAI/SafeVixAI-Dataset-Hub
- Repositorio de la aplicacion: https://github.com/SafeVixAI/SafeVixAI
- Demo interactiva: https://huggingface.co/spaces/SafeVixAI/safevixai-road-safety-demo
- Ultralytics YOLOv8: https://github.com/ultralytics/ultralytics
- Kaggle RDD2022: https://www.kaggle.com/datasets/aliabdelazez/rdd2022
