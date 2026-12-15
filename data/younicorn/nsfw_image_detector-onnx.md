# Younicorn/nsfw_image_detector-ONNX

## Resumen

`Younicorn/nsfw_image_detector-ONNX` es un repositorio de grafos ONNX cuantizados derivados del modelo base `doppeltilde/nsfw_image_detector-ONNX`, un clasificador de imagenes para deteccion de contenido NSFW (not safe for work) basado en arquitectura ViT (Vision Transformer). El autor, Younicorn, publica en un unico repositorio cuatro variantes de precision (`fp16`, `fp8`, `q4` y `yd-q4mf16`) con pesos externos adyacentes en formato `*.onnx_data`, de modo que cualquier runtime de ONNX Runtime (Python, C++, C#, transformers.js) puede cargarlas directamente.

El modelo resuelve la moderacion automatica de imagenes en entornos con restricciones de memoria o latencia, ofreciendo variantes desde 173 MB en `fp16` hasta 52 MB en `q4`, con una fidelidad declarada frente al grafo float32 de referencia entre el 83,33 % y el 84,50 % en la metrica de moderacion nsfw-coco. Su relevancia actual radica en que permite desplegar moderacion visual en GPU de consumo, CPU y WebGPU/WASM sin depender de un servicio externo.

El repositorio tiene 0,6 GB de tamano total, 46 descargas y 0 likes en el momento de la consulta. La model card no proporciona datos de arquitectura detallada, parametros totales ni longitud de contexto; se limita a documentar las precisiones, tamanos, velocidades y consumo de memoria medidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT (Vision Transformer), segun el tag `vit` del repositorio |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de clasificacion de imagen, no de texto) |
| Tipos de cuantizacion | `fp16`, `fp8` (E4M3, W8A8), `q4` (4 bits, computo float32), `yd-q4mf16` (Youni Dynamic, 4,85 bits de media, computo float16) |
| Idiomas soportados | no disponible (modelo de vision, sin salida textual multilingue documentada) |
| Licencia | `other` / `base-model-licence` (heredada del modelo base) |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

Tabla de precisiones publicada en la model card (mediciones en NVIDIA RTX 4070 Ti 12 GB e Intel i7-8700K, ONNX Runtime 1.29):

| Precision | Tamano | Ejecuta en | Calidad (moderation nsfw-coco, %) | Velocidad | Memoria |
|---|---|---|---|---|---|
| `fp16` | 173 MB | GPU, CPU, WebGPU, WASM | 84,33 | 43,5 imagenes/s (GPU) | 627 MB |
| `fp8` | 88 MB | TensorRT, CUDA | 84,50 | 42,0 imagenes/s | 434 MB |
| `q4` | 52 MB | CPU, WASM | 84,33 | 29,4 imagenes/s | 187 MB |
| `yd-q4mf16` | 60 MB | GPU, CPU, WASM | 83,33 | 45,5 imagenes/s (GPU) | 445 MB |

## Arquitectura y entrenamiento

El modelo es un clasificador de imagenes basado en Vision Transformer (ViT), segun el tag `vit` del repositorio. El repositorio de Younicorn no entrena un modelo nuevo: publica grafos ONNX derivados del modelo base `doppeltilde/nsfw_image_detector-ONNX`, con pesos externos en archivos `*.onnx_data` junto a cada grafo. Los grafos float32 son la referencia a partir de la cual se construyen las variantes cuantizadas y no se publican.

No se dispone de informacion sobre el numero de tokens o imagenes de entrenamiento, la composicion del dataset, ni si se aplico RLHF, DPO o tecnicas de ajuste equivalentes. La model card indica que las variantes que perdian calidad o no aportaban ganancia fueron eliminadas y no se listan. La fidelidad de cada precision se mide como similitud coseno de las salidas frente al grafo float32 sobre entradas reales (1 = identico), y la calidad se evalua con la metrica de moderacion `nsfw-coco`.

## Capacidades

- Clasificacion de imagenes para deteccion de contenido NSFW (moderacion de contenido).
- Inferencia en multiples precisiones: `fp16`, `fp8`, `q4` y `yd-q4mf16`, seleccionables segun el compromiso entre tamano, velocidad y calidad.
- Ejecucion en GPU (CUDA, TensorRT), CPU, WebGPU y WASM mediante ONNX Runtime.
- Integracion directa en programas ONNX Runtime en Python, C++, C# y transformers.js.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes, vision generativa, audio ni modo thinking.

## Casos de uso

