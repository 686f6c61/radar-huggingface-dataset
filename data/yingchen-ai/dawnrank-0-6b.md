# yingchen-ai/DawnRank-0.6B

## Resumen

DawnRank-0.6B es un reranker cross-encoder generativo multilingue e instruction-aware de 595.776.512 parametros (~0,6B), desarrollado por yingchen-ai y publicado bajo licencia Apache-2.0. Su funcion es puntuar pares consulta-documento para tareas de recuperacion de informacion (information retrieval), devolviendo una probabilidad de relevancia tras una instruccion en lenguaje natural. Esta construido sobre la familia Qwen3 (base Qwen/Qwen3-Reranker-0.6B y Yuanbao-Search/Yuanbao-Reranker-0.6B) y se distribuye en formato safetensors compatible con Transformers y con endpoints de inferencia.

El modelo se obtiene mediante destilacion multi-profesor descontaminada (Qwen3-Reranker-8B, bge-reranker-v2-m3 y Yuanbao-Reranker-4B) sobre 212.671 grupos de destilacion, seguida de una interpolacion lineal de cuencas de pesos en FP32 entre linajes distintos (0,55 del linaje Yuanbao-S1 y 0,45 del linaje DawnRank-0.6B-Inst). La innovacion principal es una cabeza de puntuacion diferencial en FP32 que calcula la proyeccion del estado oculto final sobre la diferencia de los embeddings de los tokens "yes" y "no", lo que alinea la evaluacion offline en PyTorch con el modo `from_2_way_softmax` de vLLM y reduce drásticamente los empates en el ranking.

Es relevante ahora porque ofrece un reranker de 0,6B con rendimiento cercano a modelos de mayor tamano en MTEB (MMTEB-4 MAP de 76,13, por encima de bge-reranker-v2-m3 con 69,07), soporte multilingue (chino, ingles y multilingue) y una mejora notable en seguimiento de instrucciones (FollowIR-3 p-MRR de 5,73 frente a 2,30 de Yuanbao-Reranker-0.6B), con un coste de inferencia reducido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder causal (familia Qwen3) con cabeza de puntuacion diferencial FP32; usado como cross-encoder generativo |
| Parametros totales | 595.776.512 (~0,6B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos publicados en safetensors; la guia de uso emplea bfloat16) |
| Idiomas soportados | Chino (zh), ingles (en) y multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

DawnRank-0.6B es un cross-encoder generativo derivado de Qwen3-Reranker-0.6B y Yuanbao-Reranker-0.6B. En lugar de una cabeza de clasificacion binaria clasica, utiliza una cabeza de puntuacion diferencial en FP32: la puntuacion se obtiene como el producto escalar entre el estado oculto final del modelo y la diferencia entre los embeddings de los tokens "yes" y "no" (`W_yes - W_no`). Esta formulacion evita la materializacion completa de logits de vocabulario (151k tokens), reduce el uso de VRAM en un 88,4% frente a un forward ingenuo de vocabulario completo y elimina el colapso de empates en BF16 (de un 22,4%-89,0% de empates en Top-10 a un 0%-3%).

El entrenamiento combina destilacion multi-profesor descontaminada (profesores Qwen3-Reranker-8B, bge-reranker-v2-m3 y Yuanbao-Reranker-4B) sobre el dataset yingchen-ai/DawnRank-Distill-Data (212.671 grupos descontaminados), con una interpolacion lineal de cuencas de pesos en FP32 entre linajes distintos (0,55 del linaje Yuanbao-S1 y 0,45 del linaje DawnRank-0.6B-Inst). La fusion de vectores de tarea es casi ortogonal (coseno de +0,0072), lo que permite conservar la precision de recuperacion en chino y multilingue mientras se mejora el seguimiento de instrucciones. Ademas, se emplea un esquema de entrenamiento denominado LeafTree FlexAttention con empaquetado de prefijos radix/star, mascara centinela segura frente a NaN para el relleno final y poda exacta de hojas en la ultima capa, que acelera la destilacion hasta 6,58x frente a un entrenamiento con relleno ingenuo (2,92x con AdamW fusionado sin recomputacion) y reduce la VRAM un 76,3%.

