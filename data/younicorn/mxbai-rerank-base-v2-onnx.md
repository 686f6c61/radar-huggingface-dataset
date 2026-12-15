# Younicorn/mxbai-rerank-base-v2-ONNX

## Resumen

`mxbai-rerank-base-v2-ONNX` es una redistribución en formato ONNX del modelo de reranking `mixedbread-ai/mxbai-rerank-base-v2`, publicada por el usuario Younicorn. El modelo original es un reranker basado en la arquitectura Qwen2 (según los tags del repositorio) desarrollado por Mixedbread AI, pensado para reordenar candidatos recuperados en pipelines de búsqueda y RAG (Retrieval-Augmented Generation). Esta versión empaqueta todos los grafos ONNX en un único repositorio, con pesos externos adyacentes, de modo que cualquier programa de ONNX Runtime (Python, C++, C#, transformers.js) puede cargarlos directamente sin depender de PyTorch.

La aportación principal de este repositorio no es un modelo nuevo, sino la conversión y cuantización del reranker original a múltiples precisiones (fp16, mxfp4, q4 y q4f16) con métricas de fidelidad medidas frente al grafo float32 de referencia. El repositorio ocupa 3,8 GB e incluye variantes optimizadas para GPU, CPU, WebGPU y WASM, lo que facilita el despliegue en entornos con recursos limitados o en el navegador. Su relevancia actual radica en que permite integrar un reranker de calidad en aplicaciones de búsqueda y RAG sin necesidad de stack de PyTorch, con opciones de cuantización de 4 bits que reducen el tamaño a menos de 500 MB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2 (según tags del repositorio; modelo base: mixedbread-ai/mxbai-rerank-base-v2) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, mxfp4 (4-bit floats, bloques de 32), q4 (4-bit pesos, cómputo float32), q4f16 (4-bit pesos, cómputo float16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo base `mixedbread-ai/mxbai-rerank-base-v2` está etiquetado como Qwen2 en los tags del repositorio, lo que indica una arquitectura transformer decoder-only adaptada a la tarea de reranking (puntuación de pares consulta-documento). Esta versión ONNX no aporta información sobre el entrenamiento del modelo original: no se detallan el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. Tampoco se describe ninguna innovación técnica específica del modelo base más allá de su naturaleza de reranker.

La contribución técnica de este repositorio es la conversión a ONNX y la cuantización en cuatro precisiones, con métricas de fidelidad (similitud coseno frente al grafo float32 sobre entradas reales) y de calidad de reranking (ndcg10 en los conjuntos bitext-fr-en y squad-en). Los grafos float32 de referencia no se publican; las variantes que perdían calidad o no aportaban ganancia fueron eliminadas.

## Capacidades

- Reranking de documentos: reordena candidatos recuperados por un motor de búsqueda o un retriever vectorial, puntuando pares consulta-documento.
- Evaluación de calidad medida en tareas de reranking: ndcg10 en bitext-fr-en y squad-en (ver sección de benchmarks).
- Ejecución multiplataforma vía ONNX Runtime: Python, C++, C#, transformers.js, WebGPU y WASM según la precisión.
- Carga directa de grafos ONNX con pesos externos (`*.onnx_data`), sin dependencia de PyTorch.
- No se documentan capacidades de generación de texto, tool calling, agentes, visión, audio ni modo thinking; el modelo es un reranker, no un generador.
- Capacidades multilingües: no disponibles en la información proporcionada (aunque el benchmark bitext-fr-en sugiere evaluación en francés-inglés, no se declara soporte multilingüe formal).

## Casos de uso

- Reranking en pipelines RAG: tras recuperar los top-K documentos de un índice vectorial, el modelo reordena los candidatos para mejorar la precisión del contexto entregado al LLM generador. Es adecuado porque su tarea nativa es precisamente puntuar pares consulta-documento y se integra como paso intermedio sin stack de PyTorch.
- Búsqueda empresarial en CPU: con la variante `q4` (737 MB, 731 MB de memoria, 0,057 queries/s en un i7-8700K) se puede desplegar reranking en servidores sin GPU, aceptando el coste de latencia.
- Despliegue en GPU de consumo: la variante `fp16` (990 MB, 1.323 MB de memoria, 7,9 queries/s en una RTX 4070 Ti) cabe en GPUs de 12 GB y ofrece la mejor fidelidad (ndcg10 100,00 % en bitext-fr-en, 95,77 % en squad-en).
- Reranking en el navegador: las variantes `q4f16` (476 MB) y `fp16` son compatibles con WebGPU y WASM, lo que permite ejecutar reranking en cliente con transformers.js sin enviar datos a un servidor.
- Servicios de búsqueda con TensorRT: la variante `mxfp4` (463 MB) está orientada a TensorRT y CPU, útil para despliegues de baja latencia en infraestructura NVIDIA con compilación previa.
- Integración en aplicaciones C++/C#: al ser grafos ONNX estándar, se pueden cargar desde aplicaciones nativas sin runtime de Python, útil en productos de escritorio o servicios embebidos.

## Benchmarks y rendimiento

Datos publicados en la model card del repositorio (medidos con ONNX Runtime 1.29 en una NVIDIA RTX 4070 Ti de 12 GB y un Intel i7-8700K):

| Precision | Tamano | Ejecuta en | Calidad (ndcg10 bitext-fr-en) | Calidad (ndcg10 squad-en) | Velocidad | Memoria |
|---|---|---|---|---|---|---|
| fp16 | 990 MB | GPU, CPU, WebGPU, WASM | 100,00 % | 95,77 % | 7,9 queries/s (GPU) | 1.323 MB |
| mxfp4 | 463 MB | TensorRT, CPU | 99,82 % | 95,84 % | no disponible | no disponible |
| q4 | 737 MB | CPU, WASM | 99,48 % | 96,56 % | 0,057 queries/s | 731 MB |
| q4f16 | 476 MB | GPU, CPU, WebGPU, WASM | 99,82 % | 96,53 % | 7,6 queries/s (GPU) | 835 MB |

La fidelidad se mide como similitud coseno de las salidas frente al grafo float32 de referencia sobre entradas reales (1 = idéntico). Los huecos en velocidad y memoria indican que no se midieron en las condiciones propias de esa precisión. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1.323 MB en `fp16` y 835 MB en `q4f16` (medidos en proceso con carga ligera; un batch mayor o el pool de memoria por defecto de ONNX Runtime consume más).
- Memoria en CPU: 731 MB en `q4`; el resto de precisiones no tienen medición de memoria en CPU publicada.
- GPU recomendadas: RTX 4070 Ti (12 GB) es la referencia medida; por tamaño de pesos, cualquier GPU con al menos 2 GB de VRAM libre debería poder cargar `fp16` o `q4f16`.
- Cabe en GPU de consumo: sí, todas las variantes GPU caben en GPUs consumer de gama media y alta (por debajo de 1,5 GB de memoria de proceso).
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js), TensorRT (para `mxfp4`), WebGPU y WASM.
- Latencia y throughput estimados: 7,9 queries/s en GPU con `fp16`, 7,6 queries/s en GPU con `q4f16` y 0,057 queries/s en CPU con `q4` (i7-8700K). No hay datos de latencia por consulta individual.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad medida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mxbai-rerank-base-v2-ONNX (este) | no disponible | no disponible | ndcg10 100,00 % (bitext-fr-en) / 95,77 % (squad-en) en fp16 | apache-2.0 | ONNX, 4 precisiones |
| mixedbread-ai/mxbai-rerank-base-v2 (original) | no disponible | no disponible | no disponible en esta ficha | apache-2.0 | PyTorch (formato original) |
| Otras alternativas de reranking | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación directa disponible es con el modelo base original, del que este repositorio es una conversión ONNX cuantizada. No se dispone de datos de otros rerankers comparables en la información proporcionada.

## Limitaciones y advertencias

- Es un reranker, no un modelo generativo: no debe usarse para generar texto, responder preguntas ni como LLM.
- No se documentan sesgos conocidos del modelo base ni de la cuantización.
- Riesgo de alucinación: no aplica en el sentido generativo, pero la puntuación de relevancia puede ser imprecisa en dominios fuera de la distribución de entrenamiento; no hay datos al respecto.
- Limitaciones de contexto e idioma: no disponibles; no se declara longitud máxima de entrada ni lista de idiomas soportados.
- Restricciones de licencia: apache-2.0, permisiva para uso comercial, heredada del modelo base. No se indican restricciones adicionales.
- Caveats para producción: las variantes cuantizadas pierden algo de calidad frente a float32 (por ejemplo, `q4` baja a 99,48 % en bitext-fr-en); la velocidad en CPU con `q4` es muy baja (0,057 queries/s); las mediciones de memoria son en carga ligera y pueden crecer con batches mayores; los grafos float32 de referencia no se publican, por lo que no se puede reproducir la fidelidad declarada sin reconstruirlos.
- El repositorio tiene muy poca tracción (29 descargas, 0 likes) y fue creado en diciembre de 2026; no hay señales de mantenimiento continuado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/mxbai-rerank-base-v2-ONNX
- Modelo base: https://huggingface.co/mixedbread-ai/mxbai-rerank-base-v2
