# Younicorn/ettin-reranker-68m-v1-ONNX

## Resumen

Ettin-reranker-68m-v1-ONNX es una conversión a formato ONNX del modelo cross-encoder/ettin-reranker-68m-v1, un reranker (cross-encoder) de 68 millones de parámetros basado en la arquitectura ModernBERT. Lo publica el usuario Younicorn, que actúa como empaquetador: el modelo original es de la organización cross-encoder. El repositorio no entrena ni modifica el modelo, sino que exporta los grafos ONNX en múltiples precisiones para su uso directo con ONNX Runtime desde Python, C++, C#, WebGPU o transformers.js.

El problema que resuelve es el despliegue de un reranker ligero en entornos heterogéneos: en lugar de depender de PyTorch, ofrece un único repositorio con nueve precisiones (fp16, fp8, int8, int16, mxfp4, q4, q4f16, q8f16 y yd-q4sf16) que cubren CPU, GPU, NPU, WebGPU y wasm. La tarea es el reordenamiento de resultados de búsqueda: dado un par consulta-documento, produce una puntuación de relevancia. Con 68M de parámetros y pesos de entre 43 MB y 147 MB según precisión, está pensado para integrarse en pipelines de recuperación aumentada (RAG) con requisitos de latencia y memoria ajustados.

