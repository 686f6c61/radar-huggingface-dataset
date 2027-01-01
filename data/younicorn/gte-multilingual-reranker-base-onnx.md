# Younicorn/gte-multilingual-reranker-base-ONNX

## Resumen

`Younicorn/gte-multilingual-reranker-base-ONNX` es el paquete de grafos ONNX del modelo `Alibaba-NLP/gte-multilingual-reranker-base`, un reranker multilingüe basado en GTE (General Text Embeddings) de Alibaba-NLP. Un reranker asigna una puntuación de relevancia a un par (consulta, documento), lo que lo convierte en la segunda etapa habitual de los pipelines de recuperación aumentada por generación (RAG): tras la búsqueda vectorial o léxica, reordena los candidatos para quedarse con los más relevantes antes de pasarlos al modelo generativo. Este repositorio no contiene pesos propios, sino grafos ONNX preconvertidos en varias precisiones para ejecutar el modelo con ONNX Runtime en Python, C++, C#, transformers.js o el navegador (WebGPU/WASM).

El interés de esta versión radica en la variedad de cuantizaciones publicadas en un único repositorio (fp16, int16, int8, q8, q4f16, q4 y una variante propietaria `yd-q4sf16` de Younicorn) y en la tabla comparativa de fidelidad, tamaño y velocidad publicada en la model card. La variante `yd-q4sf16` ocupa 209 MB con una fidelidad coseno de 0.999 respecto al grafo float32 de referencia a 153,6 ejecuciones por segundo en GPU, lo que la hace adecuada para despliegues en entornos de recursos limitados.

