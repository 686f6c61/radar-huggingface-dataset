# Younicorn/yolo26s-seg-ONNX

## Resumen

yolo26s-seg-ONNX es un paquete de grafos ONNX exportados del modelo YOLO26s-seg de Ultralytics, una red de segmentacion de instancias de la familia YOLO (variante "s" de tamano pequeno-medio). Lo publica el usuario Younicorn en Hugging Face y su proposito es ofrecer el modelo en formatos ONNX listos para cargar desde cualquier runtime compatible (Python, C++, C#, transformers.js, WebGPU, WASM), sin depender del ecosistema PyTorch.

El repositorio agrupa varias precisiones en un unico lugar, con los pesos externos junto a cada grafo (`*.onnx_data`), e incluye el grafo float32 de referencia ademas de la variante float16. El modelo original esta bajo licencia AGPL-3.0, heredada del asset de Ultralytics del que se exporta. Es relevante para desarrolladores que necesitan desplegar segmentacion de instancias en entornos ligeros o multiplataforma con ONNX Runtime, con un peso de repositorio de unos 0,1 GB.

No se dispone de informacion sobre el pipeline declarado, los idiomas soportados ni la arquitectura interna detallada mas alla de lo indicado en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red YOLO de segmentacion de instancias (YOLO26s-seg), exportada a ONNX; detalles internos de capas no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | fp16 y fp32 (variantes que perdian calidad o no aportaban se eliminaron) |
| Idiomas soportados | no disponible |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

Se trata de la exportacion a ONNX del modelo `yolo26s-seg.pt` publicado en los assets de Ultralytics, una red de segmentacion de instancias de la familia YOLO en su variante de tamano "s". El repositorio no documenta la arquitectura interna (backbone, neck, cabezas), el numero de parametros ni los datos de entrenamiento; unicamente indica que los grafos se generan a partir del asset oficial y que cada componente se distribuye en su propia precision.

La model card describe dos precisiones: `fp16` (pesos y computo en float16) y `fp32` (pesos y computo en float32, referencia). La fidelidad se mide como similitud coseno de las salidas frente al grafo float32 sobre entradas reales; para `fp16` se reporta un 99,81 % de fidelidad en `vision coco-seg`. No se mencionan tecnicas de entrenamiento, RLHF, DPO ni innovaciones de decodificacion.

## Capacidades

- Segmentacion de instancias sobre imagenes: el modelo produce mascaras por instancia ademas de las detecciones, segun su naturaleza YOLO-seg.
- Inferencia en multiples precisiones (fp16 y fp32) con pesos externos adjuntos.
- Ejecucion en GPU y CPU mediante ONNX Runtime, ademas de WebGPU y WASM para entornos web.
- Carga directa desde cualquier programa ONNX Runtime (Python, C++, C#, transformers.js).
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni multilingues, dado que es un modelo de vision.

## Casos de uso

- Deteccion y segmentacion de objetos en pipelines de vision por computador: el modelo puede integrarse en aplicaciones ONNX Runtime para segmentar instancias en imagenes, aprovechando que los grafos se cargan directamente sin PyTorch.
- Despliegue en navegador: al soportar WebGPU y WASM, puede ejecutarse en aplicaciones web del lado del cliente para tareas de segmentacion en tiempo real sin backend dedicado.
- Procesamiento en CPU de bajo coste: la variante fp16 y la fp32 funcionan en CPU, adecuadas para entornos sin GPU donde se requiere segmentacion ocasional.
- Integracion en aplicaciones de escritorio en C++ o C#: los grafos ONNX se cargan desde estos lenguajes mediante ONNX Runtime, facilitando su inclusion en software nativo.
- Prototipado rapido en Python con ONNX Runtime: util para validar segmentacion sobre conjuntos COCO-seg antes de integrar en produccion.
- Sistemas embebidos o edge con GPU limitada: el tamano de 22 MB en fp16 y el consumo de 339 MB de memoria del proceso lo hacen viable en equipos con 12 GB o menos, como la RTX 4070 Ti usada en las mediciones.

## Benchmarks y rendimiento

La model card reporta mediciones de fidelidad, velocidad y memoria en una NVIDIA RTX 4070 Ti (12 GB) con un Intel i7-8700K y ONNX Runtime 1.29:

| Precision | Tamano | Ejecucion | Calidad | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 22 MB | GPU, CPU, WebGPU, WASM | vision coco-seg: fidelidad 99,81 % | 34,0 imagenes/s (GPU) | 339 MB |
| fp32 | 43 MB | GPU, CPU, WebGPU, WASM | fidelidad a float32: referencia | 34,5 imagenes/s (GPU) | 415 MB |

No se han publicado resultados de benchmarks estandar (mAP, mIoU) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no se reporta VRAM especifica; la memoria del proceso medida es de 339 MB (fp16) y 415 MB (fp32) en carga ligera, con la advertencia de que lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen mas.
- GPU recomendadas: las mediciones se hicieron en una NVIDIA RTX 4070 Ti (12 GB); no se especifican otras GPU.
- Cabe en GPU de consumo: si, dado el bajo consumo de memoria del proceso (339-415 MB); no se detallan modelos concretos mas alla de la RTX 4070 Ti.
- Opciones de despliegue: ONNX Runtime en Python, C++, C#, transformers.js, WebGPU y WASM.
- Latencia y throughput: 34,0 imagenes/s (fp16, GPU) y 34,5 imagenes/s (fp32, GPU) en la RTX 4070 Ti; no se reportan latencias ni throughput en CPU.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencia estructural, el propio repositorio incluye dos variantes del mismo modelo (fp16 y fp32) con los datos de la tabla de benchmarks anterior; no se han encontrado comparativas con otras familias de segmentacion en la model card.

## Limitaciones y advertencias

- Licencia AGPL-3.0: impone obligaciones de copyleft para uso en red y distribucion; debe revisarse antes de uso comercial o en productos propietarios.
- No se documentan sesgos conocidos ni riesgos de alucinacion, pero al ser un modelo de vision entrenado sobre datos no especificados, su rendimiento depende de la distribucion de las imagenes de entrada.
- No se indica el conjunto de datos de entrenamiento ni el dominio cubierto, por lo que la generalizacion fuera de COCO-seg no esta garantizada.
- Las mediciones de velocidad y memoria corresponden a un unico hardware (RTX 4070 Ti, i7-8700K) y a ONNX Runtime 1.29; otros entornos pueden variar.
- La memoria reportada es en carga ligera; lotes mayores o configuraciones por defecto de ONNX Runtime consumen mas.
- No se documentan idiomas ni capacidades fuera de la segmentacion de instancias.
- No se indica el pipeline ni la tarea declarada en Hugging Face, lo que puede complicar la integracion automatica con herramientas del ecosistema.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/yolo26s-seg-ONNX
- Asset original de Ultralytics: https://github.com/ultralytics/assets/releases/latest/download/yolo26s-seg.pt
