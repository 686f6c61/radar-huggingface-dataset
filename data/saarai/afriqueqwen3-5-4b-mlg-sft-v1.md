# SaarAI/AfriqueQwen3.5-4B-mlg-sft-v1

## Resumen

AfriqueQwen3.5-4B-mlg-sft-v1 es un ajuste fino supervisado (SFT) de parámetros completos del modelo McGill-NLP/AfriqueQwen3.5-4B-50Langs-Instruct-v1, orientado a mejorar el rendimiento en malgache (mg). Lo desarrolla SaarAI y forma parte de una serie de adaptaciones a lenguas africanas que incluye modelos equivalentes para kinyarwanda, amárico y zulú. El modelo resuelve el problema de la baja calidad de los LLM generalistas en malgache, una lengua con recursos limitados y escasa representación en corpus de preentrenamiento.

Se trata de un transformer denso de 4.539 millones de parámetros (aproximadamente 4,5B), construido sobre la familia Qwen3.5, con soporte multimodal de entrada imagen-texto según los tags del repositorio, aunque el pipeline declarado es text-generation. El ajuste se realizó con LLaMA-Factory sobre 576.271 filas de entrenamiento del dataset SaarAI/mlg-post-training, cubriendo tareas de traducción, QA, instrucciones, resumen, generación y clasificación.

Es relevante ahora porque demuestra que un ajuste fino completo con un presupuesto de cómputo moderado (24,6 horas en una sola H100 80GB) puede producir mejoras sustanciales en tareas de comprensión y traducción en malgache: +26,1 puntos en Belebele y +15,1 en Global MMLU respecto al modelo base, con licencia CC-BY-4.0 que permite uso comercial con atribución.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.5) |
| Parámetros totales | 4.539.265.536 |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | 4096 tokens (longitud de corte en entrenamiento); contexto nativo del base no disponible |
| Tipos de cuantización | no disponible (pesos en bf16; compatible con cuantización estándar de transformers) |
| Idiomas soportados | malgache (mg), inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer denso de la familia Qwen3.5, con 4.539 millones de parámetros, ajustado mediante fine-tuning completo (no LoRA) sobre el checkpoint instructivo McGill-NLP/AfriqueQwen3.5-4B-50Langs-Instruct-v1. El entrenamiento se ejecutó en una única GPU H100 de 80GB, con pesos en bf16 puro, AdamW de 8 bits y kernels Liger, sin DeepSpeed. Se usó la plantilla `qwen3_5_nothink`, longitud de corte de 4096 tokens y batches agrupados por longitud, con learning rate de 1e-5, scheduler coseno sobre 3 épocas, 3% de warmup y batch efectivo de 32 (16 x 2 de acumulación de gradiente).

El dataset de entrenamiento fue SaarAI/mlg-post-training completo: 576.271 filas de entrenamiento procedentes de 6 ficheros y 2.000 filas de validación. Las tareas dominantes son traducción en<->mlg (unas 223.000 filas), question answering, seguimiento de instrucciones, continuación de texto y chat; en menor proporción incluye generación de títulos, artículos y poemas, resumen, chat de código, diálogo, simplificación de texto, enlace de eventos, identificación de paráfrasis, razonamiento matemático, clasificación de sentimiento y tópico, POS tagging y NER. No se filtraron las licencias de las fuentes (uso de investigación).

El run estaba programado para 54.027 pasos (18.009 por época), pero se subió el checkpoint con menor eval loss, el paso 35.000 (época 1,94). La eval loss subió al inicio de la tercera época y se mantuvo plana mientras la train loss seguía bajando, señal de sobreajuste; por eso no se publicaron los pesos finales. La eval loss del checkpoint subido es 0,8970 frente a 0,9183 en el último paso.

## Capacidades

- Generación de texto conversacional en malgache e inglés, con plantilla de chat y modo de pensamiento desactivado (`qwen3_5_nothink`).
- Traducción bidireccional inglés<->malgache, con mejoras medibles en BLEU y chrF sobre el modelo base.
- Question answering y comprensión lectora (Belebele, SIB, Global MMLU).
- Seguimiento de instrucciones y diálogo multi-turno.
- Resumen, simplificación de texto y generación de artículos, poemas y títulos.
- Razonamiento matemático básico (entrenado con datos de math reasoning del dataset).
- Clasificación de sentimiento y tópico, POS tagging y reconocimiento de entidades nombradas.
- Chat de código (tarea incluida en el dataset de entrenamiento, sin benchmarks publicados).
- Entrada imagen-texto según los tags del repositorio; no se documenta el alcance real de la capacidad visual.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no documentadas específicamente.

