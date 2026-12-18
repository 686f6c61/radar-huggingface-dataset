# Younicorn/moonshine-base-ja-ONNX

## Resumen

`Younicorn/moonshine-base-ja-ONNX` es la exportación a formato ONNX del modelo de reconocimiento automático del habla (ASR) `UsefulSensors/moonshine-base-ja`, una variante en japonés de la familia Moonshine. El repositorio agrupa en un único paquete todas las precisiones de cuantización del modelo base (fp32, fp16, q8f16, int16, q8, yd-q4mf16, q4f16 y q4), de modo que cualquier runtime compatible con ONNX Runtime puede cargar los grafos directamente desde Python, C++, C#, WebGPU o WASM.

El interés práctico de esta ficha reside en que el modelo está orientado a inferencia en el borde y en navegador: los grafos cuantizados ocupan entre 60 MB y 98 MB, frente a los 247 MB del grafo fp32 de referencia, con fidelidad medida frente a float32 de entre 0,856 y 1,000 según la precisión. El autor publica además mediciones de velocidad y memoria sobre una RTX 4070 Ti (12 GB) e un Intel i7-8700K con ONNX Runtime 1.29, lo que permite estimar requisitos de despliegue con datos reales y no teóricos.

La relevancia actual del repositorio es la de servir como distribución lista para producción de un ASR japonés pequeño y cuantizado, con soporte explícito de WebGPU y WASM, y con la advertencia de que las capas de 8 bits requieren `onnxruntime-web` 1.30 o superior en el navegador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Moonshine de tipo encoder-decoder para ASR; detalles de capas y atención no disponibles en la información proporcionada) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32, fp16, q8f16, int16 (A16W8), q8 (int8 dinámico), yd-q4mf16 (4,85 bits de media), q4f16, q4 |
| Idiomas soportados | japonés (variante `-ja` del modelo base); lista oficial de idiomas no disponible |
| Licencia | other — `base-model-licence`, heredada de `UsefulSensors/moonshine-base-ja` |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |
| Tamaño del repositorio | 2,9 GB |
| Pipeline | automatic-speech-recognition |
| Librería | onnx |
| Modelo base | UsefulSensors/moonshine-base-ja |
| Descargas / likes | 76 descargas, 0 likes |
| Fecha de creación / actualización | 2026-12-12 / 2026-12-15 |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo base más allá de su pertenencia a la familia Moonshine y su tarea de reconocimiento automático del habla. Tampoco se detallan el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO. Lo que sí está documentado es la estructura de la exportación ONNX: cada componente del modelo se publica como `onnx/{component}_{precision}.onnx` acompañado de sus pesos externos `*.onnx_data`, y existe un grafo float32 de referencia a partir del cual se construyen las demás precisiones.

Las precisiones publicadas y su definición técnica son: `fp32` (pesos y cómputo en float32), `fp16` (pesos y cómputo en float16), `q8f16` (pesos de 8 bits con cómputo en float16), `int16` (activaciones int16 y pesos int8, esquema A16W8), `q8` (int8 dinámico en pesos y activaciones), `yd-q4mf16` (Youni Dynamic, 4,85 bits de media con cómputo en float16), `q4f16` (pesos de 4 bits con cómputo en float16) y `q4` (pesos de 4 bits con cómputo en float32). El autor indica que las variantes que perdían calidad o no aportaban ganancia fueron eliminadas y no aparecen listadas. Una restricción concreta de la exportación: `int16` no incluye `decoder_with_past_model`, por lo que debe tomarse el de `fp16`.

## Capacidades

- Reconocimiento automático del habla en japonés, con pipeline `automatic-speech-recognition`.
- Inferencia en múltiples precisiones seleccionables según el compromiso calidad/velocidad/memoria deseado.
- Ejecución en GPU (CUDA), CPU, WebGPU y WASM mediante ONNX Runtime.
- Carga directa desde Python, C++, C# y transformers.js.
- Ejecución en navegador con `onnxruntime-web` 1.30 o superior para WebGPU; WASM funciona desde cualquiera de las dos importaciones.
- Soporte de aceleración en NPU y WebNN en la precisión `int16`.
- No se documentan en la información disponible capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio generativo ni modo de pensamiento.

## Casos de uso

- Transcripción de audio en el navegador: con los grafos `q8f16` (82 MB) o `q4f16` (60 MB) y `onnxruntime-web/webgpu` 1.30+, se puede transcribir voz japonesa en cliente sin enviar el audio a un servidor, lo que reduce latencia y coste de infraestructura.
- Subtitulado y actas de reuniones en japonés: el modelo base está especializado en japonés, por lo que encaja en pipelines de transcripción de reuniones o clases con audio de un solo idioma, usando `fp16` o `q8f16` en GPU para mayor fidelidad.
- Asistentes de voz embebidos en dispositivos: la precisión `int16` (115 MB, A16W8) está pensada para NPU, WebNN y CPU, lo que permite integrar ASR en hardware de bajo consumo sin GPU dedicada.
- Procesamiento por lotes en CPU: con `q8` (63 MB, 4,0 runs/s) o `q4` (98 MB, 10,1 runs/s) se puede transcribir audio en servidores sin GPU, aceptando una fidelidad frente a float32 de 0,895 y 0,856 respectivamente.
- Aplicaciones de escritorio en C# o C++: al publicarse como grafos ONNX con pesos externos, cualquier programa ONNX Runtime en esos lenguajes carga los modelos directamente, sin dependencias de Python.
- Evaluación y validación de cuantizaciones: el repositorio incluye el grafo `fp32` de referencia junto a todas las variantes, lo que permite medir fidelidad (cosine similarity) y decidir la precisión óptima para un despliegue concreto.
- Prototipado rápido con transformers.js: la disponibilidad de grafos WASM permite probar el reconocedor en una aplicación web antes de decidir el despliegue definitivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks académicos (WER, MMLU, etc.) en la información disponible. El autor sí publica mediciones de fidelidad, velocidad y memoria de cada precisión, tomadas en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29. La fidelidad es la similitud coseno de las salidas frente al grafo float32 sobre entradas reales (1 = idéntico); la memoria es la del proceso en carga ligera; una ejecución ("run") es una llamada de todos los componentes sobre entradas grabadas.

