# Younicorn/nsfw_image_detection_26-ONNX

## Resumen

`Younicorn/nsfw_image_detection_26-ONNX` es un repositorio de grafos ONNX cuantizados derivados del modelo de clasificacion de imagenes `Falconsai/nsfw_image_detection_26`, orientado a la deteccion de contenido para adultos (NSFW). El autor, Younicorn, no entrena un modelo nuevo: exporta y cuantiza el modelo base a multiples precisiones para que pueda ejecutarse en practicamente cualquier runtime de ONNX (Python, C++, C#, transformers.js, WebGPU, WASM, NPU o TensorRT).

El interes practico esta en el empaquetado: reune en un unico repositorio todas las precisiones utiles (`fp16`, `int16`, `int8`, `q4`, `q4f16`, `q8`) con pesos externos (`*.onnx_data`), de modo que el integrador elige el equilibrio entre tamano, memoria y velocidad segun su hardware. Segun la model card, el autor midio fidelidad coseno de 1.000 frente al grafo float32 de referencia en todas las precisiones publicadas, y elimino las variantes que perdian calidad o no aportaban ganancia.

El modelo base es un Vision Transformer (ViT) de clasificacion de imagenes, segun las etiquetas del repositorio. El repositorio ocupa 1.0 GB e incluye los grafos y sus pesos asociados; la licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT), segun etiquetas del repo; detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | fp16, int16 (A16W8), int8 (W8A8), q4 (4-bit weights, float32 compute), q4f16 (4-bit weights, float16 compute), q8 (dynamic int8) |
| Idiomas soportados | no disponible (modelo de vision) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

Precisiones publicadas segun la model card:

| Precision | Tamano | Ejecuta en | Fidelidad a float32 | Velocidad | Memoria |
|---|---|---|---|---|---|
| `fp16` | 172 MB | GPU, CPU, WebGPU, WASM | 1.000 | 208.9 runs/s (GPU) | 449 MB |
| `int16` | 89 MB | NPU, CPU, WebNN, WASM | 1.000 | no disponible | no disponible |
| `int8` | 89 MB | NPU, TensorRT, CPU, WebNN, WASM | 1.000 | 14.7 runs/s | 117 MB |
| `q4` | 49 MB | CPU, WASM | 1.000 | 11.0 runs/s | 71 MB |
| `q4f16` | 50 MB | GPU, CPU, WebGPU, WASM | 1.000 | 184.9 runs/s (GPU) | 265 MB |
| `q8` | 87 MB | CPU, WASM | 1.000 | 14.7 runs/s | 112 MB |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura interna ni el proceso de entrenamiento del modelo original; solo indica que se trata de una exportacion ONNX de `Falconsai/nsfw_image_detection_26`, que las etiquetas del repo identifican como ViT. No hay informacion sobre numero de capas, dimensiones de embedding, resolucion de entrada, dataset de entrenamiento, numero de imagenes ni si se aplico ajuste fino o tecnicas de RLHF/DPO (poco habituales en clasificacion de imagenes).

La innovacion tecnica del repositorio es el pipeline de cuantizacion y empaquetado: cada componente se publica en `onnx/{component}_{precision}.onnx` junto a sus pesos externos, y las variantes se seleccionaron midiendo fidelidad coseno frente al grafo float32 de referencia sobre entradas reales. El autor indica que las variantes que perdian calidad o no ganaban nada fueron eliminadas, y que los grafos float32 de referencia no se publican. Las mediciones se realizaron en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29, usando CUDA en GPU y CPU para las precisiones destinadas a ella. Una ejecucion ("run") equivale a una llamada de todos los componentes sobre entradas grabadas.

## Capacidades

- Clasificacion de imagenes para deteccion de contenido NSFW (categoria binaria o multiclase segun el modelo base; no disponible el detalle de etiquetas).
- Inferencia en multiples backends ONNX Runtime: Python, C++, C#, transformers.js, WebGPU, WASM, WebNN, NPU y TensorRT.
- Ejecucion en CPU, GPU y aceleradores de borde gracias a las precisiones `q4`, `q8`, `int16` e `int8`.
- No es un modelo generativo: no soporta generacion de texto, tool calling, agentes ni razonamiento multi-paso.
- No hay capacidades multilingues ni de audio documentadas.
- No se documenta modo "thinking" ni etiquetas think.

## Casos de uso