## Casos de uso

- Traducción automática inglés-malgache en producción: el modelo mejora el BLEU de 20,7 a 24,7 en mlg->eng y de 13,7 a 15,5 en eng->mlg sobre NTREX, lo que lo hace adecuado para pipelines de localización de contenido hacia malgache con revisión humana.
- Atención al cliente en malgache: puede gestionar conversaciones multi-turno con contexto de hasta 4096 tokens, suficiente para historiales de soporte típicos, y responde tanto en malgache como en inglés.
- Comprensión lectora y QA documental: con 46,9 de accuracy en Global MMLU y 74,3 en Belebele, sirve para construir sistemas de extracción de respuestas sobre documentos en malgache.
- Generación de contenido editorial: el entrenamiento incluye tareas de generación de artículos, poemas y títulos, útil para medios o plataformas que publiquen en malgache.
- Análisis de sentimiento y clasificación de tópicos: para monitorización de redes sociales o encuestas en malgache, aprovechando las tareas de clasificación del dataset.
- Etiquetado lingüístico (POS tagging y NER): como componente en pipelines de procesamiento del lenguaje natural para malgache, por ejemplo para anonimización o indexación.
- Resumen y simplificación de textos: para adaptar documentación administrativa o técnica a un registro más accesible en malgache.
- Asistente educativo bilingüe: combinando QA, razonamiento matemático básico y explicaciones en malgache e inglés para entornos de aprendizaje.

## Benchmarks y rendimiento

Resultados de lm-eval 0.4.13 sobre tareas en malgache, plantilla de chat, pensamiento desactivado, máximo 512 tokens nuevos, semilla 42. Las tareas AfroBench usan solo el prompt 1.

| Tarea | Métrica | Ítems | Base | Este modelo | Diferencia |
|---|---|---:|---:|---:|---:|
| belebele_plt_prompt_1 | acc | 900 | 48,2 | 74,3 | +26,1 |
| sib_plt_prompt_1 | acc | 204 | 77,5 | 77,0 | -0,5 |
| global_mmlu_full_mg | acc | 14.042 | 31,9 | 46,9 | +15,1 |
| global_mmlu_full_mg_stem | acc | 3.153 | 24,2 | 43,9 | +19,7 |
| global_mmlu_full_mg_humanities | acc | 4.705 | 33,1 | 41,1 | +7,9 |
| global_mmlu_full_mg_social_sciences | acc | 3.077 | 34,3 | 52,0 | +17,7 |
| global_mmlu_full_mg_other | acc | 3.107 | 35,3 | 53,8 | +18,6 |
| global_piqa_parallel_cloze_plt_latn | acc | 103 | 33,0 | 32,0 | -1,0 |
| global_piqa_nonparallel_cloze_plt_latn | acc | 100 | 56,0 | 56,0 | 0,0 |
| ntrex_eng_Latn-mlg_Latn_prompt_1 | BLEU | 1.997 | 13,7 | 15,5 | +1,8 |
| ntrex_eng_Latn-mlg_Latn_prompt_1 | chrF | 1.997 | 49,0 | 50,6 | +1,6 |
| ntrex_mlg_Latn-eng_Latn_prompt_1 | BLEU | 1.997 | 20,7 | 24,7 | +4,0 |
| ntrex_mlg_Latn-eng_Latn_prompt_1 | chrF | 1.997 | 47,4 | 51,2 | +3,7 |

