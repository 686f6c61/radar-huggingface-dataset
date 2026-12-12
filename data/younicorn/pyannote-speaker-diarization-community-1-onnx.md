# Younicorn/pyannote-speaker-diarization-community-1-ONNX

## Resumen

`Younicorn/pyannote-speaker-diarization-community-1-ONNX` es una conversión a formato ONNX del modelo `pyannote/speaker-diarization-community-1`, un sistema de diarización de hablantes (identificación de "quién habla y cuándo" en un audio). El autor de la conversión es el usuario de Hugging Face Younicorn, mientras que el modelo original pertenece al proyecto pyannote. El repositorio empaqueta en un único lugar los grafos ONNX de cada componente del pipeline en múltiples precisiones, junto con los pesos externos (`*.onnx_data`), de forma que cualquier programa con ONNX Runtime (Python, C++, C#, transformers.js) pueda cargarlos directamente.

La relevancia de esta ficha es práctica: el modelo original de pyannote se distribuye habitualmente como pesos PyTorch, lo que limita su despliegue en entornos no-Python o en dispositivos con aceleración específica. Esta conversión ofrece variantes que van desde 6 MB hasta 32 MB según precisión, cubriendo GPU, CPU, NPU, WebGPU, wasm y TensorRT, con métricas de fidelidad respecto al grafo float32 de referencia. Es, por tanto, una pieza útil para integrar diarización en aplicaciones web, móviles o embebidas.

No se dispone de información sobre arquitectura interna, datos de entrenamiento ni benchmarks de calidad de diarización (DER) en la información proporcionada; la model card se centra exclusivamente en las precisiones ONNX y su fidelidad numérica.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: `pyannote/speaker-diarization-community-1`) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, int16 (A16W8), q4, q4f16, q8, q8f16, int8 (W8A8), yd-q4mf16, yd-q4sf16, yd-q4xf16, yd-q8mf16, yd-q8xf16 |
| Idiomas soportados | no disponible |
| Licencia | cc-by-4.0 |
| Formato de pesos | ONNX (grafos `.onnx` con pesos externos `.onnx_data`) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base `pyannote/speaker-diarization-community-1` en la información proporcionada. El repositorio no documenta el tipo de red (si es un pipeline de segmentación + embeddings, un modelo end-to-end, etc.), el número de parámetros ni los datos de entrenamiento.

Lo que sí está documentado es el proceso de conversión: se parte de grafos float32 (no publicados) como referencia y se generan variantes cuantizadas con distintas estrategias. Se describen dos familias: cuantizaciones estándar (fp16, int16, q4, q4f16, q8, q8f16, int8) y las propias del autor bajo la etiqueta "Youni Dynamic", que aplican precisión mixta con un número medio de bits por peso (por ejemplo, `yd-q4mf16` usa 4,85 bits de media; `yd-q8xf16`, 9,0 bits de media). La calidad se mide como fidelidad al float32 mediante similitud coseno de las salidas sobre entradas reales. Las variantes que perdían calidad fueron eliminadas del repositorio.

## Capacidades

- Diarización de hablantes: identificación de segmentos de habla y asignación de hablantes en un audio.
- Ejecución multiplataforma vía ONNX Runtime: Python, C++, C#, transformers.js, WebGPU, wasm, TensorRT y NPU.
- Selección de precisión según el hardware: desde 6 MB (int8) hasta 32 MB (q4), con fidelidades al float32 entre 0,945 y 0,992.
- Despliegue en dispositivos con aceleración específica (NPU con int16/int8, WebGPU con fp16/q4f16, wasm con q8f16/yd-*f16).
- No se documentan capacidades de generación de texto, tool calling, agentes ni multilingüismo; es un modelo de audio especializado.

## Casos de uso

- Transcripción con etiquetado de hablantes: se ejecuta la diarización ONNX sobre el audio y se alinean los segmentos con la salida de un ASR para producir transcripciones tipo "Hablante 1: ...". La variante `q8` (8 MB) permite hacerlo en CPU sin GPU dedicada.
- Actas de reuniones: procesar grabaciones multi-participante en servidor con `fp16` o `q4f16` sobre GPU para separar intervenciones antes de resumir con un LLM.
- Aplicaciones web en el navegador: usar `q4f16` o `q8f16` con WebGPU/wasm vía transformers.js para diarizar audio del usuario sin enviarlo a un servidor, útil por privacidad.
- Análisis de llamadas de atención al cliente: separar agente y cliente en grabaciones para métricas de tiempo de habla, solapamientos y turnos, desplegando `int8` en NPU o CPU.
- Investigación en lingüística de corpus: procesar grandes volúmenes de audio en CPU con `q8` o `yd-q8mf16` (11 MB) para obtener anotaciones de hablante a bajo coste computacional.
- Integración en pipelines C++/C#: cargar los grafos ONNX directamente en aplicaciones de escritorio o sistemas embebidos sin dependencia de PyTorch.
- Subtitulado y postproducción: etiquetar hablantes en material audiovisual antes de generar subtítulos con identificación de interlocutor.

