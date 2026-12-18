# Younicorn/snowflake-arctic-embed-m-v2.0-ONNX

## Resumen

Repositorio de grafos ONNX cuantizados del modelo de embeddings `Snowflake/snowflake-arctic-embed-m-v2.0`, publicado por el usuario Younicorn. Se trata de una conversión a formato ONNX que reúne varias precisiones en un único repositorio (`onnx/{component}_{precision}.onnx` con pesos externos `*.onnx_data`), pensada para cargarse directamente desde cualquier runtime de ONNX Runtime (Python, C++, C#, transformers.js) y para ejecutarse también en navegador mediante WebGPU o WASM.

El modelo base es un encoder de frases de Snowflake orientado a sentence-similarity y feature-extraction, con soporte multilingüe declarado para más de 90 idiomas y licencia Apache 2.0. Esta variante no modifica la arquitectura: ofrece el mismo encoder en cinco precisiones (fp16, int16, yd-q4xf16, q4f16 y q4) con fidelidad medida frente al grafo float32 de referencia.

Su relevancia práctica radica en la portabilidad y el coste de despliegue: la versión `yd-q4xf16` ocupa 224 MB y mantiene una fidelidad de 0,998 respecto a float32, mientras que `fp16` alcanza 158,4 ejecuciones por segundo en una RTX 4070 Ti. Esto permite desplegar búsqueda semántica y recuperación de información en entornos con recursos limitados o en cliente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo transformer (modelo base Snowflake/snowflake-arctic-embed-m-v2.0); grafos ONNX con pesos externos |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, int16 (A16W8: activaciones int16, pesos int8), yd-q4xf16 (Youni Dynamic, 5,3 bits de media, cómputo fp16), q4f16 (pesos 4 bits, cómputo fp16), q4 (pesos 4 bits, cómputo fp32) |
| Idiomas soportados | 90+ idiomas declarados en la model card: af, ar, az, be, bg, bn, ca, ceb, cs, cy, da, de, el, en, es, et, eu, fa, fi, fr, gl, gu, he, hi, hr, ht, hu, hy, id, is, it, ja, jv, ka, kk, km, kn, ko, ky, lo, lt, lv, mk, ml, mn, mr, ms, my, ne, nl, pa, pl, pt, qu, ro, ru, si, sk, sl, so, sq, sr, sv, sw, ta, te, th, tl, tr, uk, ur, vi, yo, zh |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |
| Tamano del repositorio | 4,8 GB |
| Pipeline | sentence-similarity / feature-extraction |
| Libreria | onnx |
| Modelo base | Snowflake/snowflake-arctic-embed-m-v2.0 |

## Arquitectura y entrenamiento

El repositorio no entrena un modelo nuevo: exporta a ONNX el encoder `Snowflake/snowflake-arctic-embed-m-v2.0`, un modelo de embeddings de frases del catálogo Arctic de Snowflake, etiquetado con las etiquetas `mteb`, `arctic` y `snowflake-arctic-embed`, lo que indica que el modelo base se evaluó en el benchmark MTEB. El grafo se organiza por componentes (`onnx/{component}_{precision}.onnx`), con pesos externos en archivos `*.onnx_data` adyacentes, y se carga mediante ONNX Runtime.

Las precisiones publicadas son fp16 (pesos y cómputo float16), int16 (activaciones int16 con pesos int8, esquema A16W8), yd-q4xf16 (Youni Dynamic, 5,3 bits de media con cómputo float16), q4f16 (pesos de 4 bits con cómputo float16) y q4 (pesos de 4 bits con cómputo float32). El autor indica que las variantes que perdían calidad o no aportaban nada fueron eliminadas, y que los grafos float32 de referencia no se publican. No se dispone de datos sobre tokens de entrenamiento, composición del dataset ni si el modelo base empleó RLHF o DPO.

## Capacidades

- Generación de embeddings de frases para similitud semántica (pipeline `sentence-similarity`).
- Extracción de características (`feature-extraction`) para tareas de recuperación de información.
- Soporte multilingüe declarado para más de 90 idiomas, incluido el español.
- Evaluación en MTEB según las etiquetas del repositorio.
- Ejecución multiplataforma: Python, C++, C#, transformers.js y navegador mediante onnxruntime-web.
- Aceleración por WebGPU y WASM en navegador (requiere onnxruntime-web 1.30 o superior para el proveedor WebGPU).
- No es un modelo generativo: no hay soporte declarado de tool calling, agentes, razonamiento multi-paso, visión ni audio.

## Casos de uso

- Búsqueda semántica en producción con requisitos de memoria estrictos: la variante `yd-q4xf16` ocupa 224 MB con fidelidad 0,998 respecto a float32, lo que permite indexar y consultar corpus grandes en servidores modestos.
- Búsqueda y recuperación dentro del navegador: los grafos fp16, yd-q4xf16, q4f16 y q4 se ejecutan con WASM o WebGPU, habilitando búsqueda semántica local sin enviar los documentos al servidor.
- Sistemas RAG (retrieval-augmented generation): usar el modelo como encoder de consultas y de fragmentos documentales para recuperar contexto antes de pasarlo a un LLM generativo.
- Deduplicación y agrupación de documentos: similitud coseno entre embeddings para detectar duplicados o clusters temáticos en corpus multilingües.
- Clasificación de textos por similitud con prototipos: comparar el embedding de un texto contra embeddings de categorías precalculados, útil cuando no se dispone de datos etiquetados para entrenar un clasificador.
- Despliegue en dispositivos con NPU o CPU de gama media: la variante `int16` (A16W8, 887 MB) está orientada a NPU, CPU, WebNN y WASM.
- Filtrado de candidatos en pipelines de recomendación: generar embeddings de ítems y usuarios para recuperar los candidatos más similares antes de una etapa de ranking más costosa.
- Sistemas de atención al cliente con recuperación de respuestas: emparejar la consulta del usuario con una base de respuestas frecuentes en varios idiomas.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad y rendimiento de las exportaciones ONNX medidas en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29. La fidelidad es la similitud coseno de las salidas frente al grafo float32 en entradas reales (1 = idéntico). Una ejecución equivale a una llamada de todos los componentes sobre entradas grabadas.

| Precision | Tamano | Plataformas | Fidelidad a float32 | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 613 MB | GPU, CPU, WebGPU, WASM | 1,000 | 158,4 ejecuciones/s (GPU) | 851 MB |
| int16 | 887 MB | NPU, CPU, WebNN, WASM | 0,999 | no medida | no medida |
| yd-q4xf16 | 224 MB | GPU, CPU, WebGPU, WASM | 0,998 | 147,8 ejecuciones/s (GPU) | 483 MB |
| q4f16 | 450 MB | GPU, CPU, WebGPU, WASM | 0,959 | 133,9 ejecuciones/s (GPU) | 685 MB |
| q4 | 833 MB | CPU, WASM | 0,941 | 15,9 ejecuciones/s | 811 MB |

No se han publicado resultados de benchmarks de calidad de embeddings (MTEB u otros) en la información disponible para esta variante ONNX; las etiquetas del repositorio mencionan `mteb`, pero sin cifras.

## Requisitos de hardware

- Memoria en ejecución según la precisión: 851 MB (fp16), 483 MB (yd-q4xf16), 685 MB (q4f16) y 811 MB (q4) en carga ligera; un batch mayor o el pool de memoria por defecto de ONNX Runtime consumen más.
- GPU recomendadas: los datos publicados se midieron en una NVIDIA RTX 4070 Ti (12 GB); cualquier GPU compatible con CUDA y ONNX Runtime debería funcionar, y las variantes WebGPU requieren un navegador con WebGPU y onnxruntime-web 1.30 o superior.
- Cabe en GPU de consumo: sí; con 483 MB en yd-q4xf16 o 685 MB en q4f16 es viable en tarjetas de gama media y en equipos con poca VRAM.
- CPU: la variante q4 está pensada para CPU y WASM (15,9 ejecuciones/s en el i7-8700K); int16 apunta a NPU, CPU, WebNN y WASM.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), transformers.js, onnxruntime-web (WebGPU o WASM). No hay soporte nativo declarado para vLLM, llama.cpp, Ollama ni TGI, al tratarse de un modelo de embeddings y no de un LLM.
- Throughput estimado en GPU: 158,4 ejecuciones/s (fp16), 147,8 (yd-q4xf16) y 133,9 (q4f16) en la RTX 4070 Ti con ONNX Runtime 1.29.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/snowflake-arctic-embed-m-v2.0-ONNX (esta ficha) | no disponible | no disponible | fidelidad 0,941-1,000 frente a float32 según precisión; 133,9-158,4 ejecuciones/s en GPU (RTX 4070 Ti) | apache-2.0 | Hugging Face, 99 descargas, 0 likes |
| Snowflake/snowflake-arctic-embed-m-v2.0 | no disponible | no disponible | no disponible en la información proporcionada | apache-2.0 | Hugging Face (modelo base oficial) |
| Otras exportaciones ONNX de modelos de embeddings multilingües | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para comparar con alternativas concretas de la misma categoría (por ejemplo, otros modelos de embeddings multilingües de tamaño medio); la única comparación directa posible es con el modelo base original, que no publica aquí cifras de rendimiento.

