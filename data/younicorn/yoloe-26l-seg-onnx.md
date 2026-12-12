# Younicorn/yoloe-26l-seg-ONNX

## Resumen

Younicorn/yoloe-26l-seg-ONNX es una distribucion en formato ONNX del modelo YOLOE-26L-Seg de Ultralytics, un modelo de vision por computador que combina deteccion de objetos y segmentacion de instancias en una sola pasada. El repositorio no entrena ni modifica el modelo original: exporta los grafos ONNX en varias precisiones (fp16, q4, q4f16, q8f16) para que cualquier programa compatible con ONNX Runtime pueda cargarlos directamente desde Python, C++, C# o transformers.js.

La relevancia practica del repositorio esta en la cuantizacion: ofrece variantes de 58 MB y 114 MB con una fidelidad respecto al grafo float32 de referencia del 99,74 % al 100,00 % en la metrica coco-seg, medidas sobre una RTX 4070 Ti de 12 GB. Esto permite desplegar segmentacion de instancias en CPU, CUDA o WebGPU con un consumo de VRAM de entre 460 MB y 800 MB, lo que lo hace apto para entornos con recursos limitados.

El modelo subyacente es la variante L (large) de la familia YOLOE-26 con cabeza de segmentacion. La model card no documenta el numero de parametros, la longitud de contexto (no aplica a vision) ni los idiomas; se trata de un modelo puramente visual. La licencia es AGPL-3.0, heredada del modelo original de Ultralytics, lo que condiciona su uso en productos de red.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOE-26L-Seg (deteccion de objetos y segmentacion de instancias), exportada a grafos ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | fp16, q4 (pesos 4 bits, computo float32), q4f16 (pesos 4 bits, computo float16), q8f16 (pesos 8 bits, computo float16) |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX con pesos externos en ficheros `*.onnx_data` |

## Arquitectura y entrenamiento

El modelo base es YOLOE-26L-Seg de Ultralytics, un detector-segmentador de una sola etapa con cabeza de segmentacion de instancias. La model card no aporta detalles sobre la arquitectura interna (backbone, neck, cabeza), el numero de tokens de entrenamiento ni la composicion del dataset; solo indica que el checkpoint de partida es `yoloe-26l-seg.pt` distribuido en las releases de Ultralytics.

El repositorio en si no contiene entrenamiento: es un proceso de exportacion y cuantizacion. Cada componente se publica como `onnx/{component}_{precision}.onnx` con sus pesos externos al lado. Las variantes que perdieron calidad fueron descartadas y no se listan; los grafos float32 son la referencia de la que se derivan las demas y no se publican. La fidelidad se mide como similitud coseno de las salidas respecto al grafo float32 sobre entradas reales.

## Capacidades

- Deteccion de objetos en imagenes (cajas delimitadoras) y segmentacion de instancias (mascaras por objeto).
- Inferencia en CPU, CUDA y WebGPU segun la precision elegida.
- Carga directa desde ONNX Runtime en Python, C++, C# y transformers.js.
- Cuantizacion a 4 y 8 bits con perdida de fidelidad minima (99,74 %-100,00 % en coco-seg).
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision multimodal conversacional, tool calling ni capacidades de agente.
- No soporta multilinguismo: es un modelo puramente visual.

## Casos de uso

- Segmentacion en el navegador: la variante `fp16` o `q4f16` (58 MB) puede ejecutarse con WebGPU mediante transformers.js, permitiendo mascaras de instancias en cliente sin backend.
- Procesamiento en CPU sin GPU: la variante `q4` (114 MB) corre en CPU con ONNX Runtime y 800 MB de VRAM, adecuada para servidores sin acelerador o dispositivos edge.
- Pipelines de vision en produccion con CUDA: `q4f16` o `q8f16` ofrecen 24-26 items/s en una RTX 4070 Ti con 463-723 MB de VRAM, lo que permite multiples instancias por GPU.
- Analisis de imagenes medicas o industriales: la segmentacion de instancias permite aislar regiones de interes por objeto para conteo o medicion.
- Moderacion y analisis de contenido visual: deteccion y segmentacion de objetos en lotes de imagenes subidas por usuarios.
- Automatizacion de anotacion: generar mascaras preetiquetadas para revisar manualmente en herramientas de etiquetado.
- Integracion en aplicaciones .NET o C++: al ser ONNX puro, se carga en aplicaciones de escritorio sin dependencias de Python.

