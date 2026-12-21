# rish-madan/bart-large-cnn

## Resumen

`rish-madan/bart-large-cnn` es una réplica del checkpoint `facebook/bart-large-cnn`: un modelo BART grande (encoder-decoder transformer seq2seq) preentrenado en inglés y afinado sobre el corpus CNN/DailyMail para resumen extractivo-abstravo de noticias. El modelo original fue presentado por Lewis et al. en el paper "BART: Denoising Sequence-to-Sequence Pre-training for Natural Language Generation, Translation, and Comprehension" (arXiv:1910.13461) y liberado por el equipo de fairseq; la model card de este repositorio procede de la plantilla de Hugging Face.

Con 406.290.432 parámetros, BART-large combina un encoder bidireccional tipo BERT y un decoder autorregresivo tipo GPT, preentrenado mediante corrupción de texto y reconstrucción. Al estar afinado sobre pares texto-resumen de CNN/DailyMail, es un referente clásico para tareas de summarization en inglés, con métricas ROUGE publicadas en la propia model card.

Es relevante ahora como baseline ligero y desplegable en hardware modesto para pipelines de resumen de noticias, actas o documentación en inglés, y como punto de comparación frente a modelos generativos más grandes (LLM decoder-only) en tareas de summarization.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BART (transformer encoder-decoder seq2seq, encoder bidireccional + decoder autorregresivo) |
| Parametros totales | 406.290.432 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (BART-large trabaja tipicamente con posiciones absolutas hasta 1024 tokens) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | en (ingles) |
| Licencia | mit |
| Formato de pesos | safetensors, pytorch, tf, jax, rust |

## Arquitectura y entrenamiento

BART es un transformer encoder-decoder seq2seq. El encoder es bidireccional (estilo BERT) y el decoder es autorregresivo (estilo GPT). El preentrenamiento consiste en corromper el texto de entrada con una función de ruido arbitraria (masking, permutación, borrado, rotaciones) y entrenar al modelo para reconstruir el texto original. Esta formulación hace que BART sea especialmente eficaz cuando se afina para generación de texto (resumen, traducción) y también funciona bien en tareas de comprensión (clasificación, question answering).

Este checkpoint concreto ha sido afinado sobre CNN/DailyMail, un conjunto de pares texto-resumen de noticias en inglés. La model card no detalla el número exacto de tokens de entrenamiento ni si se aplicaron técnicas de RLHF o DPO; el autor original del checkpoint es el equipo de fairseq y la model card ha sido redactada por el equipo de Hugging Face. No se documentan innovaciones técnicas adicionales más allá del propio esquema de preentrenamiento denoising de BART.

## Capacidades

- Generación de resúmenes en inglés (tarea principal para la que está afinado).
- Comprensión de texto en inglés: clasificación, question answering (según la model card, BART funciona bien en tareas de comprensión tras fine-tuning).
- Generación de texto condicionada a una entrada (seq2seq).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés (etiqueta `en`).
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Resumen automático de noticias en inglés: el modelo está afinado específicamente sobre CNN/DailyMail, por lo que produce resúmenes coherentes de artículos periodísticos con la API `pipeline("summarization")`.
- Resumen de actas o informes internos en inglés: útil en pipelines batch donde se requiere un modelo ligero (406 M parámetros) que quepa en GPU de consumo.
- Preprocesado para sistemas RAG: comprimir documentos largos en inglés antes de indexarlos o pasarlos a un LLM mayor, reduciendo coste de contexto.
- Generación de titulares y sumarios cortos: configurando `max_length` y `min_length` en el pipeline se obtienen resúmenes de longitud controlada.
- Baseline de evaluación en investigación: referencia clásica para comparar nuevos modelos de summarization en inglés frente a ROUGE publicados.
- Servicio de resumen en producción con latencia baja: al ser un modelo de 406 M parámetros, la inferencia en GPU consumer es rápida y el despliegue con Transformers o TGI es directo.
- Etiquetado y curación de datasets: generar resúmenes de referencia para conjuntos de noticias en inglés antes de revisión humana.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (model-index), evaluados sobre `cnn_dailymail` versión 3.0.0, split `train`. Las métricas figuran con `verified: false` en los metadatos del Hub y `verified: true` en la model card; se reproducen tal cual.