## Benchmarks y rendimiento

La model card no publica métricas de calidad de diarización (como DER) ni comparaciones con otros sistemas. Solo se ofrece la fidelidad al grafo float32:

| Precision | Tamano | Ejecuta en | Fidelidad a float32 |
|---|---|---|---|
| fp16 | 16 MB | GPU, WebGPU | 0,991 |
| int16 | 13 MB | NPU | 0,991 |
| q4 | 32 MB | CPU, CUDA | 0,992 |
| q4f16 | 16 MB | GPU, WebGPU | 0,991 |
| q8 | 8 MB | CPU | 0,977 |
| q8f16 | 16 MB | GPU, wasm | 0,991 |
| int8 | 6 MB | NPU, TensorRT, CPU | 0,945 |
| yd-q4mf16 | 9 MB | GPU, CPU, wasm | 0,965 |
| yd-q4sf16 | 9 MB | GPU, CPU, wasm | 0,959 |
| yd-q4xf16 | 9 MB | GPU, CPU, wasm | 0,979 |
| yd-q8mf16 | 11 MB | GPU, CPU, wasm | 0,991 |
| yd-q8xf16 | 12 MB | GPU, CPU, wasm | 0,991 |

Las columnas de velocidad y VRAM están vacías en la model card. Las mediciones se realizaron en una NVIDIA RTX 4070 Ti (12 GB) con ONNX Runtime 1.29 y CUDA, salvo las variantes exclusivas de CPU. No se han publicado resultados de benchmarks de calidad de diarización en la información disponible.

## Requisitos de hardware

- VRAM estimada: muy baja; los grafos pesan entre 6 MB y 32 MB, por lo que caben holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con soporte CUDA u ONNX Runtime; las mediciones de referencia se hicieron en una RTX 4070 Ti (12 GB).
- Cabe en GPU consumer: sí, en todas las variantes; también en CPU, NPU, WebGPU y wasm.
- Opciones de despliegue: ONNX Runtime en Python, C++, C#, transformers.js, WebGPU, wasm y TensorRT.
- Latencia y throughput: no disponibles (la model card deja vacías las columnas de velocidad y VRAM).

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de otros modelos de diarización comparables ni métricas de calidad que permitan una comparación rigurosa. Como referencia, el modelo base `pyannote/speaker-diarization-community-1` es la alternativa natural en formato PyTorch, pero no se dispone de sus especificaciones en esta búsqueda.

## Limitaciones y advertencias

- No se documentan sesgos conocidos del modelo base ni del proceso de cuantización.
- Riesgo de alucinación: no aplica en el sentido generativo, pero la diarización puede producir errores de asignación de hablante, especialmente en audio con solapamientos o ruido; no hay métricas publicadas para cuantificarlo.
- La fidelidad al float32 es una medida numérica, no una garantía de calidad de diarización; `int8` (0,945) y `yd-q4sf16` (0,959) son las variantes con menor fidelidad.
- No se especifican idiomas soportados; el modelo base de pyannote suele ser independiente del idioma, pero no está confirmado en la información disponible.
- Licencia cc-by-4.0: permite uso comercial con atribución; es necesario citar al autor original (pyannote) y respetar los términos.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo día (2026-12-12); no hay evidencia de uso en producción ni de validación por terceros.
- Los grafos float32 de referencia no se publican, lo que dificulta reproducir las mediciones de fidelidad.
- La fecha de creación indicada (2026) es futura respecto a la fecha habitual de consulta; conviene verificar la vigencia del repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/pyannote-speaker-diarization-community-1-ONNX
- Modelo base: https://huggingface.co/pyannote/speaker-diarization-community-1
- No se han encontrado otros enlaces relevantes (papers, blogs, repos, demos) en la búsqueda web proporcionada.
