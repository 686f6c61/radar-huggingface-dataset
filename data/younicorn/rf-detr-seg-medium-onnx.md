# Younicorn/rf-detr-seg-medium-ONNX

## Resumen

`Younicorn/rf-detr-seg-medium-ONNX` es una exportación a formato ONNX del modelo de segmentación de instancias `Roboflow/rf-detr-seg-medium`, publicada por el usuario Younicorn. El repositorio reúne en un único paquete las distintas precisiones del grafo (fp32, fp16, int16, int8 y q8), con sus pesos externos asociados (`*.onnx_data`), de modo que cualquier runtime de ONNX Runtime puede cargarlas directamente desde Python, C++, C#, transformers.js o el navegador.

El objetivo de esta conversión es facilitar el despliegue en entornos heterogéneos: desde GPU de consumo con CUDA hasta CPU, NPU, WebNN, WASM y WebGPU. Las variantes int8 y q8 reducen el tamaño del grafo a 41 MB y 35 MB respectivamente, frente a los 130 MB del fp32, manteniendo una fidelidad alta frente al grafo de referencia (coseno de 0,911 y 0,985).

La relevancia actual radica en que permite ejecutar un modelo de segmentación de instancias basado en RF-DETR en el navegador y en hardware sin GPU dedicada, con requisitos de memoria que bajan de 571 MB (fp32 en GPU) a 149-167 MB en las variantes cuantizadas. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | RF-DETR (DETR con backbone Real-Time, no disponible el detalle exacto del backbone) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantización | fp32, fp16, int16 (A16W8), int8 estático (W8A8), q8 dinámico |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo subyacente es `Roboflow/rf-detr-seg-medium`, un detector-segmentador de la familia RF-DETR (Real-Time DETR) orientado a segmentación de instancias. La model card de esta conversión no detalla la arquitectura interna, el número de parámetros ni el proceso de entrenamiento del modelo base: esa información corresponde a la ficha del modelo original de Roboflow.

La aportación de este repositorio es exclusivamente la exportación y cuantización a ONNX. Se publican cinco precisiones construidas a partir del grafo float32 de referencia: fp32 (pesos y cómputo en float32), fp16 (float16), int16 (activaciones int16 con pesos int8, A16W8), int8 estático (W8A8) y q8 dinámico. Según el autor, las variantes que perdían calidad o no aportaban ganancia fueron eliminadas en lugar de listarse. El repositorio ocupa 0,8 GB e incluye todos los grafos y sus pesos externos.

## Capacidades

- Segmentación de instancias sobre imágenes, con máscaras por objeto.
- Detección de objetos implícita en el pipeline de segmentación.
- Ejecución multiplataforma mediante ONNX Runtime: Python, C++, C#, transformers.js.
- Ejecución en navegador con WebGPU (onnxruntime-web 1.30 o superior) y WASM.
- Compatibilidad con aceleradores NPU, TensorRT y WebNN en las precisiones adecuadas (int16, int8).
- No se documentan capacidades de generación de texto, tool calling, agentes ni multilingüismo (no aplica).

## Casos de uso

- Segmentación en el navegador sin backend: cargando el grafo q8 o fp16 con onnxruntime-web y WebGPU (1.30+), se pueden generar máscaras de instancias en el cliente para herramientas de edición de imagen o anotación colaborativa, sin enviar datos a un servidor.
- Procesado en dispositivos de borde sin GPU: las variantes int8 (W8A8) y int16 (A16W8) están pensadas para NPU, WebNN y CPU, lo que permite segmentar imágenes en equipos industriales o cámaras inteligentes con presupuesto de memoria reducido (149-167 MB en carga ligera).
- Integración en pipelines C++ o C#: al distribuir grafos ONNX con pesos externos, aplicaciones de escritorio de visión artificial (inspección de calidad, conteo de objetos) pueden incorporar el modelo sin depender de marcos de Python.
- Segmentación por lotes en servidor con GPU de consumo: la variante fp32 alcanza 55,2 ejecuciones por segundo en una RTX 4070 Ti (12 GB) con 571 MB de memoria, suficiente para servicios de análisis de imagen en tiempo cuasi real.
- Análisis de imágenes médicas o agrícolas en entornos con CPU: el grafo int8 rinde 2,7 ejecuciones por segundo en un Intel i7-8700K, útil para procesos offline donde la latencia no es crítica y no hay GPU disponible.
- Prototipado rápido con transformers.js: al cargar los grafos en el ecosistema JavaScript, se pueden construir demos y validaciones de concepto de segmentación en aplicaciones web sin infraestructura de inferencia propia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible (no hay cifras de mAP, IoU ni métricas de conjuntos estándar como COCO). Los únicos datos de rendimiento son de la propia model card, medidos en una NVIDIA RTX 4070 Ti (12 GB) con CUDA y en un Intel i7-8700K, con ONNX Runtime 1.29:

