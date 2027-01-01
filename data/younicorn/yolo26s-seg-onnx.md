# Younicorn/yolo26s-seg-ONNX

## Resumen

Yolo26s-seg-ONNX es la exportación a ONNX del modelo de segmentación de instancias `yolo26s-seg.pt` publicado por Ultralytics. El repositorio, mantenido por el usuario Younicorn, empaqueta los grafos ONNX en dos precisiones (`fp32` y `fp16`) junto con sus pesos externos, de modo que cualquier entorno con ONNX Runtime (Python, C++, C#, transformers.js o navegador vía WebGPU/WASM) pueda ejecutar el modelo sin depender de PyTorch ni de la librería Ultralytics.

La familia YOLO26 en su variante `s` (small) y tarea `seg` resuelve segmentación de instancias en imagen: detecta objetos y produce máscaras por instancia en una única pasada. Es relevante ahora porque la exportación ONNX con precisión mixta y soporte WebGPU permite desplegar segmentación en tiempo casi real tanto en GPU de servidor como en cliente (navegador), con un coste de memoria muy contenido (339 MB en fp16 según el autor).

El repositorio ocupa 0,1 GB y no incluye información sobre arquitectura interna, número de parámetros ni contexto; los datos disponibles se limitan a las precisiones, tamaños, velocidad y fidelidad medidas por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26 variante `s`, tarea de segmentación de instancias (no se detalla la arquitectura interna) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no textual) |
| Tipos de cuantizacion | fp32, fp16 |
| Idiomas soportados | no disponible (modelo de imagen) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX (con pesos externos `*.onnx_data`) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura interna, el conjunto de datos de entrenamiento, el número de tokens/imágenes ni el proceso de ajuste (RLHF/DPO no aplica a un modelo de visión). La model card solo indica que los grafos ONNX se generan a partir de `yolo26s-seg.pt`, publicado en los assets de Ultralytics, y que las variantes con pérdida de calidad o sin ganancia fueron eliminadas del repositorio.

La innovación destacable es la publicación conjunta de dos precisiones con pesos externos (`fp32` y `fp16`) y la compatibilidad declarada con ONNX Runtime en GPU (CUDA), CPU y navegador (WebGPU y WASM), con la advertencia de que WebGPU requiere `onnxruntime-web` 1.30 o superior para evitar salidas incorrectas en algunos grafos `fp16`.

## Capacidades

- Segmentación de instancias en imagen (detección + máscara por objeto).
- Inferencia en GPU (CUDA), CPU, WebGPU y WASM mediante ONNX Runtime.
- Ejecución en navegador con `onnxruntime-web` (WebGPU o WASM).
- Carga directa desde Python, C++, C# y transformers.js.
- No se declaran capacidades de texto, tool calling, agentes ni multilingüismo (es un modelo de visión).

## Casos de uso

- Segmentación en el navegador: cargar el grafo `fp16` con `onnxruntime-web` y ejecutar segmentación en cliente sin backend, útil para herramientas de edición de imagen o anotación.
- Preprocesado en pipelines de visión industrial: detectar y segmentar piezas en cinta transportadora usando ONNX Runtime con CUDA, aprovechando los 34,5 img/s medidos en GPU.
- Anotación asistida de datasets: generar máscaras iniciales para revisión humana en flujos de etiquetado.
- Análisis de imagen médica o científica como primer filtro de regiones de interés (con validación posterior).
- Aplicaciones de realidad aumentada o vídeo: segmentación por fotograma en GPU de consumo (RTX 4070 Ti reporta 34 img/s en fp32).
- Despliegue en dispositivos sin PyTorch: integrar el ONNX en servicios C++/C# existentes que ya usan ONNX Runtime.

## Benchmarks y rendimiento

Datos medidos por el autor en una NVIDIA RTX 4070 Ti (12 GB) e Intel i7-8700K con ONNX Runtime 1.29:

| Precision | Tamano | Ejecucion | Fidelidad a fp32 | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp32 | 43 MB | GPU, CPU, WebGPU, WASM | referencia | 34,5 img/s (GPU) | 415 MB |
| fp16 | 22 MB | GPU, CPU, WebGPU, WASM | 1.000 (99,81 % en coco-seg) | 34,0 img/s (GPU) | 339 MB |

No se han publicado resultados de benchmarks estándar (mAP, máscara AP) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el autor reporta 415 MB (fp32) y 339 MB (fp16) de memoria de proceso en carga ligera; con lotes mayores o el pool por defecto de ONNX Runtime aumenta.
- GPU recomendadas: cualquier GPU con soporte CUDA; el autor midió en RTX 4070 Ti (12 GB).
- Cabe en GPU de consumo: sí, con amplio margen (menos de 0,5 GB en carga ligera).
- Despliegue: ONNX Runtime (Python, C++, C#, CUDA, CPU), onnxruntime-web (WebGPU/WASM, versión 1.30+ para WebGPU).
- Latencia/throughput: 34,5 img/s (fp32) y 34,0 img/s (fp16) en RTX 4070 Ti; no se reportan cifras en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Yolo26s-seg-ONNX | no disponible | no aplica | 34,5 img/s (fp32, RTX 4070 Ti), 415 MB | AGPL-3.0 | Hugging Face (ONNX) |
| yolo26s-seg.pt (Ultralytics) | no disponible | no aplica | no disponible | AGPL-3.0 | Assets de Ultralytics |
| Otros modelos YOLO-seg exportados a ONNX | no disponible | no aplica | no disponible | variable (AGPL-3.0 en Ultralytics) | Hugging Face |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Licencia AGPL-3.0: impone obligaciones de copyleft y de publicación de código fuente en servicios en red; revisar antes de uso comercial cerrado.
- No se publican métricas de precisión (mAP) ni composición del dataset; el rendimiento real en dominios distintos de COCO es desconocido.
- Riesgo de alucinación entendido como falsos positivos/negativos en detección y máscaras imprecisas en objetos ocluidos o pequeños.
- En navegador, algunos grafos `fp16` dan salidas incorrectas con la versión antigua del proveedor WebGPU de `onnxruntime-web`; es obligatorio usar 1.30+ y el import `onnxruntime-web/webgpu`.
- La memoria reportada corresponde a carga ligera; lotes grandes o el pool por defecto de ONNX Runtime incrementan el consumo.
- No hay información sobre sesgos, idiomas ni uso fuera de visión por computador.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/yolo26s-seg-ONNX
- Pesos originales Ultralytics: https://github.com/ultralytics/assets/releases/latest/download/yolo26s-seg.pt
- ONNX Runtime Web: https://www.npmjs.com/package/onnxruntime-web
- Repositorio Ultralytics: https://github.com/ultralytics/ultralytics
