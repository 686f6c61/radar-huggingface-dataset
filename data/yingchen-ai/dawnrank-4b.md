# yingchen-ai/DawnRank-4B

## Resumen

DawnRank-4B es un reranker generativo de tipo cross-encoder, multilingue e instruccional, con 4.021.784.576 parametros, publicado por yingchen-ai bajo licencia Apache-2.0. Se obtiene a partir de Yuanbao-Search/Yuanbao-Reranker-4B mediante destilacion tri-profesor con LoRA (r=32, alpha=64) y WiSE-FT en FP32 (0.75/0.25), usando el dataset yingchen-ai/DawnRank-Distill-Data. Su proposito es puntuar pares consulta-documento en pipelines de recuperacion de informacion, con soporte de instrucciones en el prompt.

El modelo esta construido sobre la familia Qwen3 (etiqueta qwen3 en el Hub) y expone la tarea text-ranking con pipeline text-ranking. Su innovacion principal es una cabeza de puntuacion diferencial en FP32 que calcula s(q, d) = h_{-1} . (W_yes - W_no), alineando la evaluacion offline con la decodificacion from_2_way_softmax de vLLM y reduciendo el pico de VRAM de puntuacion un 61,8 % respecto al calculo ingenuo de logits sobre todo el vocabulario.

Es relevante porque recupera el rendimiento instruccional sin degradar la recuperacion: mejora +4,20 puntos de p-MRR en FollowIR-3 (6,71 a 10,91) y +1,79 de MRR en InstructIR-test (93,42 a 95,21) frente a su modelo base, manteniendo o superando C-MTEB-4, Extra-3 y Ret-11. Existe tambien un hermano de 0,6B (DawnRank-0.6B).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3) con cabeza de puntuacion diferencial FP32 sobre tokens "yes"/"no" |
| Parametros totales | 4.021.784.576 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, inferencia de referencia en bfloat16) |
| Idiomas soportados | zh, en, multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (tamano del repo: 8,1 GB) |

## Arquitectura y entrenamiento

DawnRank-4B es un cross-encoder generativo: recibe un prompt con prefijo de sistema, instruccion, consulta y documento, y puntua el par mediante la diferencia de pesos del vocabulario entre los tokens "yes" y "no" aplicada al estado oculto final en FP32. Esta cabeza diferencial evita el colapso de empates por cuantizacion en BF16 y reduce el pico de VRAM de puntuacion un 61,8 % frente al calculo completo de logits sobre el vocabulario.

El entrenamiento parte de Yuanbao-Search/Yuanbao-Reranker-4B y aplica destilacion tri-profesor decontaminada con tres profesores (Qwen3-Reranker-8B, bge-reranker-v2-m3 y Yuanbao-Reranker-4B), usando LoRA con r=32 y alpha=64, seguido de WiSE-FT en FP32 con pesos 0,75/0,25. El dataset de destilacion es yingchen-ai/DawnRank-Distill-Data (split ret_parent_23k y pipeline completo). El codigo de entrenamiento y evaluacion esta disponible en el repositorio GitHub del autor bajo Apache-2.0.

## Capacidades

- Puntuacion de relevancia consulta-documento en modo cross-encoder (reranking) para motores de busqueda y sistemas RAG.
- Reranking instruccional: acepta una instruccion en el prompt (etiqueta `<Instruct>`) para adaptar el criterio de relevancia a la tarea.
- Capacidad multilingue con soporte declarado de chino, ingles y multilingue.
- Salida de puntuacion continua mediante sigmoide sobre la diferencia de logits "yes"/"no", apta para ordenar candidatos.
- Compatible con endpoints del Hub (tag endpoints_compatible) y con transformers.
- No dispone de modo de razonamiento extendido: el prompt de referencia incluye etiquetas think vacias antes de la respuesta.
- No se declaran capacidades de vision, audio, tool calling ni agentes multi-paso.

## Casos de uso

- Reranking en pipelines RAG: el modelo reordena los k documentos recuperados por un retriever denso o BM25 antes de pasarlos al LLM generador; su cabeza diferencial FP32 permite integrarlo en vLLM con from_2_way_softmax sin recalcular logits completos.
- Busqueda web instruccional: con la instruccion "Given a web search query, retrieve relevant passages that answer the query" el modelo puntua pasajes segun la intencion de la consulta, util en motores de busqueda que necesitan reordenar resultados en zh y en.
- Filtrado de contexto para agentes: dado un contexto recuperado, el modelo descarta fragmentos irrelevantes antes de la generacion, reduciendo tokens de entrada y alucinaciones por contexto ruidoso.
- Evaluacion de calidad de datasets de recuperacion: el modelo sirve como juez de relevancia (pares consulta-pasaje) para curar corpus de entrenamiento o validar anotaciones humanas.
- Busqueda empresarial multilingue: en entornos con documentacion en chino e ingles, el cross-encoder puntua pares en ambos idiomas sin cambiar de modelo, aprovechando el soporte multilingue declarado.
- Reranking con criterios personalizados: la capacidad instruccional permite definir el criterio de relevancia (por ejemplo, "recupera pasajes que respondan a la consulta" frente a "recupera pasajes que mencionen la entidad"), util en dominios legales o tecnicos.
- Destilacion de un reranker ligero: el hermano DawnRank-0.6B permite desplegar la misma tarea en entornos con menos VRAM, usando DawnRank-4B como referencia de calidad.