## Capacidades

- Reranking de pares consulta-documento en tareas de recuperacion de informacion, devolviendo una probabilidad de relevancia.
- Seguimiento de instrucciones en la puntuacion (instruction-aware): acepta una instruccion en lenguaje natural que define los requisitos del documento.
- Multilingue: soporte de chino, ingles y otros idiomas (etiqueta multilingual).
- Evaluado en benchmarks MTEB (C-MTEB-4, MMTEB-4, Extra-3, Ret-11, FollowIR-3 e InstructIR-test).
- Compatible con el modo `from_2_way_softmax` de vLLM, lo que alinea la evaluacion offline con el despliegue en produccion.
- No se reportan capacidades de generacion de texto libre, codigo, matematicas, vision, audio, tool calling ni agentes; el modelo esta especializado en ranking.

## Casos de uso

- Reranking en pipelines RAG empresariales: tras una recuperacion inicial (por ejemplo, con un modelo bi-encoder), DawnRank-0.6B reordena los candidatos segun relevancia a la consulta, mejorando la precision de los pasajes que llegan al LLM generador con un coste de 0,6B parametros.
- Busqueda web multilingue: el modelo puntua resultados en chino, ingles y otros idiomas, por lo que sirve como etapa de reordenacion en motores de busqueda que atienden consultas en varios idiomas.
- Filtrado de documentos con instrucciones especificas: gracias a su naturaleza instruction-aware, permite descartar pasajes que no cumplen requisitos concretos (por ejemplo, "solo resultados de los ultimos cinco anos") sin reentrenar el modelo.
- Sistemas de preguntas y respuestas sobre documentacion tecnica: reordena fragmentos de manuales, RFC o documentacion de API antes de pasarlos a un modelo generador, reduciendo respuestas basadas en pasajes irrelevantes.
- Evaluacion de relevancia en plataformas de contenido: puntua la correspondencia entre consultas de usuario y articulos o fichas de producto para ordenar resultados de busqueda interna.
- Investigacion en recuperacion de informacion: el codigo de entrenamiento y evaluacion (Apache-2.0) y el dataset de destilacion permiten reproducir y extender experimentos en MTEB, FollowIR e InstructIR.
- Reordenacion en entornos con recursos limitados: su tamano de 0,6B y la cabeza diferencial en FP32 permiten desplegarlo en GPU de consumo o incluso en CPU con cuantizacion, si se dispone de pesos convertidos.

## Benchmarks y rendimiento

Resultados publicados en la model card (evaluacion con SDPA estandar exacto y cabeza diferencial FP32, configuracion H2/meta):

| Modelo | C-MTEB-4 (MAP) | MMTEB-4 (MAP) | Extra-3 (MAP) | Ret-11 (MAP) | FollowIR-3 (p-MRR) | InstructIR-test (MRR, 8.371q) |
|---|---:|---:|---:|---:|---:|---:|
| bge-reranker-v2-m3 (568M) | 66,92 | 69,07 | 74,23 | 69,70 | 0,03 | — |
| Qwen3-Reranker-0.6B (H2/meta) | 63,86 | 75,47 | 71,80 | 70,25 | 6,83 | 83,30 |
| Yuanbao-Reranker-0.6B (H2/meta) | 68,08 | 76,11 | 74,94 | 72,87 | 2,30 | 90,34 |
| DawnRank-0.6B (H2/meta) | 67,49 | 76,13 | 75,25 | 72,75 | 5,73 | 90,44 |

