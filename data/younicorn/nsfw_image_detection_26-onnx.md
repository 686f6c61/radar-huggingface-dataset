# Younicorn/nsfw_image_detection_26-ONNX

## Resumen

`nsfw_image_detection_26-ONNX` es una distribucion en formato ONNX del modelo de clasificacion de imagenes `Falconsai/nsfw_image_detection_26`, publicada por el usuario Younicorn. No se trata de un modelo nuevo entrenado desde cero, sino de una conversion del modelo base a grafos ONNX en multiples precisiones, pensada para que cualquier runtime de ONNX Runtime (Python, C++, C#, transformers.js) pueda cargar los pesos directamente sin depender de PyTorch ni de la libreria transformers.

El repositorio empaqueta doce variantes de cuantizacion en un unico lugar, con nombres del tipo `onnx/{component}_{precision}.onnx` y pesos externos adjuntos (`*.onnx_data`). Las precisiones cubren desde fp16 (172 MB) hasta variantes de 4 bits (49-63 MB), incluyendo esquemas propietarios "Youni Dynamic" con medias de 4,5 a 9,0 bits. Segun la model card, todas las variantes publicadas mantienen una fidelidad de 1.000 (similitud coseno) respecto al grafo float32 de referencia en entradas reales.

La relevancia practica esta en el despliegue: el modelo base es un clasificador de contenido NSFW basado en arquitectura ViT, y esta version ONNX permite integrarlo en pipelines de moderacion en produccion con un footprint de entre 49 y 172 MB, ejecutable en CPU, GPU, NPU o WebGPU. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y esta marcado como `not-for-all-audiences`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT), heredada del modelo base; grafos ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, int16, int8, q4, q4f16, q8, q8f16, yd-q4mf16, yd-q4sf16, yd-q4xf16, yd-q8mf16, yd-q8xf16 |
| Idiomas soportados | no disponible (clasificador de imagenes; los idiomas no aplican) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo base `Falconsai/nsfw_image_detection_26` es un clasificador de imagenes de tipo ViT (Vision Transformer) orientado a la deteccion de contenido no apto para todo publico. Esta distribucion no reentrena ni modifica el modelo: genera grafos ONNX a partir de los pesos originales en float32 (no publicados) y aplica distintos esquemas de cuantizacion estatica y dinamica. Los detalles de entrenamiento del modelo base (numero de imagenes, composicion del dataset, posible fine-tuning o RLHF) no se recogen en la informacion proporcionada.

La innovacion tecnica de esta publicacion esta en la capa de cuantizacion. Las variantes "Youni Dynamic" (`yd-*`) aplican precisiones medias variables (4,5, 4,85, 5,3, 8,4 y 9,0 bits) con computo en float16, buscando un equilibrio entre tamano y fidelidad. Las variantes `int16` (A16W8) e `int8` (W8A8 estatico) estan orientadas a NPU y TensorRT; `q4` y `q8` a CPU; `q4f16`, `q8f16` y las `yd-*f16` a GPU, WebGPU y wasm. Segun el autor, las variantes que perdian calidad fueron eliminadas y no se listan, y todas las publicadas alcanzan fidelidad 1.000 frente al grafo float32.

## Capacidades

- Clasificacion binaria de imagenes en categorias de contenido (NSFW frente a seguro), heredada del modelo base.
- Inferencia en CPU, GPU, NPU y WebGPU segun la precision elegida.
- Compatibilidad con cualquier programa de ONNX Runtime: Python, C++, C#, transformers.js.
- Ejecucion en navegador mediante WebGPU o wasm en las variantes `fp16`, `q4f16`, `q8f16` y `yd-*f16`.
- Despliegue en TensorRT con la variante `int8`.
- No dispone de generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues: es un clasificador de vision.
- No se documentan modos especiales (thinking, vision adicional, audio) mas alla de la clasificacion de imagen.

## Casos de uso

- Moderacion de contenido en plataformas de subida de imagenes: el modelo clasifica cada imagen entrante y permite bloquear o marcar contenido NSFW antes de almacenarlo; la variante `q8` (87 MB) es adecuada para servidores CPU sin GPU dedicada.
- Filtrado en el navegador con WebGPU: usando `q4f16` (50 MB) o `yd-q4sf16` (54 MB), la clasificacion puede ejecutarse en el cliente antes de enviar la imagen al servidor, reduciendo coste de ancho de banda y mejorando la privacidad.
- Moderacion en dispositivos moviles o edge: la variante `int8` (89 MB) esta pensada para NPU y permite ejecutar el clasificador en hardware de bajo consumo sin conexion.
- Pipeline de revision previa en herramientas de generacion de imagenes: integrar el clasificador como paso de validacion de salidas antes de mostrarlas al usuario, usando `fp16` (172 MB) en GPU para minimizar latencia.
- Procesamiento por lotes en backend: con `q4` (49 MB) o `yd-q4mf16` (58 MB) en CPU se puede clasificar grandes volumenes de imagenes con un footprint de memoria reducido.
- Integracion en aplicaciones .NET o C++: al ser grafos ONNX puros, se cargan directamente desde ONNX Runtime en entornos donde no se quiere arrastrar PyTorch ni transformers.
- Cumplimiento y auditoria: clasificacion retroactiva de catalogos de imagenes para detectar contenido inapropiado en repositorios existentes, ejecutable en local sin dependencias de nube.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de clasificacion (accuracy, precision, recall, F1) sobre el modelo base ni sobre las variantes. Solo se documenta la fidelidad respecto al grafo float32 y el tamano de cada variante. No se han publicado resultados de benchmarks en la informacion disponible.

