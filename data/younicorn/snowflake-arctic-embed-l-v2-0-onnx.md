# Younicorn/snowflake-arctic-embed-l-v2.0-ONNX

## Resumen

Este repositorio contiene graficos ONNX cuantizados del modelo de embeddings de texto Snowflake/snowflake-arctic-embed-l-v2.0, publicado por el usuario Younicorn. No se trata de un modelo nuevo, sino de una conversion del modelo original de Snowflake a formato ONNX en multiples precisiones (fp16, fp8, int16, q4, q4f16, q8, q8f16 y una variante propietaria yd-q4sf16), pensada para ejecutarse directamente con ONNX Runtime en Python, C++, C#, transformers.js y otros entornos compatibles.

El modelo base es un encoder de la familia xlm-roberta orientado a recuperacion de informacion (retrieval) y generacion de embeddings densos. Su proposito es convertir texto en vectores para busqueda semantica, RAG y sistemas de similitud. La relevancia de esta conversion radica en que empaqueta todas las precisiones en un unico repositorio con pesos externos, de modo que cualquier programa ONNX Runtime puede cargarlas sin conversion adicional.

El repo ocupa 6,8 GB e incluye mediciones de calidad (ndcg10 en los conjuntos bitext-fr-en y squad-en), velocidad y VRAM sobre una NVIDIA RTX 4070 Ti de 12 GB con ONNX Runtime 1.29. La licencia es apache-2.0, heredada del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | xlm-roberta (encoder transformer, modelo base Snowflake/snowflake-arctic-embed-l-v2.0) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, fp8 (E4M3 W8A8), int16 (A16W8), q4, q4f16, q8, q8f16, yd-q4sf16 (4,5 bits de media) |
| Idiomas soportados | no disponible (el modelo base es multilingue, sin detalle en la informacion proporcionada) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo Snowflake/snowflake-arctic-embed-l-v2.0, un encoder de la familia xlm-roberta disenado para generar embeddings de texto. Esta publicacion no entrena ningun modelo: exporta los grafos del modelo original a ONNX en distintas precisiones. Los grafos en float32 son la referencia a partir de la cual se construyen las demas variantes y no se publican.

Las variantes incluidas son: `fp16` (pesos y computo float16), `fp8` (pesos y activaciones FP8 E4M3, W8A8), `int16` (activaciones int16, pesos int8, A16W8), `q4` (pesos de 4 bits con computo float32), `q4f16` (pesos de 4 bits con computo float16), `q8` (int8 dinamico en pesos y activaciones), `q8f16` (pesos de 8 bits con computo float16) y `yd-q4sf16` (Youni Dynamic, 4,5 bits de media con computo float16). Las variantes que perdian calidad fueron descartadas por el autor. No hay informacion sobre el dataset de entrenamiento, el numero de tokens ni el proceso de alineacion del modelo base.

## Capacidades

- Generacion de embeddings densos de texto para busqueda semantica y recuperacion de informacion.
- Similitud semantica entre frases y documentos.
- Recuperacion bilingue y multilingue (se reportan resultados en bitext-fr-en).
- Recuperacion sobre pares pregunta-respuesta (conjunto squad-en).
- Ejecucion en multiples entornos via ONNX Runtime: Python, C++, C#, wasm y transformers.js.
- Despliegue en GPU, CPU, WebGPU y NPU segun la precision elegida.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, tool calling ni agentes, al tratarse de un modelo de embeddings.

## Casos de uso

- Busqueda semantica en produccion: se generan embeddings de documentos y consultas con la variante `fp16` o `q8f16` y se indexan en una base vectorial; la ventana de contexto y la calidad de recuperacion del modelo base permiten busquedas sobre corpus multilingues.
- RAG (generacion aumentada por recuperacion): el encoder produce los vectores de los fragmentos que alimentan a un LLM; la variante `yd-q4sf16` (355 MB) reduce el coste de memoria en el servicio de recuperacion.
- Deduplicacion y clustering de documentos: la similitud coseno entre embeddings permite agrupar textos casi identicos en pipelines de limpieza de datos.
- Clasificacion y filtrado de contenido: los embeddings sirven como caracteristicas de entrada para clasificadores ligeros en moderacion o enrutado de tickets.
- Busqueda en el navegador: la variante `q8f16` corre en wasm y `fp16`/`q4f16` en WebGPU, lo que permite busqueda semantica local sin servidor.
- Despliegue en CPU sin GPU: las variantes `q4` y `q8` estan pensadas para CPU, utiles en entornos sin acelerador o con presupuesto de memoria ajustado.
- Recuperacion bilingue frances-ingles: los resultados reportados en bitext-fr-en (ndcg10 entre 99,88 % y 100,00 %) respaldan su uso en busqueda entre esos idiomas.

