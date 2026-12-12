# Younicorn/snowflake-arctic-embed-m-v2.0-ONNX

## Resumen

Esta ficha describe `Younicorn/snowflake-arctic-embed-m-v2.0-ONNX`, una redistribucion en formato ONNX del modelo de embeddings `Snowflake/snowflake-arctic-embed-m-v2.0` de Snowflake. No se trata de un modelo nuevo entrenado desde cero, sino de una conversion del modelo base a grafos ONNX en multiples precisiones (fp16, int16, q4, q4f16, q8f16 y las variantes propietarias "Youni Dynamic"), publicada por el usuario Younicorn bajo licencia Apache 2.0. El objetivo es facilitar el despliegue del modelo de embeddings fuera del ecosistema PyTorch: cualquier runtime de ONNX Runtime (Python, C++, C#, transformers.js) puede cargar los grafos directamente.

El modelo base es un encoder de embeddings de la familia GTE (General Text Embeddings), segun la etiqueta `gte` del repositorio, orientado a tareas de recuperacion y similitud semantica. El repositorio ONNX incluye pesos externos junto a cada grafo (`*.onnx_data`) y ocupa 4,8 GB en total, lo que refleja la suma de todas las precisiones publicadas. La relevancia de esta publicacion esta en la portabilidad: permite ejecutar el modelo en CPU, GPU, WebGPU, WebAssembly y NPU con distintos compromisos de tamano y fidelidad respecto al grafo float32 de referencia.

No se dispone de informacion sobre el numero de parametros, la longitud de contexto ni los idiomas soportados en la documentacion proporcionada; estos datos corresponden al modelo base y no se detallan en la model card de la conversion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | encoder tipo GTE (familia de embeddings); detalles no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, int16 (A16W8), q4, q4f16, q8f16, yd-q4mf16, yd-q4sf16, yd-q4xf16, yd-q8mf16, yd-q8xf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna ni el proceso de entrenamiento del modelo base. La etiqueta `gte` sugiere que se trata de un encoder transformer de la familia GTE, especializado en generar representaciones vectoriales de texto para busqueda semantica y similitud. Al ser una conversion, no hay entrenamiento adicional: los grafos ONNX se derivan del modelo `Snowflake/snowflake-arctic-embed-m-v2.0` en float32 (referencia no publicada) y se transforman a las distintas precisiones.

La innovacion tecnica de esta publicacion es el conjunto de variantes "Youni Dynamic" (prefijo `yd-`), que aplican precisiones medias entre 4,5 y 9,0 bits por peso con computo en float16. La model card reporta la fidelidad de cada variante respecto al grafo float32 mediante similitud coseno sobre entradas reales: desde 1.000 en fp16, q8f16 y yd-q8mf16 hasta 0.941 en q4. Las variantes que perdian calidad fueron descartadas y no se listan.

## Capacidades

- Generacion de embeddings de texto para similitud semantica y recuperacion de informacion.
- Ejecucion en multiples backends via ONNX Runtime: Python, C++, C#, transformers.js.
- Soporte de GPU, WebGPU, WebAssembly (wasm), CPU y NPU segun la precision elegida.
- Variantes de baja precision (desde 224 MB) aptas para entornos con memoria limitada.
- No se documentan capacidades de generacion de texto, tool calling, agentes ni vision; es un modelo exclusivamente de embeddings.

## Casos de uso

- Busqueda semantica en produccion: los grafos ONNX permiten indexar y consultar documentos con ONNX Runtime sin dependencia de PyTorch, integrandose en servicios backend en C++ o C#.
- Recuperacion aumentada (RAG): el modelo genera embeddings de chunks de documentos y de consultas para alimentar un pipeline de recuperacion; la variante `yd-q4xf16` (224 MB) reduce el coste de memoria en servidores modestos.
- Ejecucion en el navegador: las variantes compatibles con WebGPU y wasm permiten calcular embeddings en cliente con transformers.js, evitando enviar texto a un servidor.
- Despliegue en NPU: la variante `int16` (A16W8) esta pensada para aceleradores de inferencia con soporte de enteros de 16 bits.
- Clasificacion y deduplicacion de textos: comparando embeddings se pueden agrupar documentos similares o detectar duplicados en pipelines de datos.
- Sistemas embebidos y edge: las variantes "Youni Dynamic" de menor tamano caben en dispositivos con poca VRAM o RAM, manteniendo una fidelidad alta respecto a float32 (0.991-1.000 en las variantes q8).

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de tareas (MMLU, MTEB, etc.). Solo reporta fidelidad respecto al grafo float32 y datos parciales de tamano:

| Precision | Tamano | Fidelidad a float32 | Backend |
|---|---|---|---|
| fp16 | 613 MB | 1.000 | GPU, WebGPU |
| int16 | 887 MB | 0.999 | NPU |
| q4 | 833 MB | 0.941 | CPU |
| q4f16 | 450 MB | 0.959 | GPU, WebGPU |
| q8f16 | 507 MB | 1.000 | GPU, wasm |
| yd-q4mf16 | 302 MB | 0.995 | GPU, CPU, wasm |
| yd-q4sf16 | 289 MB | 0.991 | GPU, CPU, wasm |
| yd-q4xf16 | 224 MB | 0.998 | GPU, CPU, wasm |
| yd-q8mf16 | 340 MB | 1.000 | GPU, CPU, wasm |
| yd-q8xf16 | 362 MB | 1.000 | GPU, CPU, wasm |

Las columnas de velocidad y VRAM aparecen vacias en la model card; solo se indica que se midieron en una NVIDIA RTX 4070 Ti (12 GB) con ONNX Runtime 1.29, y que no se aportan cifras para mxfp4, fp8 e int16.

## Requisitos de hardware

- VRAM estimada: desde 224 MB (yd-q4xf16) hasta 887 MB (int16) segun la precision; el grafo fp16 ocupa 613 MB.
- GPU recomendadas: cualquier GPU con soporte de ONNX Runtime CUDA o WebGPU; la model card cita una RTX 4070 Ti como banco de pruebas.
- Cabe en GPU de consumo: si, todas las variantes caben en GPUs consumer con 8 GB o menos.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js), con backends CUDA, WebGPU, wasm y CPU; tambien variantes para NPU.
- Latencia y throughput: no disponibles; la model card no aporta cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/snowflake-arctic-embed-m-v2.0-ONNX | no disponible | no disponible | ONNX | Apache 2.0 | Hugging Face |
| Snowflake/snowflake-arctic-embed-m-v2.0 | no disponible | no disponible | safetensors (PyTorch) | Apache 2.0 | Hugging Face |
| Otras conversiones ONNX de embeddings GTE | no disponible | no disponible | ONNX | variable | Hugging Face |

La comparativa se limita al modelo base y a conversiones equivalentes; no se dispone de datos de rendimiento para comparar con alternativas de la misma categoria.

## Limitaciones y advertencias

- Es una conversion, no un modelo nuevo: hereda las limitaciones y sesgos del modelo base, que no se documentan en esta model card.
- La fidelidad reportada es respecto al grafo float32 del propio autor, no una evaluacion de calidad en tareas reales (MTEB u otras).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion.
- La model card advierte de que las variantes con perdida de calidad fueron eliminadas, pero no detalla el criterio de corte.
- No se documentan idiomas soportados; el comportamiento multilingue depende del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base de Snowflake.
- El tamano del repositorio (4,8 GB) incluye todas las precisiones; descargar solo la variante necesaria requiere seleccionar archivos concretos.

## Enlaces

- Repositorio ONNX: https://huggingface.co/Younicorn/snowflake-arctic-embed-m-v2.0-ONNX
- Modelo base: https://huggingface.co/Snowflake/snowflake-arctic-embed-m-v2.0