| Precision | Tamano | Ejecuta en | Calidad (fidelidad a float32) |
|---|---|---|---|
| fp16 | 172 MB | GPU, WebGPU | 1.000 |
| int16 | 89 MB | NPU | 1.000 |
| int8 | 89 MB | NPU, TensorRT, CPU | 1.000 |
| q4 | 49 MB | CPU | 1.000 |
| q4f16 | 50 MB | GPU, WebGPU | 1.000 |
| q8 | 87 MB | CPU | 1.000 |
| q8f16 | 92 MB | GPU, wasm | 1.000 |
| yd-q4mf16 | 58 MB | GPU, CPU, wasm | 1.000 |
| yd-q4sf16 | 54 MB | GPU, CPU, wasm | 1.000 |
| yd-q4xf16 | 63 MB | GPU, CPU, wasm | 1.000 |
| yd-q8mf16 | 96 MB | GPU, CPU, wasm | 1.000 |
| yd-q8xf16 | 102 MB | GPU, CPU, wasm | 1.000 |

Las columnas de velocidad y VRAM aparecen vacias en la model card para todas las variantes: el autor indica que solo se miden en las condiciones propias de cada precision y que no hay cifras para `mxfp4`, `fp8` ni `int16`. Las mediciones de referencia se realizaron en una NVIDIA RTX 4070 Ti (12 GB) con ONNX Runtime 1.29 y CUDA, pero no se trasladan a la tabla.

## Requisitos de hardware

- VRAM estimada: entre 49 MB y 172 MB segun la variante, mas el overhead del runtime de ONNX Runtime (tipicamente cientos de MB en GPU).
- GPU recomendadas: cualquier GPU con soporte CUDA para las variantes `fp16`, `q4f16`, `q8f16` y `yd-*f16`; la RTX 4070 Ti (12 GB) es la referencia de medicion del autor. Para `int8` se recomienda TensorRT o NPU.
- Cabe en cualquier GPU de consumo: el mayor grafo (fp16, 172 MB) ocupa una fraccion minima de VRAM en tarjetas como RTX 3060, RTX 4060 o superiores.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, JavaScript), TensorRT para `int8`, WebGPU y wasm en navegador, y ejecucion en NPU para `int16` e `int8`.
- Latencia y throughput: no disponibles; la model card no publica cifras de velocidad para ninguna variante.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/nsfw_image_detection_26-ONNX | no disponible | no aplica | ONNX (12 precisiones) | apache-2.0 | Hugging Face, 0 descargas |
| Falconsai/nsfw_image_detection_26 (base) | no disponible | no aplica | PyTorch (safetensors/bin) | apache-2.0 | Hugging Face |
| Clasificadores NSFW ViT genericos | no disponible | no aplica | PyTorch / ONNX | variable | Hugging Face |

No se dispone de datos de rendimiento del modelo base ni de alternativas en la informacion proporcionada, por lo que la comparativa se limita a formato, licencia y disponibilidad.

## Limitaciones y advertencias

- El repositorio esta marcado como `not-for-all-audiences`: el contenido de las imagenes que procesa puede ser explicito.
- No se publican metricas de calidad de clasificacion (accuracy, F1, tasas de falsos positivos y negativos) del modelo base ni de las variantes; la fidelidad 1.000 solo indica similitud con el grafo float32, no calidad predictiva.
- El modelo base puede heredar sesgos del dataset de entrenamiento original, que no se documenta en la informacion disponible.
- Riesgo de alucinacion no aplica en sentido estricto (es un clasificador), pero si de clasificaciones erroneas en imagenes ambiguas o fuera de distribucion.
- El autor advierte que las variantes que perdian calidad fueron eliminadas; no se detalla el criterio ni el umbral aplicado.
- No hay cifras de latencia ni throughput, lo que dificulta estimar el coste en produccion sin medir previamente.
- La licencia apache-2.0 permite uso comercial, pero se recomienda verificar la licencia y condiciones del modelo base `Falconsai/nsfw_image_detection_26` antes de desplegar en produccion.
- El repositorio tiene 0 descargas y 0 likes: no hay evidencia de uso en produccion ni validacion externa.
- La fecha de creacion indicada (2026-12-12) es futura respecto a la consulta; conviene verificar la integridad y procedencia de los ficheros antes de usarlos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/nsfw_image_detection_26-ONNX
- Modelo base: https://huggingface.co/Falconsai/nsfw_image_detection_26