| Metrica | Valor |
|---|---|
| ROUGE-1 | 42.9486 |
| ROUGE-2 | 20.8149 |
| ROUGE-L | 30.6186 |
| ROUGE-LSUM | 40.0376 |
| loss | 2.529000997543335 |
| gen_len | 78.5866 |

No se han publicado en la información disponible resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) para este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 1,6 GB solo para pesos (406 M parámetros × 4 bytes), más overhead de activaciones; en fp16/bf16 aproximadamente 0,8 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para fp16; RTX 3060, RTX 4090, A100 o H100 son suficientes y sobradas para este tamaño.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna con 4 GB o más de VRAM (incluidas GTX 1650, RTX 3050, RTX 4060, etc.).
- Opciones de despliegue: Hugging Face `transformers` (pipeline `summarization`), Text Generation Inference (TGI), ONNX Runtime, y exportación a otros runtimes (el repo incluye pesos en pytorch, tf, jax, rust y safetensors).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ROUGE en CNN/DailyMail | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rish-madan/bart-large-cnn (este) | 406.290.432 | no disponible | ROUGE-1 42,95 / ROUGE-2 20,81 / ROUGE-L 30,62 / ROUGE-LSUM 40,04 | MIT | Hugging Face |
| facebook/bart-large-cnn | 406 M (mismo checkpoint base) | no disponible | mismas metricas declaradas | MIT | Hugging Face |
| facebook/bart-base-cnn | ~139 M | no disponible | no disponible en la informacion | MIT | Hugging Face |
| google/pegasus-large-cnn_dailymail | ~568 M | no disponible | no disponible en la informacion | Apache-2.0 (segun el repo original) | Hugging Face |

Nota: la comparativa se limita a modelos de la misma familia o tarea (summarization en inglés sobre CNN/DailyMail). No se dispone de métricas verificadas de los modelos alternativos en la información proporcionada, por lo que no se incluyen cifras comparativas.

## Limitaciones y advertencias

- Sesgos: al estar entrenado sobre noticias en inglés (CNN/DailyMail), puede heredar sesgos de ese corpus (temas, entidades, estilo periodístico estadounidense).
- Riesgo de alucinación: como todo modelo generativo seq2seq, puede producir detalles no presentes en el texto fuente; conviene revisión humana en aplicaciones sensibles.
- Limitaciones de contexto: la información disponible no especifica la longitud máxima de entrada; BART-large está diseñado para entradas relativamente cortas (del orden de 1024 tokens en su configuración original), por lo que documentos muy largos requieren truncado o segmentación.
- Limitaciones de idioma: solo inglés; no debe usarse para resumir textos en castellano u otros idiomas.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial, con la obligación de mantener el aviso de copyright y la licencia.
- Caveats para producción: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere que no es un checkpoint ampliamente validado; conviene contrastar con el original `facebook/bart-large-cnn` antes de desplegarlo. La model card indica que el equipo original no escribió una model card propia y que la de Hugging Face es una plantilla.
- Fecha de creación/actualización del repo: 2026-12-20 (según metadatos del Hub); revisar la procedencia del checkpoint antes de usarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/rish-madan/bart-large-cnn
- Paper BART (arXiv:1910.13461): https://arxiv.org/abs/1910.13461
- Repositorio fairseq con ejemplos BART: https://github.com/pytorch/fairseq/tree/master/examples/bart
- Dataset CNN/DailyMail: https://huggingface.co/datasets/cnn_dailymail
- Documentación de pipelines de Transformers: https://huggingface.co/transformers/main_classes/pipelines.html
