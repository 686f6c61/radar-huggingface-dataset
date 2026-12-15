# Younicorn/rf-detr-large-ONNX

## Resumen

rf-detr-large-ONNX es una exportación a formato ONNX del modelo de detección de objetos Roboflow/rf-detr-large, publicada por el usuario Younicorn. El repositorio reúne en un único lugar las distintas precisiones del grafo (fp32, fp16, int16, int8 y q8), junto con sus pesos externos en ficheros `*.onnx_data`, de modo que cualquier runtime compatible con ONNX Runtime (Python, C++, C#, transformers.js, WebGPU, WASM, TensorRT) puede cargarlas directamente sin necesidad de conversión adicional.

El modelo subyacente, RF-DETR large de Roboflow, es un detector de objetos basado en arquitectura transformer (DETR con mejoras de entrenamiento de Roboflow). Esta versión ONNX está pensada para despliegue en producción: el autor publica métricas de fidelidad frente al grafo float32, velocidad y consumo de memoria medidas en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29.

La relevancia actual radica en que ofrece un abanico de precisiones cuantizadas (desde 34 MB en q8 hasta 122 MB en fp32) con fidelidades documentadas, facilitando la elección entre rendimiento y calidad según el hardware objetivo, incluidos entornos sin GPU (CPU, NPU, WebNN, WASM).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector de objetos transformer (RF-DETR, familia DETR) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión para detección de objetos) |
| Tipos de cuantizacion | fp32, fp16, int16 (A16W8), int8 estático (W8A8), q8 dinámico |
| Idiomas soportados | no disponible (modelo de visión, sin componente de lenguaje) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

RF-DETR es un detector de objetos de la familia DETR (Detection Transformer), que combina un backbone de extracción de características con un decoder transformer que predice cajas y clases de forma conjunta mediante matching bipartito, evitando las anchor boxes y el post-procesado NMS típico de detectores convolucionales como YOLO. La variante "large" corresponde al mayor tamaño de la familia publicada por Roboflow.

Esta ficha corresponde únicamente a la exportación ONNX del modelo base Roboflow/rf-detr-large. El repositorio no documenta detalles del entrenamiento original (número de tokens, composición del dataset, uso de RLHF/DPO ni innovaciones de entrenamiento); esos datos deben consultarse en la model card del modelo base. La contribución de esta versión es la conversión a ONNX en cinco precisiones, con métricas de fidelidad (similitud coseno frente al grafo float32) y de rendimiento medidas por el autor.

## Capacidades

- Detección de objetos en imágenes (predicción de cajas delimitadoras y clases).
- Ejecución multiplataforma mediante ONNX Runtime: Python, C++, C#, transformers.js, WebGPU, WASM, WebNN y TensorRT.
- Despliegue en GPU (CUDA), CPU, NPU y entornos web (WebGPU/WASM/WebNN) según la precisión elegida.
- Cuantización seleccionable por precisión: fp32 y fp16 para máxima fidelidad, int16 e int8 para NPU/TensorRT, q8 para CPU/WASM.
- No dispone de generación de texto, razonamiento, código, tool calling, capacidades de agente ni multilingües: es un modelo puramente de visión para detección.

## Casos de uso

- Detección de objetos en servidores con GPU: usar la variante fp16 (62 MB, 71,4 runs/s en RTX 4070 Ti, fidelidad 0,985) para pipelines de análisis de imágenes en tiempo real con latencia baja.
- Despliegue en navegador: emplear fp16 o fp32 con WebGPU/WASM vía transformers.js para aplicaciones web que detectan objetos en el cliente sin enviar imágenes al servidor.
- Inferencia en CPU de bajo coste: usar q8 (34 MB, 1,7 runs/s, fidelidad 0,964) o int8 (40 MB, 2,2 runs/s, fidelidad 0,913) en servidores sin GPU para procesamiento por lotes no crítico en latencia.
- Aceleración en NPU o TensorRT: usar int16 (40 MB, fidelidad 0,996) o int8 en dispositivos edge con NPU o en pipelines TensorRT para maximizar fidelidad con huella mínima.
- Integración en aplicaciones C++/C#: cargar los grafos ONNX directamente en software de escritorio o sistemas embebidos con ONNX Runtime, sin dependencias de Python.
- Control de calidad industrial o videovigilancia: detección de objetos en flujos de vídeo con el grafo fp32 (122 MB, 67,7 runs/s en GPU) como referencia de máxima calidad cuando la precisión es prioritaria.
- Prototipado y validación: usar el grafo fp32 como referencia para comparar la degradación de calidad de las variantes cuantizadas antes de decidir el despliegue en producción.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad (similitud coseno frente al grafo float32), velocidad y memoria medidas en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29. Una "run" corresponde a una llamada de todos los componentes sobre entradas grabadas.