| Precisión | Tamaño | Plataformas | Fidelidad (coseno frente a fp32) | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp32 | 130 MB | GPU, CPU, WebGPU, WASM | referencia | 55,2 ejecuciones/s (GPU) | 571 MB |
| fp16 | 66 MB | GPU, CPU, WebGPU, WASM | 0,957 | 62,2 ejecuciones/s (GPU) | 375 MB |
| int16 | 41 MB | NPU, CPU, WebNN, WASM | 1,000 | no medido | no medido |
| int8 | 41 MB | NPU, TensorRT, CPU, WebNN, WASM | 0,911 | 2,7 ejecuciones/s (CPU) | 149 MB |
| q8 | 35 MB | CPU, WASM | 0,985 | 1,6 ejecuciones/s | 167 MB |

Nota del autor: una ejecución equivale a una llamada de cada componente sobre entradas grabadas; la fidelidad es la similitud coseno de las salidas frente al grafo float32; la memoria es la del proceso en carga ligera.

## Requisitos de hardware

- VRAM estimada: 571 MB de memoria de proceso en fp32 sobre GPU; 375 MB en fp16; 149-167 MB en las variantes int8 y q8 en CPU.
- GPU recomendadas: el autor validó con una NVIDIA RTX 4070 Ti (12 GB); cualquier GPU compatible con CUDA y ONNX Runtime debería servir, y las variantes fp16/int8 se orientan también a TensorRT.
- Cabe en GPU de consumo: sí, con amplio margen (571 MB en fp32 es muy inferior a los 12 GB de la probada).
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), ONNX Runtime con ejecución en NPU, TensorRT (int8), WebNN (int16), WASM y onnxruntime-web 1.30+ con proveedor WebGPU para navegador.
- Latencia y throughput: 55,2 ejecuciones/s en fp32 sobre GPU y 62,2 en fp16; 2,7 ejecuciones/s en int8 sobre CPU (i7-8700K) y 1,6 en q8. Las variantes int16 no tienen velocidad ni memoria publicadas.
- Advertencia de navegador: para WebGPU es necesario importar `onnxruntime-web/webgpu` (1.30 o posterior); el import plano de onnxruntime-web puede producir salidas incorrectas en algunos grafos fp16. WASM funciona desde cualquiera de los dos imports.

## Comparativa con modelos similares

No se dispone de datos comparativos con otros modelos de segmentación en la información proporcionada (ni de parámetros del modelo base ni de métricas de calidad). Como referencia estructural, se compara con el propio modelo base:

| Modelo | Formato | Precisión | Tamaño del grafo | Fidelidad frente a fp32 | Licencia |
|---|---|---|---|---|---|
| Younicorn/rf-detr-seg-medium-ONNX | ONNX | fp32/fp16/int16/int8/q8 | 35-130 MB | 0,911-1,000 | Apache 2.0 |
| Roboflow/rf-detr-seg-medium | no disponible | no disponible | no disponible | no disponible | Apache 2.0 |

Alternativas de la misma categoría (otros detectores-segmentadores como Mask R-CNN o YOLO-seg) no aparecen en la información disponible; no se indican cifras.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero las variantes cuantizadas pierden calidad frente al fp32 (fidelidad 0,911 en int8, 0,957 en fp16); en aplicaciones sensibles conviene usar fp32, fp16 o int16 (fidelidad 1,000).
- Limitaciones de contexto o idioma: no aplica; es un modelo de visión y no se documentan idiomas.
- Restricciones de licencia: Apache 2.0, heredada del modelo base Roboflow/rf-detr-seg-medium; permite uso comercial con las obligaciones de atribución y aviso de la licencia.
- Caveats de producción: las variantes int16, int8 y q8 tienen condiciones de plataforma restringidas (int8 estático requiere NPU/TensorRT/CPU/WebNN/WASM; q8 solo CPU/WASM); el uso en navegador con WebGPU exige onnxruntime-web 1.30 o superior y el import específico `/webgpu`; los datos de velocidad y memoria se midieron en un único entorno (RTX 4070 Ti e i7-8700K) y con carga ligera, no en producción; no se han publicado métricas de calidad de segmentación (mAP, IoU) ni datos del proceso de entrenamiento del modelo base en esta ficha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Younicorn/rf-detr-seg-medium-ONNX
- Modelo base: https://huggingface.co/Roboflow/rf-detr-seg-medium
