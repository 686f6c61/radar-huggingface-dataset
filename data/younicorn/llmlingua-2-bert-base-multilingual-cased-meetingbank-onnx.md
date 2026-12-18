# Younicorn/llmlingua-2-bert-base-multilingual-cased-meetingbank-ONNX

## Resumen

`Younicorn/llmlingua-2-bert-base-multilingual-cased-meetingbank-ONNX` es un paquete de grafos ONNX cuantizados del modelo `microsoft/llmlingua-2-bert-base-multilingual-cased-meetingbank`, un modelo BERT-base multilingue especializado en compresion de prompts mediante clasificacion de tokens (token classification). El autor, Younicorn, publica en un unico repositorio todas las precisiones disponibles (`fp16`, `fp8`, `int16`, `yd-q4sf16` y `q4f16`), con pesos externos adyacentes en ficheros `*.onnx_data`.

El modelo resuelve un problema concreto de ingenieria de contexto: identificar que tokens de un prompt son prescindibles para reducir su longitud antes de enviarlo a un LLM, manteniendo la calidad de la tarea (se reporta un 77,00 % de tokens conservados en la tarea prompt compression squad-en). Su relevancia practica esta en que cualquier runtime de ONNX Runtime (Python, C++, C#, transformers.js) puede cargar los grafos directamente, incluido el navegador via WebGPU o WASM con onnxruntime-web 1.30 o superior.

Al tratarse de una conversion cuantizada y no de un modelo nuevo, el valor anadido esta en el empaquetado multprecision y en las mediciones de tamano, velocidad y memoria publicadas por el autor sobre una RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-base (transformer encoder), tarea de token classification |
| Parametros totales | no disponible (modelo base BERT-base; el repo ocupa 1,5 GB con todas las precisiones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, fp8 (FP8 E4M3, W8A8), int16 (activaciones int16, pesos int8, A16W8), yd-q4sf16 (Youni Dynamic, 4,5 bits de media con computo fp16), q4f16 (pesos 4 bits, computo fp16) |
| Idiomas soportados | no disponible (el nombre del modelo base indica multilingue con casing) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo subyacente es `microsoft/llmlingua-2-bert-base-multilingual-cased-meetingbank`, un BERT-base multilingue con casing afinado para token classification sobre el corpus MeetingBank, orientado a la compresion de prompts de LLMLingua-2. La salida es una etiqueta por token que permite decidir que tokens conservar y cuales eliminar antes de enviar el prompt a un LLM.

El repositorio de Younicorn no entrena un modelo nuevo: convierte el modelo base a grafos ONNX en varias precisiones y publica las mediciones de fidelidad, velocidad y memoria. La fidelidad se mide como similitud coseno de las salidas frente al grafo float32 (1 = identico). Los grafos float32 de referencia no se publican. Las variantes que perdian calidad o no aportaban mejora fueron eliminadas y no aparecen listadas.

## Capacidades

- Clasificacion de tokens para compresion de prompts: identifica tokens prescindibles y reduce la longitud del contexto enviado al LLM.
- Ejecucion en multiples runtimes: cualquier programa de ONNX Runtime (Python, C++, C#, transformers.js).
- Ejecucion en navegador: WebGPU y WASM mediante onnxruntime-web 1.30 o superior.
- Ejecucion en GPU (CUDA, TensorRT), CPU, NPU y WebNN segun la precision.
- Multilingue: el modelo base es multilingue con casing (idiomas concretos no disponibles).
- No dispone de generacion de texto, tool calling, agentes ni modo thinking: es un modelo discriminativo de etiquetado por token.

## Casos de uso

- Compresion de prompts en produccion: antes de llamar a un LLM, se pasa el prompt por el grafo ONNX para eliminar tokens redundantes y reducir coste por token y latencia, con un 77,00 % de tokens conservados en squad-en.
- Preprocesado en pipelines RAG: comprimir el contexto recuperado antes de incluirlo en el prompt final, reduciendo la ventana consumida sin cambiar la tarea.
- Ejecucion en navegador: integrar la compresion en una aplicacion web con onnxruntime-web (WebGPU o WASM) para reducir el tamano de las peticiones enviadas a un backend LLM.
- Servicio de compresion en CPU: con `yd-q4sf16` (112 MB) o `int16` (455 MB) se puede desplegar en servidores sin GPU y procesar lotes de prompts.
- Aceleracion en GPU con TensorRT: usar `fp8` (178 MB, 182,5 textos/s) para maximizar throughput en un servicio de compresion de alta carga.
- Despliegue en dispositivos con NPU o WebNN: la precision `int16` (A16W8) esta pensada para NPU, CPU, WebNN y WASM.
- Integracion en herramientas de desarrollo: plugin o CLI en C++/C# que comprime prompts localmente antes de enviarlos a APIs de LLM.

## Benchmarks y rendimiento

Mediciones publicadas por el autor sobre una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29. La calidad es el porcentaje de tokens conservados en prompt compression squad-en (mayor es mas fidelidad al comportamiento del modelo base); la fidelidad frente al grafo float32 es 1 en todas las precisiones listadas.

| Precision | Tamano | Ejecuta en | Calidad (tokens conservados, %) | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 355 MB | GPU, CPU, WebGPU, WASM | 77,00 | 147,0 textos/s (GPU) | 623 MB |
| fp8 | 178 MB | TensorRT, CUDA | 77,00 | 182,5 textos/s | 519 MB |
| int16 | 455 MB | NPU, CPU, WebNN, WASM | 77,00 | no disponible | no disponible |
| yd-q4sf16 | 112 MB | GPU, CPU, WebGPU, WASM | 77,00 | 133,1 textos/s (GPU) | 331 MB |
| q4f16 | 233 MB | GPU, CPU, WebGPU, WASM | 76,50 | 109,4 textos/s (GPU) | 445 MB |

Notas del autor: la velocidad y memoria de `fp8` son su ganancia sobre `fp16` en TensorRT aplicada a la fila de `fp16`. La memoria es la del proceso en carga ligera; un lote mayor o el pool de memoria por defecto de ONNX Runtime consumen mas. No se publican resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) porque el modelo no es generativo.

## Requisitos de hardware

- VRAM estimada: entre 331 MB (`yd-q4sf16`) y 623 MB (`fp16`) de memoria de proceso en carga ligera segun la tabla del autor.
- GPU recomendadas: el autor midio sobre una RTX 4070 Ti (12 GB); `fp8` requiere TensorRT o CUDA; el resto funciona en GPU con CUDA, CPU, WebGPU, WASM, NPU o WebNN segun la precision.
- Cabe en cualquier GPU consumer: el grafo mas grande (`int16`, 455 MB) y el de mayor consumo (`fp16`, 623 MB) caben en GPUs de gama baja y en iGPU con WebGPU.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js), onnxruntime-web 1.30+ para WebGPU y WASM, TensorRT para `fp8`.
- Latencia y throughput: 182,5 textos/s con `fp8`, 147,0 con `fp16`, 133,1 con `yd-q4sf16` y 109,4 con `q4f16` en GPU (RTX 4070 Ti). No se publican cifras de CPU ni de latencia por peticion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repo (ONNX multprecision) | BERT-base (no disponible) | no disponible | 77,00 % tokens conservados (squad-en) | apache-2.0 | ONNX en HF |
| microsoft/llmlingua-2-bert-base-multilingual-cased-meetingbank | BERT-base (no disponible) | no disponible | referencia float32 | apache-2.0 | PyTorch en HF |
| microsoft/llmlingua-2-bert-base-multilingual-cased-meetingbank | BERT-base (no disponible) | no disponible | no disponible | apache-2.0 | PyTorch en HF |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo de token classification, no un LLM: no genera texto ni responde preguntas.
- La calidad de compresion se reporta solo para la tarea squad-en; el comportamiento en otros idiomas o dominios no esta documentado.
- Los grafos float32 de referencia no se publican, por lo que la fidelidad solo puede contrastarse con las cifras del autor.
- En navegador, el import `onnxruntime-web` antiguo no carga las capas de 8 bits (`yd-q4sf16`) y algunos grafos `fp16` dan salidas incorrectas; es necesario `onnxruntime-web/webgpu` 1.30 o superior para WebGPU.
- `fp8` solo funciona en TensorRT y CUDA; no es portable a CPU, WebGPU ni WASM.
- La memoria medida corresponde a carga ligera; lotes grandes o el pool de memoria por defecto de ONNX Runtime incrementan el consumo.
- Licencia apache-2.0: uso comercial permitido con las obligaciones habituales de atribucion y aviso de licencia.
- Riesgo de alucinacion no aplica directamente al ser un modelo discriminativo, pero una compresion agresiva puede eliminar informacion relevante del prompt.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/llmlingua-2-bert-base-multilingual-cased-meetingbank-ONNX
- Modelo base: https://huggingface.co/microsoft/llmlingua-2-bert-base-multilingual-cased-meetingbank
