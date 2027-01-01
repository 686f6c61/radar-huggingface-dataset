# Younicorn/nsfw-classifier-ONNX

## Resumen
`Younicorn/nsfw-classifier-ONNX` es un paquete de grafos ONNX derivados de `onnx-community/nsfw-classifier-ONNX`, un clasificador de imágenes basado en Vision Transformer (ViT) orientado a tareas de moderación de contenido NSFW. Lo publica el usuario Younicorn y reúne en un único repositorio todas las precisiones disponibles de la conversión, con pesos externos adjuntos (`*.onnx_data`).

La relevancia práctica del paquete es operativa: una sola descarga (0,4 GB) permite integrar el clasificador en cualquier runtime ONNX (Python, C++, C#, transformers.js) y en navegador mediante WebGPU o WASM con onnxruntime-web 1.30 o superior. El autor documenta métricas de fidelidad y velocidad por precisión, lo que facilita elegir el equilibrio entre memoria, rendimiento y calidad.

No se dispone de información sobre el tamaño en parámetros, la longitud de contexto (irrelevante en clasificación de imágenes) ni los idiomas soportados, ya que la model card se centra exclusivamente en las variantes cuantizadas y en cómo cargarlas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT), segun los tags del repositorio |
| Parametros totales | no disponible |
| Parametros activos | no se aplica (no es un modelo MoE) |
| Longitud de contexto | no se aplica (clasificacion de imagenes) |
| Tipos de cuantizacion | `fp16`, `q8f16` (pesos 8 bits, computo float16), `int16` (activaciones int16 y pesos int8, A16W8), `q8` (int8 dinamico) |
| Idiomas soportados | no disponible |
| Licencia | `other`, denominada `base-model-licence`, heredada de onnx-community/nsfw-classifier-ONNX |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`), ficheros `onnx/{component}_{precision}.onnx` |

Detalle de las variantes publicadas:

| Precision | Tamano | Ejecuta en | Calidad (nsfw-coco, aciertos, %) | Fidelidad frente a float32 | Velocidad | Memoria |
|---|---|---|---|---|---|---|
| `fp16` | 172 MB | GPU, CPU, WebGPU, WASM | 72,50 | 1,000 | 135,2 imagenes/s (GPU) | 453 MB |
| `q8f16` | 92 MB | GPU, CPU, WebGPU, WASM | 72,50 | 1,000 | 129,5 imagenes/s (GPU) | 361 MB |
| `int16` | 89 MB | NPU, CPU, WebNN, WASM | 72,67 | 1,000 | no disponible | no disponible |
| `q8` | 87 MB | CPU, WASM | 73,50 | 0,999 | 13,9 imagenes/s | 114 MB |

El autor indica que las variantes que perdian calidad o no aportaban nada fueron eliminadas; los grafos float32 son la referencia de partida y no se publican.

## Arquitectura y entrenamiento
El modelo es un clasificador de imágenes de arquitectura ViT, segun los tags del repositorio y la etiqueta de pipeline `image-classification`. Este paquete no contiene el entrenamiento original, sino la conversión a ONNX de `onnx-community/nsfw-classifier-ONNX` en distintas precisiones, cada una con su grafo y sus pesos externos. No se detalla en la información disponible el número de capas, la dimensión de los embeddings, la resolución de entrada ni el tamaño en parámetros del backbone.

Tampoco se documentan los datos de entrenamiento (número de tokens o de imágenes, composición del dataset, técnicas de ajuste como RLHF o DPO) ni innovaciones técnicas más allá de la cuantización. Las variantes `q8f16`, `int16` y `q8` se presentan con métricas de fidelidad calculadas como similitud coseno de las salidas frente al grafo float32 sobre entradas reales; el autor reporta fidelidad 1,000 para `fp16`, `q8f16` e `int16` y 0,999 para `q8`.

## Capacidades
- Clasificación binaria o multietiqueta de imágenes para detección de contenido NSFW (la model card menciona la métrica de moderación sobre `nsfw-coco`).
- Ejecución en cualquier runtime ONNX: Python, C++, C#, transformers.js.
- Ejecución en navegador con WebGPU y WASM mediante onnxruntime-web 1.30 o superior; alternativamente en NPU y WebNN con la variante `int16`.
- Cuantización de 8 bits con pérdida de fidelidad mínima (0,999-1,000) respecto a float32.
- No se describe soporte de tool calling, agentes, razonamiento multi-paso, visión generativa ni otras modalidades que no sean clasificación de imágenes.

## Casos de uso
- Moderación de contenido en plataformas UGC: el clasificador puntúa imágenes subidas por usuarios antes de almacenarlas o publicarlas; la variante `q8f16` ofrece 129,5 imágenes/s en GPU con 92 MB de pesos, adecuada para picos de tráfico.
- Filtrado en navegador antes de la subida: con WebGPU o WASM y onnxruntime-web 1.30, la inferencia se ejecuta en el cliente y evita enviar imágenes no deseadas al servidor; útil en aplicaciones web donde la privacidad del remitente es prioritaria.
- Moderación en el borde (edge) o en dispositivos sin GPU: la variante `q8` ocupa 87 MB, consume 114 MB de proceso y funciona solo con CPU y WASM, permitiendo desplegar el clasificador en entornos con memoria restringida.
- Integración en servidores de moderación existentes en Python o C#: al ser grafos ONNX estándar con pesos externos, se cargan desde aplicaciones con ONNX Runtime sin conversión adicional; encaja en servicios de clasificación por lotes.
- Procesamiento en NPU o WebNN: la variante `int16` (activaciones int16 y pesos int8) está pensada para NPU y WebNN, útil en portátiles o dispositivos con aceleradores dedicados donde no hay GPU discreta.
- Higiene de datasets de entrenamiento: filtrar imágenes NSFW de corpus rastreados antes de entrenar modelos de visión o multimodal; la clasificación rápido en `q8` (13,9 imágenes/s en CPU) permite barrer lotes grandes en máquinas modestas.
- Moderación de marketplace o mensajería de imágenes: puntuar automáticamente fotos de productos o adjuntos antes de la revisión humana, reduciendo la cola de revisión al enviar solo las puntuaciones dudosas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La única métrica reportada es la calidad del clasificador en `nsfw-coco`, expresada como porcentaje de aciertos y comparada entre variantes:

| Variante | Calidad (nsfw-coco, %) | Fidelidad frente a float32 |
|---|---|---|
| `fp16` | 72,50 | 1,000 |
| `q8f16` | 72,50 | 1,000 |
| `int16` | 72,67 | 1,000 |
| `q8` | 73,50 | 0,999 |

No se reportan valores de MMLU, HumanEval, GSM8K ni otros benchmarks estándar, ni comparaciones con clasificadores alternativos.

## Requisitos de hardware
- VRAM estimada: no reportada directamente; el autor indica el consumo de memoria total del proceso bajo carga ligera: 453 MB con `fp16`, 361 MB con `q8f16` y 114 MB con `q8`. Para `int16` la memoria no fue medida. Un lote mayor o el pool de memoria por defecto de ONNX Runtime incrementan el uso.
- GPU recomendadas: el autor midió sobre una NVIDIA RTX 4070 Ti (12 GB), lo que sugiere que cualquier GPU con soporte CUDA y varias decenas de MB de memoria libre es suficiente. No hay datos para A100, H100 u otras GPUs.
- Cabe en GPU de consumo: si, con gran holgura. El `fp16` ocupa 172 MB de pesos y 453 MB de proceso; el `q8f16` reduce a 92 MB y 361 MB. Cualquier GPU de gama media reciente con CUDA puede ejecutar el modelo.
- CPU: el autor midió con un Intel i7-8700K con ONNX Runtime 1.29, obteniendo 13,9 imágenes/s con `q8`.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, WebGPU, WebNN), onnxruntime-web 1.30 o superior para navegador; llama.cpp, Ollama o TGI no son aplicables a un clasificador de imágenes ONNX.
- Nota de navegador: el proveedor WebGPU antiguo del import `onnxruntime-web` no carga las capas de 8 bits (`q8f16`) y produce salidas incorrectas en algunos grafos `fp16`; es necesario el import `onnxruntime-web/webgpu` con `executionProviders: ["webgpu"]`.
- Latencia y throughput: en GPU, 135,2 imágenes/s con `fp16` y 129,5 imágenes/s con `q8f16`; en CPU, 13,9 imágenes/s con `q8`. No se ofrecen latencias en milisegundos ni mediciones para `int16`.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Younicorn/nsfw-classifier-ONNX | ViT (ONNX, cuantizado) | no disponible | no se aplica | 72,5-73,5% en nsfw-coco; 129,5 imagenes/s en `q8f16` (GPU) | other (base-model-licence) | Hugging Face, 94 descargas |
| onnx-community/nsfw-classifier-ONNX | ViT (modelo base) | no disponible | no se aplica | no disponible | la de la base (other) | Hugging Face |
| Alternativas de clasificacion NSFW no comparecidas en la informacion disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

El único punto de comparación documentado es el modelo base; no se han encontrado datos de modelos alternativos en la información proporcionada.

## Limitaciones y advertencias
- La información disponible no describe sesgos concretos; al ser un clasificador de imágenes NSFW, se conocen en general riesgos de falsos positivos en anatomía, arte o fotografías familiares, pero no hay datos del propio autor al respecto.
- La calidad reportada es del 72,5-73,5 % en el conjunto de moderación `nsfw-coco`, cifra que no es perfecta; conviene aplicar umbrales conservadores y revisión humana en casos límite.
- La licencia es `other`, identificada como `base-model-licence` y enlazada al repositorio base; no se detal la en el paquete, por lo que debe consultarse antes de cualquier uso comercial.
- La variante `q8` tiene una fidelidad de 0,999, ligeramente inferior al resto; en aplicaciones sensibles conviene validar la misma que `fp16`/`q8f16`.
- Para navegador es imprescindible onnxruntime-web 1.30 o superior y el import `onnxruntime-web/webgpu`; versiones anteriores dan resultados incorrectos con `q8f16` y algunos grafos `fp16`.
- No hay datos sobre tamaño en parámetros, resolución de entrada ni idiomas; la model card no documenta cuantos datos o imágenes se usaron para entrenar el modelo base.
- No se han publicado mediciones para la variante `int16` en velocidad y memoria; conviene medir en el hardware objetivo antes de desplegarla.
- El repositorio tiene 0 likes y 94 descargas en la fecha de consulta; la adopción y el soporte de la comunidad son limitados.

## Enlaces
- Hugging Face del paquete: https://huggingface.co/Younicorn/nsfw-classifier-ONNX
- Modelo base: https://huggingface.co/onnx-community/nsfw-classifier-ONNX
- Licencia del modelo base: https://huggingface.co/onnx-community/nsfw-classifier-ONNX
- ONNX Runtime: no disponible en la información proporcionada
- Paper o articulo tecnico: no disponible en la información proporcionada
- Repositorio de codigo o demo: no disponible en la información proporcionada
