# Younicorn/yolo26l-cls-ONNX

## Resumen

yolo26l-cls-ONNX es una conversión a formato ONNX del modelo de clasificación de imágenes yolo26l-cls, publicado por el usuario Younicorn. No se trata de un modelo de lenguaje, sino de un clasificador visual derivado de los assets de Ultralytics, distribuido como grafos ONNX listos para ejecutarse en cualquier runtime compatible con ONNX Runtime (Python, C++, C#, transformers.js). El repositorio agrupa varias precisiones en un mismo espacio, con los pesos externos almacenados junto a cada grafo.

La relevancia de esta ficha es acotada: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, el tamaño declarado es de 0.0 GB y no se publican resultados de benchmarks ni detalles del dataset de entrenamiento original. La model card se limita a describir las precisiones disponibles (`fp16` y `yd-q8mf16`), sus métricas de fidelidad respecto al grafo float32 de referencia y su rendimiento medido en una RTX 4070 Ti.

La licencia es AGPL-3.0, heredada del asset original de Ultralytics, lo que condiciona fuertemente su uso en productos propietarios. No hay información sobre idiomas, pipeline ni parámetros del modelo, por lo que buena parte de las especificaciones habituales quedan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de clasificacion de imagenes derivado de yolo26l-cls) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | `fp16` (float16) y `yd-q8mf16` (Youni Dynamic, 8.4 bits de media, computo float16) |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo original yolo26l-cls ni sobre su proceso de entrenamiento (numero de tokens, composicion del dataset, tecnicas de alineacion). La model card unicamente indica que los grafos ONNX se generan a partir de `yolo26l-cls.pt`, publicado en los assets de Ultralytics, y que los grafos float32 constituyen la referencia a partir de la cual se construyen las demas precisiones (aunque no se publican).

La innovacion tecnica destacable de este repositorio es el esquema de cuantizacion propietario denominado "Youni Dynamic" (`yd-q8mf16`), que aplica 8.4 bits de media con computo en float16 y mantiene una fidelidad del 99.50 % respecto al grafo float32. El repositorio descarta las variantes que perdian calidad en lugar de listarlas, lo que sugiere un proceso de validacion por fidelidad de salida (similitud coseno sobre entradas reales).

## Capacidades

- Clasificacion de imagenes: el modelo devuelve etiquetas de clase para una imagen de entrada, segun el esquema de clasificacion de Ultralytics (evaluado sobre coco-cls en la model card).
- Inferencia en multiples backends: los grafos ONNX son cargables desde Python, C++, C#, transformers.js y cualquier programa basado en ONNX Runtime.
- Ejecucion en GPU, CPU y WebGPU: `fp16` esta pensado para GPU y WebGPU; `yd-q8mf16` cubre GPU, CPU y wasm (con WebGPU cuando no hay MatMul a 8 bits).
- Pesos externos: los grafos usan ficheros `*.onnx_data` adyacentes, lo que permite cargar modelos de mayor tamano sin embeberlos en el `.onnx`.
- No dispone de tool calling, razonamiento multi-paso, capacidades multilingues ni modo thinking: es un clasificador visual, no un modelo generativo de lenguaje.

## Casos de uso

- Clasificacion de imagenes en produccion con ONNX Runtime: el grafo `fp16` (28 MB) se integra en un servicio de inferencia GPU o WebGPU con 290 MB de VRAM, adecuado para etiquetado automatico de imagenes en pipelines existentes.
- Etiquetado en el navegador con transformers.js: la variante `yd-q8mf16` (16 MB) puede ejecutarse en wasm/WebGPU, lo que permite clasificar imagenes en el cliente sin enviar datos a un servidor.
- Preprocesado en pipelines de vision: usar el clasificador como etapa de filtrado o enrutamiento (por ejemplo, descartar imagenes que no pertenecen a las clases de interes) antes de modelos mas costosos.
- Despliegue en CPU sin GPU: `yd-q8mf16` corre en CPU con 283 MB de VRAM y 104.4 items/s medidos en la RTX 4070 Ti, lo que lo hace viable en entornos sin acelerador dedicado.
- Prototipado rapido en C++ o C#: al ser ONNX puro, se puede cargar desde aplicaciones de escritorio con ONNX Runtime sin dependencias de PyTorch.
- Evaluacion comparativa de precisiones: el repositorio permite medir fidelidad y velocidad entre `fp16` y `yd-q8mf16` sobre el mismo modelo base para decidir el compromiso adecuado.

## Benchmarks y rendimiento

Los unicos datos publicados en la model card son mediciones de fidelidad, velocidad y VRAM sobre una NVIDIA RTX 4070 Ti (12 GB) con ONNX Runtime 1.29 y CUDA:

| Precision | Tamano | Ejecuta en | Calidad (coco-cls) | Velocidad | VRAM |
|---|---|---|---|---|---|
| `fp16` | 28 MB | GPU, WebGPU | fidelidad 100.00 % | 41.0 items/s | 290 MB |
| `yd-q8mf16` | 16 MB | GPU, CPU, wasm | fidelidad 99.50 % | 104.4 items/s | 283 MB |

No se han publicado resultados de benchmarks en la informacion disponible (no hay MMLU, HumanEval, GSM8K ni metricas de precision top-1/top-5 sobre coco-cls).

## Requisitos de hardware

- VRAM estimada: 290 MB para `fp16` y 283 MB para `yd-q8mf16`, medidos en RTX 4070 Ti.
- GPU recomendadas: cualquier GPU con soporte CUDA para ONNX Runtime; la medicion de referencia usa una RTX 4070 Ti (12 GB). Para WebGPU, se requiere un navegador con soporte WebGPU.
- Cabe en GPU de consumo: si, con un consumo de VRAM inferior a 300 MB, cabe en practicamente cualquier GPU consumer moderna e incluso en iGPU con WebGPU.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, wasm), transformers.js, y cualquier runtime compatible con ONNX. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un clasificador visual.
- Latencia y throughput: 41.0 items/s para `fp16` y 104.4 items/s para `yd-q8mf16` en RTX 4070 Ti; no se publican latencias por item ni mediciones en otras GPU.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria ni datos de rendimiento de alternativas.

## Limitaciones y advertencias

- Licencia AGPL-3.0: cualquier uso comercial o despliegue en red obliga a liberar el codigo fuente derivado bajo la misma licencia; es una restriccion importante para productos propietarios.
- Repositorio sin traccion: 0 descargas y 0 likes, sin historial de uso ni validacion por parte de la comunidad.
- Sin datos del modelo base: no se publican parametros, arquitectura, dataset de entrenamiento ni metricas de precision top-1/top-5, solo fidelidad respecto al float32.
- Fidelidad, no precision: las cifras de "calidad" miden similitud coseno con el grafo float32, no acierto real sobre coco-cls; un 99.50 % de fidelidad no equivale a un 99.50 % de precision.
- Grafos float32 no publicados: no es posible verificar la referencia contra la que se miden las fidelidades.
- Ambito limitado: es un clasificador de imagenes; no soporta generacion de texto, codigo, tool calling ni agentes.
- Riesgo de sesgo y alucinacion: no documentado en la model card; al derivar de Ultralytics, hereda los sesgos del dataset original, que no se detalla.
- Fecha de creacion futura (2026-12-12): conviene verificar la integridad y procedencia de los ficheros antes de usarlos en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/yolo26l-cls-ONNX
- Asset original del modelo: https://github.com/ultralytics/assets/releases/latest/download/yolo26l-cls.pt
