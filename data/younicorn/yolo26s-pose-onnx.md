# Younicorn/yolo26s-pose-ONNX

## Resumen

yolo26s-pose-ONNX es un repositorio de grafos ONNX derivados del modelo YOLO26s-Pose de Ultralytics, orientado a la deteccion de puntos clave (keypoint detection) sobre personas. Lo publica el usuario Younicorn y su proposito es ofrecer el modelo en formato ONNX listo para consumir desde cualquier runtime compatible (ONNX Runtime en Python, C++, C#, transformers.js), evitando la dependencia del framework original de Ultralytics. El repositorio agrupa todas las precisiones disponibles en una unica ubicacion con la convencion `onnx/{component}_{precision}.onnx`, junto a los pesos externos `*.onnx_data` cuando son necesarios.

La relevancia practica del repositorio reside en su portabilidad: al estar en ONNX, el modelo puede ejecutarse tanto en GPU con CUDA como en CPU, WebGPU o WASM en el navegador, lo que facilita despliegues en entornos web y sistemas embebidos. El autor documenta mediciones concretas de fidelidad, velocidad y memoria para cada precision sobre un equipo de referencia (NVIDIA RTX 4070 Ti de 12 GB e Intel i7-8700K con ONNX Runtime 1.29). El tamano del repositorio es de aproximadamente 0,1 GB y la licencia es AGPL-3.0, heredada del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26s-Pose (detector de poses de la familia YOLO26 de Ultralytics), exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | fp32 (float32) y fp16 (float16); el autor indica que las variantes que perdian calidad o no aportaban mejora fueron eliminadas |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX (con pesos externos `*.onnx_data` cuando corresponde) |

## Arquitectura y entrenamiento

El modelo subyacente es YOLO26s-Pose, un detector de la familia YOLO26 de Ultralytics especializado en estimacion de pose: detecta personas y predice sus puntos clave (keypoints). El repositorio no entrena un modelo nuevo, sino que exporta el checkpoint oficial `yolo26s-pose.pt` a grafos ONNX en dos precisiones, fp32 y fp16. La arquitectura interna concreta (backbone, neck y cabeza de keypoints) no se detalla en la model card; se remite al modelo original de Ultralytics.

No se proporcionan datos sobre el conjunto de entrenamiento, numero de tokens o imagenes, composicion del dataset ni si hubo tecnicas de ajuste como RLHF o DPO (no aplicables a un modelo de vision de este tipo). La innovacion destacable del repositorio es la exportacion multiplataforma: los grafos ONNX permiten ejecucion en GPU con CUDA, CPU, WebGPU y WASM, y el autor advierte que en navegador con WebGPU se requiere onnxruntime-web 1.30 o superior para evitar salidas incorrectas en algunos grafos fp16.

## Capacidades

- Deteccion de puntos clave (keypoint detection) sobre personas, con pipeline `keypoint-detection`.
- Ejecucion en multiples backends via ONNX Runtime: Python, C++, C#, transformers.js.
- Ejecucion en navegador con WebGPU (onnxruntime-web 1.30 o superior) y WASM.
- Ejecucion en GPU con CUDA y en CPU.
- Dos niveles de precision: fp32 (referencia de fidelidad) y fp16 (mitad de tamano, fidelidad del 99,75 % respecto a fp32 en coco-pose).
- No dispone de generacion de texto, razonamiento, codigo, matematicas ni capacidades multilingues: es un modelo puramente de vision.
- No se menciona soporte de tool calling, agentes ni modos de pensamiento.

## Casos de uso

- Analisis de postura en aplicaciones web: el grafo ONNX puede cargarse con onnxruntime-web (WebGPU o WASM) para estimar poses directamente en el navegador sin servidor, util en entrenamiento fisico o rehabilitacion con retroalimentacion en tiempo real.
- Monitorizacion de ergonomia en puestos de trabajo: integrado en un pipeline de camaras con ONNX Runtime en C++ o Python, el modelo detecta keypoints para evaluar posturas y generar alertas de riesgo ergonomico.
- Control de calidad en entornos industriales: la version fp16 (21 MB, 44,3 imagenes/s en GPU) permite procesar flujos de video a alta velocidad para verificar posturas o movimientos de operarios en lineas de produccion.
- Aplicaciones moviles y de borde: al ejecutarse en CPU y con un peso de 21-42 MB, el modelo cabe en dispositivos con recursos limitados para analisis de pose offline en apps de deporte o danza.
- Sistemas de seguridad y prevencion de caidas: la deteccion de keypoints permite identificar posturas anomalas (caidas, inmovilidad) en residencias o entornos laborales, con despliegue en GPU o CPU segun presupuesto.
- Investigacion en vision por computador: el repositorio sirve como referencia reproducible en ONNX para comparar precisiones fp32 y fp16 y medir fidelidad, velocidad y memoria en distintos hardware.
- Integracion en pipelines de CI/CD de vision: al ser grafos ONNX autocontenidos, pueden versionarse y desplegarse como artefactos en sistemas de inferencia existentes sin instalar el framework de Ultralytics.

## Benchmarks y rendimiento

El autor publica mediciones propias sobre una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29. La fidelidad se mide como similitud coseno de las salidas respecto al grafo float32 sobre entradas reales (1 = identico). La memoria es la consumida por el proceso en carga ligera; el tamano es lo que carga un programa (decodificador fusionado o su par dividido, no ambos). Una celda vacia indica que no se midio en las condiciones de esa precision.

| Precision | Tamano | Ejecucion | Calidad | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp32 | 42 MB | GPU, CPU, WebGPU, WASM | fidelidad a float32: referencia | 45,4 imagenes/s (GPU) | 391 MB |
| fp16 | 21 MB | GPU, CPU, WebGPU, WASM | vision coco-pose: fidelidad 99,75 % | 44,3 imagenes/s (GPU) | 305 MB |

No se han publicado resultados de benchmarks estandar (mAP, OKS, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el autor reporta 391 MB de memoria de proceso en carga ligera para fp32 y 305 MB para fp16; un batch mayor o el pool de memoria por defecto de ONNX Runtime incrementa el consumo.
- GPU recomendadas: el autor midio sobre una NVIDIA RTX 4070 Ti (12 GB) con CUDA; no se especifican otras GPU, pero al tratarse de un modelo de 21-42 MB cabe en cualquier GPU consumer moderna.
- Cabe en GPU consumer: si, con amplio margen; el modelo es muy ligero (decenas de MB) y el cuello de botella es el runtime, no la VRAM.
- Opciones de despliegue: ONNX Runtime en Python, C++, C# y transformers.js; en navegador, onnxruntime-web 1.30 o superior con WebGPU o WASM.
- Latencia y throughput: 45,4 imagenes/s en GPU para fp32 y 44,3 imagenes/s para fp16, medidos con ONNX Runtime 1.29 sobre RTX 4070 Ti. No se reportan cifras de CPU ni de WebGPU/WASM.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada (no se incluyen parametros, contexto ni benchmarks de alternativas como YOLOv8-Pose, YOLO11-Pose u otros exportadores ONNX de pose). No disponible.

## Limitaciones y advertencias

- Licencia AGPL-3.0: es una licencia copyleft fuerte; el uso comercial o la integracion en productos propietarios puede obligar a liberar el codigo fuente, por lo que conviene revisar las implicaciones legales antes de desplegarlo en produccion.
- Es un exportador de un modelo de terceros (Ultralytics): la calidad y los sesgos del modelo subyacente no se documentan en la model card.
- No se publican metricas de precision (mAP, OKS) ni evaluaciones de sesgo del modelo original; no hay datos sobre rendimiento por grupos demograficos, condiciones de iluminacion o resolucion.
- En navegador, algunos grafos fp16 dan salidas incorrectas con la importacion antigua de onnxruntime-web; es obligatorio usar onnxruntime-web 1.30 o superior con el proveedor WebGPU.
- Las mediciones de velocidad y memoria son del autor en un hardware concreto y con carga ligera; no garantizan el rendimiento en otros equipos ni con batches mayores.
- El modelo solo realiza deteccion de poses; no soporta texto, idiomas ni tareas generativas.
- El repositorio tiene muy pocas descargas (86) y 0 likes, sin evidencia de validacion por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/yolo26s-pose-ONNX
- Modelo original (checkpoint): https://github.com/ultralytics/assets/releases/latest/download/yolo26s-pose.pt
- Repositorio de assets de Ultralytics: https://github.com/ultralytics/assets/releases/latest/download/yolo26s-pose.pt
- ONNX Runtime (documentacion y descargas): no disponible en la informacion proporcionada
- onnxruntime-web (npm): no disponible en la informacion proporcionada
