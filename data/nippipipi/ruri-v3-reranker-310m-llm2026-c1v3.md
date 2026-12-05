# nippipipi/ruri-v3-reranker-310m-llm2026-c1v3

## Resumen

ruri-v3-reranker-310m-llm2026-c1v3 es un modelo de reranking (reordenación de documentos por relevancia) en japonés, desarrollado por el usuario nippipipi como trabajo final del curso "LLM講座2 2026". Se trata de un fine-tuning del modelo cl-nagoya/ruri-v3-reranker-310m, que a su vez deriva de la familia ModernBERT. El modelo resuelve el problema de la segunda fase de recuperación de información (retrieval): dado un conjunto de documentos candidatos devueltos por un buscador, estima la relevancia de cada uno respecto a una consulta.

El modelo tiene 315.203.329 parámetros (aproximadamente 310 millones, coherente con su nombre) y está especializado exclusivamente en japonés. No es un modelo generativo: la model card indica explícitamente que no debe usarse para generar respuestas, sino solo para puntuar pares consulta-documento. Su relevancia radica en que aplica entrenamiento listwise (1 ejemplo positivo y 15 negativos por muestra) sobre datos japoneses de QA y Wikipedia, una técnica que suele mejorar la calidad del ranking frente al entrenamiento por pares.

