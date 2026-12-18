# Younicorn/yoloe-26l-seg-ONNX

## Resumen

yoloe-26l-seg-ONNX es la conversión a formato ONNX del modelo YOLOE-26L-Seg, un detector y segmentador de instancias de la familia YOLO publicada por Ultralytics. El repositorio, mantenido por el usuario Younicorn, distribuye los grafos ONNX en dos precisiones (fp32 y fp16) junto con sus pesos externos, de modo que cualquier runtime compatible con ONNX Runtime pueda cargarlos directamente en Python, C++, C#, el navegador (WebGPU/WASM) o transformers.js.

El modelo resuelve la tarea de segmentación de instancias: detecta objetos en una imagen y devuelve máscaras por instancia. Es relevante porque ofrece una vía de despliegue portable y sin dependencia del framework original de PyTorch, con métricas de fidelidad y rendimiento medidas por el autor sobre hardware de consumo (RTX 4070 Ti e Intel i7-8700K).

El repositorio ocupa 0,3 GB e incluye los grafos separados por componente y precisión (`onnx/{component}_{precision}.onnx`) más los ficheros de pesos externos `*.onnx_data`. La licencia es AGPL-3.0, heredada del modelo original de Ultralytics.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOE-26L-Seg (detector/segmentador de instancias de la familia YOLO de Ultralytics), exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | fp32 y fp16 (solo estas dos precisiones; el autor indica que las variantes que perdian calidad o no aportaban nada fueron eliminadas) |
| Idiomas soportados | no disponible (modelo de vision) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo subyacente es YOLOE-26L-Seg, un segmentador de instancias de la familia YOLO de Ultralytics (variante "L", la de mayor tamaño de la gama). El repositorio no documenta detalles del entrenamiento, del número de tokens ni de la composición del dataset; únicamente indica que los grafos ONNX se generan a partir del checkpoint oficial `yoloe-26l-seg.pt` publicado en las releases de Ultralytics.

La innovación técnica de este repositorio no está en la arquitectura sino en el empaquetado: se publican grafos ONNX por componente y precisión, con los pesos externos al lado, de forma que cualquier programa con ONNX Runtime pueda cargarlos sin conversión previa. La precisión fp16 se valida frente al grafo fp32 de referencia con una fidelidad (similitud coseno de las salidas sobre entradas reales) del 99,74 % en el conjunto coco-seg.

## Capacidades

- Segmentación de instancias: detección de objetos con máscara por instancia sobre imágenes.
- Ejecución multiplataforma vía ONNX Runtime: Python, C++, C#, transformers.js.
- Ejecución en navegador con onnxruntime-web 1.30 o superior, mediante los proveedores WebGPU y WASM.
- Ejecución en GPU (CUDA) y en CPU con el mismo grafo.
- No dispone de capacidades de generación de texto, razonamiento, código ni tool calling; es un modelo puramente de visión.
- No se documentan capacidades multilingües ni de agentes.

## Casos de uso

- Segmentación de objetos en aplicaciones web: cargando el grafo fp16 con onnxruntime-web 1.30+ y el proveedor WebGPU se puede segmentar una imagen directamente en el navegador sin backend, con un peso de 58 MB.
- Procesamiento por lotes en servidor con GPU: el grafo fp32 sobre CUDA alcanza 26,8 imágenes/s en una RTX 4070 Ti, adecuado para pipelines de anotación automática o preetiquetado de datasets.
- Despliegue en entornos sin GPU: el grafo fp32 puede ejecutarse en CPU con ONNX Runtime, útil para dispositivos embebidos o servidores sin acelerador.
- Integración en aplicaciones de escritorio en C++ o C#: al ser ONNX estándar, se integra en aplicaciones nativas sin arrastrar el stack de PyTorch.
- Segmentación en tiempo casi real en hardware de consumo: la variante fp16 rinde 28,5 imágenes/s en una RTX 4070 Ti con 445 MB de memoria de proceso, lo que permite flujos de vídeo o cámaras con hardware modesto.
- Prototipado con transformers.js: el modelo puede cargarse en entornos JavaScript para demos o herramientas de anotación en el navegador.