| Precision | Tamano | Ejecuta en | Fidelidad a fp32 | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 62 MB | GPU, CPU, WebGPU, WASM | 0,985 | 71,4 runs/s (GPU) | 497 MB |
| fp32 | 122 MB | GPU, CPU, WebGPU, WASM | referencia | 67,7 runs/s (GPU) | 803 MB |
| int16 | 40 MB | NPU, CPU, WebNN, WASM | 0,996 | no disponible | no disponible |
| int8 | 40 MB | NPU, TensorRT, CPU, WebNN, WASM | 0,913 | 2,2 runs/s | 227 MB |
| q8 | 34 MB | CPU, WASM | 0,964 | 1,7 runs/s | 252 MB |

No se han publicado resultados de benchmarks de detección (mAP, COCO, etc.) en la información disponible; las métricas anteriores son de fidelidad y rendimiento de la exportación ONNX, no de calidad de detección del modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 227 MB (int8) y 803 MB (fp32) de memoria de proceso en carga ligera, según las mediciones del autor; lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen más.
- GPU recomendadas: el autor midió en una NVIDIA RTX 4070 Ti (12 GB); cualquier GPU con CUDA y al menos ~1 GB de VRAM libre debería bastar para las variantes fp16/fp32 en lotes pequeños, aunque no se han publicado mediciones en otras GPU.
- Cabe en GPU de consumo: sí, con amplio margen; el grafo fp32 ocupa 122 MB y 803 MB de memoria de proceso, por lo que cabe en tarjetas de gama media y baja.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js), WebGPU, WASM, WebNN, TensorRT (para int8).
- Latencia y throughput estimados: 71,4 runs/s en fp16 y 67,7 runs/s en fp32 sobre RTX 4070 Ti; 2,2 runs/s en int8 y 1,7 runs/s en q8 en CPU (i7-8700K). No hay mediciones de int16.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Licencia | Notas |
|---|---|---|---|---|
| rf-detr-large-ONNX (este) | Exportación ONNX cuantizada de RF-DETR large | 34-122 MB según precisión | apache-2.0 | Múltiples precisiones, métricas de fidelidad publicadas |
| Roboflow/rf-detr-large | Modelo base RF-DETR large | no disponible | apache-2.0 | Pesos originales (no ONNX); referencia de calidad de detección |
| Detectores YOLO (p. ej. YOLOv8/v11) | Detector convolucional | decenas de MB | varía (AGPL/GPL en Ultralytics) | No es un transformer DETR; ecosistema distinto |

No se dispone de datos comparativos de mAP ni de parámetros frente a otros detectores en la información proporcionada; la comparación se limita a formato, licencia y disponibilidad.

## Limitaciones y advertencias

- Es una exportación ONNX de un modelo de detección de objetos: no genera texto ni tiene capacidades de lenguaje, razonamiento o agentes.
- La variante int8 reduce la fidelidad a 0,913 frente a fp32; puede degradar la precisión de detección en producción y debe validarse en el dominio objetivo.
- Las métricas de velocidad y memoria se midieron en un único hardware (RTX 4070 Ti, i7-8700K) y con ONNX Runtime 1.29; el rendimiento en otros equipos puede diferir.
- No se han publicado métricas de calidad de detección (mAP) en esta ficha; deben consultarse en la model card de Roboflow/rf-detr-large.
- La memoria indicada corresponde a carga ligera; lotes grandes o el pool de memoria por defecto de ONNX Runtime incrementan el consumo.
- Licencia apache-2.0 heredada del modelo base: permite uso comercial, pero conviene verificar los términos del modelo base Roboflow/rf-detr-large.
- Repositorio con muy pocas descargas (41) y sin likes: menor validación comunitaria que el modelo base.
- No se documentan sesgos conocidos ni riesgos de alucinación específicos (no aplica al ser un detector).

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/Younicorn/rf-detr-large-ONNX
- Modelo base: https://huggingface.co/Roboflow/rf-detr-large
