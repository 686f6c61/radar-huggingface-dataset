# Younicorn/nsfw_image_detection_26-ONNX

## Resumen

`Younicorn/nsfw_image_detection_26-ONNX` es un repositorio de grafos ONNX cuantizados del clasificador de imagenes `Falconsai/nsfw_image_detection_26`, un modelo basado en Vision Transformer (ViT) dedicado a la deteccion de contenido no apto para todo publico. Lo publica el usuario Younicorn y no introduce un modelo nuevo: empaqueta el modelo base en seis precisiones distintas (`fp16`, `int16`, `int8`, `q8`, `q4f16` y `q4`) con sus pesos externos, de modo que cualquier runtime de ONNX Runtime pueda cargarlos directamente en Python, C++, C#, WebGPU o WASM.

Su relevancia practica esta en la compresion: el grafo `fp16` ocupa 172 MB y el `q4` baja a 49 MB, con una fidelidad medida frente al grafo float32 de referencia de 1.000 en casi todas las variantes y 0.999 en `int8`. En GPU, `fp16` alcanza 208.9 ejecuciones por segundo y `q4f16` 184.9 sobre una RTX 4070 Ti; en CPU, las variantes enteras se quedan en 14.7 (`int8`, `q8`) y 11.0 (`q4`) ejecuciones por segundo.

El repo esta pensado para despliegues de moderacion de imagenes en entornos con recursos limitados, incluido el navegador via onnxruntime-web 1.30 o superior. El pipeline declarado es `image-classification` y la licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) exportado a ONNX; detalles de capas y dimensiones no disponibles |
| Parametros totales | No disponible (el repo ocupa 1.0 GB e incluye seis precisiones con pesos externos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (clasificacion de imagen; resolucion de entrada no disponible) |
| Tipos de cuantizacion | `fp16`, `int16` (A16W8), `int8` (W8A8 estatico), `q8` (int8 dinamico), `q4f16` (pesos 4 bits, computo fp16), `q4` (pesos 4 bits, computo fp32) |
| Idiomas soportados | No disponible (tarea de vision; las etiquetas de salida no se detallan en la informacion) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo base es un Vision Transformer segun la etiqueta `vit` del repositorio, especializado en clasificacion binaria o multietiqueta de contenido NSFW. La informacion disponible no detalla el numero de capas, la dimension de los embeddings, la resolucion de entrada ni el tamano exacto del checkpoint original; solo se conoce el prefijo de nombre `nsfw_image_detection_26` y que el pipeline es `image-classification`.

El trabajo de este repositorio es de conversion y cuantizacion, no de entrenamiento. Las variantes se generan a partir de un grafo float32 de referencia que no se publica, y se eliminan las precisiones que perdian calidad o no aportaban ganancia. La fidelidad se mide como similitud coseno de las salidas frente al grafo float32 sobre entradas reales, con valores de 1.000 para `fp16`, `int16`, `q8`, `q4f16` y `q4`, y 0.999 para `int8`. Las etiquetas `model-surgeon` y `attested-lineage` aparecen en el repositorio, lo que sugiere un proceso de cirugia de modelo con trazabilidad de linaje, aunque no se documenta el procedimiento. No hay informacion sobre dataset de entrenamiento, numero de tokens, tecnicas de alineacion (RLHF/DPO) ni innovaciones de decodificacion.

## Capacidades

- Clasificacion de imagenes para detectar contenido no apto para todo publico (pipeline `image-classification`).
- Inferencia en Python, C++, C# y transformers.js mediante ONNX Runtime.
- Ejecucion en navegador con onnxruntime-web 1.30 o superior, usando el proveedor WebGPU (`onnxruntime-web/webgpu` con `executionProviders: ["webgpu"]`) o WASM.
- Ejecucion en NPU y WebNN con las variantes `int16` e `int8`, y en TensorRT con `int8`.
- Seleccion de precision segun el compromiso entre tamano, velocidad y fidelidad: de 172 MB y 208.9 ejecuciones por segundo en `fp16` en GPU hasta 49 MB y 11.0 ejecuciones por segundo en `q4` en CPU.
- No dispone de generacion de texto, tool calling, razonamiento multi-paso ni capacidades multimodales mas alla de la clasificacion de imagen.

## Casos de uso

- Moderacion de imagenes subidas por usuarios en una plataforma web: el grafo `int8` o `q8` de 87-89 MB se ejecuta a 14.7 imagenes por segundo en CPU, suficiente para filtrar en el backend antes de almacenar el contenido.
- Filtrado en el cliente dentro del navegador: con `q4f16` (50 MB) u `fp16` (172 MB) y onnxruntime-web 1.30 sobre WebGPU, la imagen se evalua localmente antes de subirla, reduciendo coste de servidor y exposicion de contenido sensible.
- Moderacion en dispositivos de borde o moviles: las variantes `int16` e `int8` estan pensadas para NPU y WebNN, con 89 MB de peso y 117 MB de memoria en `int8`, lo que permite desplegar en hardware sin GPU dedicada.
- Pipeline de revision de catalogos de imagenes a gran escala: `fp16` en GPU procesa 208.9 imagenes por segundo en una RTX 4070 Ti, adecuado para barridos nocturnos de bibliotecas de millones de imagenes.
- Servicio de clasificacion dentro de una aplicacion .NET o C++: el formato ONNX con pesos externos se carga directamente desde el runtime del lenguaje sin dependencias de Python.
- Prototipado y evaluacion en entornos sin GPU: `q4` ocupa 71 MB de memoria y 49 MB de disco, y funciona en CPU con WASM o el runtime nativo, lo que permite validar el comportamiento del modelo en un portatil.
- Uso como componente de una cadena de moderacion combinada: al ser un clasificador puro, se puede encadenar antes o despues de modelos de deteccion de texto o de politica de contenido en un pipeline de seguridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8N ni similares) en la informacion disponible. Los unicos datos de rendimiento son las mediciones del propio autor sobre una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29:

| Precision | Tamano | Ejecucion | Fidelidad a float32 | Velocidad | Memoria |
|---|---|---|---|---|---|
| `fp16` | 172 MB | GPU, CPU, WebGPU, WASM | 1.000 | 208.9 ejec/s (GPU) | 449 MB |
| `int16` | 89 MB | NPU, CPU, WebNN, WASM | 1.000 | No medido | No medido |
| `int8` | 89 MB | NPU, TensorRT, CPU, WebNN, WASM | 0.999 | 14.7 ejec/s (CPU) | 117 MB |
| `q8` | 87 MB | CPU, WASM | 1.000 | 14.7 ejec/s | 112 MB |
| `q4f16` | 50 MB | GPU, CPU, WebGPU, WASM | 1.000 | 184.9 ejec/s (GPU) | 265 MB |
| `q4` | 49 MB | CPU, WASM | 1.000 | 11.0 ejec/s | 71 MB |

Una ejecucion equivale a una llamada de cada componente del grafo sobre entradas grabadas. La memoria corresponde al proceso con carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen mas. Las celdas vacias en la tabla original no se midieron en las condiciones propias de esa precision.

## Requisitos de hardware

- VRAM estimada: 449 MB de memoria de proceso con `fp16` en GPU y 265 MB con `q4f16`, medidos en carga ligera sobre una RTX 4070 Ti.
- Memoria en CPU: 117 MB con `int8`, 112 MB con `q8` y 71 MB con `q4`.
- GPU recomendadas: cualquier GPU con soporte CUDA suficiente para ONNX Runtime; las mediciones publicadas se hicieron en una RTX 4070 Ti de 12 GB. No se han publicado datos para A100, H100 u otras GPU.
- Cabe en GPU de consumo: si, con margen amplio; el grafo `fp16` completo ocupa 172 MB de pesos y 449 MB de memoria de proceso, por lo que una GPU de gama media o baja es suficiente.
- Opciones de despliegue: ONNX Runtime en Python, C++ y C#; onnxruntime-web 1.30 o superior para WebGPU y WASM; TensorRT para la variante `int8`; WebNN y NPU para `int16` e `int8`; transformers.js para flujos JavaScript.
- Latencia y throughput: 208.9 ejecuciones por segundo en GPU con `fp16`, 184.9 con `q4f16`, 14.7 en CPU con `int8` y `q8`, y 11.0 en CPU con `q4`. No se publican latencias individuales ni datos de throughput con lotes mayores.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Younicorn/nsfw_image_detection_26-ONNX` | No disponible (repo de 1.0 GB con seis precisiones) | Imagen; resolucion no disponible | 208.9 ejec/s en GPU con `fp16` (RTX 4070 Ti) | Apache 2.0 | ONNX, pesos externos |
| `Falconsai/nsfw_image_detection_26` (modelo base) | No disponible | Imagen; resolucion no disponible | No disponible | Apache 2.0 | Pesos originales del modelo base |
| Otros clasificadores NSFW de la familia Falconsai | No disponible | No disponible | No disponible | No disponible | No disponible en la informacion proporcionada |

No se dispone de datos de modelos comparables de terceros en la informacion proporcionada, por lo que la comparativa se limita al modelo base del que derivan estos grafos.

## Limitaciones y advertencias

- El modelo es un clasificador binario o multietiqueta de contenido NSFW: no genera texto, no razona y no admite instrucciones; cualquier uso fuera de clasificacion de imagenes requiere otro componente.
- Riesgo de falsos positivos y negativos inherente a los clasificadores de moderacion; la informacion disponible no incluye metricas de precision, recall, AUC ni matrices de confusion, por lo que no se puede cuantificar su fiabilidad.
- La fidelidad de 0.999 de `int8` frente a float32 es una similitud coseno media, no una garantia de que las decisiones de clasificacion coincidan en todos los casos; conviene validar el umbral de decision tras cuantizar.
- En navegador, la importacion plana de `onnxruntime-web` mantiene un proveedor WebGPU antiguo en el que algunos grafos `fp16` dan salidas incorrectas; es obligatorio importar `onnxruntime-web/webgpu` con version 1.30 o superior para usar WebGPU.
- El repositorio esta marcado como `not-for-all-audiences`: el propio modelo trata contenido sensible y su despliegue debe acompanarse de politicas de uso y registro.
- La licencia Apache 2.0 permite uso comercial, pero se hereda del modelo base y no se documentan restricciones adicionales del autor del modelo original en esta ficha.
- No se publica el grafo float32 de referencia ni el procedimiento de cuantizacion, lo que limita la reproducibilidad exacta de las mediciones de fidelidad.
- No hay informacion sobre sesgos demograficos, de genero o culturales del clasificador, ni sobre su comportamiento con imagenes artisticas, medicas o de desnudez no sexual.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/nsfw_image_detection_26-ONNX
- Modelo base: https://huggingface.co/Falconsai/nsfw_image_detection_26
- Documentacion de onnxruntime-web (referenciada en la model card): no disponible como enlace en la informacion proporcionada
- Paper, blog, repositorio de codigo o demo: no disponibles en la informacion proporcionada
