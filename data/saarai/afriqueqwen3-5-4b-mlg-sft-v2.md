# SaarAI/AfriqueQwen3.5-4B-mlg-sft-v2

## Resumen

AfriqueQwen3.5-4B-mlg-sft-v2 es un ajuste fino supervisado de parámetros completos (full fine-tuning) del modelo McGill-NLP/AfriqueQwen3.5-4B-50Langs-Instruct-v1, desarrollado por SaarAI para mejorar el rendimiento en malgache (mg). Se basa en la familia Qwen3.5, con aproximadamente 4.539 millones de parámetros (4,54 mil millones) y un enfoque multimodal de tipo image-text-to-text según las etiquetas del repositorio, aunque el pipeline declarado es text-generation.

El modelo resuelve el problema de la baja cobertura del malgache en modelos multilingües de gran escala: parte de un modelo ya instruido en 50 idiomas y lo especializa mediante SFT con un corpus extenso de tareas en malgache (traducción, pregunta-respuesta, seguimiento de instrucciones, continuación de texto y conversación multi-turno). Es relevante porque demuestra mejoras medibles en benchmarks específicos del malgache (Belebele, SIB, Global MMLU) respecto tanto al modelo base como a la versión v1 de la misma serie.

Esta v2 se entrenó desde el modelo base (no desde v1) con los mismos hiperparámetros que v1, cambiando únicamente los datos: añade conversaciones multi-turno del dataset SaarAI/malagasy-multiturn-conversations. Los pesos publicados corresponden al checkpoint de menor eval loss (paso 35.000, época 1,92), descartando los pesos posteriores por sobreajuste.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5), ajuste fino completo |
| Parámetros totales | 4.539.265.536 (4,54 mil millones) |
| Parámetros activos | no disponible (no es MoE según la información) |
| Longitud de contexto | no disponible (cutoff de entrenamiento: 4096 tokens) |
| Tipos de cuantización | no disponible (pesos en bf16 puro) |
| Idiomas soportados | malgache (mg), inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer de la familia Qwen3.5 con aproximadamente 4,54 mil millones de parámetros, ajustado mediante full fine-tuning sobre el modelo McGill-NLP/AfriqueQwen3.5-4B-50Langs-Instruct-v1. El entrenamiento se realizó con LLaMA-Factory sobre 1 GPU H100 de 80 GB, con pesos en bf16 puro, AdamW de 8 bits, kernels Liger y sin DeepSpeed. Se usó la plantilla qwen3_5_nothink (razonamiento desactivado), longitud de corte de 4096 tokens y batches agrupados por longitud.

Los datos de entrenamiento suman 582.677 filas de entrenamiento y 2.952 de validación. Incluye el dataset completo SaarAI/mlg-post-training (576.271 filas de entrenamiento, 2.000 de validación), con tareas de traducción en<->mlg (~223k filas), pregunta-respuesta, seguimiento de instrucciones, continuación de texto y chat. La novedad de v2 son las 6.406 conversaciones de entrenamiento y 952 de validación de SaarAI/malagasy-multiturn-conversations (1,1% de las filas), fundamentadas en corpus malgache, texto web, GSM8K, bitext, SciQ y Wikipedia. Las conversaciones multi-turno no se filtraron por calidad, solo por estructura. El entrenamiento se programó para 3 épocas (54.627 pasos) con learning rate 1e-5 (coseno, 3% warmup) y batch efectivo de 32, durante 25,3 horas en total. Se conservó el checkpoint del paso 35.000 (época 1,92) con eval loss de 0,9254; los pesos posteriores mostraban sobreajuste (eval loss 0,9400 al final) y no se publicaron.

## Capacidades