## Benchmarks y rendimiento

Datos publicados en la model card, medidos en una NVIDIA RTX 4070 Ti (12 GB) con ONNX Runtime 1.29:

| Precision | Tamano | Ejecuta en | Calidad (coco-seg) | Velocidad | VRAM |
|---|---|---|---|---|---|
| fp16 | 58 MB | GPU, WebGPU | fidelidad 99,74 % | 26,1 items/s | 460 MB |
| q4 | 114 MB | CPU, CUDA | fidelidad 100,00 % | 26,6 items/s | 800 MB |
| q4f16 | 58 MB | GPU, WebGPU | fidelidad 99,74 % | 25,9 items/s | 723 MB |
| q8f16 | 58 MB | GPU, wasm | fidelidad 99,74 % | 24,1 items/s | 463 MB |

La calidad se expresa como fidelidad al grafo float32 (similitud coseno de salidas sobre entradas reales, 1 = identico). No se publican resultados absolutos de mAP ni de mascaras AP frente a otros modelos.

## Requisitos de hardware

- VRAM estimada: 460 MB (fp16), 463 MB (q8f16), 723 MB (q4f16), 800 MB (q4).
- GPU recomendadas: cualquier GPU con soporte CUDA u ONNX Runtime GPU; las medidas se tomaron en una RTX 4070 Ti de 12 GB.
- Cabe en GPU de consumo: si, con margen amplio; tambien en CPU (variante q4) y en navegador via WebGPU (fp16, q4f16).
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), transformers.js, WebGPU, WebAssembly (wasm para q8f16).
- Rendimiento: 24,1-26,6 items/s en la RTX 4070 Ti segun precision; no se documentan latencias por item ni throughput en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/yoloe-26l-seg-ONNX | no disponible | no aplica | ONNX cuantizado | AGPL-3.0 | Hugging Face |
| YOLOE-26L-Seg (Ultralytics, original) | no disponible | no aplica | PyTorch (.pt) | AGPL-3.0 | Releases de Ultralytics |
| YOLOv8-seg / YOLO11-seg (Ultralytics) | no disponible | no aplica | PyTorch, ONNX | AGPL-3.0 | Ultralytics y Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada; la unica comparacion documentada es la fidelidad de las variantes cuantizadas respecto al grafo float32 del propio modelo.

## Limitaciones y advertencias

- La licencia AGPL-3.0 es copyleft de red: el uso del modelo en un servicio accesible por red puede obligar a liberar el codigo fuente del servicio. Revisar antes de uso comercial.
- No se documentan sesgos del modelo base; al ser un detector entrenado sobre coco-seg, su rendimiento en dominios distintos (medico, industrial, aereo) puede degradarse sin fine-tuning.
- Riesgo de falsos positivos y negativos inherente a la deteccion de objetos; no se publican metricas absolutas de mAP para calibrar el umbral de confianza.
- No se publican los grafos float32 de referencia, solo las variantes cuantizadas; la fidelidad del 99,74 % implica una pequena desviacion respecto al original.
- El repositorio tiene 0 descargas y 0 likes, sin validacion de la comunidad; conviene verificar los pesos antes de usarlos en produccion.
- No hay informacion sobre el numero de parametros, el dataset de entrenamiento ni los idiomas (no aplica), lo que limita la evaluacion previa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/yoloe-26l-seg-ONNX
- Checkpoint original: https://github.com/ultralytics/assets/releases/latest/download/yoloe-26l-seg.pt
- Repositorio de Ultralytics (assets): https://github.com/ultralytics/assets/releases/latest