- Moderacion de contenido en plataformas UGC: clasificar imagenes subidas por usuarios antes de publicarlas, usando la variante `q4f16` en GPU para alto throughput (184.9 runs/s medidos en RTX 4070 Ti) o `q8` en CPU para despliegues sin GPU.
- Filtrado en pipelines de ingesta de datos: descartar imagenes NSFW de un dataset de entrenamiento antes de entrenar modelos generativos, con la variante `fp16` por su fidelidad 1.000 y 208.9 runs/s en GPU.
- Moderacion en el navegador (edge): usar `q4` (49 MB) o `q8` (87 MB) con ONNX Runtime Web/WASM para prefiltrar imagenes en cliente antes de enviarlas al servidor, reduciendo coste de red y cumpliendo requisitos de privacidad.
- Despliegue en dispositivos de borde o NPU: la variante `int16` (89 MB) esta pensada para NPU, CPU, WebNN y WASM, adecuada para camaras o gateways con aceleradores de inferencia.
- Integracion en servicios C#/.NET: al publicarse como grafos ONNX estandar, se carga directamente con ONNX Runtime desde C# sin dependencias de Python, util en backends empresariales.
- Servicio de moderacion de baja latencia con TensorRT: la variante `int8` (W8A8) esta marcada para TensorRT y NPU, con 117 MB de memoria y 14.7 runs/s en CPU, adecuada para servidores con GPUs NVIDIA y requisitos de latencia estrictos.
- Clasificacion por lotes en CPU de bajo coste: `q4` con 71 MB de memoria y 11.0 runs/s permite procesar volumenes moderados en hardware commodity sin GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de clasificacion (exactitud, precision, recall, AUC) en la informacion disponible. La model card solo aporta metricas de fidelidad coseno frente al grafo float32 (1.000 en todas las precisiones) y de rendimiento de inferencia:

| Precision | Velocidad | Memoria | Hardware de medida |
|---|---|---|---|
| `fp16` | 208.9 runs/s | 449 MB | RTX 4070 Ti (GPU, CUDA) |
| `q4f16` | 184.9 runs/s | 265 MB | RTX 4070 Ti (GPU, CUDA) |
| `int8` | 14.7 runs/s | 117 MB | CPU (i7-8700K) |
| `q8` | 14.7 runs/s | 112 MB | CPU (i7-8700K) |
| `q4` | 11.0 runs/s | 71 MB | CPU (i7-8700K) |
| `int16` | no disponible | no disponible | no disponible |

Nota: la fidelidad coseno de 1.000 indica que las salidas son practicamente identicas al float32, pero no sustituye a una evaluacion de exactitud de clasificacion sobre un conjunto etiquetado.

## Requisitos de hardware

- VRAM/memoria estimada: entre 71 MB (`q4`) y 449 MB (`fp16`) de memoria de proceso en carga ligera, segun mediciones del autor; lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen mas.
- GPU recomendadas: cualquier GPU con soporte CUDA para `fp16` y `q4f16`; las mediciones se hicieron en una RTX 4070 Ti (12 GB). No se reportan datos para A100, H100 ni otras GPUs.
- Cabe en GPU de consumo: si, con amplio margen; incluso una GPU integrada o de gama baja puede ejecutar `q4f16` (50 MB de pesos, 265 MB de memoria) o `fp16` (172 MB de pesos).
- Ejecucion en CPU: `q4`, `q8` e `int8` estan disenadas para CPU y WASM, con 11-14.7 runs/s en un i7-8700K.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, Web, WebGPU, WASM, WebNN), TensorRT y NPU; no aplica vLLM, llama.cpp, Ollama ni TGI por ser un modelo de vision, no un LLM.
- Latencia y throughput: 208.9 runs/s en GPU (`fp16`), 184.9 runs/s en GPU (`q4f16`), 14.7 runs/s en CPU (`int8`/`q8`) y 11.0 runs/s en CPU (`q4`), medidos con ONNX Runtime 1.29.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de clasificacion ni de especificaciones detalladas del modelo base en la informacion proporcionada, por lo que no es posible construir una comparativa cuantitativa fiable con alternativas. Como referencia cualitativa:

| Modelo | Tipo | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|
| `Younicorn/nsfw_image_detection_26-ONNX` | ViT ONNX cuantizado (6 precisiones) | 49-172 MB por grafo | apache-2.0 | Hugging Face |
| `Falconsai/nsfw_image_detection_26` (modelo base) | ViT (formato original, no disponible) | no disponible | apache-2.0 | Hugging Face |
| Otras alternativas de deteccion NSFW | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El repositorio esta marcado como `not-for-all-audiences`: el modelo clasifica contenido sexual y puede producir falsos positivos o falsos negativos con impacto en moderacion.
- No se publican metricas de exactitud, precision, recall ni AUC del modelo base, por lo que el rendimiento real de clasificacion es desconocido.
- La fidelidad coseno de 1.000 frente a float32 no garantiza que la decision de clasificacion sea correcta; solo indica que la cuantizacion no degrada la salida respecto al modelo original.
- No hay informacion sobre sesgos del modelo base ni sobre su comportamiento en imagenes no fotograficas (ilustraciones, anime, render 3D).
- El modelo es solo de clasificacion: no genera texto ni descripciones, y no debe usarse para tareas fuera de la deteccion de imagenes.
- El tamano del repositorio (1.0 GB) incluye todas las precisiones; en produccion conviene descargar solo el grafo y los pesos de la precision elegida.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar las condiciones del modelo base `Falconsai/nsfw_image_detection_26` y las obligaciones de atribucion.
- El autor advierte que la memoria medida corresponde a carga ligera; lotes grandes o el pool de memoria por defecto de ONNX Runtime incrementan el consumo.
- No se documenta la resolucion de entrada ni el preprocesado requerido; el integrador debe consultar el modelo base para replicar el pipeline de imagenes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/nsfw_image_detection_26-ONNX
- Modelo base: https://huggingface.co/Falconsai/nsfw_image_detection_26