- Generación de texto y conversación multi-turno en malgache e inglés.
- Traducción bidireccional inglés-malgache (tarea con mayor volumen en el corpus de entrenamiento).
- Pregunta-respuesta (question answering) sobre contexto.
- Seguimiento de instrucciones (instruction following).
- Continuación de texto.
- Razonamiento matemático básico (incluye datos de GSM8K en el entrenamiento multi-turno).
- Razonamiento de sentido común y conocimiento general en malgache (evaluado con Global MMLU y PIQA).
- Plantilla de chat con razonamiento desactivado (qwen3_5_nothink).
- No se documenta soporte de tool calling ni function calling en la información disponible.
- No se documenta explícitamente capacidad de agentes o multi-step reasoning más allá del diálogo multi-turno.
- Etiquetas del repositorio sugieren entrada image-text-to-text, pero no se detalla la capacidad de visión en la model card.

## Casos de uso

- Traducción inglés-malgache en producción: el modelo se entrenó con aproximadamente 223k pares de traducción y obtiene 15,4 BLEU y 50,8 chrF en NTREX eng->mlg, por lo que es adecuado para pipelines de localización de contenido hacia malgache.
- Atención al cliente en malgache: puede gestionar conversaciones multi-turno gracias a los datos de diálogo añadidos en v2, aunque la ventana de contexto de entrenamiento es de 4096 tokens.
- Asistente educativo en malgache: responde preguntas de conocimiento general y ciencia (entrenado con SciQ y evaluado en Global MMLU malgache con 48,7 de accuracy), útil para plataformas de aprendizaje.
- Generación de contenido y continuación de texto en malgache: para redacción asistida, resúmenes o completado de documentos a partir de corpus y texto web malgache.
- Investigación en procesamiento de lenguas de bajos recursos: como punto de partida o referencia para experimentos de SFT en malgache, dado que la serie documenta pérdidas de evaluación y comparativas con el modelo base.
- Moderación y clasificación de texto malgache vía prompting: el modelo puede formularse como clasificador zero-shot o few-shot aprovechando su comprensión del idioma.
- Evaluación comparativa de modelos multilingües: sirve como baseline especializado en malgache para medir mejoras de futuros ajustes.

## Benchmarks y rendimiento

Resultados de tareas malgache con lm-eval 0.4.13 (plantilla de chat, razonamiento desactivado, máximo 512 tokens nuevos, semilla 42). `base` es el modelo McGill-NLP/AfriqueQwen3.5-4B-50Langs-Instruct-v1 y `v1` es AfriqueQwen3.5-4B-mlg-sft-v1.

| Tarea | Métrica | Ítems | base | v1 | v2 |
|---|---|---:|---:|---:|---:|
| belebele_plt_prompt_1 | acc | 900 | 48,2 | 74,3 | 76,8 |
| sib_plt_prompt_1 | acc | 204 | 77,5 | 77,0 | 85,3 |
| global_mmlu_full_mg | acc | 14.042 | 31,9 | 46,9 | 48,7 |
| global_mmlu_full_mg_stem | acc | 3.153 | 24,2 | 43,9 | 47,4 |
| global_mmlu_full_mg_humanities | acc | 4.705 | 33,1 | 41,1 | 42,1 |
| global_mmlu_full_mg_social_sciences | acc | 3.077 | 34,3 | 52,0 | 53,8 |
| global_mmlu_full_mg_other | acc | 3.107 | 35,3 | 53,8 | 55,2 |
| global_piqa_parallel_cloze_plt_latn | acc | 103 | 33,0 | 32,0 | 33,0 |
| global_piqa_nonparallel_cloze_plt_latn | acc | 100 | 56,0 | 56,0 | 53,0 |
| ntrex_eng_Latn-mlg_Latn_prompt_1 | BLEU | 1.997 | 13,7 | 15,5 | 15,4 |
| ntrex_eng_Latn-mlg_Latn_prompt_1 | chrF | 1.997 | 49,0 | 50,6 | 50,8 |