Media de accuracy sobre 5 tareas (Belebele, SIB, Global MMLU completo y los dos conjuntos Global PIQA): base 49,3, este modelo 57,3, una mejora de 7,9 puntos. Solo se ejecutó el prompt 1 en las tareas AfroBench, por lo que los números no son comparables con el leaderboard de AfroBench, que promedia varios prompts. No se ejecutó FLORES por estar el dataset restringido en Hugging Face. Los modelos kinyarwanda, amárico y zulú de la serie se evaluaron con otro conjunto de tareas, por lo que sus medias no son comparables.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 9-10 GB en bf16 (4,54B parámetros); unos 5-6 GB en cuantización de 8 bits; unos 3 GB en 4 bits (estimación estándar, no publicada por el autor).
- GPU recomendadas: H100 80GB o A100 80GB para entrenamiento o inferencia en bf16 sin cuantizar con contexto completo; A100 40GB y L40S también suficientes para inferencia.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) o RTX 3090 (24 GB) en bf16; en RTX 4060 Ti 16GB o inferiores requiere cuantización de 8 o 4 bits.
- Opciones de despliegue: transformers (librería declarada), vLLM, TGI, llama.cpp y Ollama mediante conversión a GGUF; LLaMA-Factory para reentrenamiento o ajuste adicional.
- Latencia y throughput: no disponibles; el autor solo reporta 24,6 horas para el entrenamiento completo de 3 épocas en una H100 80GB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| AfriqueQwen3.5-4B-mlg-sft-v1 | 4,54B | 4096 (entrenamiento) | mg, en | CC-BY-4.0 | Ajuste específico para malgache; +7,9 puntos de media sobre su base |
| McGill-NLP/AfriqueQwen3.5-4B-50Langs-Instruct-v1 | ~4,5B | no disponible | 50 lenguas africanas + en | no disponible en la información | Modelo base; peor en malgache (media 49,3 frente a 57,3) |
| SaarAI/AfriqueQwen3.5-4B-kin-sft-v3 | ~4,5B | 4096 (entrenamiento) | ki, en | no disponible en la información | Mismo pipeline para kinyarwanda; evaluación con otro conjunto de tareas, no comparable |
| SaarAI/AfriqueQwen3.5-4B-amh-sft (serie) | ~4,5B | 4096 (entrenamiento) | am, en | no disponible en la información | Mismo pipeline para amárico; no comparable directamente |

No se dispone de datos de benchmarks de modelos alternativos de tamaño similar específicos para malgache en la información proporcionada, por lo que la comparación cuantitativa se limita al modelo base.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al entrenarse sobre datos de fuentes no filtradas por licencia, puede heredar sesgos de esos corpus.
- Riesgo de alucinación: presente como en cualquier LLM de 4,5B; la eval loss de 0,8970 no garantiza fidelidad factual en producción.
- Limitaciones de contexto: el entrenamiento usó una longitud de corte de 4096 tokens; no se documenta el contexto nativo del modelo base ni el rendimiento más allá de esa longitud.
- Limitaciones de idioma: solo se declaran malgache e inglés; no hay evaluación de otras lenguas, aunque el base cubre 50 lenguas africanas.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial con atribución, pero el autor advierte que las licencias de las fuentes del dataset no se filtraron (uso de investigación) y recomienda verificar las licencias de los datasets de origen antes de cualquier uso comercial.
- Sobreajuste: los pesos publicados corresponden al paso 35.000 (época 1,94); la eval loss empeoró en la época 3, por lo que no deben usarse checkpoints posteriores.
- Solapamiento de benchmarks no verificado: el dataset de entrenamiento incluye sib200 (681 filas) y aya_PIQA_T (9.920 filas), lo que puede inflar los resultados en SIB y PIQA.
- Comparabilidad limitada: las tareas AfroBench se evaluaron solo con el prompt 1, por lo que los resultados no son comparables con el leaderboard oficial.
- Capacidad multimodal incierta: aunque los tags indican image-text-to-text, no se documenta el alcance ni la calidad de la entrada visual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SaarAI/AfriqueQwen3.5-4B-mlg-sft-v1
- Modelo base: https://huggingface.co/McGill-NLP/AfriqueQwen3.5-4B-50Langs-Instruct-v1
- Modelo de la serie para kinyarwanda: https://huggingface.co/SaarAI/AfriqueQwen3.5-4B-kin-sft-v3
- LLaMA-Factory (herramienta de entrenamiento): https://github.com/hiyouga/LLaMA-Factory
- Dataset de post-entrenamiento: SaarAI/mlg-post-training (referenciado en la model card; no se proporciona URL directa)
- lm-evaluation-harness (versión 0.4.13 usada en la evaluación): no se proporciona URL en la información disponible
