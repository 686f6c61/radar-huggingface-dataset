# Younicorn/snowflake-arctic-embed-m-v2.0-ONNX

## Resumen

`Younicorn/snowflake-arctic-embed-m-v2.0-ONNX` es un repositorio de conversión a ONNX del modelo de embeddings `Snowflake/snowflake-arctic-embed-m-v2.0`, publicado por el usuario Younicorn. No se trata de un modelo nuevo entrenado desde cero, sino de una redistribución del modelo base de Snowflake en formato ONNX con múltiples precisiones cuantizadas, pensada para su uso directo en programas que emplean ONNX Runtime (Python, C++, C#, transformers.js, WebGPU, WASM, WebNN).

El valor práctico del repositorio reside en que agrupa en un único lugar todas las variantes de precisión (fp16, int16, q4, q4f16 y una cuantización propia denominada Youni Dynamic `yd-q4xf16`), con métricas de fidelidad respecto al grafo float32 de referencia, velocidad y consumo de memoria medidas en un entorno concreto (RTX 4070 Ti de 12 GB e Intel i7-8700K con ONNX Runtime 1.29). Esto permite elegir el compromiso entre tamaño, calidad y rendimiento sin tener que reconvertir el modelo original.

El modelo base es un encoder de embeddings de texto de la familia Arctic Embed v2 de Snowflake, con licencia Apache 2.0. La información disponible no detalla el número de parámetros, la longitud de contexto ni los idiomas del modelo base, por lo que esos datos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (familia GTE, segun los tags del repositorio); modelo base `Snowflake/snowflake-arctic-embed-m-v2.0` |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | fp16, int16 (A16W8), q4 (pesos de 4 bits con cómputo float32), q4f16 (pesos de 4 bits con cómputo float16), yd-q4xf16 (Youni Dynamic, 5,3 bits de media con cómputo float16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El repositorio no entrena un modelo nuevo: exporta a ONNX el modelo base `Snowflake/snowflake-arctic-embed-m-v2.0`, un encoder de la familia GTE (según los tags) orientado a la generación de embeddings de texto. Cada componente se publica como un grafo ONNX independiente con pesos externos, siguiendo el patrón `onnx/{component}_{precision}.onnx`, de modo que cualquier programa con ONNX Runtime puede cargarlos directamente.

Las precisiones se construyen a partir de un grafo float32 de referencia que no se publica. La model card indica que las variantes que perdían calidad o no aportaban nada fueron eliminadas. La cuantización `yd-q4xf16` ("Youni Dynamic") usa 5,3 bits de media con cómputo float16 y mantiene una fidelidad de 0,998 respecto al float32, mientras que `q4f16` (0,959) y `q4` (0,941) sacrifican más calidad a cambio de menor tamaño. No hay información sobre datos de entrenamiento, número de tokens ni técnicas de ajuste como RLHF o DPO, ya que corresponden al modelo base y no se detallan en la información proporcionada.

## Capacidades

- Generación de embeddings de texto para búsqueda semántica, recuperación de información y similitud entre textos.
- Ejecución multiplataforma mediante ONNX Runtime: Python, C++, C#, transformers.js, WebGPU, WASM y WebNN según la precisión.
- Selección de precisión según el hardware: fp16 para GPU/CPU/WebGPU/WASM, int16 para NPU/CPU/WebNN/WASM, q4 para CPU/WASM, q4f16 y yd-q4xf16 para GPU/CPU/WebGPU/WASM.
- Fidelidad medida frente al grafo float32: 1,000 (fp16), 0,999 (int16), 0,998 (yd-q4xf16), 0,959 (q4f16) y 0,941 (q4).
- No se documentan capacidades de generación de texto, razonamiento, código, tool calling, agentes ni multimodalidad; el modelo es un encoder de embeddings.

## Casos de uso

- Búsqueda semántica en aplicaciones web: cargando la variante `q4f16` o `yd-q4xf16` con transformers.js o WebGPU, se pueden calcular embeddings en el navegador para búsqueda por similitud sin backend, con un tamaño de 450 MB o 224 MB respectivamente.
- Recuperación aumentada (RAG) en servicios Python: usar `fp16` con ONNX Runtime y CUDA para indexar y consultar documentos con alta fidelidad (1,000) y 158,4 ejecuciones por segundo en una RTX 4070 Ti.
- Clasificación y deduplicación de contenidos: calcular embeddings de artículos o tickets y agrupar por similitud coseno; la variante `q4` (833 MB, 15,9 ejecuciones por segundo en CPU) es adecuada para procesamiento por lotes en servidores sin GPU.
- Búsqueda en dispositivos con NPU: la variante `int16` (A16W8, 887 MB) está pensada para NPU, CPU, WebNN y WASM, lo que permite integrar búsqueda semántica en portátiles y dispositivos edge.
- Integración en aplicaciones .NET o C++: al publicarse grafos ONNX con pesos externos, cualquier programa con ONNX Runtime en C# o C++ puede cargarlos directamente sin dependencias de Python.
- Servicios de similitud de baja latencia en GPU: con `yd-q4xf16` (224 MB, 147,8 ejecuciones por segundo en GPU, 483 MB de memoria) se obtiene casi la misma fidelidad que fp16 (0,998 frente a 1,000) con menos de la mitad de memoria.
- Evaluación comparativa de cuantizaciones: el repositorio permite medir en un mismo entorno el impacto de cada precisión en calidad, velocidad y memoria antes de decidir el despliegue en producción.

## Benchmarks y rendimiento

La model card proporciona métricas de fidelidad (similitud coseno frente al grafo float32), velocidad y memoria medidas en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29. Una ejecución equivale a una llamada de todos los componentes con entradas grabadas. La memoria corresponde al proceso en carga ligera; un lote mayor o el pool de memoria por defecto de ONNX Runtime consumen más. El tamaño es lo que carga un programa (un decoder fusionado o su par dividido, no ambos).

| Precision | Tamano | Ejecuta en | Fidelidad a float32 | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 613 MB | GPU, CPU, WebGPU, WASM | 1,000 | 158,4 ejecuciones/s (GPU) | 851 MB |
| int16 | 887 MB | NPU, CPU, WebNN, WASM | 0,999 | No medida | No medida |
| q4 | 833 MB | CPU, WASM | 0,941 | 15,9 ejecuciones/s | 811 MB |
| q4f16 | 450 MB | GPU, CPU, WebGPU, WASM | 0,959 | 133,9 ejecuciones/s (GPU) | 685 MB |
| yd-q4xf16 | 224 MB | GPU, CPU, WASM | 0,998 | 147,8 ejecuciones/s (GPU) | 483 MB |

No se han publicado resultados de benchmarks estándar (MMLU, MTEB, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: entre 483 MB (yd-q4xf16) y 851 MB (fp16) de memoria de proceso en carga ligera según las mediciones del autor; un lote mayor o el pool de memoria por defecto de ONNX Runtime incrementan el consumo.
- GPU recomendadas: las mediciones se realizaron en una NVIDIA RTX 4070 Ti de 12 GB con CUDA; no se especifican otras GPU, pero por el tamaño de los grafos (224-887 MB) cabe en cualquier GPU consumer con unos pocos GB de VRAM.
- Cabe en GPU consumer: sí, todas las variantes de GPU (fp16, q4f16, yd-q4xf16) ocupan menos de 1 GB de memoria en carga ligera.
- Opciones de despliegue: ONNX Runtime en Python, C++, C#, transformers.js, WebGPU, WASM y WebNN; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 158,4 ejecuciones/s (fp16 en GPU), 147,8 ejecuciones/s (yd-q4xf16 en GPU), 133,9 ejecuciones/s (q4f16 en GPU) y 15,9 ejecuciones/s (q4 en CPU), medidos con ONNX Runtime 1.29 en el entorno indicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/snowflake-arctic-embed-m-v2.0-ONNX | No disponible | No disponible | ONNX (5 precisiones) | Apache 2.0 | Hugging Face, 38 descargas |
| Snowflake/snowflake-arctic-embed-m-v2.0 | No disponible | No disponible | Pesos originales del modelo base | Apache 2.0 | Hugging Face (modelo base) |
| Otras conversiones ONNX del mismo modelo base | No disponible | No disponible | ONNX | Apache 2.0 | No disponible en la información proporcionada |

La comparativa se limita al modelo base y a este repositorio de conversión; no se dispone de datos de rendimiento de terceros para comparar.

## Limitaciones y advertencias

- Es una conversión de terceros (usuario Younicorn), no una publicación oficial de Snowflake; la fidelidad y el mantenimiento dependen del autor.
- El grafo float32 de referencia no se publica, por lo que no es posible reproducir las mediciones de fidelidad desde el repositorio.
- Las variantes q4 (0,941) y q4f16 (0,959) pierden calidad frente a float32; para tareas sensibles a la precisión conviene usar fp16, int16 o yd-q4xf16.
- Las métricas de velocidad y memoria se midieron en un entorno concreto (RTX 4070 Ti, i7-8700K, ONNX Runtime 1.29) y en carga ligera; no son extrapolables a otros hardware o lotes.
- No hay información sobre sesgos, riesgo de alucinación, idiomas soportados ni longitud de contexto del modelo base en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base `Snowflake/snowflake-arctic-embed-m-v2.0`.
- El repositorio tiene 38 descargas y 0 likes; el soporte de la comunidad es muy limitado.
- No se documentan benchmarks estándar de recuperación (MTEB u otros), por lo que el rendimiento en tareas reales de búsqueda no está verificado en la información disponible.

## Enlaces

- Repositorio ONNX: https://huggingface.co/Younicorn/snowflake-arctic-embed-m-v2.0-ONNX
- Modelo base: https://huggingface.co/Snowflake/snowflake-arctic-embed-m-v2.0
