# Younicorn/ms-marco-MiniLM-L-6-v2-ONNX

## Resumen

Repositorio de grafos ONNX del cross-encoder `cross-encoder/ms-marco-MiniLM-L6-v2`, un modelo BERT de 6 capas y aproximadamente 22,7 millones de parametros especializado en reranking de pasajes (pipeline `text-ranking`). Lo publica el usuario Younicorn y no anade entrenamiento nuevo: empaqueta el modelo base en formato ONNX con multiples precisiones en un mismo repositorio, desde `fp32` de referencia hasta `q4f16` y `mxfp4`.

El valor practico esta en la portabilidad y el tamano: cada precision se exporta acompanada de sus pesos externos (`*.onnx_data`) y se puede cargar directamente desde cualquier runtime de ONNX Runtime (Python, C++, C#, transformers.js), incluyendo WebGPU y WASM en navegador con onnxruntime-web 1.30 o superior. El grafo `fp32` ocupa 91 MB y el `q4f16`, 19 MB, lo que permite desplegar un reranker de calidad practicamente identica al original en CPU, GPU consumer o cliente web.

Es relevante ahora porque el reranking ligero es una pieza habitual en pipelines RAG y de busqueda (recuperacion densa seguida de reordenacion por cross-encoder), y esta publicacion ofrece variantes cuantizadas verificadas con metricas de fidelidad frente al grafo `fp32` y de calidad NDCG@10 en SQuAD-en, en lugar de conversiones sin validar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder), base MiniLM-L6-v2 segun el modelo base `cross-encoder/ms-marco-MiniLM-L6-v2` |
| Parametros totales | No disponible de forma explicita en la informacion; el modelo base MiniLM-L6-v2 ronda los 22,7 M (dato inferido del tamano de 91 MB en fp32, no confirmado en la ficha) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | ONNX en `fp32`, `fp16`, `fp8` (E4M3 W8A8), `q8` (int8 dinamico), `q4f16` (pesos 4 bits, computo fp16), `mxfp4` (4-bit floats en bloques de 32) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`onnx/{component}_{precision}.onnx`) con pesos externos `*.onnx_data` |

## Arquitectura y entrenamiento

La arquitectura es la del cross-encoder `cross-encoder/ms-marco-MiniLM-L6-v2`: un transformer encoder BERT de capas MiniLM (destilado a partir de modelos mayores, 6 capas) que recibe pares consulta-documento concatenados y emite una puntuacion de relevancia. Esta publicacion no documenta entrenamiento adicional ni fine-tuning propio; su aporte es la exportacion a ONNX y la cuantizacion de los pesos del modelo base.

La generacion de las variantes se hizo con ONNX Runtime 1.29 y se midio en una NVIDIA RTX 4070 Ti (12 GB) con CUDA y en un Intel i7-8700K para las variantes de CPU. Las variantes que perdian calidad o no aportaban mejora fueron eliminadas. Se conserva el grafo `fp32` como referencia y se reporta fidelidad (similitud coseno de las salidas frente a `fp32` sobre entradas reales): `fp16`, `fp8` y `q8` tienen fidelidad 1.000; `q4f16` y `mxfp4`, 0.999. La variante `mxfp4` almacena pesos en bloques de 32 con escala compartida (OCP Microscaling); su calidad se midio decodificando esos pesos a `fp16` porque el kernel de ejecucion de FP4 no estaba disponible en el equipo de prueba.

## Capacidades

- Reranking de pasajes y documentos: puntua la relevancia de un par consulta-documento, tarea del pipeline `text-ranking`.
- Clasificacion de texto en pares (tag `text-classification`), al estar basada en un cross-encoder BERT.
- Ejecucion en multiples backends via ONNX Runtime: Python, C++, C#, transformers.js; Modelos compatibles con Text Embeddings Inference (`text-embeddings-inference`) y tags `endpoints_compatible`.
- Despliegue en navegador con onnxruntime-web 1.30 o superior: WebGPU (importando `onnxruntime-web/webgpu`) y WASM.
- Solo ingles: el modelo base esta entrenado y evaluado en MS MARCO en ingles.
- No se documentan capacidades de generacion de texto, tool calling, agentes, vision ni audio.

## Casos de uso

- Reranking en pipelines RAG: tras una primera recuperacion (BM25 o embeddings), reordenar los 50-100 candidatos con una variante `q8` o `q4f16` en CPU, que ocupa 19-23 MB y anade calidad sin apenas coste de memoria.
- Busqueda web o documental en produccion: usar la variante `fp8` o `fp16` con ONNX Runtime en GPU para obtener 49-57 consultas por segundo segun las mediciones del autor, reordenando los resultados antes de mostrarlos.
- Busqueda semantica en el navegador: integrar la variante `q4f16` con onnxruntime-web (WebGPU o WASM) para reordenar resultados localmente sin enviar los datos al servidor.
- Evaluacion offline de datasets de relevancia: emplear el grafo `fp32` como referencia para calcular NDCG@10 o metricas de ranking en experimentos reproducibles.
- Sistemas de recomendacion o FAQ: puntuar pares pregunta-respuesta en un catalogo cerrado y ordenar por relevancia con un modelo de 6 capas que cabe en cualquier entorno.
- Servicios de bajo recurso (edge, contenedores pequenos, Raspberry): el `q8` de 23 MB y 37 MB de memoria en carga ligera es adecuado para despliegues con RAM limitada.
- Compatibilidad con Hugging Face Text Embeddings Inference: usar la exportacion ONNX directamente en un servicio TEI de reranking ya existente.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card, medidos sobre una RTX 4070 Ti (12 GB) e Intel i7-8700K con ONNX Runtime 1.29. La calidad es NDCG@10 en reranking de SQuAD-en (porcentaje) y la fidelidad es la similitud coseno frente a `fp32`.