- Moderacion de imagenes subidas por usuarios en una plataforma: el modelo clasifica cada imagen y permite rechazar o marcar contenido NSFW antes de publicarlo, con la variante `fp16` en GPU a 43,5 imagenes/s o `q4` en CPU a 29,4 imagenes/s.
- Filtrado en el navegador con WebGPU/WASM: la variante `fp16` o `yd-q4mf16` puede ejecutarse en el cliente mediante transformers.js, evitando enviar imagenes a un servidor y reduciendo la exposicion de datos.
- Moderacion en el borde (edge) con recursos limitados: la variante `q4` ocupa 52 MB y 187 MB de memoria, adecuada para dispositivos con poca RAM o CPU sin GPU.
- Procesamiento por lotes offline de un corpus de imagenes: con `fp8` en TensorRT o `fp16` en CUDA se alcanzan 42-43,5 imagenes/s en una RTX 4070 Ti, suficiente para revisar grandes volumenes en pipelines de datos.
- Integracion en servicios C++ o C#: al ser grafos ONNX con pesos externos, se cargan directamente en aplicaciones nativas sin dependencias de Python.
- Servicio de moderacion como componente de un pipeline de contenido generado por IA: clasificar salidas de modelos generativos antes de mostrarlas al usuario final.
- Auditoria de datasets: etiquetar automaticamente imagenes NSFW en conjuntos de datos de entrenamiento o evaluacion para depurar corpus.

## Benchmarks y rendimiento

Los unicos datos de rendimiento publicados son los de la tabla de precisiones de la model card, medidos en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29:

| Precision | Calidad (nsfw-coco, %) | Velocidad | Memoria |
|---|---|---|---|
| `fp16` | 84,33 | 43,5 imagenes/s (GPU) | 627 MB |
| `fp8` | 84,50 | 42,0 imagenes/s | 434 MB |
| `q4` | 84,33 | 29,4 imagenes/s | 187 MB |
| `yd-q4mf16` | 83,33 | 45,5 imagenes/s (GPU) | 445 MB |

La model card aclara que la velocidad y memoria de `fp8` corresponden a su ganancia sobre `fp16` en TensorRT aplicada a la fila de `fp16`. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: entre 187 MB (`q4`) y 627 MB (`fp16`) segun la model card, en carga ligera; un batch mayor o el pool de memoria por defecto de ONNX Runtime consume mas.
- GPU recomendadas: la model card cita como referencia una NVIDIA RTX 4070 Ti (12 GB); `fp8` requiere TensorRT o CUDA, `fp16` funciona en GPU, CPU, WebGPU y WASM, y `q4` en CPU y WASM.
- Cabe en GPU de consumo: si, con margen amplio; las variantes `fp16` y `yd-q4mf16` caben en cualquier GPU consumer con WebGPU o CUDA.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js), TensorRT para `fp8`, WebGPU y WASM para ejecucion en navegador o entornos web.
- Latencia y throughput estimados: 43,5 imagenes/s (`fp16` en GPU), 42,0 imagenes/s (`fp8`), 29,4 imagenes/s (`q4`) y 45,5 imagenes/s (`yd-q4mf16` en GPU), medidos en la RTX 4070 Ti.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. La model card no incluye comparativas frente a otros detectores NSFW (como clasificadores ViT o CNN de moderacion) ni frente a otras variantes del modelo base. Los unicos puntos de comparacion internos son las cuatro precisiones del propio repositorio, recogidas en la tabla de benchmarks.

## Limitaciones y advertencias

- El repositorio esta marcado con `not-for-all-audiences`, por lo que su uso debe limitarse a moderacion y filtrado, no a exhibicion de contenido.
- La licencia es `other` / `base-model-licence` heredada del modelo base `doppeltilde/nsfw_image_detector-ONNX`; las condiciones exactas de uso comercial no estan detalladas en la informacion disponible y deben consultarse en el enlace de licencia del modelo base.
- Riesgo de alucinacion y falsos positivos/negativos en la clasificacion: la calidad declarada en `nsfw-coco` es de 84,33 % (`fp16` y `q4`), 84,50 % (`fp8`) y 83,33 % (`yd-q4mf16`), lo que implica un margen de error no despreciable en produccion.
- La variante `yd-q4mf16` pierde aproximadamente 1 punto de calidad frente a `fp16` (83,33 % frente a 84,33 %).
- No hay informacion sobre sesgos del modelo, composicion del dataset de entrenamiento ni cobertura de idiomas o culturas.
- No se documentan parametros totales, arquitectura interna detallada ni contexto, lo que dificulta estimar el comportamiento fuera de la tarea de moderacion.
- Los grafos float32 de referencia no se publican, por lo que no es posible reproducir la medicion de fidelidad coseno desde este repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Younicorn/nsfw_image_detector-ONNX
- Modelo base: https://huggingface.co/doppeltilde/nsfw_image_detector-ONNX
- Enlace de licencia (modelo base): https://huggingface.co/doppeltilde/nsfw_image_detector-ONNX
