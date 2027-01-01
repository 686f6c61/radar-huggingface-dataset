# Tiendat88/e5-base-v2-mlx-6bit

## Resumen

`Tiendat88/e5-base-v2-mlx-6bit` es una conversion comunitaria a 6 bits en formato MLX del modelo de embeddings `intfloat/e5-base-v2`, pensada para ejecutar busqueda semantica en Apple silicon (Mac con chip M1/M2/M3/M4) mediante la libreria `mlx-embeddings`. El modelo original es un transformer tipo BERT-base de la familia E5 (EmbEddings from bidirEctional Encoder Representations), entrenado para similitud de frases y recuperacion de informacion en ingles. Esta version reduce el peso del checkpoint a 89 MB (frente a los 438 MB del original en FP32) manteniendo una similitud coseno de 0.9990 con las embeddings del modelo original.

El interes practico de esta ficha radica en que permite ejecutar un encoder de recuperacion de calidad contrastada en hardware de consumo Apple sin depender de CUDA ni de servicios en la nube. Con 89 MB de pesos y un contexto de 512 tokens, es adecuado para indices de recuperacion densa en local, prototipos de RAG, busqueda documental personal y filtros de similitud en aplicaciones de escritorio.

Se trata, no obstante, de una conversion de terceros sin publicar metricas propias de entrenamiento: hereda las caracteristicas, sesgos y limitaciones del modelo base `intfloat/e5-base-v2`, y solo soporta ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-base (transformer encoder bidireccional) heredada de `intfloat/e5-base-v2` |
| Parametros totales | No disponible (el recuento de parametros de la ficha de Hugging Face no esta verificado; el modelo base E5-base tiene ~109M, dato no confirmado en esta ficha) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (truncado en el ejemplo de uso) |
| Tipos de cuantizacion | 6-bit (MLX); existe tambien una variante 8-bit del mismo autor |
| Idiomas soportados | Ingles (`en`); solo se midio ingles |
| Licencia | MIT (misma que el modelo original) |
| Formato de pesos | safetensors (formato MLX), tamano del repo 0.1 GB (weights 89 MB) |

## Arquitectura y entrenamiento

La arquitectura corresponde al encoder BERT-base subyacente de `intfloat/e5-base-v2`: un transformer bidireccional con pooling por media de tokens ("mean pooling") y normalizacion L2 de las embeddings resultantes. El modelo original E5-base-v2 fue entrenado por intfloat con un objetivo de recuperacion contrastiva sobre pares consulta-documento, con prefijos `query:` y `passage:` para distinguir ambos roles en la entrada.

Esta version concreta es una cuantizacion post-entrenamiento a 6 bits realizada con la libreria MLX de Apple, no un reentrenamiento: no se ha aplicado RLHF ni DPO adicional, y no se han publicado datos de entrenamiento propios de la conversion. El autor reporta que la cuantizacion a 6 bits preserva una similitud coseno de 0.9990 frente a las embeddings del modelo original, y a 8 bits de 0.9999. No hay innovaciones tecnicas adicionales documentadas (decodificacion especulativa, attention linear, etc.).

## Capacidades

- Generacion de embeddings de texto (sentence-similarity) con media de tokens y normalizacion L2.
- Recuperacion densa de pasajes y documentos mediante similitud coseno entre consulta (`query:`) y documento (`passage:`).
- Busqueda semantica local en ingles.
- Soporte para tareas de similitud de frases, deduplicacion semantica y clustering basico de textos cortos.
- No se documenta soporte de tool calling, function calling, agentes, multi-step reasoning, vision, audio ni thinking mode.

## Casos de uso

