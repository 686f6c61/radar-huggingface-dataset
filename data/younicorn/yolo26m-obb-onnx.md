# Younicorn/yolo26m-obb-ONNX

## Resumen

yolo26m-obb-ONNX es una exportación a formato ONNX del modelo YOLO26m-OBB de Ultralytics, orientado a detección de objetos con cajas delimitadoras orientadas (oriented bounding boxes, OBB). El repositorio, publicado por el usuario Younicorn, reúne en un único espacio los grafos ONNX en distintas precisiones (`fp16` y `fp32`), con los pesos externos adjuntos en ficheros `*.onnx_data`, de modo que cualquier runtime compatible con ONNX Runtime (Python, C++, C#, transformers.js) puede cargarlos directamente.

El modelo no es un modelo de lenguaje sino un detector visual especializado en objetos rotados, lo que lo hace relevante para tareas de visión por computador donde las cajas axis-aligned no son adecuadas, como imágenes aéreas, satelitales o de dron. El autor reporta métricas de fidelidad frente al grafo float32 de referencia y datos de velocidad y memoria medidos sobre una NVIDIA RTX 4070 Ti (12 GB) con ONNX Runtime 1.29. La licencia es AGPL-3.0, heredada del modelo original de Ultralytics.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26m-OBB (detector de objetos con cajas orientadas), exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | fp16 y fp32 (variantes que perdían calidad o no aportaban nada fueron eliminadas) |
| Idiomas soportados | no disponible (modelo de visión) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`); ficheros `onnx/{component}_{precision}.onnx` |

## Arquitectura y entrenamiento

Se trata de un detector YOLO de la familia YOLO26 en su variante `m` (medium) con cabeza OBB, es decir, predice cajas delimitadoras orientadas en lugar de cajas alineadas con los ejes. El repositorio no documenta la arquitectura interna, el número de parámetros ni el proceso de entrenamiento; únicamente indica que los grafos ONNX se derivan del checkpoint `yolo26m-obb.pt` publicado en las releases de Ultralytics.

La innovación principal del repositorio es la organización de las exportaciones: cada precisión se sirve como un grafo ONNX independiente con sus pesos externos al lado, permitiendo cargar directamente la variante deseada en cualquier programa que use ONNX Runtime. El autor señala que las variantes que perdían calidad o no aportaban ganancia fueron descartadas en lugar de listarse.

## Capacidades

- Detección de objetos con cajas delimitadoras orientadas (OBB) sobre imágenes.
- Ejecución en GPU (CUDA), CPU, WebGPU y WASM a través de ONNX Runtime.
- Carga directa desde múltiples lenguajes y entornos: Python, C++, C#, transformers.js.
- Dos precisiones disponibles: `fp16` (pesos y cómputo en float16) y `fp32` (pesos y cómputo en float32, referencia).
- No dispone de generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni capacidades multilingües: es exclusivamente un modelo de visión.
- No se documentan modos especiales como thinking, audio o visión multimodal más allá de la propia detección visual.

## Casos de uso

- Detección de objetos en imágenes aéreas o satelitales: las cajas orientadas permiten ajustar la orientación de vehículos, barcos, aviones o edificios, algo que las cajas axis-aligned no capturan con precisión. El modelo está pensado para este tipo de escenas rotadas.
- Análisis de imágenes de dron para agricultura o inspección: la variante OBB facilita contar y localizar elementos alineados con orientaciones arbitrarias en el terreno.
- Despliegue en navegador o entornos web: al estar en ONNX y soportar WebGPU y WASM, puede integrarse en aplicaciones cliente mediante transformers.js u ONNX Runtime Web sin servidor backend.
- Integración en pipelines de C++ o C#: el formato ONNX con pesos externos se carga directamente en aplicaciones de escritorio o embebidas que usen ONNX Runtime, sin dependencias de Python.
- Procesamiento en CPU en entornos sin GPU: el autor reporta que las precisiones están pensadas también para CPU, con el grafo `fp32` como referencia de fidelidad.
- Prototipado y validación de modelos: el grafo `fp32` publicado sirve como referencia para comparar fidelidad de otras precisiones o de futuras exportaciones.

## Benchmarks y rendimiento

Datos medidos por el autor sobre una NVIDIA RTX 4070 Ti (12 GB) e Intel i7-8700K con ONNX Runtime 1.29 (GPU con CUDA, CPU para las precisiones destinadas a ella). La fidelidad es la similitud coseno de las salidas frente al grafo float32 sobre entradas reales (1 = idéntico). La memoria es la del proceso en carga ligera; un batch mayor o el pool de memoria por defecto de ONNX Runtime consumen más. El tamaño es lo que carga un programa (un decoder fusionado o su par dividido, no ambos).

| Precisión | Tamaño | Ejecuta en | Calidad | Velocidad | Memoria |
|---|---|---|---|---|---|
| `fp16` | 43 MB | GPU, CPU, WebGPU, WASM | visión aerial-obb: fidelidad 99,89 % | 40,3 imágenes/s (GPU) | 385 MB |
| `fp32` | 85 MB | GPU, CPU, WebGPU, WASM | fidelidad a float32: referencia | 44,9 imágenes/s (GPU) | 557 MB |

No se han publicado resultados de benchmarks estándar (mAP, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el autor reporta 385 MB de memoria de proceso para `fp16` y 557 MB para `fp32` en carga ligera; un batch mayor o el pool de memoria por defecto de ONNX Runtime incrementan el consumo.
- GPU recomendadas: el autor midió sobre una NVIDIA RTX 4070 Ti (12 GB); no se especifican otras GPU.
- Cabe en GPU de consumo: sí, con un consumo de memoria muy bajo (cientos de MB), por lo que es viable en cualquier GPU consumer con CUDA.
- Opciones de despliegue: ONNX Runtime en Python, C++, C#, transformers.js, WebGPU y WASM; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de visión).
- Latencia y throughput estimados: 40,3 imágenes/s en GPU para `fp16` y 44,9 imágenes/s en GPU para `fp32`, según las mediciones del autor.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de otros modelos comparables de la misma categoría (detectores OBB en ONNX) ni métricas que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Licencia AGPL-3.0: impone obligaciones de copyleft fuerte; el uso comercial en productos distribuidos o servicios en red puede requerir liberar el código fuente, por lo que conviene revisar la compatibilidad antes de producción.
- No se documentan sesgos conocidos ni riesgos de alucinación (es un detector visual, no un modelo generativo), pero tampoco se describe la composición del dataset de entrenamiento ni su cobertura.
- No se especifican limitaciones de idioma ni de contexto porque no aplican a un modelo de visión; no obstante, no hay información sobre el dominio visual cubierto (tipos de objeto, resoluciones, condiciones de iluminación).
- El repositorio tiene muy poca tracción (44 descargas, 0 likes) y fue creado y actualizado en diciembre de 2026; no hay evidencia de mantenimiento continuado.
- Las métricas de rendimiento provienen de una única configuración de hardware y de una sola medición del autor; no hay validación independiente.
- La memoria reportada corresponde a carga ligera con el pool de memoria por defecto de ONNX Runtime; en producción con batches mayores el consumo será superior.
- El modelo depende del checkpoint `yolo26m-obb.pt` de Ultralytics; cualquier cambio en la licencia o disponibilidad de ese origen afecta a este repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/yolo26m-obb-ONNX
- Checkpoint original: https://github.com/ultralytics/assets/releases/latest/download/yolo26m-obb.pt
- Repositorio de Ultralytics: https://github.com/ultralytics/assets/releases/latest
