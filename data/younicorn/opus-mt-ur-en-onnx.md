# Younicorn/opus-mt-ur-en-ONNX

## Resumen

`Younicorn/opus-mt-ur-en-ONNX` es una coleccion de grafos ONNX cuantizados del modelo de traduccion automatica `Helsinki-NLP/opus-mt-ur-en`, un sistema neuronal de traduccion urdu-ingles basado en la arquitectura Marian (transformer encoder-decoder). El repositorio lo publica el usuario Younicorn y distribuye todas las precisiones en un unico espacio: `onnx/{componente}_{precision}.onnx` con los pesos externos en ficheros `*.onnx_data` adyacentes.

El valor practico del modelo reside en la variedad de precisiones empaquetadas (fp16, fp8, int16, int8, q8, yd-q4sf16 y mxfp4) para un mismo grafo de traduccion, lo que permite ejecutarlo desde Python, C++, C#, transformers.js o en navegador con onnxruntime-web 1.30 o superior (WebGPU y WASM). El modelo base es pequeno y ligero (entre 119 MB y 517 MB segun precision), lo que facilita su despliegue en entornos con recursos limitados, desde CPUs hasta NPUs y GPUs de consumo.

Es relevante ahora porque cubre un par de idiomas poco atendido en herramientas de traduccion abiertas (urdu-ingles) y porque el formato ONNX con multiples precisiones simplifica la integracion en pipelines de produccion y en aplicaciones web sin necesidad de reentrenar ni convertir pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, fp8 (E4M3 W8A8), int16 (A16W8), int8 (W8A8 estatico), q8 (int8 dinamico), yd-q4sf16 (Youni Dynamic, 4.5 bits de media), mxfp4 (MXFP4, bloques de 32) |
| Idiomas soportados | urdu (ur), ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo es una reimplementacion en ONNX del modelo `Helsinki-NLP/opus-mt-ur-en`, un sistema de traduccion automatica neuronal de la familia OPUS-MT basado en Marian, que emplea una arquitectura transformer encoder-decoder. El autor del repositorio no ha documentado en la model card los datos de entrenamiento del modelo base (numero de tokens, composicion del corpus OPUS, uso de tecnicas de ajuste como RLHF o DPO); esta informacion no esta disponible en la documentacion proporcionada.

La innovacion tecnica del repositorio no esta en la arquitectura del transformer, sino en la generacion de un conjunto completo de grafos ONNX cuantizados en distintas precisiones, todos derivados de grafo de referencia en float32 (no publicado). Cada variante tiene un proposito de despliegue claro: `fp16` para GPU y WebGPU, `fp8` para TensorRT y CUDA, `int16` para NPU y WebNN, `int8` para CPU y NPU, `q8` (int8 dinamico) para CPU y WASM, `yd-q4sf16` (formato "Youni Dynamic", 4.5 bits de media con computo en float16) para GPU/CPU/WASM, y `mxfp4` (flotantes de 4 bits en bloques de 32 con escala compartida, OCP Microscaling) para GPUs que calculen FP4. El autor indica que se eliminaron las variantes que perdian calidad o no aportaban mejora.

## Capacidades

- Traduccion automatica de urdu a ingles (pipeline `translation`).
- Ejecucion en multiples entornos: Python, C++, C#, transformers.js y navegador con onnxruntime-web.
- Soporte de WebGPU y WASM en navegador (requiere onnxruntime-web 1.30 o superior para WebGPU; WASM funciona desde cualquiera de los dos imports).
- Multiples precisiones adaptadas a distintos aceleradores: CUDA, TensorRT, CPU, NPU, WebGPU, WASM, WebNN.
- No se documentan capacidades de generacion de texto general, razonamiento, codigo, matematicas, vision, tool calling, agentes ni multimodalidad; el modelo esta especializado unicamente en traduccion.
- No se documenta modo "thinking" ni etiquetas think.

