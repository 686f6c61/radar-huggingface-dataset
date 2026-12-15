# Younicorn/pplx-embed-v2-late-0.6b-ONNX

## Resumen

`Younicorn/pplx-embed-v2-late-0.6b-ONNX` es una conversión a ONNX y cuantización del modelo base `perplexity-ai/pplx-embed-v2-late-0.6b`, publicado por el usuario Younicorn. Se trata de un modelo de embeddings de aproximadamente 0,6 mil millones de parámetros (según indica el nombre del checkpoint) orientado a tareas de recuperación y reranking, distribuido en múltiples precisiones numéricas dentro de un mismo repositorio. La conversión permite cargar los grafos directamente desde cualquier runtime de ONNX Runtime (Python, C++, C#, transformers.js), sin depender de PyTorch.

El interés de esta publicación radica en que ofrece variantes cuantizadas (fp16, int16, int8, mxfp4, q4, q4f16, q8 y una variante propia denominada yd-q4sf16) con métricas de fidelidad frente al grafo float32 de referencia y mediciones de velocidad y memoria sobre hardware de consumo (RTX 4070 Ti de 12 GB e Intel i7-8700K). Esto facilita el despliegue en entornos con recursos limitados, incluyendo GPU de consumo, CPU, NPU y WebGPU/WASM.

La licencia es MIT, heredada del modelo base, lo que permite uso comercial sin restricciones significativas. El repositorio ocupa 8,3 GB en total, aunque cada variante individual pesa entre 496 MB y 1.260 MB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta `qwen3_5` en los metadatos del repo; arquitectura exacta no detallada) |
| Parámetros totales | aproximadamente 0,6 mil millones (según el nombre del checkpoint; cifra exacta no disponible) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | fp16, int16 (A16W8), int8 (W8A8 estático), mxfp4 (4 bits, bloques de 32), q4 (4 bits con cómputo fp32), q4f16 (4 bits con cómputo fp16), q8 (int8 dinámico), yd-q4sf16 (Youni Dynamic, 4,5 bits de media con cómputo fp16) |
| Idiomas soportados | no disponible (las métricas de evaluación incluyen bitext fr-en y SQuAD en inglés) |
| Licencia | MIT |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base más allá de la etiqueta `qwen3_5` presente en los metadatos del repositorio, que sugiere una familia basada en Qwen. No se especifican el número de capas, la dimensión de los embeddings, el mecanismo de atención ni la función de pooling utilizada para generar las representaciones.

Tampoco se documentan los datos de entrenamiento: no hay información sobre el número de tokens, la composición del corpus, ni si se emplearon técnicas de ajuste como RLHF o DPO. Lo que sí se documenta es el proceso de conversión y cuantización: los grafos float32 de referencia (no publicados) sirven como base para generar todas las variantes, y la fidelidad de cada una se mide como similitud coseno de las salidas frente a ese grafo float32 sobre entradas reales. Las variantes que perdían calidad o no aportaban ganancia fueron eliminadas.

## Capacidades

- Generación de embeddings de texto para tareas de recuperación y reranking.
- Reranking de pares consulta-documento, evaluado con ndcg10 sobre los conjuntos bitext-fr-en y squad-en.
- Ejecución en múltiples backends mediante ONNX Runtime: Python, C++, C#, transformers.js, WebGPU, WASM, WebNN, NPU y TensorRT (según la precisión).
- Compatibilidad con aceleración por GPU (CUDA), CPU y aceleradores de borde (NPU, WebNN).
- Capacidades multilingües: no confirmadas explícitamente; la evaluación incluye un conjunto bilingüe francés-inglés (bitext-fr-en), lo que sugiere cierto soporte multilingüe, pero no se detalla.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (es un modelo de embeddings, no un generador de texto conversacional).
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Búsqueda semántica en aplicaciones web: el modelo genera embeddings que pueden indexarse en una base vectorial para recuperar documentos relevantes ante consultas en lenguaje natural; su tamaño reducido (desde 496 MB en q8) permite desplegarlo en servidores modestos.
- Reranking en pipelines RAG: dado un conjunto de candidatos recuperados por un retriever inicial, el modelo reordena los resultados; las métricas ndcg10 de 96-97 % en squad-en y 99-99,8 % en bitext-fr-en indican calidad competitiva incluso en cuantizaciones agresivas.
- Despliegue en el navegador con transformers.js: las variantes fp16, q4f16 y q8 son compatibles con WebGPU y WASM, lo que permite ejecutar búsqueda semántica completamente en cliente sin backend.
- Procesamiento en dispositivos de borde (NPU): las variantes int16 e int8 están diseñadas para NPU y WebNN, adecuadas para asistentes locales en dispositivos con recursos limitados.
- Servicio de embeddings en CPU: las variantes q8 (496 MB, 294 MB de memoria) y q4 (1.146 MB) permiten ejecutar inferencia en CPU con un throughput de 0,15-0,19 queries/s, suficiente para cargas de baja concurrencia o procesamiento por lotes.
- Clasificación y agrupamiento de documentos: los embeddings generados pueden alimentar tareas de clustering, deduplicación o clasificación temática en pipelines de análisis de datos.
- Evaluación de calidad de recuperación en entornos de investigación: la disponibilidad de múltiples precisiones con métricas de fidelidad documentadas facilita experimentar con el compromiso entre calidad, velocidad y memoria.

