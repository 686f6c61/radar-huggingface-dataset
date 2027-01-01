# Younicorn/opus-mt-ur-en-ONNX

## Resumen

`Younicorn/opus-mt-ur-en-ONNX` es un repositorio de grafos ONNX generados a partir del modelo de traduccion automatica `Helsinki-NLP/opus-mt-ur-en`, un sistema Marian entrenado para traducir de urdu (`ur`) a ingles (`en`). El autor, Younicorn, publica en un unico repositorio todas las precisiones disponibles (`fp16`, `fp8`, `int16`, `int8`, `q8`, `yd-q4sf16` y `mxfp4`), de modo que cualquier runtime compatible con ONNX Runtime puede cargar el modelo directamente en Python, C++, C#, transformers.js o en navegador con WebGPU/WASM.

El modelo resuelve la necesidad de ejecutar traduccion urdu-ingles en entornos con recursos limitados (CPU, GPU de consumo, navegador o NPU), ofreciendo variantes cuantizadas de entre 119 MB y 280 MB con fidelidad medida frente al grafo en float32 de entre 0,963 y 1,000 segun la precision. El repositorio ocupa 3,3 GB en total e incluye pesos externos (`*.onnx_data`). Es relevante ahora porque la publicacion de grafos ONNX multprecision permite desplegar traduccion sin depender de frameworks de deep learning completos y con soporte de WebGPU y WASM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer seq2seq) exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, fp8 (E4M3 W8A8), int16 (A16W8), int8 (W8A8 estatico), q8 (int8 dinamico), yd-q4sf16 (4,5 bits media, computo fp16), mxfp4 (4-bit float en bloques de 32) |
| Idiomas soportados | urdu (`ur`), ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo base es `Helsinki-NLP/opus-mt-ur-en`, un sistema de traduccion neuronal de arquitectura Marian (transformer encoder-decoder) entrenado sobre corpus paralelos multilingues del proyecto OPUS. El repositorio de Younicorn no reentrena el modelo: exporta el grafo original a formato ONNX y genera variantes cuantizadas a partir de un grafo de referencia en float32 (que no se publica).

Las variantes se construyen con distintas estrategias de precision: `fp16` en pesos y computo; `fp8` con pesos y activaciones E4M3 (W8A8); `int16` con activaciones int16 y pesos int8 (A16W8); `int8` estatico (W8A8); `q8` dinamico; `yd-q4sf16` (cuantizacion "Youni Dynamic" de 4,5 bits de media con computo en float16); y `mxfp4` con pesos de 4 bits en formato float y bloques de 32 con una escala compartida (OCP Microscaling). Las variantes que perdian calidad o no aportaban mejora fueron descartadas. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Traduccion automatica unidireccional de urdu a ingles.
- Ejecucion en multiples backends ONNX Runtime: Python, C++, C#, transformers.js y navegador.
- Soporte de WebGPU (via `onnxruntime-web/webgpu` 1.30 o posterior) y WASM.
- Multiples precisiones seleccionables segun el hardware: GPU, CPU, NPU, WebNN, TensorRT y WASM.
- Capacidades de tool calling, agentes, vision, audio o modo pensamiento: no disponibles.

## Casos de uso

- Traduccion en navegador: usar la variante `q8` (141 MB) con WASM o la `fp16` (280 MB) con WebGPU permite traducir texto urdu a ingles en cliente sin servidor, con fidelidad de 0,994 y 1,000 respectivamente frente a float32.
- Procesamiento por lotes en CPU: la variante `int8` rinde 37,3 ejecuciones por segundo en un Intel i7-8700K con 461 MB de memoria, adecuada para traducir volumenes moderados en servidores sin GPU.
- Despliegue en GPU de consumo: la variante `fp16` alcanza 32,6 ejecuciones por segundo en una RTX 4070 Ti con 1.261 MB de memoria; `yd-q4sf16` ocupa 119 MB y logra 35,5 ejecuciones por segundo con fidelidad 0,990.
- Integracion en aplicaciones moviles o embebidas: `int16` (232 MB) esta pensada para NPU, CPU, WebNN y WASM, con fidelidad 1,000 frente a float32.
- Inferencia de baja latencia con TensorRT: `fp8` (231 MB, fidelidad 0,997) y `mxfp4` (169 MB, fidelidad 0,963) estan orientadas a GPUs con soporte de FP8 y FP4, aunque `mxfp4` no tiene mediciones de velocidad en el entorno de pruebas del autor.
- Traduccion en pipelines de C# o C++: cualquier programa con ONNX Runtime puede cargar los grafos directamente, util en aplicaciones de escritorio o servicios empresariales sin dependencia de Python.

