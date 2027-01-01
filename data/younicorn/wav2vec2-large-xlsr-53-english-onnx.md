# Younicorn/wav2vec2-large-xlsr-53-english-ONNX

## Resumen

`wav2vec2-large-xlsr-53-english-ONNX` es la exportación a ONNX de `jonatasgrosman/wav2vec2-large-xlsr-53-english`, un modelo de reconocimiento automático del habla (ASR) en inglés basado en la arquitectura wav2vec2-large con preentrenamiento XLSR-53. Lo publica el usuario Younicorn y ofrece, en un único repositorio, grafos ONNX en tres precisiones (`fp16`, `q8f16`, `int16`) junto con sus pesos externos (`*.onnx_data`), de modo que cualquier runtime de ONNX Runtime (Python, C++, C#, transformers.js) pueda cargarlos directamente.

La relevancia de esta ficha está en que el modelo original está pensado para ejecutarse en PyTorch, mientras que esta versión empaqueta las variantes cuantizadas y de precisión reducida, con métricas medidas por el autor sobre una NVIDIA RTX 4070 Ti (12 GB) e Intel i7-8700K con ONNX Runtime 1.29. Eso permite desplegar ASR en GPU de 12 GB, en CPU, en NPU o en navegador vía WebGPU (onnxruntime-web 1.30 o superior) y WASM.

El modelo traduce audio en inglés a texto (pipeline `automatic-speech-recognition`), se licencia en Apache-2.0 y ocupa 1.3 GB en el repositorio. No dispone de cifras detalladas de parámetros en la información proporcionada; la ficha se limita a los datos publicados por el autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | wav2vec2-large (transformer acústico con preentrenamiento XLSR-53), exportado a ONNX |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | `fp16`, `q8f16` (pesos int8, cómputo fp16), `int16` (activaciones int16, pesos int8, A16W8) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (grafos `onnx/{component}_{precision}.onnx` con pesos externos `*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo base `jonatasgrosman/wav2vec2-large-xlsr-53-english` procede de wav2vec2-large con preentrenamiento XLSR-53 (aprendizaje autosupervisado multilingüe en 53 idiomas), afinado posteriormente para ASR en inglés. La model card de la exportación ONNX no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; solo referencia los conjuntos Mozilla Foundation Common Voice 6.0 y el evento Robust Speech / XLSR fine-tuning week mediante etiquetas.

La aportación de esta versión es la conversión a ONNX Runtime con tres precisiones cuantizadas. El autor indica que las variantes que perdían calidad o no aportaban ventajas se eliminaron y no se listan; los grafos en float32 no se publican, pero son la referencia a partir de la que se construyen las demás. La fidelidad de cada precisión respecto a float32 se mide con la similitud coseno de las salidas sobre entradas reales (1 = idéntico), y la calidad con la alineación de FLEURS `en_us` dentro de una tolerancia, expresada en porcentaje.

## Capacidades

- Reconocimiento automático del habla (ASR) en inglés: convierte audio en texto.
- Inferencia en múltiples entornos de ejecución: Python, C++, C# y transformers.js mediante ONNX Runtime.
- Ejecución en GPU (CUDA), CPU, NPU, WebGPU y WASM según la precisión elegida.
- Disponibilidad de variantes optimizadas para distintos hardware: `fp16` para GPU/CPU/WebGPU/WASM, `q8f16` para GPU/CPU/WebGPU/WASM, `int16` para NPU/CPU/WebNN/WASM.
- No se han documentado en la información disponible capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio generativo ni modo de razonamiento (thinking).

## Casos de uso

- Transcripción de reuniones y llamadas en inglés en local: el grafo `q8f16` (348 MB) se puede cargar en una GPU de 12 GB con ONNX Runtime (CUDA) y ofrece ~7,1 clips/s, suficiente para transcribir audio en tiempo real con menor huella de memoria (~795 MB).
- Despliegue en navegador: con `onnxruntime-web` 1.30 o superior y el proveedor WebGPU (`import 'onnxruntime-web/webgpu'`), los grafos `fp16` y `q8f16` pueden ejecutarse en cliente para dictado web en inglés; para WASM se recomienda la ruta estándar.
- Servidores de subtitulado sin GPU: la variante `int16` orientada a CPU, NPU y WebNN permite correr ASR en máquinas con aceleradores integrados o NPUs de bajo consumo, sin depender de CUDA.
- Integración en aplicaciones .NET o C++: al publicar pesos externos (`*.onnx_data`) y grafos ONNX estándar, se puede integrar en servicios nativos sin dependencias de PyTorch.
- Análisis de grabaciones de atención al cliente en inglés: lotes de audio procesados con ONNX Runtime y batch moderado en GPU; el autor advierte que lotes mayores o el pool de memoria por defecto aumentan el consumo.
- Evaluación de pipelines ASR comparando precisiones: la tabla de calidad de alineación FLEURS `en_us` (fp16 99,73; q8f16 99,29; int16 98,75) permite elegir el compromiso entre tamaño y calidad en cada caso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks convencionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor publica medidas de calidad, fidelidad, velocidad y memoria sobre RTX 4070 Ti (12 GB) e Intel i7-8700K con ONNX Runtime 1.29:

| Precisión | Tamaño | Ejecución | Calidad (alineación FLEURS en_us, %) | Fidelidad a float32 | Velocidad | Memoria |
|---|---|---|---|---|---|---|
| `fp16` | 632 MB | GPU, CPU, WebGPU, WASM | 99,73 | 1,000 | 7,5 clips/s (GPU) | 1.065 MB |
| `q8f16` | 348 MB | GPU, CPU, WebGPU, WASM | 99,29 | 1,000 | 7,1 clips/s (GPU) | 795 MB |
| `int16` | 356 MB | NPU, CPU, WebNN, WASM | 98,75 | 1,000 | no disponible | no disponible |

No resultan evaluables comparativas directas con modelos similares porque el autor no las publica.

## Requisitos de hardware

- Memoria recomendada según la precisión: ~1.065 MB para `fp16`, ~795 MB para `q8f16`; los datos de `int16` no están publicados.
- GPU recomendadas: el autor valida sobre una NVIDIA RTX 4070 Ti (12 GB) con CUDA. No se indica compatibilidad con A100, H100 ni otras tarjetas.
- Cabe en GPU de consumo: sí, las cifras medidas caben en 12 GB; no se documenta comportamiento en tarjetas menores.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, `transformers.js`); en navegador `onnxruntime-web` 1.30 o superior con WebGPU y WASM. No se menciona vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~7,5 clips/s (GPU) en `fp16` y ~7,1 clips/s (GPU) en `q8f16`; no se publica latencia por clip ni no desempeño de `int16`.

## Comparativa con modelos similares

| Modelo | Tipo | Precisión / tamaño | Idiomas | Licencia | Observaciones |
|---|---|---|---|---|---|
| `Younicorn/wav2vec2-large-xlsr-53-english-ONNX` | ONNX, ASR | fp16/q8f16/int16, 348–632 MB por programa | en | Apache-2.0 | Incluye WebGPU/WASM; grafos ONNX y pesos externos |
| `jonatasgrosman/wav2vec2-large-xlsr-53-english` | PyTorch, ASR | solo fp32 (no publicada en este repo) | en | Apache-2.0 | Modelo base original; requiere PyTorch |
| Otros modelos ASR en inglés | no disponible | no disponible | no disponible | no disponible | No hay datos en la información proporcionada |

## Limitaciones y advertencias

- Idioma: solo inglés; no se garantiza comportamiento en otras lenguas.
- Sesgos: no se documentan, pero es esperable que un modelo entrenado con datasets de habla (Common Voice, FLEURS) herede sesgos de acento, género y calidad de audio presentes en esos corpus.
- Riesgo de alucinación: los ASR pueden producir transcripciones plausibles pero incorrectas en audio ruidoso o con acentos atípicos; no hay métricas de WER publicadas en la información disponible.
- Limitaciones de contexto: no se especifica longitud máxima de audio soportada.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el usuario debe cumplir sus condiciones de atribución y avisos.
- Caveat de WebGPU: en `onnxruntime-web` < 1.30 el proveedor WebGPU antiguo no soporta capas de 8 bits (`q8f16`) y algunos grafos `fp16` producen salidas incorrectas; es necesario importar `onnxruntime-web/webgpu` (1.30+).
- Memoria: un batch mayor o el pool de memoria por defecto de ONNX Runtime incrementan el consumo por encima de las cifras medidas en carga ligera.
- Calidad de la cuantización: `int16` es la variante con menor alineación FLEURS (98,75 % frente a 99,73 % de `fp16`), por lo que conviene evaluar el impacto en el caso de uso.
- No se publican grafos float32 de referencia, lo que dificulta auditorías de fidelidad por parte del usuario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Younicorn/wav2vec2-large-xlsr-53-english-ONNX
- Modelo base: https://huggingface.co/jonatasgrosman/wav2vec2-large-xlsr-53-english
- Conjunto Common Voice 6.0 (referenciado en etiquetas): https://huggingface.co/datasets/mozilla-foundation/common_voice_6_0
- ONNX Runtime Web: https://www.npmjs.com/package/onnxruntime-web
- No se encontraron papers, blogs, repos adicionales ni demos en la información proporcionada.