La relevancia actual reside en que la mayoría de frameworks de búsqueda vectorial incorporan una fase de reranking; disponer de variantes ONNX cuantizadas permite ejecutar esa fase en el mismo proceso que el resto del pipeline, sin GPU dedicada y con calidad prácticamente idéntica al float32 (las métricas de fidelidad y de tarea se mantienen por encima del 96 % de nDCG@10 en todos los casos publicados).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer, cross-encoder para reranking) |
| Parametros totales | 68 millones |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | fp16, fp8 (E4M3 W8A8), int16 (A16W8), int8 (W8A8), mxfp4, q4, q4f16, q8f16, yd-q4sf16 |
| Idiomas soportados | no disponible (el benchmark publicado es sobre squad-en) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (con pesos externos en ficheros `*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo subyacente es un cross-encoder basado en ModernBERT de 68M de parámetros. Un cross-encoder procesa conjuntamente la consulta y el documento en una sola pasada del encoder y emite una puntuación de relevancia, a diferencia de los bi-encoders que generan embeddings independientes. ModernBERT incorpora atención con rotación posicional (RoPE), alternancia de capas de atención global y local, y un vocabulario ampliado respecto a BERT clásico; no se dispone en la información proporcionada de los detalles concretos de preentrenamiento ni del proceso de ajuste fino del reranker original.

Esta ficha corresponde exclusivamente a la conversión ONNX, no al entrenamiento. El autor no documenta el dataset de entrenamiento ni si hubo RLHF, DPO u otras fases de alineación, ya que el trabajo realizado es la exportación y cuantización de los grafos. La innovación técnica del repositorio es la variedad de precisiones publicadas, incluida una cuantización propia denominada Youni Dynamic (yd-q4sf16) de 4,5 bits de media con cómputo en float16, que alcanza 24,6 items/s y 433 MB de VRAM en una RTX 4070 Ti, con nDCG@10 de 96,94 % en squad-en, la mejor cifra de la tabla. Las variantes que perdían calidad fueron descartadas y no se publican.

## Capacidades

- Reranking de pares consulta-documento: asigna una puntuación de relevancia a cada par, apta para reordenar los resultados de un retriever previo.
- Ejecución multiplataforma vía ONNX Runtime: Python, C++, C#, WebGPU, wasm y transformers.js.
- Despliegue en CPU, GPU, NPU y TensorRT según la precisión elegida.
- Cuantizaciones con calidad medida: todas las variantes publicadas mantienen nDCG@10 entre 96,33 % y 96,94 % en squad-en.
- Modelo ligero (68M parámetros): adecuado para fases de reranking de baja latencia en pipelines de búsqueda.
- No soporta generación de texto, tool calling, agentes ni visión: es un modelo de puntuación, no un modelo generativo.
- Capacidades multilingües: no documentadas en la información disponible.

## Casos de uso

- Reranking en pipelines RAG: tras la recuperación vectorial o BM25, el modelo reordena los candidatos por relevancia real consulta-documento; con 68M de parámetros y variantes de 43-147 MB, la fase de reranking puede ejecutarse en CPU junto al resto del pipeline sin GPU dedicada.
- Búsqueda empresarial interna: reordenar resultados de un buscador sobre documentación corporativa; la variante int8 o q4 permite desplegarlo en servidores sin acelerador y con huella de memoria mínima.
- Búsqueda en aplicaciones de escritorio o móviles: la variante yd-q4sf16 (43 MB, ejecutable en wasm) permite incorporar reranking de calidad en clientes ligeros o extensiones de navegador.
- Filtrado de candidatos en sistemas de preguntas y respuestas: puntuar pares pregunta-pasaje para descartar los irrelevantes antes de pasarlos a un modelo generativo, reduciendo el coste de tokens del LLM.
- Evaluación y monitorización de motores de búsqueda: usar el cross-encoder como juez de relevancia para medir la calidad de un retriever en producción sobre consultas reales.
- Servicios de alto throughput en GPU: la variante q4f16 alcanza 23,4 items/s con 560 MB de VRAM en una RTX 4070 Ti, lo que permite atender reranking concurrente en una GPU de consumo.
- Despliegue en NPU: las variantes int8 e int16 están orientadas a NPUs, útiles en dispositivos de borde con aceleradores neuronales integrados.

## Benchmarks y rendimiento

Los únicos datos publicados son los de la model card, medidos en una NVIDIA RTX 4070 Ti (12 GB) con ONNX Runtime 1.29 y CUDA salvo en las precisiones solo-CPU. La métrica de tarea es nDCG@10 sobre squad-en (mayor es mejor). La velocidad y la VRAM son medias sobre los datasets; los huecos indican que no se midieron en las condiciones de esa precisión.

| Precision | Tamano | Ejecuta en | nDCG@10 (squad-en) | Velocidad | VRAM |
|---|---|---|---|---|---|
| fp16 | 137 MB | GPU, WebGPU | 96,80 % | 15,1 items/s | 808 MB |
| fp8 | 69 MB | CUDA, TensorRT | 96,89 % | no medido | no medido |
| int16 | 147 MB | NPU | 96,33 % | no medido | no medido |
| int8 | 147 MB | NPU, TensorRT, CPU | 96,47 % | no medido | no medido |
| mxfp4 | 75 MB | TensorRT (GPU FP4), compiladores | 96,74 % | no medido | no medido |
| q4 | 126 MB | CPU | 96,90 % | no medido | no medido |
| q4f16 | 76 MB | GPU, WebGPU | 96,94 % | 23,4 items/s | 560 MB |
| q8f16 | 97 MB | GPU, wasm | 96,80 % | 17,3 items/s | 2.361 MB |
| yd-q4sf16 | 43 MB | GPU, CPU, wasm | 96,94 % | 24,6 items/s | 433 MB |

No se han publicado resultados de benchmarks comparativos con otros rerankers en la informacion disponible. Tampoco se publican los grafos float32 de referencia.

## Requisitos de hardware

- VRAM: entre 433 MB (yd-q4sf16) y 2.361 MB (q8f16) en las variantes medidas en GPU; fp16 requiere 808 MB y q4f16 560 MB.
- GPU recomendadas: el autor mide en una RTX 4070 Ti (12 GB); cualquier GPU con soporte CUDA y ONNX Runtime sirve. fp8 y mxfp4 requieren hardware FP8/FP4 (TensorRT) y no se han medido en esta tarjeta.
- GPU de consumo: sí, cabe holgadamente en cualquier GPU consumer moderna; incluso la variante más exigente medida (q8f16, 2,3 GB) entra en tarjetas de 4 GB o más.
- CPU: las variantes q4, int8 y yd-q4sf16 están pensadas para CPU; el modelo completo en q4 ocupa 126 MB.
- NPU: int16 e int8 están orientadas a aceleradores neuronales.
- WebGPU y wasm: fp16, q4f16, q8f16 y yd-q4sf16 pueden ejecutarse en navegador vía transformers.js.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), TensorRT, WebGPU, wasm y transformers.js. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que no son adecuados para un cross-encoder de este tipo.
- Throughput medido: 24,6 items/s (yd-q4sf16), 23,4 items/s (q4f16), 17,3 items/s (q8f16) y 15,1 items/s (fp16) en la RTX 4070 Ti. La latencia por ítem no se publica.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de otros rerankers (por ejemplo, bge-reranker, ms-marco-MiniLM o jina-reranker) para establecer una comparación con cifras verificables. La comparación más directa es con el propio modelo base en PyTorch:

| Modelo | Parametros | Formato | Licencia | Notas |
|---|---|---|---|---|
| Younicorn/ettin-reranker-68m-v1-ONNX | 68M | ONNX (9 precisiones) | apache-2.0 | Conversión cuantizada; requiere ONNX Runtime |
| cross-encoder/ettin-reranker-68m-v1 | 68M | safetensors (PyTorch) | apache-2.0 | Modelo original; requiere transformers |
| Otros rerankers de tamano similar | no disponible | no disponible | no disponible | Sin datos verificables en la informacion disponible |

## Limitaciones y advertencias

- Es un cross-encoder de puntuación, no un modelo generativo: no produce texto ni admite instrucciones.
- Solo se publica evaluación en inglés (squad-en); el rendimiento en castellano u otros idiomas no está documentado.
- La longitud máxima de contexto no se indica en la información disponible; conviene consultar la model card del modelo base antes de usarlo con documentos largos.
- Riesgo de alucinación no aplica en el sentido generativo, pero las puntuaciones pueden ser poco calibradas fuera del dominio de entrenamiento (preguntas de tipo SQuAD).
- Las cifras de velocidad y VRAM solo están medidas en una RTX 4070 Ti con ONNX Runtime 1.29; en otro hardware o versión pueden variar.
- Las variantes fp8, mxfp4 e int16 requieren hardware específico (FP8, FP4, NPU) y no tienen métricas de velocidad ni VRAM publicadas.
- Los grafos float32 de referencia no se publican, por lo que no es posible reproducir la fidelidad declarada.
- Licencia apache-2.0, que permite uso comercial, pero heredada del modelo base: verificar los términos del modelo original si se redistribuye.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria ni mantenimiento demostrado.

## Enlaces

- Repositorio ONNX: https://huggingface.co/Younicorn/ettin-reranker-68m-v1-ONNX
- Modelo base: https://huggingface.co/cross-encoder/ettin-reranker-68m-v1
- ONNX Runtime: https://onnxruntime.ai/
- Transformers.js: https://github.com/huggingface/transformers.js
