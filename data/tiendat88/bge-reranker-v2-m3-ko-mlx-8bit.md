# Tiendat88/bge-reranker-v2-m3-ko-mlx-8bit

## Resumen
`Tiendat88/bge-reranker-v2-m3-ko-mlx-8bit` es una cuantizacion de 8 bits en formato MLX del modelo de reordenacion (reranker) `dragonkue/bge-reranker-v2-m3-ko`, una variante afinada para coreano de la familia BGE reranker v2-m3. Lo publica el usuario Tiendat88 como conversion comunitaria, sin afiliacion con los autores originales, y esta pensado para ejecutarse en Mac con chip Apple mediante la libreria `mlx-embeddings`.

El modelo resuelve una tarea concreta dentro de un pipeline de recuperacion de informacion: puntuar pares consulta-documento para reordenar candidatos recuperados por un buscador vectorial o lexico y colocar arriba los resultados mas relevantes. Su relevancia ahora radica en que ofrece la precision del modelo original (2,27 GB) en 605 MB, lo que facilita ejecutarlo en portatiles con memoria unificada Apple sin GPU dedicada.

La base arquitectonica es XLM-RoBERTa, un encoder transformer; no es un modelo generativo, sino un clasificador de relevancia que devuelve una puntuacion escalar por par de textos. El contexto de entrada esta truncado a 512 tokens segun la model card, y los idiomas declarados son coreano e ingles.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (encoder transformer) |
| Parametros totales | no disponible (el recuento de parametros de la Hugging Face no esta verificado; el repo ocupa 0,6 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (truncado indicado en la model card) |
| Tipos de cuantizacion | 8 bits MLX; existe tambien una version comunitaria de 6 bits publicada por el mismo autor |
| Idiomas soportados | coreano (ko), ingles (en) |
| Licencia | Apache-2.0 (heredada del modelo base) |
| Formato de pesos | safetensors (MLX), con la cabeza de puntuacion en `classifier.safetensors` |

## Arquitectura y entrenamiento
El modelo es un reranker basado en XLM-RoBERTa que puntua pares (consulta, documento). El checkpoint publicado por Tiendat88 es una cuantizacion a 8 bits para el framework MLX que conserva los pesos del modelo base `dragonkue/bge-reranker-v2-m3-ko` con formato safetensors. Una particularidad tecnica relevante es que la libreria `mlx-embeddings` no incluye una clase de scoring para esta arquitectura, por lo que la cabeza de clasificacion en dos capas lineales con activacion tanh se almacena aparte en `classifier.safetensors` y debe calcularse manualmente en el codigo de inferencia.

No hay informacion disponible en la documentacion proporcionada sobre el numero de tokens de entrenamiento, la composicion del dataset o si se emplearon tecnicas de RLHF o DPO; esos detalles se remiten a la model card del modelo base. La evaluacion del autor compara la salida del modelo cuantizado con la del original y reporta una correlacion de puntuaciones de 0,9999, lo que indica que la cuantizacion a 8 bits apenas altera las puntuaciones.

## Capacidades
- Reordenacion de resultados de busqueda: asigna una puntuacion de relevancia a cada par consulta-documento; puntuaciones mas altas indican mayor pertinencia.
- Recuperacion aumentada por generacion (RAG): reordenar candidatos antes de pasarlos al LLM para reducir ruido en el contexto.
- Soporte multilingue limitado a coreano e ingles.
- Datos de evaluacion propios: en Ko-StrategyQA nDCG@10 de 89,5 y en XPQA ko nDCG@10 de 44,3.
- Entrada hasta 512 tokens por fragmento; textos mas largos deben dividirse en chunks.
- No es un modelo generativo: no produce texto, no soporta tool calling ni agentes, y no maneja razonamiento multi-paso.

## Casos de uso
- Busqueda empresarial interna en coreano: tras recuperar los 50 documentos mas relevantes con un buscador vectorial, el reranker puntua y reordena pares consulta-documento en 512 tokens por fragmento, mejorando notablemente el orden final.
- RAG sobre documentacion tecnica: para reducir tokens consumidos en el LLM principal, se recuperan 20 candidatos y el reranker retiene solo los 3 de mayor puntuacion.
- Base de conocimiento de atencion al cliente en coreano: reordenar respuestas candidatas de FAQs o tickets antes de mostrar la respuesta recomendada.
- Evaluacion offline de sistemas de retrieval: calcular nDCG@10 o correlacion con anotaciones humanas empleando las puntuaciones del reranker.
- Sistemas de recomendacion de contenido en texto breve (noticias, resumenes): puntuar cada articulo candidato con la consulta del usuario.
- Despliegue local en Mac con chip Apple: ejecutar el reranker desde Python con `mlx-embeddings` en portatil con memoria unificada, sin GPU dedicada, gracias a los 605 MB del checkpoint.

## Benchmarks y rendimiento
Evaluacion del autor con 200 consultas por conjunto, cada una reordenando 20 candidatos recuperados por `Vietnamese_Embedding_v2` (el pasaje correcto siempre esta entre los candidatos, por lo que los valores no son comparables con los leaderboards); textos truncados a 512 tokens; solo se midio coreano.

| Modelo | Tamano | Ko-StrategyQA nDCG@10 | XPQA ko nDCG@10 | Correlacion de puntuaciones con el original |
|---|---|---|---|---|
| Original (`dragonkue/bge-reranker-v2-m3-ko`) | 2,27 GB | 89,5 | 44,0 | – |
| `Tiendat88/bge-reranker-v2-m3-ko-mlx-8bit` | 605 MB | 89,5 | 44,3 | 0,9999 |
| `Tiendat88/bge-reranker-v2-m3-ko-mlx-6bit` | 463 MB | 89,4 | 44,4 | 0,9990 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, etc.) en la informacion disponible, dado que el modelo es un reranker y no un LLM generativo.

