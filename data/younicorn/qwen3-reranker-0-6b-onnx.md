# Younicorn/Qwen3-Reranker-0.6B-ONNX

## Resumen

Qwen3-Reranker-0.6B-ONNX es una conversión a formato ONNX del modelo Qwen/Qwen3-Reranker-0.6B, un cross-encoder de reranking de 0,6 mil millones de parámetros desarrollado originalmente por el equipo Qwen de Alibaba. El repositorio, publicado por el usuario Younicorn, empaqueta el modelo en cuatro precisiones distintas (fp16, mxfp4, q4 y q4f16) para su uso directo con ONNX Runtime en Python, C++, C#, WebGPU, WASM y transformers.js.

La relevancia de esta ficha radica en que ofrece una alternativa de despliegue portable y cuantizada de un reranker de calidad contrastada, con métricas de fidelidad y rendimiento medidas sobre hardware concreto (RTX 4070 Ti de 12 GB e Intel i7-8700K). El modelo base resuelve el problema de reordenar documentos candidatos según su relevancia para una consulta, una pieza clave en pipelines de recuperación aumentada (RAG) y búsqueda semántica.

El repositorio ocupa 4,5 GB e incluye los grafos ONNX con sus pesos externos (`*.onnx_data`). La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder basado en Qwen3 (transformer) para reranking |
| Parametros totales | 0,6 mil millones (600M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | fp16, mxfp4 (4-bit float, bloques de 32), q4 (4-bit pesos, computo fp32), q4f16 (4-bit pesos, computo fp16) |
| Idiomas soportados | No disponibles (el modelo base Qwen3 es multilingue, pero no se detalla en esta ficha) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen3-Reranker-0.6B es un cross-encoder derivado de la familia Qwen3, disenado para la tarea de reranking: recibe una consulta y un documento candidato y produce una puntuacion de relevancia. Al ser un cross-encoder, procesa conjuntamente consulta y documento, lo que generalmente ofrece mayor precision que los bi-encoders a costa de mayor coste computacional por par evaluado.

Esta conversión ONNX no aporta información sobre el entrenamiento del modelo base: no se detallan el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La innovación técnica de este repositorio concreto es el empaquetado multi-precisión en un único repositorio, con grafos separados por componente y precisión (`onnx/{component}_{precision}.onnx`), permitiendo cargar directamente cualquiera de las cuatro variantes con ONNX Runtime. Las variantes que perdían calidad o no aportaban ventaja fueron eliminadas, y los grafos float32 de referencia no se publican.

## Capacidades

- Reranking de documentos: puntúa pares consulta-documento para reordenar resultados de búsqueda o recuperación.
- Evaluación de relevancia en pipelines RAG: selecciona los fragmentos más pertinentes antes de pasarlos a un modelo generativo.
- Ejecución multiplataforma vía ONNX Runtime: Python, C++, C#, WebGPU, WASM y transformers.js.
- Despliegue en GPU (CUDA) y CPU según la precisión elegida.
- Cuantización agresiva (4-bit) con fidelidad medida frente al grafo float32 de referencia.
- No se documentan capacidades de generación de texto, tool calling, agentes ni visión; el modelo está especializado en reranking.

## Casos de uso

- Reranking en pipelines RAG: tras una recuperación inicial con un bi-encoder, el modelo reordena los candidatos por relevancia real consulta-documento, mejorando la calidad de los fragmentos que se pasan al LLM generativo. La variante fp16 ofrece ndcg10 de 96,55 % en SQuAD-en.
- Búsqueda semántica en producción con CPU: la variante q4 (858 MB, 0,052 queries/s en i7-8700K) permite desplegar reranking en entornos sin GPU, aunque con throughput bajo.
- Despliegue en navegador o edge: las variantes q4f16 y fp16 son compatibles con WebGPU y WASM, lo que habilita reranking local en aplicaciones web sin backend.
- Servicio de reranking en GPU de gama media: la variante fp16 alcanza 6,5 queries/s en una RTX 4070 Ti (12 GB) con 1.389 MB de memoria, adecuada para volúmenes moderados.
- Evaluación de calidad de recuperación en investigación: las métricas ndcg10 sobre bitext-fr-en y squad-en permiten comparar configuraciones de cuantización frente al grafo de referencia.
- Integración en aplicaciones .NET o C++: el formato ONNX con pesos externos se carga directamente desde ONNX Runtime en C# o C++, sin dependencias de Python.
- Reranking multilingüe (francés-inglés): la variante fp16 reporta ndcg10 de 98,52 % en bitext-fr-en, útil para búsqueda bilingüe.

## Benchmarks y rendimiento

Datos medidos por el autor en una NVIDIA RTX 4070 Ti (12 GB) e Intel i7-8700K con ONNX Runtime 1.29. La fidelidad es la similitud coseno de las salidas frente al grafo float32 (1 = idéntico).

| Precisión | Tamano | Ejecuta en | Calidad (ndcg10) | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 1.194 MB | GPU, CPU, WebGPU, WASM | bitext-fr-en: 98,52 % · squad-en: 96,55 % | 6,5 queries/s (GPU) | 1.389 MB |
| mxfp4 | 545 MB | TensorRT, CPU | bitext-fr-en: 98,39 % · squad-en: 96,51 % | No medido | No medido |
| q4 | 858 MB | CPU, WASM | bitext-fr-en: 99,53 % · squad-en: 96,44 % | 0,052 queries/s (CPU) | 850 MB |
| q4f16 | 561 MB | GPU, CPU, WebGPU, WASM | bitext-fr-en: 98,88 % · squad-en: 96,95 % | 6,4 queries/s (GPU) | 777 MB |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible, dado que el modelo está especializado en reranking.

## Requisitos de hardware

- VRAM estimada: entre 545 MB (mxfp4) y 1.194 MB (fp16) de pesos; consumo de proceso medido de 777 MB (q4f16) a 1.389 MB (fp16) en carga ligera.
- GPU recomendadas: RTX 4070 Ti (12 GB) validada por el autor; cualquier GPU con CUDA y al menos 2 GB de VRAM libre debería ser suficiente para fp16 o q4f16.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna con 2 GB o más de VRAM; las variantes q4 y mxfp4 están pensadas para CPU.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, WebGPU, WASM), transformers.js, TensorRT (para mxfp4).
- Latencia y throughput: 6,5 queries/s en GPU con fp16 y 6,4 queries/s con q4f16 (RTX 4070 Ti); 0,052 queries/s en CPU con q4 (i7-8700K). No se midieron latencias para mxfp4.