## Benchmarks y rendimiento

Datos reportados por el autor sobre una NVIDIA RTX 4070 Ti (12 GB) con ONNX Runtime 1.29. La calidad se mide como ndcg10 (mayor es mejor).

| Precision | Tamano | Ejecuta en | bitext-fr-en ndcg10 | squad-en ndcg10 | Velocidad | VRAM |
|---|---|---|---|---|---|---|
| fp16 | 1.134 MB | GPU, WebGPU | 99,88 % | 87,73 % | 2.106,8 items/s | 1.737 MB |
| fp8 | 569 MB | CUDA, TensorRT | 99,88 % | 86,86 % | no disponible | no disponible |
| int16 | 1.363 MB | NPU | 99,88 % | 87,78 % | no disponible | no disponible |
| q4 | 1.220 MB | CPU | 99,88 % | 86,95 % | no disponible | no disponible |
| q4f16 | 700 MB | GPU, WebGPU | 100,00 % | 87,09 % | 2.014,7 items/s | 1.311 MB |
| q8 | 569 MB | CPU | 99,88 % | 85,39 % | no disponible | no disponible |
| q8f16 | 851 MB | GPU, wasm | 99,88 % | 87,99 % | 1.981,2 items/s | 1.537 MB |
| yd-q4sf16 | 355 MB | GPU, CPU, wasm | 100,00 % | 87,03 % | 2.033,8 items/s | 1.070 MB |

No se han publicado resultados de benchmarks del modelo base frente a otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: entre 1.070 MB (`yd-q4sf16`) y 1.737 MB (`fp16`) en las variantes medidas sobre RTX 4070 Ti.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM libre para las variantes medidas; fp16 y q4f16 requieren soporte de float16 (RTX 4070 Ti medida por el autor). Las variantes fp8 e int16 requieren hardware FP8 (CUDA, TensorRT) o NPU respectivamente, sin mediciones publicadas.
- Cabe en GPU de consumo: si, todas las variantes medidas caben en una RTX 4070 Ti de 12 GB y en GPUs consumer con 2 GB o mas de VRAM libre.
- Opciones de despliegue: ONNX Runtime en Python, C++, C#, wasm y transformers.js; WebGPU para navegador; TensorRT para fp8.
- Latencia y throughput: medidos solo en las variantes con GPU. El throughput va de 1.981,2 a 2.106,8 items/s en las cuatro variantes medidas (fp16, q4f16, q8f16, yd-q4sf16). No hay datos de latencia ni de throughput para CPU, NPU ni fp8.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/snowflake-arctic-embed-l-v2.0-ONNX | no disponible | no disponible | ONNX (8 precisiones) | apache-2.0 | Hugging Face |
| Snowflake/snowflake-arctic-embed-l-v2.0 | no disponible | no disponible | safetensors (formato original) | apache-2.0 | Hugging Face |
| Otras conversiones ONNX del mismo modelo base | no disponible | no disponible | ONNX | apache-2.0 | no disponible en la informacion proporcionada |

No se dispone de datos de benchmarks comparativos entre estas variantes y otros modelos de embeddings en la informacion proporcionada.

## Limitaciones y advertencias

- Es una conversion ONNX, no un modelo entrenado: su calidad depende integramente del modelo base Snowflake/snowflake-arctic-embed-l-v2.0.
- Los grafos en float32, referencia de las demas precisiones, no se publican; no es posible reproducir la comparacion de fidelidad sin ellos.
- La variante `yd-q4sf16` es una cuantizacion propietaria del autor (Youni Dynamic) sin documentacion tecnica detallada en la model card.
- No hay mediciones de velocidad ni VRAM para fp8, int16, q4 ni q8; su rendimiento real en produccion no esta cuantificado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion.
- No se documentan sesgos, riesgo de alucinacion ni limitaciones de idioma del modelo base en la informacion disponible.
- La licencia apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base original antes de desplegar.
- Al ser un modelo de embeddings, no genera texto: no debe usarse para tareas generativas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/snowflake-arctic-embed-l-v2.0-ONNX
- Modelo base: https://huggingface.co/Snowflake/snowflake-arctic-embed-l-v2.0