## Benchmarks y rendimiento

Datos medidos por el autor sobre una NVIDIA RTX 4070 Ti (12 GB) e Intel i7-8700K con ONNX Runtime 1.29:

| Precisión | Tamaño | Ejecución | Calidad | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp32 | 114 MB | GPU, CPU, WebGPU, WASM | referencia (fidelidad a float32) | 26,8 imágenes/s (GPU) | 621 MB |
| fp16 | 58 MB | GPU, CPU, WebGPU, WASM | fidelidad 99,74 % (coco-seg) | 28,5 imágenes/s (GPU) | 445 MB |

No se han publicado resultados de benchmarks estándar (mAP, mask mAP) en la información disponible.

## Requisitos de hardware

- VRAM/memoria de proceso: 621 MB con fp32 y 445 MB con fp16 en carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime incrementan el consumo.
- GPU recomendadas: el autor midió sobre RTX 4070 Ti; cualquier GPU con CUDA compatible con ONNX Runtime es apta. No hay datos para A100, H100 ni otras GPU.
- Cabe en GPU de consumo: sí, con 445-621 MB de memoria de proceso cabe en cualquier GPU consumer moderna.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), onnxruntime-web 1.30+ (WebGPU y WASM), transformers.js.
- Latencia y throughput: 26,8 imágenes/s (fp32) y 28,5 imágenes/s (fp16) en RTX 4070 Ti. No se midió velocidad en CPU ni en WebGPU/WASM.
- Nota sobre navegador: con el import `onnxruntime-web/webgpu` (1.30+) algunos grafos fp16 dan salidas incorrectas; hay que usar `onnxruntime-web/webgpu` y el proveedor `webgpu`. WASM funciona con cualquiera de los dos imports.

## Comparativa con modelos similares

| Modelo | Tarea | Formato | Precisión | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yoloe-26l-seg-ONNX | Segmentación de instancias | ONNX (fp32, fp16) | 114 MB / 58 MB | AGPL-3.0 | Hugging Face (este repo) |
| yoloe-26l-seg.pt (Ultralytics) | Segmentación de instancias | PyTorch | no disponible | AGPL-3.0 | Releases de Ultralytics |
| Otras variantes YOLOE-Seg de Ultralytics (S/M/X) | Segmentación de instancias | PyTorch / ONNX | no disponible | AGPL-3.0 | Ultralytics |

No se dispone de datos comparativos de rendimiento (mAP) entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Licencia AGPL-3.0: impone obligaciones de copyleft en red; para uso comercial propietario es necesario evaluar el cumplimiento o contactar con Ultralytics para una licencia comercial.
- Modelo de visión: no procesa texto ni tiene capacidades de razonamiento o generación; cualquier uso conversacional o de agentes queda fuera de su alcance.
- Riesgo de alucinación: como cualquier detector, puede producir detecciones falsas o máscaras imprecisas en objetos o escenas fuera de su dominio de entrenamiento; no se documenta el dataset de entrenamiento.
- Fidelidad fp16: 99,74 % frente a fp32 en coco-seg, lo que implica pequeñas diferencias numéricas en las salidas; para aplicaciones sensibles a la precisión conviene usar fp32.
- Compatibilidad en navegador: requiere onnxruntime-web 1.30 o superior y el import específico `onnxruntime-web/webgpu`; versiones anteriores pueden dar salidas incorrectas con fp16.
- Memoria: el consumo medido es en carga ligera; lotes grandes o el pool de memoria por defecto de ONNX Runtime aumentan el uso de memoria.
- No se documentan sesgos, idiomas ni limitaciones específicas del modelo base en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/yoloe-26l-seg-ONNX
- Checkpoint original: https://github.com/ultralytics/assets/releases/latest/download/yoloe-26l-seg.pt
