# OpenGryd/Nemotron-3.5-Rerank-1B-MLX-8bit

## Resumen

Nemotron-3.5-Rerank-1B-MLX-8bit es una conversión a 8 bits en formato MLX del modelo de reranking nvidia/Nemotron-3.5-Rerank-1B-BF16, publicada por OpenGryd. Se trata de un modelo especializado en text-ranking (reranking de pasajes para recuperación de información) construido sobre una torre bidireccional Ministral3 de 1B parámetros con una cabeza de puntuación 2048→1. El artefacto es solo de texto: el codificador de visión y el proyector del checkpoint original no se distribuyen ni se sirven.

La relevancia de esta ficha radica en que permite ejecutar un reranker de calidad en hardware Apple Silicon mediante MLX, con pesos cuantizados a 8 bits afines (grupo 64) que ocupan 1,13 GiB. La conversión ha sido verificada frente a la referencia en PyTorch: la versión BF16 en MLX coincide exactamente (peor |Δlogit| 0,0000) y la versión de 8 bits reproduce el mismo ranking con un peor |Δlogit| de 0,0331.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer bidireccional (Mistral3ForSequenceClassification, torre Ministral3-1B + cabeza de puntuación 2048→1) |
| Parámetros totales | 1B (según nombre del modelo base; recuento sin verificar) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 8-bit affine, group size 64 (MLX) |
| Idiomas soportados | no disponible (la evaluación de fidelidad se hizo con una batería multilingüe) |
| Licencia | OpenMDW-1.1 (modelos base Ministral bajo Apache-2.0) |
| Formato de pesos | MLX safetensors (1,13 GiB cuantizados; repo de 1,2 GB) |

## Arquitectura y entrenamiento

El modelo es un reranker de secuencia bidireccional: una torre Ministral3 de 1B parámetros procesa conjuntamente consulta y pasaje, y una cabeza de clasificación 2048→1 produce un logit de relevancia. La salida se interpreta como `sigmoid(logit)`, monótona respecto al logit crudo, de modo que el orden de ranking coincide con el del logit original del proveedor. El tokenizador de pares aplica el formato entrenado `query: {q}\n\npassage: {d}` con el escapado literal de `[` y `<` de la plantilla y `add_special_tokens=False` (sin BOS/EOS, coincidiendo token a token con el entrenamiento).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO en el modelo base. La conversión de OpenGryd cuantiza uniformemente la ruta de texto a 8 bits afines (grupo 64) y elimina el codificador de visión y el proyector. La fidelidad se verificó contra la referencia en PyTorch (transformers 5.27, CPU fp32, AutoModelForSequenceClassification con la plantilla de consulta/documento del proveedor): BF16 MLX frente a PyTorch exacto (peor |Δlogit| 0,0000) y 8 bits con ranking idéntico y peor |Δlogit| 0,0331; se reproducen las puntuaciones publicadas del proveedor (-3,528 frente a -3,526 y -3,747 frente a -3,751).

## Capacidades

- Reranking de pasajes para recuperación de información: puntúa pares consulta-pasaje y devuelve un score de relevancia por documento.
- Ordenación monótona equivalente a la del logit crudo del modelo original.
- Procesamiento bidireccional de la secuencia (no generativo), adecuado para puntuación de relevancia.
- Capacidad multilingüe inferida de la batería de evaluación multilingüe empleada en la verificación de fidelidad (idiomas concretos no disponibles).
- Solo texto: no incluye visión ni audio (codificador de visión y proyector no distribuidos).
- No es un modelo generativo: no soporta tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Reranking en pipelines RAG: tras una recuperación inicial (BM25 o embedding), el modelo reordena los candidatos por relevancia usando el score `sigmoid(logit)`; su tamaño de 1B y 1,13 GiB permite ejecutarlo en local en Apple Silicon junto al generador.
- Búsqueda documental en aplicaciones de escritorio en macOS: integrado vía MLX en una app nativa, reordena resultados de búsqueda sin depender de servicios en la nube.
- Filtrado de candidatos en sistemas de preguntas y respuestas: puntúa pasajes recuperados para descartar los irrelevantes antes de pasarlos a un LLM generador, reduciendo el contexto enviado.
- Evaluación offline de recuperadores: como juez de relevancia para comparar configuraciones de un sistema de búsqueda sobre un conjunto de consultas y pasajes.
- Deduplicación y priorización de noticias o tickets: ordenar documentos candidatos por relevancia a una consulta del usuario en un flujo de atención o monitorización.
- Prototipado e investigación en recuperación multilingüe: al haberse validado con una batería multilingüe, sirve para experimentos de reranking en varios idiomas en entornos locales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas de fidelidad de la conversión frente a la referencia en PyTorch:

| Comparación | Peor |Δlogit| | Ranking |
|---|---|---|
| BF16 MLX vs PyTorch fp32 | 0,0000 | idéntico |
| 8-bit MLX vs PyTorch fp32 | 0,0331 | idéntico |
| Puntuaciones publicadas del proveedor | -3,528 vs -3,526 / -3,747 vs -3,751 | reproducidas |

## Requisitos de hardware

- VRAM/unified memory estimada: 1,13 GiB de pesos cuantizados a 8 bits; el total en ejecución depende del runtime y de la longitud de las secuencias, no disponible con precisión.
- GPU recomendadas: hardware Apple Silicon (MLX); no se indica compatibilidad con CUDA.
- Cabe en equipos consumer Apple Silicon (Mac con memoria unificada) con holgura dado el tamaño de 1,13 GiB.
- Opciones de despliegue: módulo propio del repositorio (`nemotron35_rerank_mlx`), ya que `mlx_lm`/`mlx_vlm` no pueden cargar este checkpoint (Mistral3ForSequenceClassification bidireccional).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| OpenGryd/Nemotron-3.5-Rerank-1B-MLX-8bit | 1B | no disponible | MLX 8-bit | OpenMDW-1.1 | Solo texto, para Apple Silicon |
| nvidia/Nemotron-3.5-Rerank-1B-BF16 | 1B | no disponible | BF16 | OpenMDW-1.1 | Original con visión y proyector |
| Otros rerankers de la misma categoría | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la información proporcionada |

## Limitaciones y advertencias

- Es un artefacto solo de texto: no reproduce las capacidades multimodales del checkpoint original (visión y proyector ausentes).
- No es cargable con `mlx_lm` ni `mlx_vlm`; requiere el módulo específico del repositorio.
- La cuantización a 8 bits introduce una desviación de hasta 0,0331 en el logit frente a la referencia, aunque el ranking se mantiene idéntico en la batería evaluada.
- El recuento de parámetros de 1B procede del nombre del modelo base y no está verificado.
- No se dispone de datos sobre sesgos, tasa de alucinación (no aplica a un modelo de puntuación), longitud máxima de contexto ni idiomas soportados oficialmente.
- Licencia OpenMDW-1.1: revisar `LICENSE`, `NOTICE` y `THIRD_PARTY_NOTICES.md` antes de uso comercial; los modelos base Ministral son Apache-2.0.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/OpenGryd/Nemotron-3.5-Rerank-1B-MLX-8bit
- Modelo base: https://huggingface.co/nvidia/Nemotron-3.5-Rerank-1B-BF16
