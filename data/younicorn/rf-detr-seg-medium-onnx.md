# Younicorn/rf-detr-seg-medium-ONNX

## Resumen

Younicorn/rf-detr-seg-medium-ONNX es una conversión a formato ONNX del modelo de segmentación de instancias Roboflow/rf-detr-seg-medium, publicado por el usuario Younicorn. El repositorio reúne en un único paquete los grafos ONNX de todas las precisiones disponibles (fp32, fp16, int16, int8 y q8), pensados para ejecutarse con ONNX Runtime en GPU, CPU, NPU y navegador (WebGPU y WASM). El modelo resuelve la tarea de instance segmentation y está indexado en el pipeline image-segmentation de Hugging Face.

Su relevancia radica en que ofrece una batería de cuantizaciones ya preparadas y validadas frente al grafo float32 de referencia, con métricas explícitas de fidelidad (similitud coseno), tamaño de pesos, velocidad y memoria. Esto facilita el despliegue de segmentación de instancias en entornos donde el peso y la latencia importan, incluidos navegadores web mediante onnxruntime-web 1.30 o superior.

El modelo deriva directamente de la variante "medium" de RF-DETR de Roboflow bajo licencia Apache 2.0, con un tamaño de repositorio de 0.8 GB que agrupa todos los grafos y sus pesos externos. Los idiomas no aplican, dado que es un modelo puramente de visión.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR (transformer de detección y segmentación) exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantizacion | fp32, fp16, int16 (A16W8), int8 (W8A8), q8 (int8 dinámico) |
| Idiomas soportados | no aplica (modelo de visión) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con pesos externos (*.onnx_data) |

## Arquitectura y entrenamiento

El modelo es un grafo ONNX derivado de Roboflow/rf-detr-seg-medium, la variante medium del detector-segmentador RF-DETR de Roboflow. La arquitectura subyacente es RF-DETR, un modelo transformer para detección y segmentación de instancias; el repositorio no detalla la composición interna del transformer, ni el número de tokens de entrenamiento, ni la composición del dataset original.

No se dispone de información sobre el proceso de entrenamiento del modelo base en la información proporcionada. El trabajo del autor se centra en la exportación y cuantización: publica cinco precisiones distintas junto al grafo float32 de referencia, descartando explícitamente las variantes que perdían calidad o no aportaban ganancia. Las cuantizaciones incluyen fp32 (referencia), fp16, int16 con activaciones int16 y pesos int8 (A16W8), int8 estático (W8A8) y q8 con cuantización dinámica de pesos y activaciones.

## Capacidades

- Segmentación de instancias sobre imágenes, tarea principal del modelo (pipeline image-segmentation).
- Ejecución multiplataforma: los grafos ONNX funcionan en Python, C++, C#, NPU, TensorRT, WebNN, WebGPU y WASM.
- Ejecución en navegador mediante onnxruntime-web 1.30 o superior (WebGPU y WASM).
- Múltiples precisions para trade-offs controlados de calidad, tamaño y velocidad.
- No se documentan capacidades de generación de texto, tool calling, agentes, multilingüe ni multimodalidad de texto.

## Casos de uso

- Segmentación de instancias en navegador: los grafos fp16 o fp32 pueden cargarse con onnxruntime-web (WebGPU) para segmentar imágenes en cliente sin backend, dado que fp16 ocupa 66 MB y fp32 130 MB.
- Despliegue en dispositivos edge con NPU: la precisión int16 (41 MB, fidelidad 1.000 frente a fp32) está orientada a NPU y WebNN, adecuada para equipos con aceleradores de baja potencia.
- Segmentación en producción con CPU: la precisión int8 a 2.7 ejecuciones por segundo en un i7-8700K con 149 MB de memoria permite servir segmentación sin GPU en cargas moderadas.
- Aplicaciones de vigilancia o análisis de imágenes en GPU: fp16 alcanza 62.2 ejecuciones por segundo en una RTX 4070 Ti (12 GB), apto para pipelines en tiempo real.
- Entornos con memoria muy restringida: la variante q8 (35 MB) mantiene una fidelidad de 0.985 y funciona en CPU y WASM, útil para aplicaciones móviles o embebidas.
- Integración en pipelines C++/C#: al ser ONNX estándar, se integra directamente en aplicaciones de escritorio o servicios industriales sin dependencias de Python.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (tipo mAP o IoU) en la información disponible. La model card aporta métricas de fidelidad y rendimiento de las cuantizaciones:

| Precision | Tamano | Plataformas | Fidelidad a fp32 | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp32 | 130 MB | GPU, CPU, WebGPU, WASM | referencia | 55.2 runs/s (GPU) | 571 MB |
| fp16 | 66 MB | GPU, CPU, WebGPU, WASM | 0.957 | 62.2 runs/s (GPU) | 375 MB |
| int16 | 41 MB | NPU, CPU, WebNN, WASM | 1.000 | no disponible | no disponible |
| int8 | 41 MB | NPU, TensorRT, CPU, WebNN, WASM | 0.911 | 2.7 runs/s (CPU) | 149 MB |
| q8 | 35 MB | CPU, WASM | 0.985 | 1.6 runs/s | 167 MB |

Mediciones realizadas en una NVIDIA RTX 4070 Ti (12 GB) y una Intel i7-8700K con ONNX Runtime 1.29. Una ejecución corresponde a una llamada de cada componente sobre entradas registradas.

## Requisitos de hardware

- VRAM estimada: fp32 con 571 MB de memoria de proceso en carga ligera; fp16 con 375 MB; int8 con 149 MB; q8 con 167 MB (mediciones del autor en una RTX 4070 Ti).
- GPU recomendadas: el autor midió en una NVIDIA RTX 4070 Ti (12 GB); cualquier GPU compatible con CUDA y ONNX Runtime es apta.
- Cabe en GPU de consumo: sí, en cualquier GPU con CUDA; fp32 y fp16 ocupan menos de 600 MB de memoria de proceso en carga ligera.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, NPU, TensorRT, WebNN), onnxruntime-web 1.30 o superior para WebGPU y WASM.
- Latencia y throughput: fp32 a 55.2 ejecuciones por segundo y fp16 a 62.2 ejecuciones por segundo en RTX 4070 Ti; int8 a 2.7 ejecuciones por segundo y q8 a 1.6 ejecuciones por segundo en CPU i7-8700K. No hay datos de latencia para int16.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de parámetros del modelo base para compararlo de forma cuantitativa con modelos similares. Como referencia estructural:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Younicorn/rf-detr-seg-medium-ONNX | no disponible | no aplica | Apache 2.0 | Hugging Face (ONNX) |
| Roboflow/rf-detr-seg-medium | no disponible | no aplica | Apache 2.0 | Hugging Face (modelo base) |
| Alternativas de segmentación de instancias | no disponible | no aplica | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo de visión: los idiomas y la longitud de contexto no aplican; no admite texto ni generación.
- Riesgo de alucinación: inherente a modelos de segmentación; no se documentan evaluaciones de calidad (mAP, IoU) en la información disponible.
- La fidelidad a fp32 baja en int8 (0.911), por lo que en aplicaciones sensibles conviene validar int16 (1.000) o q8 (0.985).
- En navegador, la importación simple de onnxruntime-web usa un proveedor WebGPU antiguo que puede dar salidas incorrectas con algunos grafos fp16; hay que usar onnxruntime-web 1.30 o superior e importar onnxruntime-web/webgpu.
- La memoria reportada corresponde a carga ligera; un batch mayor o el pool de memoria por defecto de ONNX Runtime consume más.
- Las cifras de velocidad y memoria no se midieron para int16 en sus condiciones propias.
- Licencia Apache 2.0: uso comercial permitido con las obligaciones de la licencia.
- Es una conversión de terceros (Younicorn) del modelo de Roboflow; no la mantiene el autor original.

## Enlaces

- [Hugging Face: Younicorn/rf-detr-seg-medium-ONNX](https://huggingface.co/Younicorn/rf-detr-seg-medium-ONNX)
- [Modelo base: Roboflow/rf-detr-seg-medium](https://huggingface.co/Roboflow/rf-detr-seg-medium)
