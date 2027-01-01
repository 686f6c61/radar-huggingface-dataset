# Younicorn/yolo26m-sem-ONNX

## Resumen

yolo26m-sem-ONNX es una exportación a formato ONNX del modelo yolo26m-sem de Ultralytics, orientado a segmentación de imágenes (image-segmentation). El repositorio, publicado por el usuario Younicorn, empaqueta en un único espacio los grafos ONNX del modelo en distintas precisiones, junto con los pesos externos (`*.onnx_data`) que los acompañan.

El objetivo es facilitar el despliegue del modelo en cualquier entorno compatible con ONNX Runtime: Python, C++, C#, o el navegador mediante onnxruntime-web (con soporte de WebGPU y WASM a partir de la versión 1.30). El repositorio incluye las variantes `fp32` (referencia) y `fp16`, eliminando aquellas que perdían calidad o no aportaban ventaja.

Es relevante ahora porque permite ejecutar un modelo de segmentación de última generación (familia YOLO26) sin dependencias del ecosistema PyTorch, con fidelidad verificada frente al grafo float32 original (similitud coseno de 0,999 en `fp16`) y con requisitos de memoria moderados (457-567 MB en carga ligera).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal de segmentación de imágenes de la familia YOLO26 (detalles internos no disponibles) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de lenguaje) |
| Tipos de cuantización | fp32, fp16 |
| Idiomas soportados | no disponible |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX (con pesos externos `*.onnx_data`) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna ni el proceso de entrenamiento del modelo original `yolo26m-sem.pt`; únicamente se indica que pertenece a la familia YOLO26 en su variante de segmentación (`sem`). El repositorio se limita a la conversión del modelo a ONNX en dos precisiones: `fp32` (pesos y cómputo en float32, considerada la referencia) y `fp16` (pesos y cómputo en float16).

El proceso de exportación siguió un criterio de selección explícito: se descartaron las variantes que perdían calidad o no aportaban beneficio. La fidelidad se midió como la similitud coseno de las salidas frente al grafo float32 sobre entradas reales, obteniendo 0,999 para `fp16` y una fidelidad del 99,92 % en el conjunto vision coco-sem. No se dispone de información sobre el dataset de entrenamiento, número de tokens o imágenes, ni sobre técnicas de ajuste (RLHF, DPO u otras).

## Capacidades

- Segmentación de imágenes: tarea principal del pipeline (`image-segmentation`).
- Detección semántica de regiones y máscaras por objeto o categoría (según la variante `sem` de YOLO26).
- Inferencia en múltiples entornos mediante ONNX Runtime: Python, C++, C#, y navegador con onnxruntime-web.
- Aceleración por GPU (CUDA), WebGPU y CPU (WASM).
- Ejecución en el navegador con WebGPU y WASM a partir de onnxruntime-web 1.30.
- No se dispone de información sobre soporte de tool calling, agentes, capacidades multilingües ni otras modalidades (visión-lenguaje, audio, etc.).

## Casos de uso

- Segmentación de imágenes en aplicaciones web: cargar el grafo `fp16` (27 MB) con onnxruntime-web 1.30+ y ejecutar la inferencia en el cliente mediante WebGPU, sin servidor backend.
- Procesamiento de vídeo o lotes de imágenes en servidor con GPU: usar `fp32` o `fp16` con CUDA para alcanzar del orden de 50 imágenes/s en una RTX 4070 Ti, adecuado para pipelines de análisis visual en tiempo casi real.
- Sistemas de monitorización industrial: segmentar piezas o superficies en cadenas de inspección con inferencia local en CPU o GPU de gama media, gracias al bajo consumo de memoria en carga ligera (457-567 MB).
- Integración en aplicaciones de escritorio en C++ o C#: cargar los grafos ONNX directamente con ONNX Runtime sin dependencias de Python ni PyTorch.
- Segmentación en dispositivos con recursos limitados: la variante `fp16` con 27 MB y ~457 MB de memoria es viable en equipos consumer con GPU modesta o incluso en CPU.
- Prototipado e investigación reproducible: la publicación del grafo `fp32` de referencia permite validar y comparar implementaciones propias frente a la salida oficial.

## Benchmarks y rendimiento

Datos de rendimiento publicados por el autor, medidos en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29:

| Precisión | Tamaño | Plataformas | Fidelidad frente a fp32 | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp32 | 53 MB | GPU, CPU, WebGPU, WASM | referencia | 49,3 imágenes/s (GPU) | 567 MB |
| fp16 | 27 MB | GPU, CPU, WebGPU, WASM | 0,999 (99,92 % en vision coco-sem) | 52,9 imágenes/s (GPU) | 457 MB |

No se han publicado resultados de benchmarks de precisión (mAP, IoU u otros) del modelo en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: ~567 MB en carga ligera con `fp32`; ~457 MB con `fp16` (proceso completo, no solo el modelo).
- GPU de referencia: NVIDIA RTX 4070 Ti (12 GB) alcanza 49,3 imágenes/s (`fp32`) y 52,9 imágenes/s (`fp16`).
- Cabe holgadamente en GPU consumer: cualquier GPU con al menos 1-2 GB disponibles, incluida RTX 4090, RTX 3060, etc.
- CPU: ejecutable en CPU vía WASM; el autor usó un Intel i7-8700K para las precisiones orientadas a CPU (sin cifras de velocidad publicadas).
- Navegador: WebGPU y WASM con onnxruntime-web 1.30 o superior; importar `onnxruntime-web/webgpu` y crear la sesión con `executionProviders: ["webgpu"]`.
- Despliegue: ONNX Runtime (Python, C++, C#), onnxruntime-web (WebGPU/WASM). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: cifras del autor arriba indicadas; un batch mayor o el pool de memoria por defecto de ONNX Runtime aumenta el consumo.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yolo26m-sem-ONNX | no disponible | no disponible | 49,3-52,9 img/s en RTX 4070 Ti | AGPL-3.0 | Hugging Face (ONNX) |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia AGPL-3.0: impone obligaciones de copyleft fuerte; el uso en productos o servicios en red puede requerir la publicación del código fuente derivado. Revisar implicaciones antes de uso comercial.
- No se dispone de información sobre sesgos del modelo ni sobre el dataset de entrenamiento.
- Riesgo de alucinación no aplicable en el sentido de modelos de lenguaje, pero sí existe riesgo de segmentaciones erróneas en dominios fuera de la distribución de entrenamiento (no cuantificado).
- En el navegador, la importación `onnxruntime-web` antigua mantiene un proveedor WebGPU más antiguo que produce salidas incorrectas con algunos grafos `fp16`; es necesario usar `onnxruntime-web/webgpu` 1.30 o superior.
- Las medidas de memoria corresponden a carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime incrementan el consumo.
- El repositorio contiene pesos externos (`*.onnx_data`) junto a los grafos; deben descargarse ambos para cargar el modelo.
- No se han publicado métricas de calidad (mAP, IoU) en la información disponible, solo fidelidad frente al grafo float32.
- El soporte de idiomas figura como no disponible; el modelo es visual, no lingüístico.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/yolo26m-sem-ONNX
- Modelo original (Ultralytics): https://github.com/ultralytics/assets/releases/latest/download/yolo26m-sem.pt