## Casos de uso

- Traduccion de documentos urdu a ingles en servidor: desplegando la variante `fp16` o `int8` sobre ONNX Runtime, el modelo traduce lotes de texto en CPU o GPU con un consumo de memoria de 517-1.261 MB, adecuado para servicios de traduccion por lotes.
- Traduccion en el navegador: con `fp16` o `q8` y onnxruntime-web (WebGPU o WASM), se puede ofrecer traduccion urdu-ingles del lado del cliente sin enviar datos a un servidor, util para privacidad en aplicaciones web.
- Traduccion en dispositivos de bajos recursos: la variante `yd-q4sf16` (119 MB) o `q8` (141 MB) cabe en entornos con memoria muy limitada y puede integrarse en aplicaciones de escritorio empaquetadas en C++ o C#.
- Normalizacion de datos multilingues en pipelines de datos: para ingestas que incluyan textos en urdu y requieran convertirlos a ingles antes de aplicar clasificacion o indexacion, el modelo actua como paso de preprocesado.
- Despliegue en edge con NPU: la variante `int16` o `int8` esta pensada para aceleradores NPU y WebNN, permitiendo traducir en dispositivos sin GPU dedicada.
- Compuertas de calidad en aplicaciones moviles o embebidas: por su tamano reducido, puede incluirse en aplicaciones que necesiten traduccion puntual (notificaciones, mensajes) sin servicios en la nube.
- Integracion en herramientas de accesibilidad: subtitulado o traduccion de contenidos en tiempo casi real con la variante `yd-q4sf16` en GPU (35,5 ejecuciones por segundo en los datos medidos).

## Benchmarks y rendimiento

El repositorio no publica resultados de benchmarks estandar (BLEU, MMLU, HumanEval, GSM8K, etc.) del modelo. El autor si proporciona datos de fidelidad y rendimiento por precision, medidos en una NVIDIA RTX 4070 Ti (12 GB) con un Intel i7-8700K y ONNX Runtime 1.29. La fidelidad es la similitud coseno de las salidas frente al grafo float32 sobre entradas reales (1 = identico); la velocidad corresponde a ejecuciones por segundo ("runs/s") de un ciclo completo de todos los componentes sobre entradas grabadas.

| Precision | Tamano | Ejecuta en | Fidelidad a float32 | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 280 MB | GPU, CPU, WebGPU, WASM | 1.000 | 32,6 runs/s (GPU) | 1.261 MB |
| fp8 | 231 MB | TensorRT, CUDA | 0,997 | no disponible | no disponible |
| int16 | 517 MB | NPU, CPU, WebNN, WASM | 1.000 | no disponible | no disponible |
| int8 | 517 MB | NPU, TensorRT, CPU, WebNN, WASM | 0,996 | 16,4 runs/s (CPU) | 517 MB |
| q8 | 141 MB | CPU, WASM | 0,994 | 26,8 runs/s | 173 MB |
| yd-q4sf16 | 119 MB | GPU, CPU, WASM | 0,990 | 35,5 runs/s (GPU) | 981 MB |
| mxfp4 | 169 MB | TensorRT, CPU | 0,963 | no disponible | no disponible |

Los datos en blanco en la tabla original (fp8, int16, mxfp4) corresponden a que no se midieron velocidad o memoria en las condiciones propias de esas precisiones. En concreto, para `mxfp4` el autor senala que ONNX Runtime 1.29 no tiene kernel para computar flotantes de 4 bits en la maquina de pruebas y que su calidad se midio decodificando los pesos a float16; por eso no se da velocidad ni memoria.

## Requisitos de hardware

