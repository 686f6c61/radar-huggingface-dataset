# Younicorn/ettin-reranker-400m-v1-ONNX

## Resumen

Ettin-reranker-400m-v1-ONNX es una distribucion en formato ONNX del modelo cross-encoder/ettin-reranker-400m-v1, un reranker (cross-encoder de reordenacion) desarrollado originalmente por el equipo de Ettin y empaquetado en ONNX por el usuario Younicorn. El repositorio agrupa multiples grafos ONNX en distintas precisiones (fp16, fp8, int16, mxfp4, q4, q4f16, q8 y una variante propietaria yd-q4sf16) para que cualquier programa compatible con ONNX Runtime pueda cargarlos directamente desde Python, C++, C#, transformers.js o entornos WebGPU.

El modelo resuelve la tarea de reranking: dado un par consulta-documento, produce una puntuacion de relevancia que permite reordenar los resultados de una primera fase de recuperacion (retrieval). Es, por tanto, una pieza clave en pipelines RAG (retrieval-augmented generation) y en sistemas de busqueda semantica, donde un reranker ligero de 400M parametros ofrece un buen equilibrio entre calidad y coste computacional.

La relevancia de esta distribucion concreta reside en su empaquetado mult Precision: un mismo repositorio ofrece variantes desde 248 MB hasta 793 MB, cubriendo GPU, CPU, NPU y WebGPU, con metricas de calidad (ndcg10 sobre squad-en) y de fidelidad respecto a float32. La licencia apache-2.0 y el formato ONNX facilitan el despliegue en produccion sin dependencia de frameworks de deep learning pesados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (cross-encoder), segun tags del repositorio |
| Parametros totales | 400M (segun nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, fp8 (E4M3 W8A8), int16 (A16W8), mxfp4, q4, q4f16, q8, yd-q4sf16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (con pesos externos en ficheros `*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo base es un cross-encoder basado en la arquitectura ModernBERT, segun los tags del repositorio (`modernbert`). Un cross-encoder procesa conjuntamente la consulta y el documento en una sola pasada del transformer, produciendo una puntuacion de relevancia calibrada. Esta distribucion ONNX no aporta informacion sobre el entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF/DPO), por lo que esos datos deben consultarse en la model card del modelo original cross-encoder/ettin-reranker-400m-v1.

La innovacion tecnica de este repositorio es el empaquetado mult Precision con pesos externos: cada grafo `onnx/{component}_{precision}.onnx` se acompana de ficheros `*.onnx_data`. Se incluye una precision propietaria denominada `yd-q4sf16` (Youni Dynamic), de 4,5 bits de media con computo en float16, que segun la model card alcanza ndcg10 97,64 % en squad-en, ligeramente por encima de las demas precisiones y con el menor consumo de VRAM medido (945 MB). Las variantes que perdian calidad fueron eliminadas del repositorio.

## Capacidades

- Reranking de pares consulta-documento: produce una puntuacion de relevancia para reordenar resultados de retrieval.
- Evaluacion de relevancia semantica en tareas de busqueda y RAG.
- Inferencia en multiples backends: ONNX Runtime en Python, C++, C#, transformers.js y WebGPU.
- Ejecucion en GPU, CPU, NPU y entornos web (WebGPU), segun la precision elegida.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Reranking en pipelines RAG: tras una primera fase de recuperacion vectorial, el modelo reordena los documentos candidatos por relevancia antes de pasarlos al LLM generador; su tamano de 400M permite ejecutarlo en la misma GPU que el generador o en CPU.
- Busqueda semantica en produccion: integrado en motores de busqueda para mejorar la precision de los resultados; la variante q4 (391 MB) o q8 (397 MB) permite desplegarlo en servidores CPU sin GPU dedicada.
- Filtrado de candidatos en sistemas de recomendacion de contenido: puntuar pares consulta-articulo para priorizar los mas relevantes antes de la fase de presentacion.
- Despliegue en el navegador: la variante q4f16 (298 MB) o yd-q4sf16 (248 MB) con WebGPU permite reranking local en aplicaciones web sin enviar datos al servidor.
- Evaluacion de calidad de recuperacion: usar el modelo como juez de relevancia para medir y comparar sistemas de retrieval en experimentos offline.
- Reranking en entornos con NPU: la variante int16 (554 MB, A16W8) esta pensada para aceleradores NPU, util en dispositivos edge o portatiles con NPU integrada.
- Servicios de atencion al cliente con busqueda documental: reordenar fragmentos de base de conocimiento antes de responder, mejorando la precision de las respuestas con contexto recuperado.

## Benchmarks y rendimiento

Los datos de la model card corresponden a la metrica ndcg10 sobre el dataset squad-en (mayor es mejor) y a la fidelidad respecto a float32 (coseno, 1 = identico). Medidos en una NVIDIA RTX 4070 Ti (12 GB) con ONNX Runtime 1.29 y CUDA, salvo las precisiones solo CPU.

| Precision | Tamano | Calidad | Velocidad | VRAM |
|---|---|---|---|---|
| fp16 | 793 MB | ndcg10 97,50 % | 7,6 items/s | 1.419 MB |
| fp8 | 398 MB | ndcg10 97,32 % | no disponible | no disponible |
| int16 | 554 MB | fidelidad float32 1,000 | no disponible | no disponible |
| mxfp4 | 287 MB | ndcg10 97,31 % | no disponible | no disponible |
| q4 | 391 MB | ndcg10 97,22 % | no disponible | no disponible |
| q4f16 | 298 MB | ndcg10 97,05 % | 7,5 items/s | 1.163 MB |
| q8 | 397 MB | fidelidad float32 0,937 | no disponible | no disponible |
| yd-q4sf16 | 248 MB | ndcg10 97,64 % | 7,5 items/s | 945 MB |

No se han publicado resultados de benchmarks comparativos con otros rerankers en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 945 MB (yd-q4sf16) y 1.419 MB (fp16) medidos en RTX 4070 Ti; el resto de precisiones no reportan VRAM.
- GPU recomendadas: cualquier GPU con soporte CUDA para fp16, fp8 y q4f16; la RTX 4070 Ti (12 GB) es la referencia medida. Para fp8 se requiere hardware con soporte FP8 (TensorRT); para mxfp4, GPU con soporte FP4.
- Cabe en cualquier GPU consumer: con menos de 1,5 GB de VRAM en todas las variantes medidas, funciona en GTX/RTX de gama baja, portatiles y GPUs integradas.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), transformers.js, WebGPU, TensorRT y ejecucion en NPU para la variante int16.
- Latencia y throughput: 7,6 items/s en fp16 y 7,5 items/s en q4f16 y yd-q4sf16 sobre RTX 4070 Ti; el resto de precisiones no reportan velocidad.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparativos con otros rerankers en la informacion proporcionada. Como referencia estructural, el modelo base cross-encoder/ettin-reranker-400m-v1 comparte categoria con rerankers cross-encoder de tamano similar (por ejemplo, la familia bge-reranker), pero no se han proporcionado mediciones que permitan una comparacion cuantitativa fiable.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| ettin-reranker-400m-v1-ONNX | 400M | no disponible | apache-2.0 | ONNX (mult Precision) |
| cross-encoder/ettin-reranker-400m-v1 | 400M | no disponible | apache-2.0 | safetensors (no confirmado) |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo generativo: solo produce puntuaciones de relevancia; no puede usarse para generar texto ni para tareas de razonamiento.
- Sesgos conocidos: no disponible en la informacion proporcionada; al derivar de un modelo base entrenado con datos no documentados aqui, pueden heredarse sesgos de ese corpus.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero las puntuaciones de relevancia pueden ser erroneas en dominios alejados de los datos de entrenamiento del modelo base.
- Limitaciones de contexto e idioma: la longitud maxima de contexto y los idiomas soportados no estan documentados en esta distribucion; deben consultarse en la model card del modelo base.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero se recomienda verificar la licencia del modelo base original.
- Caveat de produccion: la calidad de las precisiones cuantizadas se ha medido principalmente en squad-en; el rendimiento en otros dominios o idiomas puede degradarse. Las variantes fp8, mxfp4 e int16 requieren hardware especifico (FP8, FP4, NPU) y no reportan velocidad ni VRAM.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es una distribucion reciente sin validacion comunitaria amplia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/ettin-reranker-400m-v1-ONNX
- Modelo base: https://huggingface.co/cross-encoder/ettin-reranker-400m-v1
