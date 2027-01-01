# Younicorn/ettin-reranker-150m-v1-ONNX

## Resumen

Younicorn/ettin-reranker-150m-v1-ONNX es una familia de grafos ONNX cuantizados del cross-encoder `cross-encoder/ettin-reranker-150m-v1`, un modelo de reranking de 150 millones de parámetros basado en la arquitectura ModernBERT. El problema que resuelve es el reordenamiento de pasajes candidatos en pipelines de recuperación de información (RAG, búsqueda semántica, motores de búsqueda), donde un cross-encoder puntúa pares consulta-documento con mayor precisión que un bi-encoder pero con mayor coste computacional.

La relevancia de esta publicación radica en que empaqueta en un único repositorio todas las precisiones cuantizadas del modelo (`fp16`, `fp8`, `int16`, `q8`, `yd-q4sf16`, `q4f16`, `q4` y `mxfp4`), permitiendo ejecutar el reranker desde Python, C++, C# o en navegador vía WebGPU y WASM con `onnxruntime-web` 1.30 o superior. Con variantes desde 94 MB hasta 300 MB, el modelo cabe en GPUs de consumo (probado en una RTX 4070 Ti de 12 GB) y en CPU, lo que facilita su despliegue en entornos edge y en el navegador.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (cross-encoder, transformer encoder) |
| Parametros totales | 150M (según nombre del modelo base) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | fp16, fp8 (E4M3, W8A8), int16 (A16W8), q8 (int8 dinámico), yd-q4sf16 (4.5 bits medio, cómputo fp16), q4f16 (4 bits, cómputo fp16), q4 (4 bits, cómputo fp32), mxfp4 (floats 4 bits en bloques de 32) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (con pesos externos `*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo base `cross-encoder/ettin-reranker-150m-v1` es un cross-encoder de 150M de parámetros basado en ModernBERT (transformer encoder con atención linealmente escalable), especializado en text-ranking: recibe un par consulta-documento y produce una puntuación de relevancia. La pérdida declarada en los tags es `MSELoss`, lo que sugiere un objetivo de regresión sobre etiquetas de relevancia continuas. El tamaño del dataset asociado es de 143.393.475 elementos según los metadatos.

Esta publicación no ha reentrenado el modelo, sino que ha generado grafos ONNX cuantizados a partir del modelo base en float32 (no publicado). Se han retirado las variantes que perdían calidad o no aportaban ganancias. La fidelidad reportada respecto al grafo float32 en entradas reales es de coseno 1.000 en `fp16` e `int16`, 0.999 en `fp8` y `q8`, 0.990-0.993 en las variantes de 4 bits (`yd-q4sf16`, `q4f16`, `q4`) y 0.979 en `mxfp4`.

## Capacidades

- Reranking de pares consulta-documento (cross-encoder) para pipelines de recuperación.
- Puntuación de relevancia por pares, integrable en etapas posteriores de un retriever.
- Ejecución multiplataforma vía ONNX Runtime: Python, C++, C#, `transformers.js`.
- Ejecución en navegador con `onnxruntime-web` 1.30+ en WebGPU y WASM.
- Compatible con Text Embeddings Inference (tag `text-embeddings-inference`) y `endpoints_compatible`.
- Soporte de cuantización dinámica para CPU y WASM (`q8`, `q4`) y aceleración GPU (`fp16`, `fp8`, `q4f16`, `yd-q4sf16`).
- Soporte de NPU y WebNN con la variante `int16`.
- Soporte de FP4 nativo (en GPU con cómputo FP4) con `mxfp4`.
- Capacidades multilingües: no, solo inglés (`en`).

## Casos de uso

- Reranking de resultados en RAG corporativo: tras una primera recuperación con un bi-encoder (BM25 o embeddings), se reordena el top-k de pasajes con el cross-encoder para mejorar la precisión del contexto entregado al LLM generador. Los 150M de parámetros y las variantes de 100 MB lo hacen viable en servidores con GPU modesta.
- Búsqueda documental en aplicaciones de escritorio o embeddings offline: usando `q4f16` o `yd-q4sf16` (alrededor de 100 MB) se puede integrar un reranker local sin depender de infraestructura externa.
- Reranking en el navegador: con `onnxruntime-web` 1.30+ y WebGPU se puede puntuar un top-20 de resultados en el cliente, reduciendo la carga del servidor y evitando el envío de consultas sensibles.
- Atención al cliente sobre base de conocimiento: el cross-encoder puede seleccionar la respuesta más relevante entre candidatos recuperados por un primer filtro semántico, mejorando la fidelidad de la respuesta final.
- Sistemas de recomendación de contenido textual: puntuación de atención entre una entrada del usuario (consulta) y candidatos (artículos, FAQ, tickets) para ordenar el feed.
- Filtrado de entradas en pipelines de contenidos o moderación secundaria: dado un conjunto candidato preclasificado, el reranker refina el orden antes de la etapa de generación o decisión.
- Integración en TEI (Text Embeddings Inference): el tag `text-embeddings-inference` permite servir el grafo ONNX como microservicio HTTP de reranking, encajando en infraestructuras basadas en TEI ya existentes.
- Pipelines de CI/CD para evaluación de calidad de rerankers: usar la variante `fp16` como referencia y comparar fidelidad de cuantizaciones en tests automatizados.

## Benchmarks y rendimiento

Calidad de reranking en SQuAD-EN (NDCG@10, %) y métricas asociadas según la model card, medidas en una NVIDIA RTX 4070 Ti (12 GB) con ONNX Runtime 1.29 sobre un Intel i7-8700K:

| Precision | Tamano | Runs on | Calidad NDCG@10 (%) | Fidelidad a fp32 | Velocidad | Memoria |
|---|---|---|---|---|---|---|
| fp16 | 300 MB | GPU, CPU, WebGPU, WASM | 97.41 | 1.000 | 15.4 queries/s (GPU) | 547 MB |
| fp8 | 151 MB | TensorRT, CUDA | 97.26 | 0.999 | 26.1 queries/s (gain sobre fp16 en TensorRT) | 407 MB |
| int16 | 267 MB | NPU, CPU, WebNN, WASM | 97.14 | 1.000 | No disponible | No disponible |
| q8 | 162 MB | CPU, WASM | 95.74 | 0.999 | 0.19 queries/s (CPU) | 216 MB |
| yd-q4sf16 | 94 MB | GPU, CPU, WebGPU, WASM | 97.07 | 0.990 | 15.8 queries/s (GPU) | 305 MB |
| q4f16 | 104 MB | GPU, CPU, WebGPU, WASM | 97.26 | 0.993 | 15.5 queries/s (GPU) | 313 MB |
| q4 | 214 MB | CPU, WASM | 97.53 | 0.992 | 0.15 queries/s (CPU) | 231 MB |
| mxfp4 | 137 MB | TensorRT, CPU | 96.79 | 0.979 | No disponible | No disponible |

Notas de la model card: la velocidad y memoria de `fp8` corresponden a la ganancia medida sobre `fp16` en TensorRT aplicada a la fila de `fp16`. El rendimiento de `mxfp4` no se ha medido porque ONNX Runtime 1.29 no incluye kernel de FP4 en el equipo de prueba; su calidad se midió decodificando pesos a fp16.

## Requisitos de hardware

- VRAM estimada (según la tabla anterior): entre 216 MB (`q8`) y 547 MB (`fp16`) en carga ligera en proceso; lotes mayores o el pool de memoria por defecto de ONNX Runtime incrementan la huella.
- GPU probada: NVIDIA RTX 4070 Ti (12 GB), con ONNX Runtime 1.29 y CUDA. Cualquier GPU NVIDIA moderna ejecutará las variantes `fp16`, `q4f16` y `yd-q4sf16`; `fp8` y `mxfp4` requieren kernels TensorRT/CUDA correspondientes.
- GPU recomendadas para producción con concurrencia: A100, H100, L40S; para despliegues pequeños, T4, L4 o RTX 4090/4070 Ti.
- Cabe en GPU de consumo: sí, con amplia holgura en RTX 3060 12 GB, RTX 4060 Ti 8/16 GB, RTX 4070 Ti, RTX 4090.
- CPU y edge: variantes `q8`, `q4`, `int16` y `mxfp4` (decodificado) permiten ejecución en CPU; `int16` cubre NPU y WebNN; `q8`/`q4` cubren WASM.
- Navegador: `onnxruntime-web` 1.30+ en WebGPU (las variantes 8-bit como `yd-q4sf16` no cargan con el proveedor WebGPU antiguo del import `onnxruntime-web` plano; usar `onnxruntime-web/webgpu`). WASM funciona con ambos imports.
- Throughput estimado (RTX 4070 Ti con ONNX Runtime 1.29, carga ligera): ~15 queries/s en GPU con `fp16`/`q4f16`/`yd-q4sf16`, ~26 queries/s con `fp8` en TensorRT, ~0.15-0.19 queries/s en CPU con cuantizaciones dinámicas.
- Opciones de despliegue: ONNX Runtime directo, Text Embeddings Inference, `transformers.js` y `onnxruntime-web`. No disponible información sobre vLLM o llama.cpp (modelo encoder, no decoder).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | NDCG@10 SQuAD-EN | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/ettin-reranker-150m-v1-ONNX (fp16) | 150M | No disponible | 97.41 | apache-2.0 | Hugging Face, ONNX |
| cross-encoder/ettin-reranker-150m-v1 (modelo base, fp32) | 150M | No disponible | No disponible en la info | apache-2.0 | Hugging Face (PyTorch) |
| Otros rerankers ONNX cuantizados de tamaño similar | No disponible | No disponible | No disponible | — | — |

La comparativa con alternativas de la misma categoría (p. ej., BGE-reranker-base/v2-m3, ms-marco-MiniLM) no está soportada con datos en la información proporcionada, por lo que se indica "no disponible" para no inventar resultados.

## Limitaciones y advertencias

- Idioma: el modelo está entrenado solo para inglés (`en`); el rendimiento en castellano u otros idiomas no está garantizado.
- Sesgos: no hay información pública sobre evaluación de sesgos en la documentación proporcionada.
- Alucinación: el reranker no genera texto, por lo que no aplica alucinación generativa; sí puede puntuar erróneamente pares ambiguos.
- Cuantización: `mxfp4` ha perdido calidad (fidelidad 0.979 frente a 1.000 en `fp16`) y no tiene medición de velocidad/memoria en el entorno del autor; su uso en producción requiere validar en la GPU objetivo.
- Compatibilidad en navegador: las variantes de 8 bits y algunos grafos `fp16` fallan con el proveedor WebGPU antiguo de `onnxruntime-web`; hay que usar la importación `onnxruntime-web/webgpu` 1.30+.
- Licencia: apache-2.0, sin restricciones específicas conocidas para uso comercial; heredera de la licencia del modelo base.
- No se publican los grafos float32 de referencia; la reproducibilidad exacta de la fidelidad reportada depende del modelo base oficial.
- Tamaño de contexto no documentado: sin él, no se puede garantizar el comportamiento en pares consulta-documento muy largos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Younicorn/ettin-reranker-150m-v1-ONNX
- Modelo base: https://huggingface.co/cross-encoder/ettin-reranker-150m-v1
- ONNX Runtime: https://onnxruntime.ai/
- `onnxruntime-web`: https://www.npmjs.com/package/onnxruntime-web
- Text Embeddings Inference: https://github.com/huggingface/text-embeddings-inference