| Precision | Tamaño | Ejecuta en | Fidelidad vs fp32 | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp32 | 247 MB | GPU, CPU, WebGPU, WASM | referencia | 35,0 runs/s (GPU) | 627 MB |
| fp16 | 124 MB | GPU, CPU, WebGPU, WASM | 1,000 | 32,3 runs/s (GPU) | 453 MB |
| q8f16 | 82 MB | GPU, CPU, WebGPU, WASM | 0,999 | 26,0 runs/s (GPU) | 401 MB |
| int16 | 115 MB | NPU, CPU, WebNN, WASM | 0,999 | no disponible | no disponible |
| q8 | 63 MB | CPU, WASM | 0,895 | 4,0 runs/s | 122 MB |
| yd-q4mf16 | 106 MB | GPU, CPU, WebGPU, WASM | 0,971 | 30,8 runs/s (GPU) | 363 MB |
| q4f16 | 60 MB | GPU, CPU, WebGPU, WASM | 0,876 | 31,1 runs/s (GPU) | 373 MB |
| q4 | 98 MB | CPU, WASM | 0,856 | 10,1 runs/s | 152 MB |

## Requisitos de hardware

- VRAM estimada para inferencia: no se publica VRAM específica, pero sí memoria total del proceso en carga ligera, que va de 122 MB (`q8`) a 627 MB (`fp32`).
- GPU recomendadas: el autor midió con una NVIDIA RTX 4070 Ti (12 GB) usando CUDA; cualquier GPU compatible con ONNX Runtime CUDA debería servir dado el reducido tamaño de los grafos.
- Cabe en GPU de consumo: sí, con amplio margen; incluso el grafo `fp32` de 247 MB y 627 MB de proceso es holgado para tarjetas de gama media.
- CPU: las precisiones `q8` (4,0 runs/s) y `q4` (10,1 runs/s) están pensadas para CPU y WASM; `int16` apunta a NPU, CPU y WebNN.
- Opciones de despliegue: ONNX Runtime en Python, C++, C# y transformers.js; en navegador, `onnxruntime-web` 1.30+ con `executionProviders: ["webgpu"]` para WebGPU, o WASM.
- Latencia y throughput estimados: según la tabla del autor, entre 26,0 y 35,0 runs/s en GPU para las precisiones con cómputo float16/float32, y entre 4,0 y 10,1 runs/s en CPU para `q8` y `q4`.
- Advertencia de memoria: un lote mayor o el pool de memoria por defecto de ONNX Runtime consumen más memoria que la cifra indicada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos alternativos en la información proporcionada, por lo que la comparativa cuantitativa no está disponible. Como referencia estructural, el propio repositorio permite comparar entre sí las ocho precisiones del mismo modelo (ver la tabla de benchmarks), que es la comparación directamente documentada por el autor.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| moonshine-base-ja-ONNX (este) | no disponible | no disponible | fidelidad 0,856–1,000 vs fp32; 4,0–35,0 runs/s | other (base-model-licence) | Hugging Face, ONNX |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible.
- Riesgo de alucinación: no se documenta para este modelo; como todo ASR, puede producir transcripciones plausibles pero incorrectas en audio ruidoso o con acentos no representados en el entrenamiento.
- Limitaciones de contexto o idioma: el modelo es una variante japonesa (`-ja`); no se documenta soporte multilingüe. La longitud de contexto de audio no está disponible.
- Restricciones de licencia: la licencia es `other` con nombre `base-model-licence`, heredada de `UsefulSensors/moonshine-base-ja`; las condiciones concretas de uso comercial deben consultarse en el enlace de licencia del modelo base, no están detalladas aquí.
- Caveat de producción en navegador: con la importación simple `onnxruntime-web` (proveedor WebGPU antiguo), las capas de 8 bits (`q8f16`, `yd-q4mf16`) no cargan y algunos grafos `fp16` dan salidas incorrectas; es obligatorio importar `onnxruntime-web/webgpu` 1.30 o superior para WebGPU.
- Caveat de exportación: la precisión `int16` no incluye `decoder_with_past_model`; debe tomarse el de `fp16`.
- Caveat de memoria: las cifras de memoria corresponden a carga ligera; lotes mayores o el pool por defecto de ONNX Runtime incrementan el consumo.
- Precisión reducida: `q4f16` (0,876) y `q4` (0,856) degradan notablemente la fidelidad frente a float32; para producción con requisitos de exactitud conviene `q8f16` (0,999) o `yd-q4mf16` (0,971).
- Repositorio con muy poca tracción (76 descargas, 0 likes) y sin documentación de evaluación de calidad ASR (WER) publicada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/moonshine-base-ja-ONNX
- Modelo base: https://huggingface.co/UsefulSensors/moonshine-base-ja
- Licencia (enlace indicado en la model card): https://huggingface.co/UsefulSensors/moonshine-base-ja