## Benchmarks y rendimiento

Los datos publicados en la model card corresponden a métricas de reranking (ndcg10) y a mediciones de velocidad y memoria sobre una RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29:

| Precisión | Tamaño | Calidad (bitext-fr-en ndcg10) | Calidad (squad-en ndcg10) | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 989 MB | 99,38 % | 96,65 % | 7,7 queries/s (GPU) | 1.325 MB |
| int16 | 1.260 MB | 99,82 % | 96,85 % | no disponible | no disponible |
| int8 | 1.260 MB | 99,46 % | 97,04 % | 0,17 queries/s | 1.284 MB |
| mxfp4 | 638 MB | 99,63 % | 96,66 % | no disponible | no disponible |
| q4 | 1.146 MB | 99,82 % | 96,98 % | 0,15 queries/s | 1.151 MB |
| q4f16 | 645 MB | 99,82 % | 96,65 % | 7,2 queries/s (GPU) | 935 MB |
| q8 | 496 MB | 99,45 % | 96,78 % | 0,19 queries/s | 294 MB |
| yd-q4sf16 | 565 MB | 99,45 % | 96,61 % | 7,2 queries/s (GPU) | 867 MB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, MTEB) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 294 MB (q8 en CPU) y 1.325 MB (fp16 en GPU) según la precisión y el backend; el repositorio completo ocupa 8,3 GB.
- GPU recomendadas: RTX 4070 Ti (12 GB) es la referencia medida; cualquier GPU con soporte CUDA y al menos 2 GB de VRAM libre puede ejecutar las variantes fp16, q4f16 y yd-q4sf16.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna con al menos 2 GB de VRAM (por ejemplo, GTX 1650, RTX 3050, RTX 4060).
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js), WebGPU, WASM, WebNN, NPU, TensorRT (para int8 y mxfp4).
- Latencia y throughput estimados: 7,7 queries/s en GPU con fp16, 7,2 queries/s en GPU con q4f16 y yd-q4sf16; 0,15-0,19 queries/s en CPU con q4, int8 y q8. Las variantes int16 y mxfp4 no tienen velocidad medida.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El modelo base `perplexity-ai/pplx-embed-v2-late-0.6b` sería la referencia natural, pero no se han incluido sus especificaciones ni métricas en la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; no se documenta análisis de sesgos.
- Riesgo de alucinación: no aplica directamente al ser un modelo de embeddings, pero la calidad de la recuperación depende de la distribución de los datos de entrenamiento, no detallada.
- Limitaciones de contexto o idioma: la longitud de contexto no está especificada; el soporte multilingüe no está confirmado más allá de la evaluación fr-en.
- Restricciones de licencia: licencia MIT, sin restricciones conocidas para uso comercial.
- Caveats para producción: el repositorio no publica los grafos float32 de referencia, por lo que no es posible reproducir las mediciones de fidelidad; las variantes int16 y mxfp4 carecen de mediciones de velocidad y memoria; el rendimiento en CPU es bajo (menos de 0,2 queries/s), lo que limita su uso en cargas de alta concurrencia sin GPU; el tamaño del repositorio completo (8,3 GB) puede ser un inconveniente si solo se necesita una precisión.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/pplx-embed-v2-late-0.6b-ONNX
- Modelo base: https://huggingface.co/perplexity-ai/pplx-embed-v2-late-0.6b
- Resultado de búsqueda web (no relacionado con el modelo): https://www.codezeros.com/nftfi-in-2025-the-rise-of-nft-collateralization-and-perpetual-rentals
