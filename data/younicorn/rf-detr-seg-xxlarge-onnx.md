# Younicorn/rf-detr-seg-xxlarge-ONNX

## Resumen

`Younicorn/rf-detr-seg-xxlarge-ONNX` es un paquete de conversión y cuantización a ONNX del modelo de segmentación de instancias `Roboflow/rf-detr-seg-xxlarge`, basado en la arquitectura RF-DETR (Real-Time Detection Transformer) de Roboflow. El modelo resuelve la detección y segmentación de instancias en imagen a tiempo real, una tarea crítica para visión artificial en producción. El repositorio de Younicorn lo distribuye en cinco precisiones distintas para que cualquier programa compatible con ONNX Runtime pueda cargarlo sin necesidad de PyTorch.

La relevancia del paquete reside en su portabilidad: los grafos ONNX con pesos externos se pueden ejecutar en Python, C++, C# o `transformers.js`, y en navegador mediante WebGPU o WASM (requiere `onnxruntime-web` 1.30 o posterior). El repositorio ocupa 0,9 GB en disco, pero cada precisión individual pesa entre 31 MB y 141 MB, lo que permite adaptar el modelo al hardware disponible. El modelo base está publicado bajo licencia Apache 2.0 y el repositorio mantiene esa misma licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR (Real-Time Detection Transformer), transformer de deteccion y segmentacion de instancias |
| Parametros totales | no disponible (el repositorio solo indica el tamano de los pesos ONNX, 31-141 MB segun precision) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | fp32, fp16, int16 (A16W8: activaciones int16, pesos int8), q8 (int8 dinamico), q4 (pesos 4-bit, computo float32) |
| Idiomas soportados | no disponible (modelo de vision) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`), archivo `onnx/{componente}_{precision}.onnx` |

## Arquitectura y entrenamiento

El modelo base `Roboflow/rf-detr-seg-xxlarge` pertenece a la familia RF-DETR de Roboflow, una arquitectura de detección de objetos y segmentación de instancias basada en transformer (DETR-like) optimizada para inferencia a tiempo real. El repositorio de Younicorn no documenta datos de entrenamiento, número de tokens ni procesos de RLHF/DPO, porque no se trata de un modelo entrenado en este repositorio sino de una conversión del modelo de Roboflow.

La innovación técnica del paquete es su esquema de cuantización multi-precisión. Los grafos `fp32`, `fp16`, `int16`, `q8` y `q4` se generaron a partir del grafo `fp32` de referencia, y se eliminaron las variantes que perdían calidad o no aportaban ganancias. La fidelidad se mide como similitud coseno frente a las salidas del grafo `fp32` sobre entradas reales: 0,981 en `fp16`, 0,987 en `int16`, 0,964 en `q8` y 0,923 en `q4`. Cada componente se distribuye por separado o como par dividido, con los pesos externos ubicados junto al grafo.

## Capacidades

- Detección y segmentación de instancias en imágenes (pipeline `image-segmentation`).
- Generación de máscaras por instancia, no solo cajas delimitadoras.
- Ejecución en GPU, CPU, NPU, WebGPU y WASM según la precisión elegida.
- Integración en aplicaciones nativas en Python, C++, C# y en entornos JavaScript.
- Ejecución en navegador con `onnxruntime-web` 1.30 o posterior, usando `import onnxruntime-web/webgpu` y `executionProviders: ["webgpu"]`.
- Sin soporte documentado de tool calling, agentes, razonamiento multilingüe ni otras capacidades propias de modelos de lenguaje.

## Casos de uso

- Segmentación de instancias en producción industrial: se carga el grafo `fp16` en ONNX Runtime con CUDA para inspeccionar piezas en cadena de montaje; los 34,4 runs/s medidos en RTX 4070 Ti permiten procesar vídeo o secuencias de imágenes en tiempo real.
- Control de calidad en líneas de fabricación: con `int16` o `q8` se ejecuta en CPU o NPU, reduciendo el coste por estación y manteniendo fidelidad superior a 0,96 respecto al `fp32`.
- Aplicaciones de visión en navegador: con WebGPU y el grafo `fp16` (71 MB) se puede ofrecer segmentación interactiva de imágenes sin enviar datos al servidor.
- Segmentación médica o científica en entornos sin GPU: `q8` (41 MB, 0,44 runs/s) permite procesar lotes por la noche en CPU en centros con infraestructura limitada.
- Procesamiento embebido: `q4` (31 MB) o `int16` (47 MB) caben en dispositivos con poca memoria y se pueden usar en cámaras o placas de borde.
- Análisis de imágenes satelitales o de dron offline: el modelo se integra en un pipeline C++ o C# con ONNX Runtime y procesa lotes contra el sistema de archivos.
- Prototipado rápido de modelos de segmentación: el grafo `fp32` de referencia (141 MB) sirve para validar pipelines antes de decidir la precisión de despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor sí aporta mediciones de velocidad, memoria y fidelidad sobre una NVIDIA RTX 4070 Ti (12 GB), un Intel i7-8700K y ONNX Runtime 1.29:

| Precisión | Tamano | Ejecuta en | Fidelidad (vs fp32) | Velocidad | Memoria | 
|---|---|---|---|---|---|
| fp32 | 141 MB | GPU, CPU, WebGPU, WASM | referencia | 20,7 runs/s (GPU) | 2.223 MB |
| fp16 | 71 MB | GPU, CPU, WebGPU, WASM | 0,981 | 34,4 runs/s (GPU) | 1.211 MB |
| int16 | 47 MB | NPU, CPU, WebNN, WASM | 0,987 | no medido | no medido |
| q8 | 41 MB | CPU, WASM | 0,964 | 0,44 runs/s | 767 MB |
| q4 | 31 MB | CPU, WASM | 0,923 | 0,58 runs/s | 1.150 MB |

Una ejecución (`run`) corresponde a una llamada de cada componente sobre entradas grabadas. Las celdas vacías indican que el autor no midió esa precisión en sus condiciones específicas.

## Requisitos de hardware

- VRAM estimada: 2.223 MB en `fp32`; 1.211 MB en `fp16`; no medida en `int16`, `q8` (767 MB en proceso) y `q4` (1.150 MB en proceso). El consumo real puede superar estas cifras con lotes mayores o con el pool de memoria por defecto de ONNX Runtime.
- GPU recomendadas: NVIDIA RTX 4070 Ti (12 GB) o superior para `fp32`/`fp16` con CUDA. No hay datos específicos para A100, H100 o RTX 4090, pero por el tamaño de los grafos es previsible que cualquier GPU con 4 GB o más vaya sobrada en `fp16` o `int16`.
- Cabe con holgura en GPU de consumo (RTX 3060 12 GB, RTX 4070 Ti, RTX 4090): el mayor grafo (`fp32`) necesita aproximadamente 2,2 GB.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), `transformers.js` y `onnxruntime-web` 1.30+ (WebGPU/WASM) para navegador. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que son herramientas para modelos de lenguaje.
- Latencia y throughput medidos: 20,7 runs/s en `fp32` GPU, 34,4 runs/s en `fp16` GPU, 0,44 runs/s en `q8` CPU y 0,58 runs/s en `q4` CPU. Los valores en `int16` y las latencias por componente no se han medido.

## Comparativa con modelos similares

| Modelo | Arquitectura | Tamano de pesos | Disponibilidad | Licencia | Precisión documentada |
|---|---|---|---|---|---|
| Younicorn/rf-detr-seg-xxlarge-ONNX | RF-DETR en ONNX | 31-141 MB segun precision | Hugging Face, ONNX Runtime, navegador | Apache 2.0 | fidelidad 0,923-0,987 vs fp32 segun precision |
| Roboflow/rf-detr-seg-xxlarge | RF-DETR original (PyTorch) | no disponible | Hugging Face, PyTorch | Apache 2.0 | no disponible |
| Otros segmentadores ONNX de la misma familia RF-DETR | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con alternativas de detección/segmentación de instancias (YOLO-seg, Mask R-CNN) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Es una conversión de otro modelo: cualquier limitación del `Roboflow/rf-detr-seg-xxlarge` original (sesgos del dataset de entrenamiento, dominios de aplicación) se hereda. No se detalla la composición del dataset original.
- Las precisiones `q4` y `q8` reducen la fidelidad a 0,923 y 0,964 respectivamente frente a `fp32`; conviene validar sobre datos reales antes de usar `q4` en producción.
- El uso en navegador con WebGPU requiere `onnxruntime-web` 1.30 o posterior: con la importación simple de `onnxruntime-web` (proveedor WebGPU antiguo) algunos grafos `fp16` producen salidas incorrectas.
- El repositorio contiene múltiples precisiones y componentes: hay que cargar el grafo correcto y sus pesos externos (`*.onnx_data`) junto a él; no se debe cargar el decodificador fusionado y su par dividido a la vez.
- Las mediciones de velocidad y memoria son puntuales del autor (RTX 4070 Ti, i7-8700K, ONNX Runtime 1.29) y pueden no extrapolarse a otros equipos.
- No hay datos sobre idiomas porque es un modelo de visión; tampoco hay información de sesgos específicos.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base de Roboflow.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/rf-detr-seg-xxlarge-ONNX
- Modelo base: https://huggingface.co/Roboflow/rf-detr-seg-xxlarge