Pérdidas de entrenamiento y evaluación: eval loss de los pesos publicados (paso 35.000, 2.952 filas de validación) = 0,9254; eval loss en el último paso (54.627, no publicado) = 0,9400; train loss medio de los primeros 500 pasos = 1,359; train loss medio de los pasos 34.501-35.000 = 0,821; train loss medio de las 3 épocas = 0,8626.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 9-10 GB solo para pesos (4,54 mil millones de parámetros x 2 bytes), más overhead de activaciones y caché KV.
- En cuantización de 8 bits: alrededor de 4,5-5,5 GB de pesos; en 4 bits: alrededor de 2,5-3 GB (estimaciones a partir del número de parámetros; no confirmadas en la model card).
- GPU recomendadas: H100 80 GB o A100 40/80 GB para entrenamiento o inferencia de alta concurrencia; RTX 4090 (24 GB) o RTX 3090 (24 GB) suficientes para inferencia en bf16 de una sola instancia.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 (16 GB) y posiblemente en GPUs de 12 GB con cuantización de 4-8 bits.
- Opciones de despliegue: transformers (librería declarada), llama.cpp/Ollama y vLLM/TGI de forma previsible dado el formato safetensors y la arquitectura Qwen3.5, aunque no se documentan explícitamente en la model card.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Rendimiento malgache |
|---|---|---|---|---|---|
| AfriqueQwen3.5-4B-mlg-sft-v2 (este) | 4,54 mil M | no disponible (entrenamiento 4096) | mg, en | CC-BY-4.0 | Global MMLU mg 48,7; Belebele 76,8; SIB 85,3 |
| AfriqueQwen3.5-4B-mlg-sft-v1 | 4,54 mil M (estimado) | no disponible | mg, en | no disponible | Global MMLU mg 46,9; Belebele 74,3; SIB 77,0 |
| McGill-NLP/AfriqueQwen3.5-4B-50Langs-Instruct-v1 | 4,54 mil M | no disponible | 50 idiomas | no disponible | Global MMLU mg 31,9; Belebele 48,2; SIB 77,5 |

No se dispone de datos de otros modelos comparables de tamaño similar especializados en malgache en la información proporcionada.

## Limitaciones y advertencias

- Riesgo de sobreajuste: los pesos publicados corresponden a la época 1,92; las épocas posteriores mostraron eval loss creciente y no se publicaron.
- Las conversaciones multi-turno no se filtraron por calidad: incluyen diálogos no aceptados por el juez del dataset y turnos truncados, lo que puede degradar la calidad de respuesta en algunos casos.
- Las licencias de los datasets de origen no se filtraron (uso de investigación); es necesario verificar las licencias de las fuentes antes de cualquier uso comercial.
- Sesgos conocidos: no documentados explícitamente, pero al entrenarse sobre corpus web y de Wikipedia malgache puede heredar sesgos de esas fuentes.
- Riesgo de alucinación: inherente a los modelos generativos; el modelo puede producir información incorrecta, especialmente fuera de los dominios cubiertos por el entrenamiento.
- Limitaciones de idioma: solo se declaran malgache e inglés; el rendimiento en otros idiomas no está garantizado.
- Limitación de contexto: el entrenamiento usó 4096 tokens de corte; no se documenta una ventana de contexto mayor.
- La licencia CC-BY-4.0 permite uso comercial con atribución, pero las restricciones de las fuentes de datos pueden imponer condiciones adicionales.
- Capacidad multimodal (image-text-to-text) sugerida por las etiquetas pero no detallada ni validada en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SaarAI/AfriqueQwen3.5-4B-mlg-sft-v2
- Modelo base: https://huggingface.co/McGill-NLP/AfriqueQwen3.5-4B-50Langs-Instruct-v1
- Versión anterior v1: https://huggingface.co/SaarAI/AfriqueQwen3.5-4B-mlg-sft-v1
- Dataset de conversaciones multi-turno: https://huggingface.co/datasets/SaarAI/malagasy-multiturn-conversations
- Dataset principal de post-entrenamiento: SaarAI/mlg-post-training (referenciado en la model card)
- LLaMA-Factory (herramienta de entrenamiento): https://github.com/hiyouga/LLaMA-Factory
