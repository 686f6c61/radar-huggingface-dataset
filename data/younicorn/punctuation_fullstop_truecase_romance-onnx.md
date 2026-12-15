# Younicorn/punctuation_fullstop_truecase_romance-ONNX

## Resumen

`punctuation_fullstop_truecase_romance-ONNX` es la exportación a formato ONNX del modelo `1-800-BAD-CODE/punctuation_fullstop_truecase_romance`, una herramienta de restauración de puntuación (puntos, comas, signos de interrogación y exclamación) y de capitalización ("truecasing") para idiomas romances. El modelo base lo desarrolla 1-800-BAD-CODE y esta versión ONNX la publica el usuario Younicorn, empaquetando todas las precisiones en un único repositorio con grafos separados por componente y precisión.

El propósito del modelo es corregir texto sin puntuación ni mayúsculas, un paso habitual en pipelines de transcripción automática (ASR), OCR y normalización de texto antes de alimentar modelos posteriores. Al estar exportado a ONNX, cualquier runtime compatible (Python, C++, C#, transformers.js, WebGPU, WASM, TensorRT) puede cargarlo directamente sin depender de PyTorch.

La relevancia de esta versión radica en la variedad de precisiones disponibles (fp32, fp16, fp8, int16, mxfp4 y q8), con tamaños que van de 36 MB a 144 MB, lo que permite desplegarlo desde entornos de servidor con GPU hasta navegadores o dispositivos de borde. El repositorio ocupa 0,6 GB e incluye pesos externos (`*.onnx_data`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de puntuación y truecasing; grafo ONNX por componente) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32, fp16, fp8 (E4M3, W8A8), int16 (A16W8), mxfp4 (4-bit float, bloques de 32), q8 (int8 dinámico) |
| Idiomas soportados | no disponible en la ficha; el nombre del modelo indica idiomas romances |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (con pesos externos `*.onnx_data`) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base en la documentación proporcionada. La model card de esta versión ONNX solo describe el proceso de exportación: se publican grafos ONNX por componente y precisión en la ruta `onnx/{component}_{precision}.onnx`, con los pesos externos en archivos `*.onnx_data` adyacentes. El grafo fp32 se publica como referencia y el resto de precisiones se construyen a partir de él.

La model card indica que las variantes que perdían calidad o no aportaban ganancia fueron eliminadas. No se detallan datos de entrenamiento, número de tokens, composición del dataset ni si hubo ajuste con RLHF o DPO.

## Capacidades

- Restauración de puntuación: inserta puntos, comas, signos de interrogación y exclamación en texto sin puntuar.
- Truecasing: aplica mayúsculas correctas a nombres propios y al inicio de oración.
- Soporte multilingüe orientado a idiomas romances (según el nombre del modelo base; la lista exacta de idiomas no está disponible).
- Ejecución en múltiples runtimes ONNX: Python, C++, C#, transformers.js, WebGPU, WASM, TensorRT, WebNN y NPU.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de razonamiento.

## Casos de uso

- Post-procesado de transcripciones ASR: tras un sistema de reconocimiento de voz que devuelve texto en minúsculas y sin signos, el modelo restaura puntuación y mayúsculas antes de mostrar el resultado al usuario o almacenarlo. Su tamaño reducido (36-144 MB) permite ejecutarlo en el mismo dispositivo que el ASR.
- Normalización de texto extraído por OCR: documentos escaneados suelen perder puntuación y capitalización; el modelo reconstruye ambos para mejorar la legibilidad y la calidad de índices de búsqueda.
- Preprocesado para modelos de lenguaje: alimentar a un LLM con texto correctamente puntuado mejora la calidad de resúmenes y traducciones; el modelo actúa como paso previo en el pipeline.
- Despliegue en navegador con transformers.js o WebGPU: la precisión fp16 (72 MB) o q8 (36 MB) permite ejecutar la puntuación en cliente sin servidor, útil en editores de texto web o formularios.
- Procesamiento por lotes en CPU: la precisión q8 (36 MB, 128,9 textos/s en un Intel i7-8700K) es adecuada para normalizar grandes volúmenes de texto en servidores sin GPU.
- Servicio de alta concurrencia en GPU: con fp16 se alcanzan 3112,7 textos/s en una RTX 4070 Ti, lo que permite atender peticiones de puntuación en tiempo real dentro de una API.
- Integración en pipelines de subtitulado: generar subtítulos con puntuación correcta a partir de transcripciones sin puntuar, mejorando la experiencia de lectura.

## Benchmarks y rendimiento

La model card proporciona métricas de calidad (punct_f1 en fleurs-fr, en %) y rendimiento medido en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29:

| Precisión | Tamaño | Ejecuta en | Calidad (punct_f1, %) | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 72 MB | GPU, CPU, WebGPU, WASM | 81,18 | 3112,7 textos/s (GPU) | 291 MB |
| fp32 | 144 MB | GPU, CPU, WebGPU, WASM | 81,18 | 2396,8 textos/s (GPU) | 371 MB |
| fp8 | 36 MB | TensorRT, CUDA | 81,49 | 3350,4 textos/s | 232 MB |
| int16 | 87 MB | NPU, CPU, WebNN, WASM | 81,20 | no disponible | no disponible |
| mxfp4 | 44 MB | TensorRT, CPU | 83,34 | no disponible | no disponible |
| q8 | 36 MB | CPU, WASM | 81,65 | 128,9 textos/s | 89 MB |

La fidelidad se mide como similitud coseno de las salidas frente al grafo fp32 (1 = idéntico). La velocidad y memoria de fp8 son la ganancia sobre fp16 en TensorRT aplicada a la fila de fp16. Los valores vacíos no se midieron en las condiciones propias de esa precisión.

## Requisitos de hardware

- VRAM estimada: entre 89 MB (q8 en CPU) y 371 MB (fp32) de memoria de proceso en carga ligera; un lote mayor o el pool de memoria por defecto de ONNX Runtime incrementan el consumo.
- GPU recomendadas: NVIDIA RTX 4070 Ti (12 GB) es la referencia medida; cualquier GPU con soporte CUDA puede ejecutar fp16/fp32. fp8 requiere TensorRT o CUDA; mxfp4 requiere TensorRT o CPU.
- Cabe en GPU de consumo: sí, con amplio margen; el grafo fp32 (144 MB) y fp16 (72 MB) caben en cualquier GPU moderna.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), transformers.js, WebGPU, WASM, WebNN, TensorRT y NPU.
- Latencia y throughput estimados: 3112,7 textos/s en fp16 con GPU; 2396,8 textos/s en fp32 con GPU; 3350,4 textos/s en fp8 con TensorRT; 128,9 textos/s en q8 con CPU (i7-8700K).

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El modelo base `1-800-BAD-CODE/punctuation_fullstop_truecase_romance` es la referencia directa, y esta versión ONNX ofrece las mismas métricas de calidad (81,18-83,34 punct_f1 en fleurs-fr) con mayor portabilidad de ejecución. No se han encontrado datos de otros modelos de puntuación romance en la información disponible.

## Limitaciones y advertencias

- No se documentan sesgos conocidos del modelo base.
- Riesgo de alucinación: no aplica en el sentido habitual de generación de texto, pero la puntuación insertada puede ser incorrecta en textos ambiguos o con estructuras atípicas.
- La lista exacta de idiomas soportados no está disponible; el nombre sugiere idiomas romances, pero no se detalla cuáles.
- La longitud de contexto no está documentada, lo que dificulta planificar el procesamiento de textos largos.
- Licencia apache-2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de licencia.
- La calidad se ha medido solo en fleurs-fr (francés); el rendimiento en otros idiomas romances no está cuantificado.
- Las métricas de velocidad y memoria se midieron en condiciones concretas (RTX 4070 Ti, i7-8700K, ONNX Runtime 1.29); otros hardware pueden dar resultados distintos.
- La precisión fp8 depende de TensorRT o CUDA; mxfp4 depende de TensorRT o CPU, lo que restringe su portabilidad.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/punctuation_fullstop_truecase_romance-ONNX
- Modelo base: https://huggingface.co/1-800-BAD-CODE/punctuation_fullstop_truecase_romance