## Benchmarks y rendimiento

El autor publica mediciones de fidelidad (similitud coseno de las salidas frente al grafo float32), velocidad y memoria en una NVIDIA RTX 4070 Ti (12 GB) con CUDA y un Intel i7-8700K, usando ONNX Runtime 1.29. Una ejecucion corresponde a una llamada de cada componente sobre entradas grabadas. No se publican resultados de benchmarks estandar (BLEU, MMLU, HumanEval, GSM8K, etc.).

| Precision | Tamano | Plataformas | Fidelidad a float32 | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 280 MB | GPU, CPU, WebGPU, WASM | 1,000 | 32,6 ejec/s (GPU) | 1.261 MB |
| fp8 | 231 MB | TensorRT, CUDA | 0,997 | no disponible | no disponible |
| int16 | 232 MB | NPU, CPU, WebNN, WASM | 1,000 | no disponible | no disponible |
| int8 | 232 MB | NPU, TensorRT, CPU, WebNN, WASM | 0,996 | 37,3 ejec/s (CPU) | 461 MB |
| q8 | 141 MB | CPU, WASM | 0,994 | 26,8 ejec/s | 173 MB |
| yd-q4sf16 | 119 MB | GPU, CPU, WASM | 0,990 | 35,5 ejec/s (GPU) | 981 MB |
| mxfp4 | 169 MB | TensorRT, CPU | 0,963 | no disponible | no disponible |

## Requisitos de hardware

- Memoria estimada: entre 173 MB (`q8`) y 1.261 MB (`fp16`) segun la precision, medidos en carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime incrementan el consumo.
- GPU recomendadas: el autor prueba en una RTX 4070 Ti (12 GB); `fp8` y `mxfp4` requieren GPUs con soporte de FP8 o FP4 (TensorRT o CUDA). No hay datos para A100, H100 ni otras GPUs.
- GPU de consumo: todas las variantes caben en esa categoria; incluso `fp16` usa aproximadamente 1,3 GB de memoria.
- CPU: `int8` alcanza 37,3 ejecuciones por segundo en un i7-8700K; `q8` 26,8 ejecuciones por segundo.
- Opciones de despliegue: ONNX Runtime en Python, C++, C#, transformers.js, onnxruntime-web (WebGPU con version 1.30 o posterior, WASM), TensorRT, WebNN y NPU. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: solo se han publicado las cifras de la tabla anterior; no hay datos de latencia p50/p99.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/opus-mt-ur-en-ONNX | no disponible | no disponible | fidelidad 0,963-1,000 frente a float32; hasta 37,3 ejec/s | Apache 2.0 | ONNX multprecision |
| Helsinki-NLP/opus-mt-ur-en | no disponible | no disponible | modelo base en formato original (PyTorch) | Apache 2.0 | Hugging Face |
| Otras exportaciones ONNX de modelos Marian | no disponible | no disponible | no disponible | variable | no disponible |

No se dispone de datos publicados sobre otros modelos comparables de traduccion urdu-ingles en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: inherente a los modelos de traduccion neuronal; no se documenta una evaluacion especifica en el repositorio.
- El modelo solo traduce de urdu a ingles (unidireccional); no cubre otras direcciones ni idiomas.
- La longitud de contexto no esta especificada; los sistemas Marian tienen ventanas limitadas.
- `mxfp4` presenta la fidelidad mas baja (0,963) y no tiene mediciones de velocidad; su calidad se midio decodificando los pesos a float16 porque ONNX Runtime 1.29 carece de kernels de computo FP4 en el equipo de pruebas.
- En navegador, las variantes `fp16` pueden dar salidas incorrectas si se usa el proveedor WebGPU del import `onnxruntime-web` clasico; es necesario `onnxruntime-web/webgpu` 1.30 o posterior.
- Los grafos en float32 de referencia no se publican.
- No se dispone de evaluacion BLEU ni de calidad traductologica mas alla de la similitud coseno frente a float32.
- Licencia Apache 2.0, heredada del modelo base, permite uso comercial sin restricciones adicionales documentadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/opus-mt-ur-en-ONNX
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-ur-en
