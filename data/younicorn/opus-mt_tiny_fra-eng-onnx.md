# Younicorn/opus-mt_tiny_fra-eng-ONNX

## Resumen

`Younicorn/opus-mt_tiny_fra-eng-ONNX` es una reedición en formato ONNX del modelo de traducción automática `Helsinki-NLP/opus-mt_tiny_fra-eng`, un modelo Marian de traducción francés-inglés. Lo publica el usuario Younicorn y no introduce cambios en la arquitectura ni en los pesos de partida: su aportación es empaquetar los grafos ONNX en múltiples precisiones (fp32, fp16, int16, int8, q8, q4 y mxfp4) dentro de un mismo repositorio, con los pesos externos en ficheros `*.onnx_data`.

El interés práctico está en la portabilidad: al ser grafos ONNX, pueden cargarse directamente desde cualquier runtime compatible (Python, C++, C#, transformers.js), incluyendo ejecución en navegador vía WebGPU y WASM con onnxruntime-web 1.30 o superior. El repositorio ocupa 1,6 GB e incluye todas las variantes de precisión, lo que permite elegir el equilibrio entre tamaño, velocidad y fidelidad respecto al grafo fp32 de referencia.

La licencia es Apache 2.0, heredada del modelo base, y el pipeline declarado es `translation`. El modelo está orientado a un caso muy acotado (traducción directa francés a inglés) y con un número de descargas reducido (80) en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder para traducción neuronal) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32, fp16, int16 (A16W8), int8 estático (W8A8), q8 (int8 dinámico), q4 (pesos 4 bits), mxfp4 (MXFP4, bloques de 32) |
| Idiomas soportados | francés (fr) e inglés (en) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo subyacente es `Helsinki-NLP/opus-mt_tiny_fra-eng`, un Marian de la familia OPUS-MT de Helsinki-NLP. Marian es una arquitectura transformer encoder-decoder pensada para traducción automática neuronal, y la variante `tiny` reduce el tamaño respecto a los modelos OPUS-MT estándar para escenarios de recursos limitados. El repositorio de Younicorn no añade entrenamiento ni ajuste fino: se limita a exportar y cuantizar el modelo base a ONNX.

La innovación técnica de esta ficha está en el proceso de cuantización y en las métricas de fidelidad publicadas por el autor. La fidelidad se mide como similitud coseno entre las salidas de cada precisión y las del grafo fp32 sobre entradas reales (1 = idéntico). Las variantes que perdían calidad o no aportaban ganancia fueron eliminadas. Las mediciones se realizaron con ONNX Runtime 1.29 sobre una NVIDIA RTX 4070 Ti (12 GB) con CUDA y un Intel i7-8700K para las precisiones de CPU.

## Capacidades

- Traducción automática directa de francés a inglés (pipeline `translation`).
- Ejecución en múltiples backends ONNX Runtime: Python, C++, C#, transformers.js.
- Ejecución en navegador mediante WebGPU (con `onnxruntime-web/webgpu` 1.30 o superior) y WASM.
- Variantes optimizadas para NPU y WebNN (`int16`, `int8`), TensorRT (`int8`, `mxfp4`) y CPU/WASM (`q8`, `q4`).
- Soporte de pesos MXFP4 para GPUs que computan FP4.
- No dispone de tool calling, modo razonamiento, visión, audio ni capacidades de agente: es un modelo de traducción puro.

## Casos de uso

- Traducción de documentación técnica francófona a inglés en pipelines de CI: el grafo `q8` (34 MB, 121 runs/s en CPU) permite procesar lotes de textos cortos en un runner sin GPU.
- Traducción en el navegador sin backend: con `onnxruntime-web/webgpu` y la variante `fp16` (68 MB), una aplicación web puede traducir formularios o comentarios de usuario localmente sin enviar datos a un servidor.
- Preprocesado multilingüe en pipelines de NLP: normalizar corpus franceses a inglés antes de pasarlos a un modelo downstream (clasificación, búsqueda, embeddings).
- Atención al cliente en francés con backend inglés: traducir mensajes entrantes al inglés para un sistema de clasificación o enrutado entrenado en inglés, manteniendo baja latencia con `int8` en CPU.
- Despliegue en dispositivos edge o NPU: las variantes `int16` e `int8` (128 MB) están pensadas para NPU y WebNN, útiles en dispositivos con aceleradores de bajo consumo.
- Servicio de traducción de bajo coste en infraestructura CPU: con `q4` (76 MB, 73,7 runs/s) o `q8` (54 MB de memoria) se puede servir traducción francesa-inglesa en contenedores pequeños sin GPU.
- Traducción por lotes de registros o logs en francés: la fidelidad de `q8` (0,995) y `fp16` (1,000) respecto a fp32 permite procesar grandes volúmenes sin degradación apreciable.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad, tamaño, velocidad y memoria por precisión (medidas con ONNX Runtime 1.29 en RTX 4070 Ti 12 GB e Intel i7-8700K). No se publican benchmarks de calidad de traducción (BLEU, MMLU, etc.).

