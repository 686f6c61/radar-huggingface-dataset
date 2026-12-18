# Younicorn/yolo26l-seg-ONNX

## Resumen

Younicorn/yolo26l-seg-ONNX es un repositorio de grafos ONNX derivados del modelo Ultralytics yolo26l-seg, un modelo de segmentacion de instancias de la familia YOLO en su variante large (l). El autor publica las conversiones a ONNX en dos precisiones (fp32 y fp16) para su uso directo en cualquier runtime compatible con ONNX Runtime, incluyendo entornos de escritorio, servidores y navegador (WebGPU y WASM).

El repositorio resuelve el problema de desplegar un modelo de segmentacion de Ultralytics fuera del ecosistema Python/PyTorch, ofreciendo grafos ONNX con pesos externos que se pueden cargar desde Python, C++, C# o transformers.js. La relevancia actual radica en la portabilidad: el mismo grafo corre en GPU CUDA, CPU y WebGPU/WASM con una fidelidad del 99,84 % respecto al grafo fp32 de referencia en la precision fp16.

El modelo se publica bajo licencia AGPL-3.0, heredada del modelo original de Ultralytics, y ocupa 0,2 GB en el repositorio. No se dispone de informacion sobre arquitectura interna, numero de parametros ni datos de entrenamiento en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO (variante seg, tamano l); detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | fp32 y fp16 (grafo ONNX); no se publican variantes int8 |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo original yolo26l-seg ni su proceso de entrenamiento. Se trata de un modelo de segmentacion de instancias de la familia YOLO en su variante large, convertido a formato ONNX por el autor del repositorio. El repositorio incluye grafos en dos precisiones: fp32 (113 MB, referencia) y fp16 (57 MB, con fidelidad del 99,84 % respecto a fp32 en coco-seg). Los grafos se organizan como `onnx/{component}_{precision}.onnx` con los pesos externos en archivos `*.onnx_data` adyacentes.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO, dado que es un modelo de vision y no un modelo de lenguaje.

## Capacidades

- Segmentacion de instancias en imagenes, con mascaras por objeto.
- Inferencia en GPU (CUDA) y CPU mediante ONNX Runtime.
- Inferencia en navegador mediante WebGPU (requiere onnxruntime-web 1.30 o superior) y WASM.
- Carga directa desde Python, C++, C#, transformers.js y cualquier programa compatible con ONNX Runtime.
- Dos precisiones disponibles: fp32 y fp16.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingues, por tratarse de un modelo de vision.

## Casos de uso

- Segmentacion de objetos en pipelines de vision por computador en produccion: el grafo ONNX se integra en servicios C++ o C# sin dependencia de PyTorch, con latencia de 26,2 imagenes/s en GPU (RTX 4070 Ti) en fp32.
- Procesamiento de imagenes en el navegador: mediante onnxruntime-web 1.30+ con WebGPU o WASM, se puede ejecutar segmentacion en cliente sin enviar imagenes al servidor, util en aplicaciones de privacidad.
- Analisis de imagenes en aplicaciones de escritorio: carga directa del grafo en programas nativos (C++, C#) para tareas de segmentacion offline.
- Automatizacion de control de calidad industrial: segmentacion de piezas o defectos en lineas de produccion, aprovechando la precision fp16 (57 MB) para despliegues con memoria limitada.
- Procesamiento de imagenes medicas o cientificas en entornos con GPU consumer: el modelo cabe en GPUs de 12 GB como la RTX 4070 Ti, con un consumo de memoria de proceso de 623 MB en fp32 y 445 MB en fp16.
- Integracion en aplicaciones web con transformers.js: el grafo ONNX se carga directamente en el navegador para tareas de segmentacion interactiva.

## Benchmarks y rendimiento

| Precision | Tamano | Ejecucion | Calidad | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp32 | 113 MB | GPU, CPU, WebGPU, WASM | referencia (float32) | 26,2 imagenes/s (GPU) | 623 MB |
| fp16 | 57 MB | GPU, CPU, WebGPU, WASM | fidelidad 99,84 % (coco-seg) | 26,5 imagenes/s (GPU) | 445 MB |

Mediciones realizadas en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29. La memoria indicada corresponde al proceso en carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen mas. No se han publicado resultados de benchmarks adicionales (mAP, IoU, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 623 MB de memoria de proceso en fp32 y 445 MB en fp16 en carga ligera (medido en RTX 4070 Ti).
- GPU recomendadas: NVIDIA RTX 4070 Ti (12 GB) como referencia de las mediciones; cualquier GPU con soporte CUDA para ONNX Runtime.
- Cabe en GPU consumer: si, con margen amplio en GPUs de 12 GB o superiores; el consumo medido es inferior a 1 GB.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), onnxruntime-web 1.30+ con WebGPU o WASM, transformers.js.
- Latencia y throughput: 26,2 imagenes/s en fp32 y 26,5 imagenes/s en fp16 en GPU (RTX 4070 Ti). No se proporcionan datos de latencia en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yolo26l-seg-ONNX (este) | no disponible | no aplica | 26,2 img/s (fp32, GPU) | AGPL-3.0 | Hugging Face (ONNX) |
| yolo26l-seg (Ultralytics, .pt) | no disponible | no aplica | no disponible | AGPL-3.0 | Ultralytics assets |
| Otras variantes YOLO seg | no disponible | no aplica | no disponible | variable | no disponible |

No se dispone de datos de benchmarks comparativos con otros modelos de segmentacion en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia AGPL-3.0: impone obligaciones de copyleft para uso en red; es necesario revisar las implicaciones para uso comercial y distribucion.
- No se dispone de informacion sobre sesgos del modelo ni sobre el dataset de entrenamiento.
- Riesgo de alucinacion no aplica directamente (modelo de vision), pero no se documenta la precision de las mascaras mas alla de la fidelidad respecto a fp32.
- Limitaciones de contexto o idioma no aplican (modelo de vision).
- En navegador, la precision fp16 con el proveedor WebGPU antiguo de onnxruntime-web puede dar salidas incorrectas; se requiere onnxruntime-web 1.30 o superior con `executionProviders: ["webgpu"]`.
- El consumo de memoria puede aumentar con lotes mayores o con el pool de memoria por defecto de ONNX Runtime.
- No se publican variantes int8 ni otras cuantizaciones; las variantes que perdian calidad o no aportaban mejoras fueron eliminadas.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/yolo26l-seg-ONNX
- Modelo original (Ultralytics): https://github.com/ultralytics/assets/releases/latest/download/yolo26l-seg.pt
