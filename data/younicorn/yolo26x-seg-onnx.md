# Younicorn/yolo26x-seg-ONNX

## Resumen

Yolo26x-seg-ONNX es un repositorio de grafos ONNX derivados del modelo de segmentacion de instancias yolo26x-seg de Ultralytics, publicado por el usuario Younicorn. Su proposito es ofrecer los pesos de ese modelo en formatos directamente consumibles por ONNX Runtime en cualquier lenguaje (Python, C++, C#, transformers.js) o en navegador mediante onnxruntime-web, sin necesidad de convertir manualmente el checkpoint original.

El repositorio incluye todas las precisiones utiles del modelo en un unico lugar, organizadas como `onnx/{componente}_{precision}.onnx` con los pesos externos adyacentes (`*.onnx_data`): una version `fp32` de referencia (252 MB) y una version `fp16` (127 MB), esta ultima con una fidelidad del 99,86 % respecto al grafo float32 en la metrica coco-seg.

Es relevante ahora porque la version ONNX elimina la dependencia del framework de entrenamiento original y permite desplegar un modelo de segmentacion de alta precision en entornos heterogeneos, desde servidores CUDA hasta navegadores con WebGPU o WASM, con una huella de memoria inferior al gigabyte en carga ligera.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada de yolo26x-seg de Ultralytics) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | fp32, fp16 |
| Idiomas soportados | no aplica (segmentacion de imagenes) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |
| Tamano del repositorio | 0,4 GB |
| Pipeline | image-segmentation |
| Biblioteca | onnx |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura interna ni el proceso de entrenamiento; se limita a publicar los grafos ONNX generados a partir del checkpoint `yolo26x-seg.pt` distribuido por Ultralytics. La model card indica que las variantes que perdian calidad o no aportaban mejoria fueron eliminadas, y que solo se conservan `fp32` (referencia) y `fp16`, ademas de los componentes que componen el grafo.

La innovacion principal del repositorio es de empaquetado y despliegue: cada grafo se acompaña de sus pesos externos (`*.onnx_data`) y se ofrece el decodificador fusionado o su par separado (no ambos). La model card advierte que, en navegador, WebGPU y WASM requieren onnxruntime-web 1.30 o superior, y que la importacion simple `onnxruntime-web` conserva el proveedor WebGPU antiguo, que produce salidas incorrectas con algunos grafos `fp16`.

## Capacidades