El modelo cubre aproximadamente 95 idiomas y se publica bajo licencia Apache 2.0, lo que facilita su integración comercial. No obstante, el repositorio tiene pocas descargas (168) y ningún "like", es un fork de conversión de un modelo ajeno y no incluye datos desglosados en la sección de idiomas (`language` en la metadata aparece como "no disponibles", aunque la model card enumera los códigos).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Derivada de Alibaba-NLP/gte-multilingual-reranker-base (transformer encoder multilingüe con `custom_code`); grafos ONNX por componente |
| Parámetros totales | No disponible en la información proporcionada (la model card no indica número de parámetros) |
| Parámetros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | `fp16`, `int16` (A16W8), `int8` (W8A8), `q8` (int8 dinámico), `yd-q4sf16` (Youni Dynamic, 4,5 bits medios, cómputo float16), `q4f16` (pesos 4 bits, cómputo fp16), `q4` (pesos 4 bits, cómputo fp32) |
| Idiomas soportados | ~95 códigos en la model card: af, ar, az, be, bg, bn, ca, ceb, cs, cy, da, de, el, en, es, et, eu, fa, fi, fr, gl, gu, he, hi, hr, ht, hu, hy, id, is, it, ja, jv, ka, kk, km, kn, ko, ky, lo, lt, lv, mk, ml, mn, mr, ms, my, ne, nl, no, pa, pl, pt, qu, ro, ru, si, sk, sl, so, sq, sr, sv, sw, ta, te, th, tl, tr, uk, ur, vi, yo, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`); estructura `onnx/{component}_{precision}.onnx`; biblioteca declarada: `onnx` |

## Arquitectura y entrenamiento

El modelo base es `Alibaba-NLP/gte-multilingual-reranker-base`, un reranker cross-encoder multilingüe: recibe conjuntamente la consulta y el documento y produce una puntuación de relevancia, a diferencia de los modelos bi-encoder que codifican consulta y documento por separado. La model card describe la conversión a ONNX de forma que cada componente del modelo se publica como un grafo independiente en cada precisión, con los pesos externos almacenados junto al grafo. Los grafos en float32 se usaron como referencia para construir el resto y no se publican.

La variante `yd-q4sf16` ("Youni Dynamic") aplica cuantización dinámica con un promedio de 4,5 bits por peso y cómputo en float16. La cuantización `int16` usa activaciones int16 y pesos int8 (A16W8), y la `int8` es estática W8A8. Según la model card, las variantes que perdían calidad o no aportaban mejora fueron eliminadas en lugar de listarse.

No se proporciona información sobre el dataset de entrenamiento del modelo base original, número de tokens, ni si se empleó RLHF o DPO (los datos de preentrenamiento del modelo Alibaba no están en la información disponible).

## Capacidades

- Puntuación de relevancia de pares (consulta, documento) para `text-ranking` y `text-classification`.
- Reordenación de resultados de recuperación en pipelines de búsqueda y RAG.
- Soporte multilingüe declarado para ~95 idiomas, incluyendo castellano, catalán, gallego y euskera.
- Ejecución con ONNX Runtime en múltiples lenguajes anfitriones: Python, C++, C#, transformers.js.
- Soporte para inferencia en CPU, GPU (CUDA), NPU, WebNN, WebGPU y WASM; las precisiones fp16, yd-q4sf16 y q4f16 corren en GPU, WebGPU y WASM; `int16` en NPU/WebNN/WASM; `q8`/`q4` en CPU/WASM; `int8` en TensorRT.
- Compatibilidad con Text Embeddings Inference (tag `text-embeddings-inference`) y con endpoints (tag `endpoints_compatible`).
- No se declare en la información proporcionada soporte de tool calling, agentes, visión, audio o modo thinking.

## Casos de uso

- **Reordenación en pipelines RAG**: tras la búsqueda vectorial o híbrida con un modelo de embeddings, usar el reranker para puntuar los 50-100 candidatos y quedarse con los 5-10 más relevantes antes de enviar el contexto al LLM generativo, mejorando la precisión de las respuestas sin un coste de inferencia elevado.
- **Búsqueda documental en intranet multiidioma**: clasificar y ordenar resultados de una búsqueda interna (documentación corporativa, soporte) en cualquiera de los ~95 idiomas soportados; útil cuando los documentos y las consultas están en idiomas distintos.
- **Despliegue en el navegador**: con WebGPU y `onnxruntime-web` 1.30 o posterior, cargar `yd-q4sf16` (209 MB) o `q4f16` (286 MB) en el cliente y ofrecer reranking de resultados sin enviar datos al servidor.
- **Servicio en CPU de bajo coste**: usar `q8` (340 MB, 3,8 ejecuciones por segundo en CPU i7-8700K con ONNX Runtime 1.29) o `q4` (865 MB, 2,8 ejecuciones por segundo) en instancias sin GPU para entornos de baja concurrencia.
- **Servicio de alto rendimiento con GPU**: usar `fp16` (629 MB) o `yd-q4sf16` (153,6 ejecuciones por segundo en RTX 4070 Ti con CUDA, según el autor) en el nodo posterior a la búsqueda vectorial de un sistema de recomendación de contenidos o de preguntas y respuestas sobre base documental.
- **Integración en pipelines de Text Embeddings Inference**: el tag `text-embeddings-inference` y `endpoints_compatible` permite desplegar el reranker como endpoint compatible con el formato de Hugging Face TEI, simplificando la sustitución de modelos en un servicio existente.
- **Filtrado de citas en asistentes de atención al cliente**: puntuar el FAQ o los artículos candidatos frente a la consulta del cliente y descartar los irrelevantes antes de redactar la respuesta, reduciendo alucinaciones derivadas de contexto irrelevante.

## Benchmarks y rendimiento

La model card publica mediciones de fidelidad, tamaño, velocidad y memoria por precisión, medidas en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29. La fidelidad es la similitud coseno de las salidas respecto al grafo float32 de referencia sobre entradas reales.

| Precisión | Tamaño | Dispositivos | Fidelidad (vs float32) | Velocidad | Memoria |
|---|---|---|---|---|---|
| `fp16` | 629 MB | GPU, CPU, WebGPU, WASM | 1.000 | 180,6 runs/s (GPU) | 927 MB |
| `int16` | 917 MB | NPU, CPU, WebNN, WASM | 1.000 | No medida | No medida |
| `int8` | 917 MB | NPU, TensorRT, CPU, WebNN, WASM | 0.965 | 3,0 runs/s (CPU) | 1.004 MB |
| `q8` | 340 MB | CPU, WASM | 0.996 | 3,8 runs/s | 422 MB |
| `yd-q4sf16` | 209 MB | GPU, CPU, WebGPU, WASM | 0.999 | 153,6 runs/s (GPU) | 527 MB |
| `q4f16` | 286 MB | GPU, CPU, WebGPU, WASM | 0.995 | 152,9 runs/s (GPU) | 595 MB |
| `q4` | 865 MB | CPU, WASM | 0.969 | 2,8 runs/s | 921 MB |

No se han publicado resultados de benchmarks de calidad (MLU, BEIR, MTEB u otros) en la información disponible.

## Requisitos de hardware

- **VRAM/RAM estimada**: según la tabla del autor, la memoria del proceso a carga ligera va de 422 MB (`q8`) a 1.004 MB (`int8`) y 927 MB (`fp16`); `yd-q4sf16` ocupa 527 MB y `q4f16` 595 MB. La model card advierte de que un lote mayor o el pool de memoria por defecto de ONNX Runtime aumentan el consumo.
- **GPU recomendadas**: la model card ofrece velocidades medidas en una RTX 4070 Ti de 12 GB; no se especifican otras GPU. `fp16`, `yd-q4sf16` y `q4f16` requieren soporte CUDA para GPU.
- **CPU**: todas las precisiones son ejecutables en CPU; los datos de velocidad y memoria en CPU se midieron en un Intel i7-8700K.
- **Consumer GPU**: sí cabe en cualquier GPU de consumo con al menos ~1 GB de memoria disponible en inferencia ligera (según las cifras del autor) y soporte CUDA para las precisiones orientadas a GPU.
- **Navegador**: WebGPU y WASM requieren `onnxruntime-web` 1.30 o posterior; con el importe `onnxruntime-web/webgpu` y `executionProviders: ["webgpu"]`. La model card advierte de que el importe simple `onnxruntime-web` mantiene el proveedor WebGPU antiguo, donde las capas de 8 bits (`yd-q4sf16`) no cargan y algunos grafos `fp16` dan salidas incorrectas.
- **Opciones de despliegue**: ONNX Runtime (CUDA, CPU, TensorRT, WebNN, WebGPU, WASM), transformers.js, y compatibilidad con Text Embeddings Inference y endpoints (tags declarados).
- **Latencia y throughput**: 153,6 runs/s en GPU con `yd-q4sf16`, 180,6 runs/s con `fp16`, 152,9 runs/s con `q4f16`; 3-3,8 runs/s en CPU en las variantes `q8`, `int8` y `q4`. Un "run" es una llamada a cada componente sobre las entradas registradas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Younicorn/gte-multilingual-reranker-base-ONNX` (esta ficha) | No disponible | No disponible | Fidelidad 0.995-1.000 frente a float32; 153-181 runs/s en GPU (RTX 4070 Ti, ONNX Runtime 1.29) | Apache 2.0 | ONNX multi-precisión, 7,3 GB de repo |
| `Alibaba-NLP/gte-multilingual-reranker-base` | No disponible | No disponible | Referencia original; sin datos de benchmark en la información disponible | Apache 2.0 | Formato original (transformers), base del paquete ONNX |
| Otras alternativas de reranker multilingüe | No disponible | No disponible | No disponible | No disponible | No disponible |