## Requisitos de hardware
- VRAM: el checkpoint ocupa 605 MB; con overhead de MLX y del tokenizer se puede ejecutar con unos 1,5-2 GB de memoria disponible.
- GPU recomendadas: chips Apple M1, M2, M3 y M4 (memoria unificada); el runtime MLX esta optimizado para Apple silicon. No se declara soporte de CUDA.
- Cabe en consumer GPU y en portatiles Apple: si, siempre que se ejecute en hardware Apple con memoria suficiente.
- Opciones de despliegue: `mlx-embeddings` (libreria oficial de la conversion); no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI, ya que el formato es safetensors MLX y no GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Tamano | Contexto | Rendimiento coreano | Licencia | Plataforma |
|---|---|---|---|---|---|
| `Tiendat88/bge-reranker-v2-m3-ko-mlx-8bit` | 605 MB | 512 tokens | 89,5 Ko-StrategyQA, 44,3 XPQA ko | Apache-2.0 | Apple silicon (MLX) |
| `dragonkue/bge-reranker-v2-m3-ko` (original) | 2,27 GB | 512 tokens | 89,5 Ko-StrategyQA, 44,0 XPQA ko | Apache-2.0 | Generica (transformers) |
| `Tiendat88/bge-reranker-v2-m3-ko-mlx-6bit` | 463 MB | 512 tokens | 89,4 Ko-StrategyQA, 44,4 XPQA ko | Apache-2.0 | Apple silicon (MLX) |
| Otros modelos de la familia BGE reranker v2-m3 | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Convertido por la comunidad: no es un modelo oficial de los autores originales.
- Solo se ha medido rendimiento en coreano; no hay evaluacion publicada del modelo afínado para ingles.
- El contexto maximo es de 512 tokens; documentos mas largos deben trocearse, con riesgo de perder coherencia entre fragmentos.
- Los resultados de benchmark se obtuvieron sobre un conjunto de candidatos siempre con el pasaje correcto incluido, por lo que no son comparables con leaderboards publicos.
- Es un reranker no generativo; no puede usarse para generar respuestas ni razonamiento.
- Requiere codigo manual para aplicar la cabeza de puntuacion (no esta integrada en `mlx-embeddings`), lo que anade riesgo de errores en la implementacion.
- Riesgo de alucinacion no aplica directamente como modelo generativo, pero si existe el riesgo de que el reranker puntue alto pasajes que contienen afirmaciones erroneas por coincidencia lexica.
- Licencia Apache-2.0 heredada del modelo base: permite uso comercial, pero conviene revisar las condiciones del modelo original `dragonkue/bge-reranker-v2-m3-ko`.

## Enlaces
- Hugging Face: https://huggingface.co/Tiendat88/bge-reranker-v2-m3-ko-mlx-8bit
- Modelo base: https://huggingface.co/dragonkue/bge-reranker-v2-m3-ko
- Version 6-bit del mismo autor: https://huggingface.co/Tiendat88/bge-reranker-v2-m3-ko-mlx-6bit
- Libreria mlx-embeddings: https://github.com/Blaizzy/mlx-embeddings