## Benchmarks y rendimiento

Resultados publicados en la model card (SDPA estandar, FP32 DiffHead H2):

| Modelo | C-MTEB-4 (MAP) | MMTEB-4 (MAP) | Extra-3 (MAP) | Ret-11 (MAP) | FollowIR-3 (p-MRR) | InstructIR-test (MRR, 8.371q) |
|---|---:|---:|---:|---:|---:|---:|
| Qwen3-Reranker-4B (H2/meta) | 66,82 | 79,22 | 77,15 | 74,15 | 14,72 | 87,87 |
| Yuanbao-Reranker-4B (H2/meta) | 69,57 | 78,39 | 79,70 | 75,54 | 6,71 | 93,42 |
| DawnRank-4B (H2/meta) | 69,82 | 78,38 | 79,76 | 75,64 | 10,91 | 95,21 |

DawnRank-4B lidera C-MTEB-4, Extra-3, Ret-11 e InstructIR-test (con 91,77 % Top-1 en InstructIR-test), mientras que Qwen3-Reranker-4B mantiene la mejor puntuacion en MMTEB-4 y FollowIR-3.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 8 GB solo para pesos (4.021.784.576 parametros a 2 bytes); el repo ocupa 8,1 GB en safetensors.
- La cabeza diferencial FP32 reduce el pico de VRAM de puntuacion un 61,8 % frente al calculo de logits sobre todo el vocabulario, segun la model card.
- GPU recomendadas: no se especifican en la informacion disponible; por tamano, cabe en GPU de 16-24 GB (por ejemplo RTX 4090, A10, L4) en bfloat16, y en A100/H100 para mayor throughput.
- Cabe en GPU consumer de 24 GB en bfloat16; en GPU de 12-16 GB seria necesario cuantizar, aunque no se publican recetas de cuantizacion.
- Opciones de despliegue: transformers (codigo de referencia en la model card), vLLM (la model card menciona alineacion con from_2_way_softmax), y endpoints del Hub (tag endpoints_compatible). No se documentan soportes para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | C-MTEB-4 (MAP) | MMTEB-4 (MAP) | FollowIR-3 (p-MRR) | InstructIR-test (MRR) | Licencia |
|---|---:|---|---:|---:|---:|---:|---|
| DawnRank-4B | 4,02B | no disponible | 69,82 | 78,38 | 10,91 | 95,21 | Apache-2.0 |
| Yuanbao-Reranker-4B (base) | 4B | no disponible | 69,57 | 78,39 | 6,71 | 93,42 | no disponible |
| Qwen3-Reranker-4B | 4B | no disponible | 66,82 | 79,22 | 14,72 | 87,87 | no disponible |

DawnRank-4B supera a su modelo base en C-MTEB-4, Extra-3, Ret-11, FollowIR-3 e InstructIR-test, y a Qwen3-Reranker-4B en cuatro de las seis metricas reportadas. Qwen3-Reranker-4B conserva ventaja en MMTEB-4 y FollowIR-3.

## Limitaciones y advertencias

- Es un modelo de reranking, no un generador de texto: no debe usarse para generar respuestas, codigo o razonamiento abierto.
- Riesgo de alucinacion no aplica en el sentido generativo, pero la puntuacion puede ser erronea en pares fuera de distribucion o con instrucciones ambiguas.
- La longitud de contexto no esta documentada en la informacion disponible, lo que limita planificar el truncado de documentos largos.
- El soporte multilingue se declara de forma generica (zh, en, multilingue); no hay evaluaciones publicadas por idioma mas alla de los conjuntos C-MTEB y MMTEB.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base Yuanbao-Reranker-4B no tiene licencia documentada en la informacion disponible; conviene verificar la cadena de licencias antes de produccion.
- El modelo tiene 56 descargas y 0 likes en el Hub, por lo que la validacion comunitaria es escasa.
- La evaluacion se realizo con SDPA estandar y FP32 DiffHead H2; los resultados pueden variar con otras implementaciones de atencion o cuantizacion.
- No se publican recetas de cuantizacion ni soporte para motores distintos de transformers y vLLM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yingchen-ai/DawnRank-4B
- Dataset de destilacion: https://huggingface.co/datasets/yingchen-ai/DawnRank-Distill-Data
- Hermano de 0,6B: https://huggingface.co/yingchen-ai/DawnRank-0.6B
- Codigo de entrenamiento y evaluacion: https://github.com/yingchen066/DawnRank
- Modelo base: https://huggingface.co/Yuanbao-Search/Yuanbao-Reranker-4B