- Segmentacion de imagenes (instancias/objetos) mediante grafos ONNX.
- Inferencia en GPU (CUDA), CPU, WebGPU y WASM con ONNX Runtime.
- Ejecucion multiplataforma con cualquier programa ONNX Runtime (Python, C++, C#, transformers.js).
- Compatibilidad con navegador via onnxruntime-web.
- Precision configurable: `fp32` como referencia y `fp16` con fidelidad del 99,86 % respecto a `fp32` en coco-seg.
- No disponible: tool calling, agentes, capacidades multilingues o modo de razonamiento (no son propias de un modelo de vision).

## Casos de uso

- Segmentacion de objetos en pipelines de vision por computador en produccion: al ser un grafo ONNX, se integra directamente en servicios C++, C# o Python con ONNX Runtime sin depender del framework de entrenamiento.
- Inferencia en navegador con WebGPU: el grafo `fp16` (127 MB) permite ejecutar segmentacion del lado cliente con onnxruntime-web 1.30+, reduciendo coste de servidor.
- Despliegue en CPU para entornos sin GPU: la version `fp32` corre tambien en CPU y WASM, adecuada para aplicaciones de escritorio o edge.
- Procesamiento por lotes en servidor GPU: `fp32` alcanza 24,5 imagenes/s en una RTX 4070 Ti (12 GB) con CUDA.
- Aplicaciones de bajo consumo de memoria: `fp16` ocupa 617 MB en carga ligera y `fp32` 935 MB, permitiendo despliegues en maquinas de 12 GB junto a otros procesos.
- Prototipado rapido en herramientas web y demos: al cargar en transformers.js o onnxruntime-web, se pueden construir demos interactivas de segmentacion sin backend propio.
- Evaluacion comparativa de precisiones: el repositorio incluye la metrica de fidelidad para decidir entre `fp16` y `fp32` segun tolerancia a perdida de calidad.

## Benchmarks y rendimiento

Datos medidos en una NVIDIA RTX 4070 Ti (12 GB) e Intel i7-8700K con ONNX Runtime 1.29 (CUDA en GPU, CPU para las precisiones disenadas para ella):

| Precision | Tamano | Ejecuta en | Fidelidad a fp32 | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp32 | 252 MB | GPU, CPU, WebGPU, WASM | referencia | 24,5 imagenes/s (GPU) | 935 MB |
| fp16 | 127 MB | GPU, CPU, WebGPU, WASM | 1.000 (99,86 % en coco-seg) | 27,3 imagenes/s (GPU) | 617 MB |

Nota de la model card: los campos de velocidad o memoria vacios no se midieron en las condiciones propias de esa precision; la memoria corresponde a carga ligera y aumenta con lotes mayores o con el pool de memoria por defecto de ONNX Runtime.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como VRAM de GPU; la model card reporta memoria de proceso en carga ligera: 935 MB (`fp32`) y 617 MB (`fp16`).
- GPU recomendadas: NVIDIA RTX 4070 Ti (12 GB) es la plataforma de medida; cualquier GPU con CUDA y al menos ~1 GB libre para el proceso es suficiente segun los datos de memoria.
- Ejecucion en consumer GPU: si, cabe con holgura en GPUs consumer de 8-12 GB (la medida es 935 MB y 617 MB).
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js), onnxruntime-web (WebGPU y WASM, version 1.30+), proveedor CUDA en GPU.
- Latencia y throughput estimados: 24,5 imagenes/s en GPU con `fp32` y 27,3 imagenes/s con `fp16` (RTX 4070 Ti, ONNX Runtime 1.29); latencia por imagen no reportada explicitamente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yolo26x-seg (Ultralytics) | no disponible | no aplica | no disponible | AGPL-3.0 | checkpoint `.pt` en releases de Ultralytics |
| Younicorn/yolo26x-seg-ONNX (`fp16`) | no disponible | no aplica | 27,3 img/s, 617 MB, fidelidad 99,86 % a fp32 | AGPL-3.0 | Hugging Face, 96 descargas |
| Younicorn/yolo26x-seg-ONNX (`fp32`) | no disponible | no aplica | 24,5 img/s, 935 MB | AGPL-3.0 | Hugging Face |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia AGPL-3.0: restringe el uso comercial en servicios en red sin publicar el codigo fuente; cualquier producto propietario debe revisar implicaciones legales antes de desplegar.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no aplica de forma directa; en segmentacion el riesgo es de falsos positivos/negativos segun el dominio de entrenamiento (no reportado).
- Limitaciones de contexto o idioma: no aplica (modelo de vision); no se documentan dominios de imagen cubiertos.
- Caveat importante en navegador: la importacion simple `onnxruntime-web` produce salidas incorrectas con algunos grafos `fp16` en WebGPU; es obligatorio usar `onnxruntime-web/webgpu` 1.30 o superior para WebGPU.
- La memoria reportada es en carga ligera; lotes mayores o el pool por defecto de ONNX Runtime incrementan el consumo.
- No se documentan parametros totales, resolucion de entrada, ni datos de entrenamiento del modelo base; cualquier evaluacion de calidad debe hacerse sobre los propios pesos.
- El repositorio tiene 96 descargas y 0 likes; es un empaquetado de terceros, no la publicacion oficial del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/yolo26x-seg-ONNX
- Checkpoint base yolo26x-seg (Ultralytics): https://github.com/ultralytics/assets/releases/latest/download/yolo26x-seg.pt
