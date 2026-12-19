# Younicorn/PII-Tracer-ONNX

## Resumen

PII-Tracer-ONNX es la exportación a formato ONNX del modelo perplexity-ai/PII-Tracer, un modelo de clasificación de tokens (token-classification) orientado a la detección y enmascarado de información personal identificable (PII). Lo publica el usuario Younicorn y su propósito es ofrecer el modelo en múltiples precisiones cuantizadas dentro de un único repositorio, de modo que cualquier runtime de ONNX Runtime (Python, C++, C#, transformers.js) pueda cargarlo directamente sin depender de PyTorch.

El modelo base está construido sobre arquitectura Qwen3 y se distribuye en siete variantes de precisión que van desde fp16 (1.546 MB) hasta cuantizaciones dinámicas de 4 bits (488 MB), con fidelidad declarada frente al grafo float32 de referencia entre 0,913 y 1,000 en similitud coseno. El repositorio ocupa 9,8 GB e incluye los grafos ONNX junto a sus pesos externos (`*.onnx_data`).

Su relevancia actual radica en el despliegue de detección de PII en entornos con restricciones de memoria o en el navegador: las variantes q8f16, yd-q4xf16 y yd-q4mf16 mantienen una fidelidad superior a 0,94 y funcionan con WebGPU y WASM usando onnxruntime-web 1.30 o posterior.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3), tarea de token-classification |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | fp16, q8f16, int16 (A16W8), int8 (W8A8 estático), q8 (int8 dinámico), yd-q4xf16 (5,3 bits de media), yd-q4mf16 (4,85 bits de media) |
| Idiomas soportados | inglés y multilingüe (según la model card) |
| Licencia | MIT |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo base es perplexity-ai/PII-Tracer, basado en la familia Qwen3 y especializado en clasificación de tokens para enmascarado de PII. Esta ficha corresponde exclusivamente a la conversión a ONNX: el autor no documenta en la model card datos sobre el entrenamiento del modelo original (número de tokens, composición del dataset, uso de RLHF o DPO), por lo que esa información debe consultarse en la ficha de perplexity-ai/PII-Tracer.

La innovación técnica de esta versión está en el empaquetado multiformato: cada componente se publica como `onnx/{componente}_{precisión}.onnx` con sus pesos externos adjuntos, cubriendo desde fp16 hasta cuantizaciones dinámicas de 4 bits denominadas "Youni Dynamic". El autor indica que las variantes que perdían calidad o no aportaban ganancia fueron eliminadas, y que los grafos float32 de referencia no se publican. Las mediciones de fidelidad, velocidad y memoria se realizaron sobre una NVIDIA RTX 4070 Ti (12 GB) con CUDA y un Intel i7-8700K con ONNX Runtime 1.29; la fidelidad se define como la similitud coseno de las salidas frente al grafo float32 sobre entradas reales.

## Capacidades

- Detección y enmascarado de información personal identificable (PII) mediante clasificación de tokens.
- Soporte multilingüe declarado en la model card (inglés y multilingüe).
- Ejecución multiplataforma vía ONNX Runtime: Python, C++, C# y transformers.js.
- Ejecución en navegador mediante WebGPU y WASM con onnxruntime-web 1.30 o posterior.
- Ejecución en NPU, TensorRT, WebNN y WASM en las precisiones int16 e int8.
- Cuantizaciones dinámicas de 4 bits (yd-q4xf16, yd-q4mf16) con cómputo en float16.
- No se documentan capacidades de generación de texto, razonamiento, tool calling ni agentes: la tarea del modelo es exclusivamente de clasificación de tokens.

## Casos de uso

- Anonimización de documentos antes de enviarlos a un LLM de terceros: el modelo etiqueta los tokens correspondientes a PII y permite sustituirlos por marcadores antes de la llamada a la API, reduciendo la exposición de datos personales.
- Procesamiento en el navegador de formularios y textos introducidos por el usuario: las variantes q8f16, yd-q4xf16 y yd-q4mf16 funcionan con WebGPU y WASM, de modo que la detección de PII ocurre en el cliente sin enviar el texto a un servidor.
- Filtrado previo en pipelines de ingesta de logs y tickets de soporte: la variante int8 (477 MB de memoria, 2,0 ejecuciones/s en CPU) permite ejecutar la detección en servidores sin GPU antes de almacenar o indexar el contenido.
- Cumplimiento normativo en flujos de datos: integración en un paso de preprocesado que marca y enmascara PII en registros antes de su persistencia, con la licencia MIT facilitando el uso comercial.
- Despliegue en dispositivos con NPU: las variantes int16 e int8 están preparadas para NPU, TensorRT y WebNN, lo que permite ejecutar la detección en hardware de borde.
- Redacción de datasets de entrenamiento: uso del modelo para eliminar PII de corpus antes de publicarlos o compartirlos con terceros.
- Protección de datos en aplicaciones de escritorio multiplataforma: al ser ONNX, el mismo grafo se carga desde C++, C# o Python sin reescritura del modelo.

## Benchmarks y rendimiento

La model card no publica benchmarks de calidad de la tarea de clasificación (F1, precisión, recall) ni comparaciones con otros modelos. Sí publica métricas de fidelidad, velocidad y memoria por precisión, medidas en una RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29:

| Precisión | Tamaño | Ejecuta en | Fidelidad a float32 | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 1.546 MB | GPU, CPU, WebGPU, WASM | 1,000 | 43,3 ejecuciones/s (GPU) | 1.523 MB |
| q8f16 | 792 MB | GPU, CPU, WebGPU, WASM | 1,000 | 39,1 ejecuciones/s (GPU) | 1.069 MB |
| int16 | 1.067 MB | NPU, CPU, WebNN, WASM | 1,000 | no disponible | no disponible |
| int8 | 1.067 MB | NPU, TensorRT, CPU, WebNN, WASM | 0,924 | 2,0 ejecuciones/s (CPU) | 477 MB |
| q8 | 598 MB | CPU, WASM | 0,944 | 2,9 ejecuciones/s | 459 MB |
| yd-q4xf16 | 523 MB | GPU, CPU, WebGPU, WASM | 0,955 | 37,8 ejecuciones/s (GPU) | 745 MB |
| yd-q4mf16 | 488 MB | GPU, CPU, WebGPU, WASM | 0,913 | 38,4 ejecuciones/s (GPU) | 709 MB |

Notas del autor: una ejecución equivale a una llamada de cada componente sobre entradas grabadas; la memoria es la que consume el proceso en carga ligera y aumenta con lotes mayores o con el pool de memoria por defecto de ONNX Runtime; el tamaño es lo que carga un programa (un decodificador fusionado o su par dividido, no ambos).

## Requisitos de hardware

- VRAM estimada: entre 459 MB (q8, CPU/WASM) y 1.523 MB (fp16) según la precisión y la memoria del proceso medida por el autor.
- GPU recomendadas: el autor midió sobre una NVIDIA RTX 4070 Ti (12 GB) con CUDA; las variantes GPU (fp16, q8f16, yd-q4xf16, yd-q4mf16) alcanzan entre 37,8 y 43,3 ejecuciones/s en esa tarjeta.
- Cabe en GPU de consumo: sí, con un consumo de memoria de proceso inferior a 1,6 GB en todas las precisiones medidas.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), transformers.js, onnxruntime-web con WebGPU o WASM (versión 1.30 o posterior para WebGPU), TensorRT y WebNN en las variantes int8/int16, NPU en int16/int8.
- Latencia y throughput: 43,3 ejecuciones/s en GPU con fp16, 39,1 con q8f16, 37,8 con yd-q4xf16 y 38,4 con yd-q4mf16; en CPU, 2,0 ejecuciones/s con int8 y 2,9 con q8.
- Advertencia de WebGPU: con el import plano de `onnxruntime-web` (proveedor WebGPU antiguo), las capas de 8 bits (q8f16, yd-q4xf16, yd-q4mf16) no cargan y algunos grafos fp16 producen salidas incorrectas; hay que importar `onnxruntime-web/webgpu` 1.30 o posterior.

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo base ni de comparaciones publicadas en la información proporcionada. La comparativa se limita a las variantes de precisión del propio repositorio:

| Variante | Tamaño | Fidelidad | Velocidad (GPU) | Memoria | Plataformas |
|---|---|---|---|---|---|
| fp16 | 1.546 MB | 1,000 | 43,3 ejecuciones/s | 1.523 MB | GPU, CPU, WebGPU, WASM |
| q8f16 | 792 MB | 1,000 | 39,1 ejecuciones/s | 1.069 MB | GPU, CPU, WebGPU, WASM |
| int16 | 1.067 MB | 1,000 | no disponible | no disponible | NPU, CPU, WebNN, WASM |
| int8 | 1.067 MB | 0,924 | 2,0 ejecuciones/s (CPU) | 477 MB | NPU, TensorRT, CPU, WebNN, WASM |
| q8 | 598 MB | 0,944 | 2,9 ejecuciones/s (CPU) | 459 MB | CPU, WASM |
| yd-q4xf16 | 523 MB | 0,955 | 37,8 ejecuciones/s | 745 MB | GPU, CPU, WebGPU, WASM |
| yd-q4mf16 | 488 MB | 0,913 | 38,4 ejecuciones/s | 709 MB | GPU, CPU, WebGPU, WASM |

Comparación con modelos alternativos de detección de PII: no disponible en la información proporcionada.

## Limitaciones y advertencias

- No se publican métricas de calidad de la tarea de detección de PII (F1, precisión, recall) en la información disponible; la fidelidad coseno mide similitud con el grafo float32, no acierto en la clasificación.
- La variante yd-q4mf16 pierde aproximadamente un 8,7 % de fidelidad frente a float32 (0,913) y la int8 un 7,6 % (0,924); en aplicaciones sensibles a falsos negativos conviene validar la precisión antes de adoptarlas.
- Los grafos float32 de referencia no se publican, por lo que no es posible reproducir las mediciones de fidelidad desde el repositorio.
- Las cifras de velocidad y memoria se midieron con una carga ligera y el pool de memoria por defecto de ONNX Runtime; lotes mayores incrementan el consumo.
- Con el proveedor WebGPU antiguo del import plano de `onnxruntime-web`, las capas de 8 bits no cargan y algunos grafos fp16 dan salidas erróneas; es obligatorio usar `onnxruntime-web/webgpu` 1.30 o posterior.
- La model card no documenta sesgos, riesgo de alucinación ni limitaciones de contexto o idioma más allá de la etiqueta "multilingual".
- La licencia MIT del modelo base se traslada a esta conversión, por lo que el uso comercial está permitido; deben respetarse igualmente los términos del modelo original perplexity-ai/PII-Tracer.
- El repositorio ocupa 9,8 GB por incluir todas las precisiones; en producción conviene descargar solo la variante necesaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/PII-Tracer-ONNX
- Modelo base: https://huggingface.co/perplexity-ai/PII-Tracer
- Documentación de onnxruntime-web (WebGPU): no disponible en la información proporcionada.