## Comparativa con modelos similares

No se dispone de datos comparativos con otros rerankers en la información proporcionada. Como referencia, el modelo base Qwen/Qwen3-Reranker-0.6B es la alternativa directa en formato safetensors/PyTorch, mientras que esta conversión ONNX añade portabilidad y cuantización. Otras alternativas de la misma categoría (rerankers de ~0,5-1B) no están documentadas en la información disponible.

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-Reranker-0.6B-ONNX (este) | 600M | No disponible | Apache 2.0 | ONNX (4 precisiones) | Hugging Face, 32 descargas |
| Qwen/Qwen3-Reranker-0.6B (base) | 600M | No disponible | Apache 2.0 | PyTorch/safetensors | Hugging Face |
| Otros rerankers ~0,5-1B | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al heredar el modelo base Qwen3, puede reflejar sesgos de sus datos de entrenamiento.
- Riesgo de alucinación: no aplica de forma directa (es un reranker, no un generador), pero las puntuaciones pueden ser poco fiables fuera de la distribución de entrenamiento.
- Limitaciones de contexto o idioma: la longitud de contexto no está documentada en esta ficha; las métricas solo cubren inglés (squad-en) y francés-inglés (bitext-fr-en).
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin garantías; verificar obligaciones de la licencia del modelo base.
- Caveats para producción: el throughput en CPU con q4 es muy bajo (0,052 queries/s), lo que limita su uso en producción sin GPU; el repositorio tiene solo 32 descargas y 0 likes, por lo que la validación comunitaria es mínima; los grafos float32 de referencia no se publican, lo que dificulta reproducir las métricas de fidelidad; el tamaño del repo (4,5 GB) incluye todas las precisiones, no solo una.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/Qwen3-Reranker-0.6B-ONNX
- Modelo base: https://huggingface.co/Qwen/Qwen3-Reranker-0.6B
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