| Precisión | Tamaño | Ejecuta en | Fidelidad a fp32 | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp32 | 135 MB | GPU, CPU, WebGPU, WASM | referencia | 78,3 runs/s (GPU) | 393 MB |
| fp16 | 68 MB | GPU, CPU, WebGPU, WASM | 1,000 | 81,6 runs/s (GPU) | 329 MB |
| int16 | 128 MB | NPU, CPU, WebNN, WASM | 1,000 | no disponible | no disponible |
| int8 | 128 MB | NPU, TensorRT, CPU, WebNN, WASM | 0,984 | 79,2 runs/s (CPU) | 136 MB |
| q8 | 34 MB | CPU, WASM | 0,995 | 121,0 runs/s | 54 MB |
| q4 | 76 MB | CPU, WASM | 0,951 | 73,7 runs/s | 94 MB |
| mxfp4 | 43 MB | TensorRT, CPU | 0,946 | no disponible | no disponible |

Notas del autor: una "run" es una llamada de todos los componentes sobre entradas grabadas; la memoria es la del proceso en carga ligera; el tamaño es lo que carga un programa (decoder fusionado o su par separado, no ambos). Para `mxfp4`, ONNX Runtime 1.29 no tiene kernel que compute FP4 en la máquina de pruebas, así que la calidad se midió decodificando los pesos a float16 (sin velocidad ni memoria).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; la memoria de proceso medida varía entre 54 MB (`q8`) y 393 MB (`fp32`) en carga ligera.
- GPU recomendadas: cualquiera compatible con CUDA para `fp32`/`fp16`; TensorRT para `int8`/`mxfp4`; GPUs con cómputo FP4 para `mxfp4`.
- Cabe en GPU consumer: sí, con margen amplio; las pruebas se hicieron en una RTX 4070 Ti (12 GB), pero el consumo de memoria es de cientos de MB, por lo que cualquier GPU consumer moderna es suficiente.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js), `onnxruntime-web` (WebGPU y WASM, versión 1.30+), TensorRT, WebNN, NPU.
- Latencia y throughput: 78,3 runs/s (fp32, GPU), 81,6 runs/s (fp16, GPU), 79,2 runs/s (int8, CPU), 121,0 runs/s (q8), 73,7 runs/s (q4). No se da latencia por token.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Younicorn/opus-mt_tiny_fra-eng-ONNX | Marian | fr→en | no disponible | apache-2.0 | ONNX (7 precisiones) | Cuantizado, portable a navegador |
| Helsinki-NLP/opus-mt_tiny_fra-eng | Marian | fr→en | no disponible | apache-2.0 | PyTorch/safetensors | Modelo base sin cuantizar |
| Helsinki-NLP/opus-mt-fr-en | Marian | fr→en | no disponible | apache-2.0 | PyTorch | Variante estándar (no tiny) de OPUS-MT |

La comparativa se limita a la familia OPUS-MT porque no se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas en la información proporcionada.

## Limitaciones y advertencias

- Modelo de traducción unidireccional francés→inglés; no soporta otros pares de idiomas ni tareas generativas.
- No se han publicado métricas de calidad de traducción (BLEU, COMET, etc.); la fidelidad publicada es respecto al grafo fp32, no respecto a traducciones humanas.
- La variante `q4` pierde calidad apreciable (fidelidad 0,951) y `mxfp4` aún más (0,946); para producción conviene `q8` (0,995) o `fp16` (1,000).
- `mxfp4` no tiene kernel de cómputo FP4 en ONNX Runtime 1.29; su velocidad y memoria no están medidas y requiere GPUs con soporte FP4.
- En navegador, el proveedor WebGPU antiguo de `onnxruntime-web` (importación simple) da salidas incorrectas con algunos grafos `fp16`; hay que usar `onnxruntime-web/webgpu` 1.30+.
- La longitud de contexto no está documentada; los modelos Marian tienen límites de secuencia cortos en la práctica, pero el dato no está disponible en la información proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero conviene conservar avisos de atribución del modelo base.
- Repositorio poco adoptado (80 descargas, 0 likes) y sin mantenimiento declarado; validar el comportamiento antes de usarlo en producción.
- Riesgo de alucinación y sesgos heredados del modelo base OPUS-MT, no evaluados en esta ficha.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/opus-mt_tiny_fra-eng-ONNX
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt_tiny_fra-eng