La información proporcionada no incluye otros rerankers comparables (por ejemplo, otros modelos GTE de reranking o alternativas de BGE/CrossEncoder) con datos verificables, por lo que la comparativa queda limitada al modelo base original.

## Limitaciones y advertencias

- El repositorio es una conversión ONNX realizada por un tercero (`Younicorn`), no el modelo oficial de Alibaba-NLP; no se indica quién ha validado la calidad más allá de la fidelidad coseno al grafo float32.
- La fidelidad se mide como similitud coseno de las salidas frente a float32, no como métricas de precisión en tareas de búsqueda; una fidelidad alta no garantiza equivalencia en rankings relevantes.
- Los grafos float32 de referencia no se publican, por lo que no es posible reproducir la comparación de fidelidad desde el propio repositorio.
- La cuantización `int8` reduce la fidelidad a 0.965 y la `q4` a 0.969; en despliegues que requieran máxima exactitud conviene usar `fp16`, `int16` o `yd-q4sf16`.
- En el navegador, el uso del importe antiguo de `onnxruntime-web` (anterior a 1.30) puede producir salidas incorrectas en `fp16` y no cargar `yd-q4sf16`; es un riesgo de integración.
- La sección de idiomas del repositorio indica "no disponibles", aunque la model card enumera los códigos; conviene verificar la cobertura real de idiomas con datos propios antes de producción.
- La licencia Apache 2.0 permite uso comercial, pero se debe consultar la licencia y condiciones del modelo base `Alibaba-NLP/gte-multilingual-reranker-base` por si existieran dependencias adicionales no reflejadas en la conversión.
- No se documenta la longitud máxima de contexto, lo que impide dimensionar correctamente la ventana de documento en producción; es un dato a verificar empíricamente.
- El repositorio pesa 7,3 GB por incluir todas las precisiones; descargar solo los archivos de la precisión elegida es necesario para reducir el coste de almacenamiento.
- Riesgo de alucinación no aplicable en sentido estricto (es un clasificador de relevancia), pero la calidad del ranking puede degradarse en dominios muy técnicos sin evaluación propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Younicorn/gte-multilingual-reranker-base-ONNX
- Modelo base original: https://huggingface.co/Alibaba-NLP/gte-multilingual-reranker-base
- No se han encontrado otros enlaces (papers, blogs, repositorios, demos) en la información disponible.