DawnRank-0.6B obtiene el mejor MMTEB-4 (76,13) y Extra-3 (75,25) de la comparativa, y el mejor InstructIR-test (90,44), con un FollowIR-3 de 5,73 que mas que duplica el de Yuanbao-Reranker-0.6B (2,30) y se acerca al de Qwen3-Reranker-0.6B (6,83).

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos en bfloat16, aproximadamente 1,2 GB para los pesos (el repositorio ocupa 1,2 GB), mas activaciones; la cabeza diferencial FP32 evita materializar logits de vocabulario completo y reduce la VRAM un 88,4% frente a un forward ingenuo.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para inferencia en bf16; GPU de datacenter como A100 o H100 para lotes grandes y entrenamiento; RTX 4090 o similar para produccion de baja latencia.
- Cabe en GPU de consumo: si, en tarjetas con 4 GB o mas de VRAM en bf16/fp16 (por ejemplo, RTX 3060, RTX 4060, RTX 4090). No se han publicado pesos GGUF ni cuantizaciones oficiales.
- Opciones de despliegue: Transformers (guia de uso oficial con AutoModelForCausalLM), vLLM (modo `from_2_way_softmax`, alineado con la evaluacion offline) y endpoints compatibles del Hub. No se mencionan llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponible en la informacion proporcionada. La model card reporta aceleraciones de entrenamiento (hasta 6,58x en destilacion con LeafTree FlexAttention) y una reduccion de VRAM del 76,3%, pero no cifras de latencia o throughput en inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMTEB-4 (MAP) | FollowIR-3 (p-MRR) | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| DawnRank-0.6B | 595.776.512 | No disponible | 76,13 | 5,73 | Apache-2.0 | Hugging Face (yingchen-ai/DawnRank-0.6B) |
| Qwen3-Reranker-0.6B | ~0,6B | No disponible | 75,47 | 6,83 | No disponible en la informacion | Hugging Face (Qwen/Qwen3-Reranker-0.6B) |
| Yuanbao-Reranker-0.6B | ~0,6B | No disponible | 76,11 | 2,30 | No disponible en la informacion | Hugging Face (Yuanbao-Search/Yuanbao-Reranker-0.6B) |
| bge-reranker-v2-m3 | 568M | No disponible | 69,07 | 0,03 | No disponible en la informacion | Hugging Face (BAAI/bge-reranker-v2-m3) |

DawnRank-0.6B iguala o supera a sus modelos base en MMTEB-4, Extra-3 y Ret-11, y mejora claramente el seguimiento de instrucciones frente a Yuanbao-Reranker-0.6B, manteniendo un tamano de 0,6B y licencia Apache-2.0. Existe tambien un hermano de mayor tamano, yingchen-ai/DawnRank-4B, no incluido en la comparativa por falta de datos en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo especializado en ranking: no esta disenado para generacion de texto libre, codigo, matematicas ni tareas generativas generales.
- Riesgo de alucinacion no aplica en el sentido generativo, pero la puntuacion puede ser erronea en dominios muy alejados de los datos de entrenamiento o con documentos muy largos si exceden la longitud de contexto (no disponible).
- Sesgos conocidos: no se documentan sesgos especificos en la informacion proporcionada; al estar entrenado con datos en chino e ingles y multilingues, el rendimiento puede variar segun el idioma y el dominio.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribucion y sin garantias; conviene revisar las licencias de los modelos base (Qwen3-Reranker-0.6B y Yuanbao-Reranker-0.6B) y del dataset de destilacion antes de un despliegue comercial.
- El modelo se publica con pocas descargas y sin likes en el momento de la consulta (50 descargas, 0 likes), por lo que la validacion comunitaria es limitada.
- La evaluacion publicada se realiza con configuracion H2/meta y SDPA exacto; diferencias en la implementacion de atencion o en la cuantizacion pueden alterar los resultados.
- No se han publicado pesos cuantizados oficiales (GGUF, AWQ, GPTQ), lo que limita el despliegue en entornos sin GPU o con VRAM muy reducida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yingchen-ai/DawnRank-0.6B
- Dataset de destilacion: https://huggingface.co/datasets/yingchen-ai/DawnRank-Distill-Data
- Codigo de entrenamiento y evaluacion: https://github.com/yingchen066/DawnRank
- Hermano de 4B: https://huggingface.co/yingchen-ai/DawnRank-4B
- Modelo base Qwen3-Reranker-0.6B: https://huggingface.co/Qwen/Qwen3-Reranker-0.6B
- Modelo base Yuanbao-Reranker-0.6B: https://huggingface.co/Yuanbao-Search/Yuanbao-Reranker-0.6B
