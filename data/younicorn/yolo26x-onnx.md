# Younicorn/yolo26x-ONNX

## Resumen

yolo26x-ONNX es un repositorio de grafos ONNX derivados del modelo de deteccion de objetos yolo26x, publicado por el usuario Younicorn en Hugging Face. No se trata de un modelo de lenguaje ni de un transformer generativo, sino de una exportacion optimizada para inferencia de un detector de la familia YOLO (Ultralytics), empaquetada en formato ONNX con pesos externos. El repositorio agrupa distintas precisiones numericas en un unico lugar, con la nomenclatura `onnx/{componente}_{precision}.onnx`.

El interes practico del repositorio reside en que cualquier runtime compatible con ONNX Runtime (Python, C++, C#, transformers.js) puede cargar los grafos directamente, sin depender del framework original de PyTorch. Incluye dos precisiones publicadas: `fp16` (112 MB) y `yd-q8mf16` (59 MB, cuantizacion dinamica de 8,4 bits de media con computo en float16), con metricas de calidad, velocidad y VRAM medidas sobre una NVIDIA RTX 4070 Ti.

La informacion disponible es muy limitada: el repositorio tiene 0 descargas y 0 likes, no declara pipeline ni idiomas, y la model card se centra exclusivamente en las caracteristicas de exportacion. No se aportan datos sobre el entrenamiento del modelo base, su composicion de dataset ni resultados de benchmarks mas alla de la metrica de deteccion sobre coco-val.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector YOLO (yolo26x, Ultralytics); grafo exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no generativo) |
| Tipos de cuantizacion | fp16 (float16); yd-q8mf16 (Youni Dynamic, 8,4 bits de media, computo float16) |
| Idiomas soportados | no disponible (no aplica a un detector) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo subyacente es yolo26x, un detector de objetos de la familia YOLO distribuido por Ultralytics. La arquitectura concreta, el numero de parametros, la composicion del dataset de entrenamiento y el numero de tokens o imagenes vistas no se detallan en la informacion proporcionada. El repositorio no contiene el modelo original en PyTorch, sino su representacion en grafos ONNX generados a partir de `yolo26x.pt`.

La innovacion tecnica documentada es la exportacion multprecision: se publican dos variantes (`fp16` y `yd-q8mf16`) y se indica que las variantes que perdian calidad fueron eliminadas, no listadas. Los grafos float32 son la referencia a partir de la cual se construyen los demas y no se publican. La variante `yd-q8mf16` aplica cuantizacion dinamica de 8,4 bits de media manteniendo el computo en float16, lo que reduce el tamano a 59 MB frente a los 112 MB de `fp16`.

## Capacidades

- Deteccion de objetos sobre imagenes, segun la metrica de deteccion coco-val reportada (f1 76,71 % en fp16).
- Inferencia en GPU y WebGPU para la variante `fp16`.
- Inferencia en GPU, CPU y wasm para `yd-q8mf16`, con WebGPU cuando ningun MatMul opera a 8 bits.
- Carga directa desde cualquier programa ONNX Runtime (Python, C++, C#, transformers.js).
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision multimodal, tool calling ni agentes.

## Casos de uso

- Deteccion de objetos en pipelines de produccion con ONNX Runtime: la variante `fp16` se carga directamente en Python o C++ y ofrece 37,9 items/s sobre RTX 4070 Ti, adecuada para procesamiento por lotes de imagenes.
- Despliegue en navegador: la variante `fp16` soporta WebGPU y `yd-q8mf16` soporta wasm, lo que permite ejecutar deteccion en cliente sin backend dedicado.
- Inferencia en CPU sin GPU: `yd-q8mf16` esta disenada para CPU y wasm, con 59 MB de pesos, util para entornos edge o servidores sin acelerador.
- Sistemas embebidos con memoria limitada: el tamano reducido de `yd-q8mf16` (59 MB) y su VRAM de 715 MB la hacen apta para dispositivos con recursos restringidos.
- Integracion en aplicaciones .NET o C#: al ser ONNX, se carga desde ONNX Runtime para C# sin dependencias de PyTorch.
- Prototipado rapido en notebooks: la carga directa del grafo ONNX evita instalar el stack de Ultralytics y facilita la comparacion de precisiones sobre el mismo conjunto de validacion.

## Benchmarks y rendimiento

Los unicos datos publicados son los de la model card, medidos sobre una NVIDIA RTX 4070 Ti (12 GB) con ONNX Runtime 1.29:

| Precision | Tamano | Calidad | Velocidad | VRAM |
|---|---|---|---|---|
| `fp16` | 112 MB | detection coco-val: f1 76,71 %; agreement 99,91 % | 37,9 items/s | 527 MB |
| `yd-q8mf16` | 59 MB | detection coco-val: f1 76,55 %; agreement 99,10 % | 32,3 items/s | 715 MB |

La metrica "agreement" es la similitud coseno de las salidas frente al grafo float32 sobre entradas reales (1 = identico). No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K ni equivalentes) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 527 MB para `fp16` y 715 MB para `yd-q8mf16` (medidas sobre RTX 4070 Ti).
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA; el autor midio sobre RTX 4070 Ti (12 GB).
- Cabe en GPU de consumo: si, con menos de 1 GB de VRAM en ambas precisiones.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js), con backend CUDA, CPU, wasm o WebGPU segun la precision.
- Latencia y throughput: 37,9 items/s en `fp16` y 32,3 items/s en `yd-q8mf16` sobre RTX 4070 Ti; no se aportan datos de latencia por item.

## Comparativa con modelos similares

No se dispone de datos de otros modelos comparables en la informacion proporcionada (ni parametros, ni contexto, ni rendimiento de alternativas). La unica referencia interna es el modelo base yolo26x en PyTorch, del que este repositorio es una exportacion ONNX.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yolo26x-ONNX (fp16) | no disponible | no aplica | f1 76,71 % en coco-val | AGPL-3.0 | Hugging Face (0 descargas) |
| yolo26x-ONNX (yd-q8mf16) | no disponible | no aplica | f1 76,55 % en coco-val | AGPL-3.0 | Hugging Face (0 descargas) |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no soporta tool calling ni agentes; cualquier uso en esos escenarios seria inadecuado.
- Los grafos float32 de referencia no se publican, por lo que no es posible reproducir la comparacion de fidelidad sin el modelo original.
- La licencia AGPL-3.0 es copyleft fuerte: el uso comercial en servicios en red puede obligar a liberar el codigo fuente derivado; conviene revisar las implicaciones antes de produccion.
- Solo se publican dos precisiones; las variantes descartadas por perdida de calidad no estan disponibles, lo que limita la eleccion segun el compromiso calidad/rendimiento.
- El repositorio tiene 0 descargas y 0 likes y fue creado y actualizado el mismo dia (2026-12-12), sin evidencia de uso o validacion por terceros.
- No se documentan sesgos, riesgos de alucinacion (no aplica a deteccion) ni limitaciones de idioma; la informacion sobre el entrenamiento del modelo base es inexistente en la ficha.
- La variante `yd-q8mf16` solo usa WebGPU cuando ningun MatMul opera a 8 bits, lo que puede degradar el rendimiento en ese backend.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/yolo26x-ONNX
- Modelo base (Ultralytics assets): https://github.com/ultralytics/assets/releases/latest/download/yolo26x.pt
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
