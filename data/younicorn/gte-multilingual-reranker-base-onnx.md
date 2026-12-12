# Younicorn/gte-multilingual-reranker-base-ONNX

## Resumen

gte-multilingual-reranker-base-ONNX es una conversión a formato ONNX del modelo Alibaba-NLP/gte-multilingual-reranker-base, un reranker (modelo de reordenación de resultados de búsqueda) multilingüe desarrollado originalmente por Alibaba NLP. El repositorio, publicado por el usuario Younicorn, no entrena un modelo nuevo: empaqueta el mismo modelo base en múltiples grafos ONNX con distintas precisiones (fp16, int8, q4, q8 y variantes propietarias "Youni Dynamic"), de modo que cualquier runtime de ONNX Runtime pueda cargarlos directamente.

La relevancia de esta ficha está en su orientación a despliegue: el modelo base es un reranker cross-encoder pensado para la segunda fase de pipelines de recuperación (RAG, búsqueda semántica), y esta conversión ofrece variantes desde 209 MB hasta 917 MB, cubriendo GPU, CPU, NPU, WebGPU y wasm. El autor reporta métricas de fidelidad respecto al grafo float32 de referencia, lo que permite elegir el compromiso precisión/tamaño con datos concretos.

No se dispone de información sobre la arquitectura interna del modelo base en la documentación proporcionada (más allá de que es un reranker de la familia GTE de Alibaba); los detalles de entrenamiento, número de parámetros y longitud de contexto no están publicados en esta model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Reranker cross-encoder (familia GTE de Alibaba); detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, int16 (A16W8), int8 (W8A8), q4, q4f16, q8, q8f16, yd-q4mf16 (4,85 bits medios), yd-q4sf16 (4,5 bits medios), yd-q4xf16 (5,3 bits medios), yd-q8mf16 (8,4 bits medios), yd-q8xf16 (9,0 bits medios) |
| Idiomas soportados | multilingue (segun nombre del modelo base); lista concreta no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`); grafos en `onnx/{component}_{precision}.onnx` |

## Arquitectura y entrenamiento

El modelo base Alibaba-NLP/gte-multilingual-reranker-base es un reranker multilingüe de Alibaba NLP, integrante de la familia GTE (General Text Embeddings). Los rerankers de este tipo suelen implementarse como cross-encoders que reciben un par consulta-documento y producen una puntuación de relevancia; sin embargo, la model card proporcionada no detalla la arquitectura exacta, el número de capas ni la dimensión de los embeddings.

Esta conversión no incluye información sobre el entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO). El trabajo del autor se limita a la exportación a ONNX y a la cuantización: genera grafos float32 de referencia (no publicados) y deriva de ellos las doce precisiones listadas, midiendo la fidelidad de cada una como similitud coseno de sus salidas respecto a las del grafo float32 sobre entradas reales. Las variantes que perdían calidad fueron descartadas y no aparecen en el repositorio.

## Capacidades

- Reordenación (reranking) de pares consulta-documento para mejorar la precisión de pipelines de recuperación.
- Soporte multilingüe heredado del modelo base (idiomas concretos no especificados).
- Ejecución en múltiples backends mediante ONNX Runtime: Python, C++, C#, transformers.js.
- Despliegue en GPU (CUDA), CPU, NPU, WebGPU y wasm según la precisión elegida.
- Variantes de muy bajo peso (desde 209 MB) aptas para entornos con memoria limitada.
- No se documentan en la información disponible capacidades de generación de texto, tool calling, agentes, visión ni audio; es un modelo de scoring, no generativo.

## Casos de uso

- Segunda fase de RAG: tras recuperar candidatos con un modelo de embeddings, el reranker reordena los documentos por relevancia real respecto a la consulta, mejorando la calidad del contexto entregado al LLM generador.
- Búsqueda semántica en producción: la variante fp16 (629 MB) o q8f16 (523 MB) permite integrar el reranker en servicios con GPU sin renunciar a fidelidad prácticamente idéntica al float32.
- Búsqueda en navegador o edge: las variantes yd-q4sf16 (209 MB) y yd-q4mf16 (222 MB) con fidelidad 0,999 están pensadas para WebGPU y wasm, lo que habilita reranking local en aplicaciones web sin servidor.
- Despliegue en CPU sin GPU: q8 (340 MB, fidelidad 0,996) y q4 (865 MB, fidelidad 0,969) permiten montar el reranker en infraestructura solo-CPU con un coste de calidad acotado y medido.
- Aceleración en NPU: las variantes int8 e int16 (917 MB) están orientadas a NPUs y TensorRT, útiles en dispositivos con aceleradores dedicados.
- Filtrado de resultados en motores de búsqueda internos: reordenar los resultados de un buscador corporativo multilingüe antes de presentarlos al usuario.
- Evaluación de calidad de recuperación: usar la salida del reranker como señal para medir y comparar pipelines de búsqueda.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, etc.) para el modelo base. Sí incluye métricas de fidelidad de cada precisión respecto al grafo float32 de referencia:

| Precision | Tamano | Ejecuta en | Fidelidad a float32 |
|---|---|---|---|
| fp16 | 629 MB | GPU, WebGPU | 1,000 |
| int16 | 917 MB | NPU | 1,000 |
| int8 | 917 MB | NPU, TensorRT, CPU | 0,953 |
| q4 | 865 MB | CPU | 0,969 |
| q4f16 | 466 MB | GPU, WebGPU | 0,995 |
| q8 | 340 MB | CPU | 0,996 |
| q8f16 | 523 MB | GPU, wasm | 1,000 |
| yd-q4mf16 | 222 MB | GPU, CPU, wasm | 0,999 |
| yd-q4sf16 | 209 MB | GPU, CPU, wasm | 0,999 |
| yd-q4xf16 | 240 MB | GPU, CPU, wasm | 1,000 |
| yd-q8mf16 | 357 MB | GPU, CPU, wasm | 1,000 |
| yd-q8xf16 | 378 MB | GPU, CPU, wasm | 1,000 |

No se han publicado resultados de benchmarks de calidad de la tarea (por ejemplo, métricas de ranking sobre datasets estándar) en la información disponible. Las columnas de velocidad y VRAM aparecen vacías en la model card para todas las precisiones listadas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el mayor grafo listado ocupa 917 MB (int8/int16) y el menor 209 MB (yd-q4sf16), por lo que el peso en memoria es reducido en todos los casos.
- GPU recomendadas: el autor midió en una NVIDIA RTX 4070 Ti (12 GB) con ONNX Runtime 1.29 y CUDA; cualquier GPU con soporte CUDA es apta para las variantes GPU.
- Cabe en GPU de consumo: sí, todas las variantes caben holgadamente en GPUs de consumo; las variantes WebGPU están pensadas para ejecución en navegador.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js), TensorRT (int8), WebGPU y wasm.
- Latencia y throughput: no disponibles; la model card no incluye cifras de velocidad medidas.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base en la información proporcionada, por lo que no es posible una comparación cuantitativa fiable. Como referencia cualitativa:

| Modelo | Tipo | Licencia | Formato | Notas |
|---|---|---|---|---|
| gte-multilingual-reranker-base-ONNX (este) | Reranker multilingüe | apache-2.0 | ONNX (12 precisiones) | Conversión de comunidad; fidelidad medida |
| Alibaba-NLP/gte-multilingual-reranker-base | Reranker multilingüe | apache-2.0 | safetensors/PyTorch | Modelo original; referencia de calidad |
| Otros rerankers multilingües (por ejemplo, familia bge-reranker) | Reranker | variable | variable | No se dispone de datos comparativos en la información disponible |

Los parámetros, contexto y rendimiento de las alternativas no están disponibles en la documentación proporcionada.

## Limitaciones y advertencias

- Es una conversión de comunidad (usuario Younicorn), no una publicación oficial de Alibaba; la validez de los grafos depende del proceso de exportación del autor.
- La model card no documenta sesgos del modelo base ni riesgos de alucinación (es un modelo de scoring, no generativo, por lo que el riesgo de alucinación no aplica del mismo modo).
- La lista concreta de idiomas soportados no está disponible; solo se indica que es multilingüe.
- No se publican cifras de velocidad ni de VRAM, pese a que la tabla incluye esas columnas.
- Las variantes int8 (fidelidad 0,953) y q4 (0,969) presentan la mayor pérdida de calidad respecto a float32; conviene validarlas en la tarea concreta antes de usarlas en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que reduce la evidencia de uso en producción.
- La licencia apache-2.0 permite uso comercial, pero se hereda del modelo base; conviene verificar las condiciones del modelo original.
- El tamaño del repositorio (6,1 GB) incluye todas las precisiones; en despliegue solo se necesita descargar el grafo y sus pesos externos correspondientes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/gte-multilingual-reranker-base-ONNX
- Modelo base: https://huggingface.co/Alibaba-NLP/gte-multilingual-reranker-base
