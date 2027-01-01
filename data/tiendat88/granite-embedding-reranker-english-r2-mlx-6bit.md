# Tiendat88/granite-embedding-reranker-english-r2-mlx-6bit

## Resumen

`Tiendat88/granite-embedding-reranker-english-r2-mlx-6bit` es una conversion cuantizada a 6 bits realizada por la comunidad (usuario Tiendat88) del reranker `ibm-granite/granite-embedding-reranker-english-r2` de IBM. Su funcion es reordenar documentos candidatos devueltos por un sistema de recuperacion, puntuando pares consulta-documento para colocar primero los pasajes mas relevantes. El modelo original esta basado en arquitectura ModernBERT y esta pensado para pipelines RAG y busqueda semantica.

La conversion usa el framework MLX de Apple y se distribuye en formato bitsandbytes/MLX con los pesos separados del clasificador final (`classifier.safetensors`), para ejecutarse en Macs con chip Apple Silicon a traves de la libreria `mlx-embeddings`. El repositorio ocupa aproximadamente 132 MB (0,1 GB segun el recuento de Hugging Face), lo que supone una reduccion de casi el 78% frente a los 598 MB del modelo original.

Es relevante porque permite ejecutar localmente un reranker de IBM en hardware de consumo Apple sin GPU dedicada, con una perdida de calidad practicamente nula segun las metricas del autor: nDCG@10 de 99,8 en XQuAD en y 87,4 en SciFact, frente a 87,6 del original. La licencia Apache 2.0, heredada del modelo base, facilita su uso comercial. No obstante, se trata de una conversion no oficial y sin verificacion independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (transformer encoder con head de clasificacion para ranking) |
| Parametros totales | no disponible (el recuento de parametros de la model card no se ha verificado y no debe inferirse) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (longitud de truncado usada en la evaluacion del autor) |
| Tipos de cuantizacion | 6-bit (MLX); existe tambien una version 8-bit del mismo autor |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base `ibm-granite/granite-embedding-reranker-english-r2` emplea ModernBERT, una arquitectura transformer encoder con mejoras de eficiencia (attention con RoPE, FlashAttention y un contexto extendido en la familia ModernBERT). El reranker procesa pares consulta-documento y aplica una cabeza de clasificacion con activacion SiLU, normalizacion de capa y una capa lineal final que produce un score de relevancia por par.

Esta version concreta no ha sido entrenada de nuevo: es una cuantizacion post-entrenamiento a 6 bits realizada con MLX. El autor indica que la cabeza de scoring se guarda por separado en `classifier.safetensors` y que el codigo de uso debe aplicarla manualmente para reproducir la activacion original y obtener logits en bruto. No hay informacion sobre corpus de entrenamiento, tokens vistos, tecnicas de alineacion (RLHF/DPO) ni innovaciones de decodificacion en la informacion disponible.

## Capacidades

- Reranking de pares consulta-documento: asigna un score de relevancia (logit en bruto) a cada par.
- Reordenacion de resultados de busqueda y candidatos recuperados en pipelines RAG.
- Procesamiento de entradas en ingles, con truncado a 512 tokens.
- Ejecucion local en Apple Silicon mediante MLX.
- No soporta vision, audio ni generacion de texto: es un modelo de ranking, no un generador.
- No se documenta soporte de tool calling ni comportamiento de agente.
- Capacidad multilingue no disponible: solo ingles.

## Casos de uso

- Reordenacion en RAG para Mac locales: dado un conjunto de 20 candidatos devueltos por un retriever y una consulta del usuario, el reranker puntua cada par y coloca primero el pasaje mas relevante, aprovechando el bajo coste de ejecucion en MLX.
- Busqueda documental en aplicaciones de escritorio: integrar el modelo en un buscador local de notas o documentos en ingles que necesita reordenar resultados sin enviar datos a la nube.
- Prototipado de pipelines de recuperacion: validar arquitecturas de two-stage retrieval (retriever barato + reranker) en un Mac antes de desplegar en produccion.
- Evaluacion offline de sistemas de QA: usar los logits para calcular metricas de ranking (nDCG, MRR) sobre datasets en ingles como XQuAD o SciFact, con el truncado a 512 tokens como limite.
- Filtrado de candidatos en bases de conocimiento internas: priorizar pasajes de documentacion tecnica en ingles antes de pasarlos a un LLM generador, reduciendo el contexto enviado.
- Sistemas de recomendacion de contenido textual: puntuar articulos o fragmentos frente a una consulta de interes del usuario y ordenar la lista resultante.
- Reordenacion de resultados de motores de busqueda academicos: clasificar abstracts o fragmentos en ingles frente a una pregunta de investigacion.