El modelo se publica bajo licencia Apache-2.0, aunque los datos de entrenamiento derivan de fuentes con licencia CC BY-SA 4.0, lo que introduce ciertas consideraciones de atribución. Es un modelo de nicho, orientado a pipelines de búsqueda en japonés, no a uso general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer, base cl-nagoya/ruri-v3-reranker-310m) |
| Parametros totales | 315.203.329 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar de transformers, no confirmado por el autor) |
| Idiomas soportados | japones (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de tipo ModernBERT, heredado del checkpoint cl-nagoya/ruri-v3-reranker-310m (revision 2c23c61a90583f0348880a2ffb2d7fd29e2d14f1). La model card confirma que se verificaron las claves y formas de todos los tensores y la configuración contra el modelo base, de modo que la estructura es idéntica: un cabezal de clasificación de relevancia sobre el encoder, sin capacidad de generación de texto.

El entrenamiento consistió en un fine-tuning listwise con 1 ejemplo positivo y 15 negativos por muestra, durante 1 época, con tasa de aprendizaje 1e-5, batch efectivo de 16, warmup de 0,05 y semilla 42. Los datos provienen de JEMHopQA (train), NIILC QA (dev), JSQuAD/JGLUE (train v1.3) y auto-wiki-qa (train), todos bajo CC BY-SA 4.0, junto con los chunks de Wikipedia distribuidos en bumbuboon/llm-course-final-2026. Los positivos y negativos se construyeron de forma mecánica (correspondencia de respuestas, alineación a chunks, extracción con semilla fija), sin anotación humana. La variante "C1 v3" está dedicada al hueco de complemento HOP de h_full, usando composición mecánica de dos saltos sobre auto-wiki-qa con un primer salto inferior al 15 %, y excluyendo artículos del conjunto de desarrollo de puente.

## Capacidades

- Puntuación de relevancia consulta-documento para reranking en japonés.
- Entrenamiento listwise que permite comparar directamente un positivo frente a múltiples negativos.
- Manejo de consultas de múltiples saltos (multi-hop), gracias a los datos de JEMHopQA y a la composición de dos saltos de auto-wiki-qa.
- Especialización en preguntas y respuestas sobre Wikipedia en japonés.
- No soporta generación de texto, tool calling, agentes, visión ni audio.
- Monolingüe: únicamente japonés.

## Casos de uso

- Reranking en buscadores corporativos en japonés: tras una primera fase de recuperación (BM25 o embeddings), el modelo reordena los candidatos por relevancia para mejorar la precisión de los resultados mostrados al usuario.
- Sistemas RAG (generación aumentada por recuperación) en japonés: se usa como segunda etapa de filtrado de chunks de Wikipedia o documentación interna antes de pasarlos al LLM generador, reduciendo el ruido en el contexto.
- Preguntas multi-hop sobre conocimiento enciclopédico: el modelo está entrenado con pares de dos saltos, por lo que puede puntuar documentos que requieren razonamiento encadenado para responder.
- Búsqueda en bases de conocimiento de atención al cliente: reordenar artículos de ayuda en japonés ante consultas de usuarios antes de mostrar resultados.
- Evaluación de pipelines de recuperación: como componente de referencia para medir la mejora de un sistema de búsqueda frente a baselines.
- Filtrado de candidatos en motores de búsqueda verticales en japonés (noticias, documentación técnica, catálogos) donde el volumen de documentos exige una segunda fase de ranking precisa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,3 GB (315 M parámetros × 4 bytes), coherente con el tamaño del repo (1,3 GB).
- En fp16/bf16: aproximadamente 0,65 GB; en cuantización de 8 bits: unos 0,35 GB.
- Cabe holgadamente en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en CPU para volúmenes moderados.
- GPU recomendadas para alto throughput: A100, H100 o L4 para servir lotes grandes; para uso individual basta una GPU consumer.
- Opciones de despliegue: transformers (AutoModelForSequenceClassification), vLLM con soporte de reranking, TGI, o exportación a ONNX; no se confirma soporte de llama.cpp/Ollama al ser un modelo de clasificación, no generativo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| ruri-v3-reranker-310m-llm2026-c1v3 | 315 M | no disponible | ja | Apache-2.0 | Fine-tuning listwise del base |
| cl-nagoya/ruri-v3-reranker-310m (base) | ~310 M | no disponible | ja | Apache-2.0 | Modelo original sin el fine-tuning del curso |
| bge-reranker-v2-m3 | ~568 M | no disponible | multilingue | MIT | Reranker multilingüe de BAAI, alternativa generalista |
| jina-reranker-v2-base-multilingual | ~278 M | no disponible | multilingue | CC BY-NC 4.0 | Alternativa multilingüe con licencia no comercial |

La comparación con bge-reranker-v2-m3 y jina-reranker-v2-base-multilingual se ofrece como referencia de categoría; no se dispone de datos de rendimiento comparativo publicados para este modelo concreto.

## Limitaciones y advertencias

- No es un modelo generativo: la model card advierte explícitamente que no debe usarse para generar respuestas.
- Monolingüe en japonés; su rendimiento fuera de ese idioma no está evaluado y probablemente sea deficiente.
- Entrenado sobre datos derivados de fuentes CC BY-SA 4.0 (JEMHopQA, NIILC QA, JSQuAD/JGLUE, auto-wiki-qa, chunks de Wikipedia); aunque el modelo se publica como Apache-2.0, conviene revisar las obligaciones de atribución de los datos subyacentes en uso comercial.
- Fine-tuning de una sola época sobre un conjunto de datos de curso; puede presentar sobreajuste a los dominios de entrenamiento (Wikipedia y QA enciclopédico) y menor generalización a otros dominios.
- Los positivos y negativos se construyeron de forma mecánica sin anotación humana, lo que puede introducir ruido en las etiquetas.
- Riesgo de sesgos heredados de Wikipedia y de los datasets de QA japoneses.
- No se dispone de datos de benchmarks ni de evaluación independiente, por lo que no se puede garantizar su superioridad frente al modelo base.
- Descargas muy bajas (451) y ausencia de likes: modelo de nicho con poca validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nippipipi/ruri-v3-reranker-310m-llm2026-c1v3
- Modelo base: https://huggingface.co/cl-nagoya/ruri-v3-reranker-310m
- JEMHopQA: https://github.com/aiishii/JEMHopQA
- NIILC QA: https://github.com/mynlp/niilc-qa
- JSQuAD / JGLUE: https://github.com/yahoojapan/JGLUE
- auto-wiki-qa: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa
- Chunks de Wikipedia del curso: https://huggingface.co/datasets/bumbuboon/llm-course-final-2026
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
