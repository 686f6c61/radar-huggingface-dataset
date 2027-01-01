# Younicorn/yolo26s-obb-ONNX

## Resumen

`yolo26s-obb-ONNX` es la exportación a ONNX del modelo `yolo26s-obb.pt` de Ultralytics, un detector de objetos en su variante OBB (oriented bounding boxes, cajas delimitadoras orientadas) optimizado para imágenes aéreas o de satélite donde los objetos aparecen rotados. Lo publica el usuario Younicorn en Hugging Face como un repositorio con los grafos ONNX en distintas precisiones, listos para cargarse desde cualquier runtime compatible: ONNX Runtime en Python, C++, C#, o en navegador vía ONNX Runtime Web (WebGPU/WASM).

El aporte principal del repositorio no es un modelo entrenado desde cero, sino un paquete de conversión y optimización: incluye el grafo de referencia `fp32` (40 MB) y su versión `fp16` (20 MB), con pesos externos adyacentes (`*.onnx_data`). Las precisiones que perdían calidad o no aportaban ventaja fueron eliminadas y no figuran en la tabla. Es relevante para desarrolladores que quieran desplegar detección con cajas orientadas sin depender de PyTorch, por ejemplo en pipelines de visión aérea, edge computing o aplicaciones web.

El modelo base `yolo26s-obb` corresponde a la familia YOLO26 de Ultralytics en su variante "small" para OBB. Toda la información disponible sobre arquitectura y parámetros procede del nombre y de la model card, que no detalla capas ni número de parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO (familia YOLO26, variante OBB para cajas orientadas); arquitectura interna no detallada en la model card |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de visión, sin contexto textual) |
| Tipos de cuantizacion | fp32 y fp16 (precisión de pesos y cómputo); otras precisiones no listadas |
| Idiomas soportados | no disponible (modelo de visión) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX (`onnx/{component}_{precision}.onnx` con pesos externos `*.onnx_data`) |

## Arquitectura y entrenamiento

El repositorio contiene la exportación ONNX del checkpoint `yolo26s-obb.pt` de Ultralytics (variante "s" — small — de la familia YOLO26 con cabeza OBB). La model card no describe la arquitectura interna ni los datos de entrenamiento: no se indica número de tokens ni imágenes, composición del dataset, ni si hubo etapas de alineamiento o refuerzo. La particularidad técnica de esta variante OBB es que predice cajas delimitadoras rotadas (oriented bounding boxes) en lugar de cajas alineadas a los ejes, algo adecuado para detección de objetos en imágenes aéreas o de satélite.

La información técnica concreta disponible se refiere al proceso de exportación a ONNX: los grafos se generan con pesos externos separados y se validan mediante similitud coseno frente al grafo `fp32` tomado como referencia. La versión `fp16` alcanza una fidelidad de 1.000 (100,00 %) respecto a `fp32` sobre entradas reales. Las precisiones que perdían calidad o no aportaban ninguna ventaja fueron eliminadas del repositorio. Para navegador, WebGPU requiere `onnxruntime-web` 1.30 o posterior con el proveedor WebGPU nuevo (importando `onnxruntime-web/webgpu`); el import antiguo de `onnxruntime-web` puede producir salidas incorrectas con algunos grafos `fp16`.

## Capacidades

- Detección de objetos con cajas delimitadoras orientadas (OBB) en imágenes, orientada a escenarios aéreos y de satélite donde los objetos aparecen rotados.
- Inferencia en GPU (CUDA), CPU, y navegador (WebGPU y WASM) mediante ONNX Runtime.
- Carga directa desde múltiples lenguajes y runtimes: Python, C++, C#, transformers.js, ONNX Runtime Web.
- Ejecución con pesos en fp32 y fp16; la fp16 es prácticamente idéntica a la fp32 en fidelidad (similitud coseno 1.000).
- No se documentan capacidades de generación de texto, razonamiento, código, tool calling, agentes ni capacidades multilingües: es exclusivamente un modelo de visión para detección.

## Casos de uso

- Detección de aeronaves en imágenes de satélite: las cajas orientadas permiten delimitar aviones con cualquier rumbo en pistas, algo que las cajas alineadas a ejes no capturan bien; el modelo puede integrarse en un pipeline de análisis de imágenes ópticas con ONNX Runtime en GPU.
- Inventario de vehículos en estacionamientos y vías: la variante OBB encaja mejor con coches y camiones que no están alineados con los ejes de la imagen; útil en procesado por lotes de ortofotografías.
- Inspección aérea de infraestructura: detección de paneles solares, naves industriales o torres con orientación arbitraria; el despliegue en CPU o GPU con ONNX elimina la dependencia de PyTorch.
- Análisis de imágenes dron en tiempo casi real: el throughput medido en GPU (45,5 img/s en fp32, 41,3 img/s en fp16 sobre una RTX 4070 Ti) permite procesar vídeo o secuencias de captura con un modelo de 20–40 MB.
- Despliegue web sin servidor: con WebGPU y `onnxruntime-web` 1.30+ se puede ejecutar la detección directamente en el navegador, útil para visores de mapas o aplicaciones de anotación que quieran previsualizar detecciones localmente.
- Integración en aplicaciones de escritorio C++/C#: los grafos ONNX se cargan en Windows o Linux mediante ONNX Runtime nativo; con fp16 el consumo ronda los 297 MB por proceso, lo que facilita su inclusión en herramientas de escritorio.
- Prototipado de sistemas de detección con cajas rotadas antes de entrenar un modelo propio: el grafo `fp32` publicado como referencia permite validar pipelines de preprocesado y postprocesado sin partir del `.pt`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye únicamente métricas de exportación medidas en una NVIDIA RTX 4070 Ti (12 GB) con un Intel i7-8700K y ONNX Runtime 1.29:

| Precisión | Tamaño | Ejecución | Fidelidad a fp32 | Velocidad (GPU) | Memoria |
|---|---|---|---|---|---|
| `fp32` | 40 MB | GPU, CPU, WebGPU, WASM | referencia | 45,5 imágenes/s | 381 MB |
| `fp16` | 20 MB | GPU, CPU, WebGPU, WASM | 1,000 (100,00 %) | 41,3 imágenes/s | 297 MB |

No se proporcionan resultados de precisión (mAP, mAP50, mAP50-95) sobre conjuntos como DOTA u otros datasets habituales en detección aérea.

## Requisitos de hardware

- VRAM estimada: no se publica consumo de VRAM como tal, sino memoria total del proceso, 381 MB en fp32 y 297 MB en fp16 (a carga ligera; con lotes mayores o el pool por defecto de ONNX Runtime, el consumo aumenta).
- GPU probadas por el autor: NVIDIA RTX 4070 Ti (12 GB) con CUDA, ONNX Runtime 1.29.
- Cabe en GPU consumer: sí; por ese consumo de memoria (menos de 0,4 GB por proceso) es compatible con cualquier GPU con al menos ~1 GB de VRAM libre, incluidas RTX 30/40 de gama baja, y en numerosos casos en CPU.
- CPU: medido sobre Intel i7-8700K, aunque la model card no detalla cifras de velocidad en CPU.
- Navegador: WebGPU requiere `onnxruntime-web` 1.30 o posterior; WASM funciona en ambos imports.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, etc.), ONNX Runtime Web (WebGPU/WASM) con `onnxruntime-web`, transformers.js; no se documenta soporte específico en vLLM, llama.cpp, Ollama ni TGI (son runtimes de LLM, no aplicables aquí).
- Latencia y throughput: 45,5 imágenes/s en fp32 y 41,3 imágenes/s en fp16 en la RTX 4070 Ti; no se aportan latencias en CPU ni en navegador.

## Comparativa con modelos similares

| Modelo | Tipo | Licencia | Formato | Tamaño | Observaciones |
|---|---|---|---|---|---|
| `yolo26s-obb-ONNX` | Detección OBB | AGPL-3.0 | ONNX | 40 MB (fp32) / 20 MB (fp16) | Este modelo; fuentes Ultralytics YOLO26s-OBB; 45,5 img/s en RTX 4070 Ti (fp32) |
| `yolo26s-obb.pt` (Ultralytics) | Detección OBB | AGPL-3.0 | PyTorch | no disponible | Checkpoint original en PyTorch del que deriva esta exportación |
| Otros YOLO OBB de Ultralytics (variantes "n", "l", "x") | Detección OBB | AGPL-3.0 | PyTorch / ONNX | no disponible | No se han aportado cifras concretas en la información disponible |

No se dispone de datos de rendimiento ni de parámetros de los modelos comparables en la información proporcionada, más allá de la familia de origen.

## Limitaciones y advertencias

- No se han publicado métricas de precisión del detector (mAP u otras) en la información disponible; no es posible evaluar su calidad para una tarea concreta sin medirla.
- Solo se ofrecen dos precisiones (fp32 y fp16). No hay cuantizaciones int8 u otras, lo que limita las opciones de despliegue en hardware muy restringido.
- La model card no detalla datos de entrenamiento, sesgos, ni dominios de aplicación; no hay indicación de qué datasets cubre o deja de cubrir.
- Uso comercial sujeto a AGPL-3.0: implica obligaciones de copyleft sobre la obra derivada y, según la interpretación aplicable, sobre el servicio en red que la distribuya. Ultralytics suele ofrecer licencia comercial alternativa, pero la ficha corresponde a la versión AGPL-3.0.
- En navegador, la ruta WebGPU antigua (import `onnxruntime-web` sin `/webgpu`) puede derivar en salidas incorrectas con algunos grafos fp16; es necesario `onnxruntime-web` 1.30+ y el import específico.
- La medición de memoria corresponde a un proceso a carga ligera; el pool por defecto de ONNX Runtime o lotes grandes aumentan el consumo.
- `fp32` y `fp16` se miden con precisiones de pesos y cómputo; la fidelidad coseno 1.000 no garantiza equivalencia funcional exacta respecto a la salida PyTorch original (`yolo26s-obb.pt`), solo respecto al grafo ONNX `fp32` publicado.
- No consta ninguna garantía de actualización del repositorio ni que el autor mantenga versiones futuras del export.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Younicorn/yolo26s-obb-ONNX
- Checkpoint original Ultralytics YOLO26s-OBB: https://github.com/ultralytics/assets/releases/latest/download/yolo26s-obb.pt
- Repositorio Ultralytics (licencia del modelo base): https://github.com/ultralytics
- ONNX Runtime: https://onnxruntime.ai/
- ONNX Runtime Web (WebGPU): paquete `onnxruntime-web/webgpu` (versión 1.30 o superior)
