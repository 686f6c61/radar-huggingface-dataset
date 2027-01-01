# Younicorn/yolo26x-pose-ONNX

## Resumen
`yolo26x-pose-ONNX` es una exportación a ONNX del modelo Ultralytics `yolo26x-pose.pt`, un detector de puntos clave (pose estimation) de la familia YOLO. Lo publica el usuario Younicorn en Hugging Face y su propósito es ofrecer grafos listos para ejecutarse en cualquier runtime compatible con ONNX (Python, C++, C#, ONNX Runtime, `onnxruntime-web` en el navegador con WebGPU o WASM), sin necesidad de depender del stack de PyTorch.

El repositorio incluye dos precisiones (`fp32` y `fp16`) con pesos externos en ficheros `*.onnx_data`, y el autor documenta una fidelidad de salida idéntica (cosine similarity 1.000 para `fp16` frente a `fp32`) medida sobre la misma máquina. Resuelve el problema de desplegar detección de pose en entornos con requisitos de tamaño y memoria ajustados: `fp16` ocupa 117 MB y `fp32` 232 MB, con velocidad medida de ~34–35 imágenes por segundo en una RTX 4070 Ti.

Es relevante ahora como ejemplo de exportación de modelos de visión a formatos portables y porque el autor documenta el proceso de poda de variantes que perdían calidad. La información disponible no detalla arquitectura interna ni número de parámetros; la model card se centra en aspectos de despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO (familia yolo26x-pose, detección de puntos clave); detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | fp32, fp16 (variantes que perdían calidad o no aportaban se eliminaron) |
| Idiomas soportados | no disponible |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`), siguiendo el patrón `onnx/{component}_{precision}.onnx` |

## Arquitectura y entrenamiento
El repositorio contiene grafos ONNX exportados desde `yolo26x-pose.pt`, un modelo de la familia Ultralytics YOLO especializado en pose estimation. La model card no describe la arquitectura interna (número de capas, backbone, mecanismo de detección de keypoints) ni los datos de entrenamiento u originales de `yolo26x-pose.pt`, por lo que estos datos no están disponibles en la información proporcionada.

La contribución técnica del repositorio es la conversión a ONNX con dos precisiones (fp32 y fp16) y la publicación de pesos externos junto a los grafos. El autor indica que las variantes que perdían calidad o no aportaban beneficio fueron retiradas, y que `fp16` alcanza una fidelidad de 1.000 (cosine similarity) respecto al grafo fp32 sobre entradas reales. No se documentan procesos de RLHF, DPO ni otros ajustes.

## Capacidades
- Detección de puntos clave (keypoint detection) sobre imágenes, con salida compatible con el pipeline `keypoint-detection`.
- Ejecución directa en ONNX Runtime (Python, C++, C#, `transformers.js`).
- Ejecución en navegador con `onnxruntime-web` 1.30 o superior mediante WebGPU y WASM.
- Dos precisiones seleccionables según presupuesto de memoria y hardware: `fp32` (232 MB) y `fp16` (117 MB).
- No se documentan capacidades de texto, razonamiento, código, tool calling, agentes ni multilingües.

## Casos de uso
- **Análisis de pose en el navegador**: integrar `onnxruntime-web` con WebGPU para estimar puntos clave en imágenes o vídeo del cliente sin enviar datos a un servidor; `fp16` reduce la descarga a 117 MB.
- **Detección de pose en aplicaciones de escritorio**: usar el grafo `fp32` en un programa C++ o C# con ONNX Runtime para procesar lotes de imágenes en local, aprovechando la velocidad medida (~34 imágenes/s en RTX 4070 Ti).
- **Monitorización de actividad física y ergonomía**: procesar capturas o fotogramas en un pipeline para estimar la postura del usuario, con `fp16` en GPU para reducir memoria.
- **Análisis deportivo y biomecánico**: extraer keypoints de secuencias de vídeo para calcular ángulos articulares y trayectorias, usando `fp32` cuando se priorice máxima fidelidad al grafo de referencia.
- **Automatización de vision por computador en servidores con ONNX Runtime**: desplegar el modelo en entornos que ya ejecutan cargas ONNX (por ejemplo, servicios con runtime ONNX) sin incorporar PyTorch.
- **Prototipado en entornos con recursos limitados**: emplear `fp16` (527 MB de memoria en carga ligera, 117 MB de pesos) en equipos con 12 GB o menos de VRAM o en CPU con las precauciones de rendimiento documentadas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card sí aporta métricas de despliegue del propio autor: velocidad de 34,3 imágenes/s (`fp32`) y 34,8 imágenes/s (`fp16`) en GPU (RTX 4070 Ti con CUDA, ONNX Runtime 1.29, Intel i7-8700K), y fidelidad de 1,000 de `fp16` frente a `fp32`.

## Requisitos de hardware
- **VRAM/memoria**: el autor mide 817 MB de proceso para `fp32` y 527 MB para `fp16` en carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen más.
- **GPU recomendadas**: RTX 4070 Ti (12 GB) es la referencia medida por el autor. No se aportan datos para A100, H100 u otras GPUs.
- **Escritorio**: cabe en GPUs de consumo de gama media-alta (la referencia cabe en 12 GB); también se ejecuta en CPU y en navegador vía WebGPU/WASM.
- **Opciones de despliegue**: ONNX Runtime (Python, C++, C#), `onnxruntime-web` 1.30+ (WebGPU y WASM), `transformers.js`.
- **Latencia y throughput**: ~34,3–34,8 imágenes/s en GPU RTX 4070 Ti según las cifras documentadas. No se publican datos de latencia en CPU.
- **Aviso de WebGPU**: el autor indica que con `onnxruntime-web/webgpu` (1.30+) se usan los proveedores actuales; la importación `onnxruntime-web` clásica mantiene el proveedor WebGPU antiguo, donde algunos grafos `fp16` dan salidas incorrectas. WASM funciona en ambas importaciones.

## Comparativa con modelos similares
No disponible: la información proporcionada no incluye modelos comparables de la misma categoría con parámetros, contexto, licencia o rendimiento medidos.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Younicorn/yolo26x-pose-ONNX` | no disponible | no aplica (visión) | 34,3 img/s (fp32) / 34,8 img/s (fp16) en RTX 4070 Ti | AGPL-3.0 | Hugging Face, 95 descargas, 0 likes |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Licencia AGPL-3.0 heredada de `yolo26x-pose.pt`: implica obligaciones copyleft para uso comercial y distribución de versiones modificadas; debe revisarse antes de producción.
- La model card no documenta sesgos, idiomas ni datos de entrenamiento, por lo que no se pueden evaluar sesgos conocidos.
- Riesgo de alucinación no aplicable en el sentido de texto; sí existe riesgo de detecciones erróneas propias de un detector de keypoints, que no está cuantificado en la información disponible.
- La compatibilidad de `fp16` en WebGPU depende de la versión de `onnxruntime-web`; con la importación clásica algunos grafos `fp16` dan salidas incorrectas.
- El rendimiento solo está medido en una configuración concreta (RTX 4070 Ti, ONNX Runtime 1.29); no se garantizan cifras equivalentes en otros entornos.
- El tamaño del repositorio (0,4 GB) incluye pesos externos `*.onnx_data` que deben descargarse junto a los grafos.
- Producto con tracción mínima (95 descargas, 0 likes) y autor individual; conviene validar la procedencia y el mantenimiento antes de usarlo en producción.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Younicorn/yolo26x-pose-ONNX
- Pesos originales Ultralytics: https://github.com/ultralytics/assets/releases/latest/download/yolo26x-pose.pt
- Repositorio de assets de Ultralytics: https://github.com/ultralytics/assets/releases/latest