| Precision | Tamano | Ejecucion | Calidad (NDCG@10, %) | Fidelidad | Velocidad | Memoria |
|---|---|---|---|---|---|---|
| fp32 | 91 MB | GPU, CPU, WebGPU, WASM | 95,69 | referencia | 49,3 consultas/s (GPU) | 257 MB |
| fp16 | 46 MB | GPU, CPU, WebGPU, WASM | 95,69 | 1,000 | 49,1 consultas/s (GPU) | 253 MB |
| fp8 | 23 MB | TensorRT, CUDA | 95,77 | 1,000 | 57,2 consultas/s | 225 MB |
| q8 | 23 MB | CPU, WASM | 95,77 | 1,000 | 1,6 consultas/s | 37 MB |
| q4f16 | 19 MB | GPU, CPU, WebGPU, WASM | 95,22 | 0,999 | 48,9 consultas/s (GPU) | 227 MB |
| mxfp4 | 30 MB | TensorRT, CPU | 95,64 | 0,999 | no medida | no medida |

Notas del autor: la velocidad y la memoria de `fp8` son la mejora sobre `fp16` en TensorRT aplicada a la fila `fp16`; el proceso puede consumir mas con lotes mayores o con el pool de memoria por defecto de ONNX Runtime. No se publican resultados de MMLU, HumanEval, GSM8K ni benchmarks generativos porque el modelo no es generativo.

## Requisitos de hardware

- VRAM/RAM: entre 19 MB y 91 MB de pesos segun precision; en carga ligera el proceso ocupa entre 37 MB (`q8` en CPU) y 257 MB (`fp32` en GPU).
- GPU recomendadas: el autor midio en una NVIDIA RTX 4070 Ti (12 GB); `fp8` requiere TensorRT o CUDA, y `mxfp4` esta pensado para GPUs que calculen FP4.
- Cabe en GPU consumer: si, cualquier GPU con soporte CUDA o WebGPU; el modelo es pequeno incluso en `fp32`.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, CUDA, TensorRT), transformers.js y onnxruntime-web 1.30 o superior para WebGPU y WASM, y Hugging Face Text Embeddings Inference.
- Latencia y throughput: 48,9-57,2 consultas/s en GPU segun precision; 1,6 consultas/s para `q8` en CPU; no se reportan latencias por consulta ni datos de `mxfp4`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Younicorn/ms-marco-MiniLM-L-6-v2-ONNX | No explicito (base MiniLM-L6-v2) | No disponible | Apache-2.0 | ONNX (multiples precisiones) | Exportacion cuantizada de un cross-encoder; calidad NDCG@10 95,22-95,77 en SQuAD-en |
| cross-encoder/ms-marco-MiniLM-L6-v2 | 22,7 M aprox. (dato inferido, no confirmado en la ficha) | No disponible | Apache-2.0 | PyTorch | Modelo base; no ofrece precisiones ONNX precomputadas |
| Otros rerankers ONNX de la misma familia | No disponible | No disponible | Variable | Variable | No se dispone de datos comparables en la informacion proporcionada |

No se dispone de benchmarks de modelos competidores en la informacion proporcionada para comparar calidad fuera de los propios graficos ONNX.

## Limitaciones y advertencias

- Solo ingles: el modelo base esta entrenado y evaluado en MS MARCO; el rendimiento en castellano u otros idiomas no esta garantizado.
- Es un cross-encoder, no un generador: no produce texto ni razonamiento, solo una puntuacion de relevancia; no sirve para tareas generativas.
- Riesgo de alucinacion no aplica del mismo modo que en LLM, pero la puntuacion puede ordenar mal documentos si el dominio se aleja de MS MARCO.
- Las metricas de calidad publicadas proceden de un unico conjunto (SQuAD-en, NDCG@10) y no cubren dominios especializados ni consultas multi-turno.
- Las variantes `fp8` y `mxfp4` requieren hardware o runtimes especificos (TensorRT/CUDA y FP4 respectivamente); en otros entornos pueden no ejecutarse o ejecutarse en modo degradado.
- En navegador, usar `onnxruntime-web/webgpu` con version 1.30 o superior; la importacion `onnxruntime-web` antigua puede dar salidas incorrectas en algunos grafos `fp16`.
- La memoria reportada corresponde a carga ligera; lotes grandes o el pool de memoria por defecto de ONNX Runtime incrementan el consumo.
- Licencia Apache-2.0 heredada del modelo base, permisiva para uso comercial, pero el usuario debe verificar la licencia del modelo original `cross-encoder/ms-marco-MiniLM-L6-v2`.
- Repositorio con pocas descargas (98) y sin likes: no hay evidencia de validacion de la comunidad, por lo que conviene verificar la calidad en el dominio propio antes de usarlo en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Younicorn/ms-marco-MiniLM-L-6-v2-ONNX
- Modelo base: https://huggingface.co/cross-encoder/ms-marco-MiniLM-L6-v2