## Limitaciones y advertencias

- Es un modelo de embeddings, no un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.
- La fidelidad de las variantes cuantizadas es inferior a float32: q4f16 baja a 0,959 y q4 a 0,941, lo que puede degradar la calidad de recuperación en tareas sensibles.
- Los grafos float32 de referencia no se publican, por lo que no es posible reproducir la comparación de fidelidad desde el propio repositorio.
- En navegador, la variante yd-q4xf16 no carga con el proveedor WebGPU antiguo incluido en el import plano de onnxruntime-web, y algunos grafos fp16 dan salidas incorrectas con ese import; es necesario onnxruntime-web 1.30 o superior con `onnxruntime-web/webgpu`.
- Las mediciones de memoria corresponden a carga ligera; lotes grandes o el pool de memoria por defecto de ONNX Runtime incrementan el consumo.
- No se han publicado métricas de calidad de embeddings (MTEB u otras) específicas de esta exportación.
- El repositorio tiene un uso muy bajo (99 descargas, 0 likes) y fue creado y actualizado en diciembre de 2026; no hay evidencia de mantenimiento a largo plazo.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Snowflake antes de desplegarlo en producción.
- No se dispone de información sobre sesgos, riesgo de alucinación (no aplica a un encoder) ni limitaciones de longitud de contexto del modelo base en la documentación proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/snowflake-arctic-embed-m-v2.0-ONNX
- Modelo base: https://huggingface.co/Snowflake/snowflake-arctic-embed-m-v2.0
- ONNX Runtime: https://onnxruntime.ai/
- onnxruntime-web: https://www.npmjs.com/package/onnxruntime-web
- transformers.js: https://huggingface.co/docs/transformers.js
