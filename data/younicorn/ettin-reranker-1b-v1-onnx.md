# Younicorn/ettin-reranker-1b-v1-ONNX

## Resumen

Ettin-reranker-1b-v1-ONNX es la distribucion en formato ONNX del modelo cross-encoder/ettin-reranker-1b-v1, un reranker de 1.000 millones de parametros desarrollado originalmente por el equipo de cross-encoder y empaquetado en ONNX por el usuario Younicorn. El repositorio agrupa en un unico lugar todas las precisiones del grafo (fp16, fp8, int16, mxfp4, q4, q4f16 y q8f16), con pesos externos al lado de cada fichero `.onnx`, de modo que cualquier programa basado en ONNX Runtime (Python, C++, C#, transformers.js) puede cargarlas directamente sin conversion adicional.

El modelo resuelve la tarea de reranking: dado un par consulta-documento, produce una puntuacion de relevancia que permite reordenar los resultados de un retriever en un pipeline RAG o de busqueda. La arquitectura subyacente es ModernBERT, segun la etiqueta `modernbert` del repositorio, con aproximadamente 1.000 millones de parametros y licencia Apache 2.0, lo que facilita su uso comercial.

La relevancia de esta publicacion es practica: elimina la friccion de convertir un reranker de transformers a ONNX y ofrece variantes cuantizadas con calidad medida (ndcg10 entre 97,16 % y 97,59 % en el dataset squad-en) y consumos de VRAM que van de 1.947 MB a 2.675 MB en GPU, lo que permite desplegar el modelo en tarjetas consumer como una RTX 4070 Ti.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (cross-encoder para reranking) |
| Parametros totales | aproximadamente 1.000 millones (segun el nombre del modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, fp8 (E4M3, W8A8), int16 (A16W8), mxfp4 (bloques de 32), q4, q4f16, q8f16 |
| Idiomas soportados | no disponible (el unico benchmark publicado es en ingles, squad-en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo base es un cross-encoder basado en ModernBERT de aproximadamente 1.000 millones de parametros. Un cross-encoder procesa conjuntamente la consulta y el documento en una sola pasada del transformer y emite una puntuacion de relevancia, a diferencia de los bi-encoders que generan embeddings independientes. Esta formulacion es mas costosa por par evaluado pero habitualmente mas precisa, por lo que se emplea en la segunda fase de un pipeline de recuperacion.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada. El repositorio ONNX no incluye detalles del entrenamiento original; unicamente documenta el proceso de exportacion y cuantizacion. La innovacion destacable de esta publicacion es la cobertura de precisiones: se conservan solo las variantes que no perdieron calidad respecto al grafo float32 de referencia (que no se publica), y se documenta la fidelidad de cada una mediante la similitud coseno con las salidas float32 en entradas reales.

## Capacidades

- Reranking de pares consulta-documento: produce una puntuacion de relevancia para reordenar resultados de un retriever.
- Evaluacion de calidad medida en reranking sobre squad-en con ndcg10 entre 97,16 % y 97,59 % segun la precision.
- Ejecucion multiplataforma mediante ONNX Runtime: Python, C++, C#, transformers.js, WebGPU, wasm y NPU.
- Variantes para CPU (q4), GPU (fp16, q4f16, q8f16), TensorRT (fp8, mxfp4) y NPU (int16).
- No se documentan capacidades de generacion de texto, tool calling, agentes, vision ni audio: es un modelo discriminativo de reranking.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Reranking en pipelines RAG: tras la recuperacion inicial con un bi-encoder, el modelo reordena los candidatos por relevancia real antes de pasarlos al LLM generador, mejorando la precision del contexto inyectado.
- Busqueda empresarial sobre documentacion interna: se integra en el backend de busqueda para puntuar pares consulta-documento y ordenar resultados; la variante q4 permite ejecutarlo en CPU sin GPU dedicada.
- Filtrado de articulos en agregadores de noticias: puntuar la relevancia de cada noticia respecto a los intereses del usuario y descartar las de baja puntuacion antes de la fase de resumen.
- Reranking en el navegador con transformers.js: la variante q4f16 o q8f16 con WebGPU permite ejecutar el modelo en cliente sin enviar las consultas a un servidor.
- Atencion al cliente con base de conocimiento: reordenar los articulos de ayuda recuperados para una consulta de usuario y seleccionar los tres mas relevantes para la respuesta.
- Despliegue en edge o NPU: la variante int16 (A16W8) esta pensada para aceleradores neuronales, util en dispositivos con restricciones de energia.
- Evaluacion offline de sistemas de recuperacion: usar el reranker como juez de relevancia para medir la calidad de un retriever durante el desarrollo.

## Benchmarks y rendimiento

Los unicos datos publicados corresponden a la tarea de reranking sobre squad-en (ndcg10, mayor es mejor) y a mediciones de velocidad y VRAM en una NVIDIA RTX 4070 Ti (12 GB) con ONNX Runtime 1.29.

| Precision | Tamano | Calidad (ndcg10 squad-en) | Velocidad | VRAM |
|---|---|---|---|---|
| fp16 | 2.064 MB | 97,59 % | 3,6 items/s | 2.675 MB |
| fp8 | 1.034 MB | 97,39 % | no disponible | no disponible |
| int16 | 1.306 MB | 97,16 % | no disponible | no disponible |
| mxfp4 | 682 MB | 97,57 % | no disponible | no disponible |
| q4 | 862 MB | 97,33 % | no disponible | no disponible |
| q4f16 | 711 MB | 97,36 % | 3,4 items/s | 1.947 MB |
| q8f16 | 1.182 MB | 97,59 % | 3,4 items/s | 2.440 MB |

No se han publicado resultados de benchmarks en la informacion disponible para tareas distintas del reranking en ingles.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 1.947 MB (q4f16) y 2.675 MB (fp16) medidos en una RTX 4070 Ti.
- GPU recomendadas: cualquier GPU con al menos 3 GB de VRAM libre para las variantes fp16 y q8f16; las variantes fp8 y mxfp4 requieren hardware con soporte FP8 o FP4 (TensorRT).
- Cabe en GPU consumer: si, en tarjetas como RTX 3060, RTX 4060, RTX 4070 Ti o superiores; la variante q4 funciona en CPU.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), transformers.js con WebGPU o wasm, TensorRT para fp8 y mxfp4, y ejecucion en NPU para int16.
- Latencia y throughput medidos: 3,6 items/s en fp16 y 3,4 items/s en q4f16 y q8f16 sobre RTX 4070 Ti; no hay datos para el resto de precisiones ni para CPU.
- Tamano total del repositorio: 7,8 GB, al incluir todas las precisiones y sus pesos externos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Younicorn/ettin-reranker-1b-v1-ONNX | aproximadamente 1.000 M | no disponible | ONNX (7 precisiones) | Apache 2.0 | Este modelo; calidad ndcg10 97,16-97,59 % en squad-en |
| cross-encoder/ettin-reranker-1b-v1 | aproximadamente 1.000 M | no disponible | safetensors (transformers) | Apache 2.0 | Modelo base del que se exporta este repositorio |
| BAAI/bge-reranker-v2-m3 | no disponible | no disponible | safetensors, ONNX | Apache 2.0 | Reranker multilingue de referencia; no se dispone de comparacion de rendimiento en la informacion proporcionada |

No se dispone de datos de rendimiento de los modelos alternativos en la informacion proporcionada que permitan una comparacion cuantitativa directa.

## Limitaciones y advertencias

- Solo se ha medido la calidad en un unico dataset (squad-en) y en una unica tarea (reranking); no hay evidencia publicada de su comportamiento en otros dominios o idiomas.
- Los idiomas soportados no se documentan; el unico benchmark disponible es en ingles, por lo que el rendimiento en castellano es desconocido.
- La longitud de contexto no se especifica en la informacion disponible; conviene consultar la model card del modelo base antes de usarlo con documentos largos.
- Es un modelo discriminativo: no genera texto ni soporta tool calling, agentes o razonamiento multi-paso.
- El repositorio no publica los grafos float32 de referencia, solo las variantes cuantizadas; la fidelidad se declara mediante similitud coseno pero no se ofrecen los valores numericos.
- Las cifras de velocidad y VRAM solo estan medidas en una RTX 4070 Ti con ONNX Runtime 1.29; el rendimiento en otro hardware puede diferir.
- El repositorio pesa 7,8 GB al incluir todas las precisiones; en produccion conviene descargar unicamente la variante necesaria.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar las condiciones del modelo base y citar adecuadamente.
- Riesgo de alucinacion no aplicable en sentido estricto al ser un reranker, pero si puede asignar puntuaciones altas a documentos irrelevantes en dominios alejados de los datos de entrenamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/ettin-reranker-1b-v1-ONNX
- Modelo base: https://huggingface.co/cross-encoder/ettin-reranker-1b-v1
- No se han encontrado en la busqueda web papers, blogs, repositorios adicionales ni demos para esta publicacion.