## Benchmarks y rendimiento

Datos publicados por el autor de la conversion en su model card (200 consultas por conjunto, reordenando 20 candidatos recuperados por Vietnamese_Embedding_v2, con el pasaje correcto siempre presente; textos truncados a 512 tokens; solo ingles; logits sin normalizar, no comparables con leaderboards):

| Modelo | Tamano | XQuAD en nDCG@10 | SciFact nDCG@10 | Correlacion de score con el original |
|---|---|---|---|---|
| Original (ibm-granite) | 598 MB | 99,8 | 87,6 | – |
| MLX 8-bit | 169 MB | 99,8 | 87,6 | 1,0000 |
| MLX 6-bit (este) | 132 MB | 99,8 | 87,4 | 0,9998 |

No se han publicado resultados de benchmarks independientes ni datos de MMLU, HumanEval o GSM8K en la informacion disponible (no aplican a un reranker).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el autor indica un tamano de modelo de 132 MB en disco, por lo que la memoria de ejecucion sera del mismo orden, considerablemente menor que en el original de 598 MB.
- GPU recomendadas: hardware Apple Silicon (M1, M2, M3 y superiores) con soporte MLX y Metal. No hay soporte documentado para GPU NVIDIA o AMD con esta conversion.
- Ejecucion en GPU de consumo: pensada especificamente para Macs con chips Apple; no se documenta ejecucion en tarjetas NVIDIA de consumo con este formato 6-bit MLX.
- Despliegue: `mlx-embeddings` (instalable via `pip install mlx-embeddings`), con `huggingface_hub.snapshot_download` para la descarga. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Rendimiento (datos del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ibm-granite/granite-embedding-reranker-english-r2 (original) | 598 MB | no disponible | XQuAD en nDCG@10 99,8; SciFact nDCG@10 87,6 | Apache 2.0 | Hugging Face, oficial de IBM |
| Tiendat88/...-mlx-8bit | 169 MB | no disponible | XQuAD en nDCG@10 99,8; SciFact nDCG@10 87,6; correlacion 1,0000 | Apache 2.0 | Hugging Face, conversion comunitaria |
| Tiendat88/...-mlx-6bit (este) | 132 MB | 512 tokens (truncado de evaluacion) | XQuAD en nDCG@10 99,8; SciFact nDCG@10 87,4; correlacion 0,9998 | Apache 2.0 | Hugging Face, conversion comunitaria |

No se dispone de comparativas con otros rerankers (por ejemplo BGE-reranker o Cohere Rerank) en la informacion proporcionada.

## Limitaciones y advertencias

- Conversion comunitaria no oficial: el autor indica explicitamente que no esta afiliado a IBM. No hay verificacion independiente de los resultados.
- Solo ingles: no existe soporte documentado para castellano ni otros idiomas.
- Truncado a 512 tokens: los documentos o pares mas largos se cortan, lo que puede degradar el ranking en pasajes extensos.
- Los scores son logits en bruto, no normalizados a 0-1; hay que aplicar la cabeza de clasificacion manualmente y, si se requiere, una transformacion posterior.
- Metricas poco comparables: la evaluacion del autor usa un protocolo particular (200 consultas, 20 candidatos, pasaje correcto siempre presente) y advierte que no es comparable con leaderboards publicos.
- Riesgo de alucinacion no aplica en sentido generativo, pero si puede haber falsos positivos de relevancia: el modelo puntua pares y puede sobrevalorar pasajes lexicamente proximos pero incorrectos.
- Sesgos: no disponibles; al estar solo entrenado en ingles, puede presentar sesgos propios del corpus del modelo base, no documentados en esta ficha.
- Restricciones de licencia: Apache 2.0, permite uso comercial; no obstante, conviene revisar la model card del modelo original para condiciones de atribucion y citacion.
- Compatibilidad limitada a MLX y Apple Silicon: no se documenta funcionamiento en CUDA ni con librerias de inferencia convencionales.
- Estado del repositorio: 0 descargas y 0 likes en el momento de la consulta, creado y actualizado el mismo dia; se recomienda precaucion en entornos de produccion hasta contar con validacion adicional.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Tiendat88/granite-embedding-reranker-english-r2-mlx-6bit
- Modelo base: https://huggingface.co/ibm-granite/granite-embedding-reranker-english-r2
- Version 8-bit del mismo autor: https://huggingface.co/Tiendat88/granite-embedding-reranker-english-r2-mlx-8bit
- Libreria mlx-embeddings: https://github.com/Blaizzy/mlx-embeddings