- Busqueda semantica local en aplicaciones de escritorio para macOS: indexar documentos locales y consultar por similitud coseno sin salir del dispositivo, gracias a los 89 MB de pesos y ejecucion en Apple silicon.
- Componente retriever en pipelines RAG en local: usar la embedding de la consulta (`query:`) para recuperar los `passage:` mas cercanos de un indice denso antes de pasar los resultados a un LLM.
- Deduplicacion de registros: comparar embeddings de titulos o descripciones en una base de datos y marcar pares con cosine por encima de un umbral.
- Clasificacion zero-shot de textos cortos: prototipar etiquetas mediante similitud entre textos y descripciones de categoria.
- Filtrado previo de candidatos en motores de recomendacion de contenido textual: reducir candidatos por similitud semantica antes de un ranking mas costoso.
- Prototipado de sistemas de busqueda en notebooks Python en Mac: cargar el modelo con `mlx-embeddings` y evaluar rapidamente calidad de recuperacion sobre colecciones pequenas (ej. XQuAD en, SciFact).

## Benchmarks y rendimiento

Datos publicados por el autor de la conversion (solo ingles, textos truncados a 512 tokens):

| Modelo | Tamano | XQuAD en nDCG@10 ↑ | SciFact nDCG@10 ↑ | Coseno con el original ↑ |
|---|---|---|---|---|
| Original (`intfloat/e5-base-v2`) | 438 MB | 97.9 | 80.0 | – |
| `Tiendat88/e5-base-v2-mlx-8bit` | 116 MB | 97.9 | 80.0 | 0.9999 |
| `Tiendat88/e5-base-v2-mlx-6bit` | 89 MB | 98.0 | 80.2 | 0.9990 |

Notas del autor: XQuAD en se evaluo con 600 consultas sobre 240 pasajes; SciFact con 300 consultas sobre una muestra de 2.000 resumenes de un corpus de 5.183, por lo que las cifras no son comparables con leaderboards publicos. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) porque el modelo es un encoder de embeddings, no un modelo generativo.

## Requisitos de hardware

- Almacenamiento: 89 MB de pesos; repo total 0.1 GB.
- VRAM/memoria unificada estimada: inferior a 1 GB en inferencia (pesos de 89 MB mas overhead de tokenizador y activaciones para lotes pequenos), no cuantificado oficialmente.
- GPU recomendadas: Apple silicon (M1, M2, M3, M4) por la dependencia de MLX; no se documenta soporte en A100, H100, RTX 4090 u otras GPUs NVIDIA/AMD.
- Caben en consumer: si, en cualquier Mac con chip Apple (familia M).
- Opciones de despliegue: `mlx-embeddings` (libreria del autor del ejemplo); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (XQuAD en nDCG@10) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `intfloat/e5-base-v2` | ~109M (no confirmado) | 512 | 97.9 | MIT | Hugging Face |
| `Tiendat88/e5-base-v2-mlx-8bit` | no disponible | 512 | 97.9 | MIT | Hugging Face |
| `Tiendat88/e5-base-v2-mlx-6bit` | no disponible | 512 | 98.0 | MIT | Hugging Face |

No hay comparativas con otros encoders (p. ej. BGE, GTE, MiniLM) en la informacion proporcionada, por lo que se omiten.

## Limitaciones y advertencias

- Solo ingles: el autor indica que solo se midio ingles; el modelo original esta orientado a `en`.
- Contexto de 512 tokens: los textos mas largos se truncan, lo que puede degradar la recuperacion en documentos extensos.
- Riesgo de alucinacion no aplica como generador de texto, pero si riesgo de falsos positivos en similitud cuando los pasajes son muy cortos o ambiguos.
- Conversion comunitaria: no es oficial de intfloat; el autor declara no estar afiliado a los autores originales.
- Dependencia de Apple silicon: requiere MLX y `mlx-embeddings`; no es portable directamente a stacks CUDA.
- Licencia MIT: uso comercial permitido, pero se recomienda revisar la model card del modelo original para detalles de entrenamiento y citacion.
- El recuento de parametros de la ficha de Hugging Face no esta verificado; no se debe inferir tamano de pesos o VRAM a partir de el.
- No hay datos publicados de latencia, throughput ni comportamiento en lotes grandes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tiendat88/e5-base-v2-mlx-6bit
- Variante 8-bit del mismo autor: https://huggingface.co/Tiendat88/e5-base-v2-mlx-8bit
- Modelo base original: https://huggingface.co/intfloat/e5-base-v2
- Libreria mlx-embeddings: https://github.com/Blaizzy/mlx-embeddings