- VRAM estimada para inferencia: entre ~119 MB (yd-q4sf16) y ~517 MB (int16/int8) de pesos; el consumo de memoria del proceso medido oscila entre 173 MB (q8) y 1.261 MB (fp16) con carga ligera.
- GPU recomendadas: NVIDIA RTX 4070 Ti (medida por el autor, 12 GB), GPUs con soporte CUDA para fp16/fp8, TensorRT para fp8/int8/mxfp4; GPUs capaces de computar FP4 para mxfp4.
- Cabe en GPUs de consumo con holgura, incluso en integradas con ~1 GB de memoria libre salvo para las variantes de mayor precision y batch grande; en CPU se observa un throughput de 16,4 runs/s (int8) y 26,8 runs/s (q8).
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), transformers.js, onnxruntime-web (WebGPU y WASM), WebNN, TensorRT y aceleradores NPU compatibles.
- Latencia y throughput estimados: 35,5 runs/s en GPU con yd-q4sf16; 32,6 runs/s en GPU con fp16; 26,8 runs/s con q8 en las condiciones medidas. No se publican latencias absolutas.
- En navegador, WebGPU requiere onnxruntime-web 1.30 o superior; el import `onnxruntime-web` antiguo mantiene un proveedor WebGPU anterior que produce salidas incorrectas en algunos grafos fp16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/opus-mt-ur-en-ONNX | no disponible (modelo base OPUS-MT) | no disponible | Fidelidad a float32 0,963-1.000 segun precision; 16-35 runs/s segun hardware | apache-2.0 | Hugging Face (ONNX) |
| Helsinki-NLP/opus-mt-ur-en | no disponible | no disponible | no disponible | apache-2.0 | Hugging Face (PyTorch) |
| Otros modelos OPUS-MT ur-en cuantizados | no disponible | no disponible | no disponible | depende del repositorio | no disponible |
| Modelos NLLB/M2M de traduccion | no disponible (no se han aportado datos comparables) | no disponible | no disponible | depende del modelo | no disponible |

En la informacion disponible solo se ha identificado el modelo base `Helsinki-NLP/opus-mt-ur-en` como alternativa directa, con la misma licencia apache-2.0 y arquitectura Marian, pero sin las variantes ONNX cuantizadas; el resto de comparativas de modelos de traduccion urdu-ingles no estan disponibles en la documentacion proporcionada.

## Limitaciones y advertencias

- Se trata de un modelo especializado en traduccion urdu-ingles; no es un LLM general ni soporta tareas de razonamiento, codigo o vision.
- Riesgo de alucinacion y errores de traduccion propios de los modelos OPUS-MT, especialmente en textos fuera de dominio o frases largas; no se publican metricas BLEU ni evaluaciones de calidad de traduccion en la informacion disponible.
- La longitud de contexto no esta documentada; el modelo base OPUS-MT tiene limites tipicos de secuencia, por lo que textos muy largos deben segmentarse.
- La variante `mxfp4` tiene una fidelidad notablemente inferior a float32 (0,963) y ONNX Runtime 1.29 no dispone de kernel de computo para FP4 en la maquina de pruebas; su rendimiento real depende de GPUs con soporte FP4.
- En navegador, el import antiguo de `onnxruntime-web` puede dar salidas incorrectas con algunos grafos `fp16`; es necesario usar `onnxruntime-web/webgpu` 1.30 o superior para WebGPU.
- Los grafos float32 de referencia no se publican, por lo que no es posible reproducir directamente la fidelidad frente a float32 sin reconstruirlos desde el modelo base.
- La licencia apache-2.0 heredada del modelo base permite uso comercial, pero el autor no documenta condiciones adicionales ni garantias de calidad para produccion.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, por lo que no existe validacion comunitaria publicada.
- No se documentan sesgos linguisticos del modelo base; al ser un modelo entrenado sobre corpus OPUS, puede presentar sesgos propios de los datos de origen.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Younicorn/opus-mt-ur-en-ONNX
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-ur-en
- ONNX Runtime Web: https://onnxruntime.ai/docs/tutorials/web/
- ONNX Runtime: https://onnxruntime.ai/
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
