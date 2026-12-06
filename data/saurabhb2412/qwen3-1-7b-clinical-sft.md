# saurabhb2412/qwen3-1.7b-clinical-sft

## Resumen

qwen3-1.7b-clinical-sft es un ajuste fino supervisado (SFT) del modelo Qwen3-1.7B de Alibaba, desarrollado por el usuario independiente saurabhb2412 como artefacto de investigación orientado a conocimiento clínico y farmacológico del contexto indio. Se trata de la tercera etapa de una cadena de ajustes (v1 y v2) cuyo objetivo concreto es inyectar conocimiento de equivalencias entre nombres comerciales y principios activos (brand↔generic) de medicamentos comercializados en India, además de reforzar la respuesta a preguntas de opción múltiple (MCQA) de ámbito médico.

El modelo mantiene la arquitectura transformer decoder-only de Qwen3-1.7B, con aproximadamente 1.720 millones de parámetros, y se distribuye en formato safetensors bajo licencia Apache-2.0. Su relevancia radica en que demuestra un incremento medible de rendimiento en tareas de conocimiento farmacológico (+12,6 puntos en el conjunto indian_drug_mcqa respecto a las versiones anteriores) manteniendo estable el rendimiento en MCQA médica general, lo que lo convierte en un caso de estudio útil sobre inyección de conocimiento de dominio en modelos pequeños.

No obstante, es un artefacto de investigación y no un dispositivo médico: la model card lo declara explícitamente y advierte de que no constituye consejo médico. Está pensado para experimentación, evaluación de pipelines de MCQA clínica y como base para futuras etapas de ajuste, no para despliegue clínico real.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) |
| Parámetros totales | 1.720.050.688 (~1,7B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el entrenamiento usa secuencias empaquetadas de 4096 tokens) |
| Tipos de cuantización | no disponible en la información proporcionada; al ser safetensors en bf16 es convertible a GGUF/AWQ/GPTQ con herramientas estándar |
| Idiomas soportados | no disponible; el entrenamiento incluye datos en inglés e hindi (MedMCQA-Indic), y el modelo base Qwen3 es multilingüe |
| Licencia | Apache-2.0 (con componente de datos CC-BY-NC-4.0 en la mezcla de entrenamiento) |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B, un transformer decoder-only denso con atención por causalidad estándar, y se ajusta mediante SFT con TRL 1.18 (SFTTrainer), learning rate 8e-6 con schedule coseno, una época, secuencias empaquetadas de 4096 tokens, batch efectivo 8×2, precisión bf16 y flash-attn2, sobre una única GPU H200 durante 39 minutos y 56 segundos. No se documenta en la información disponible el uso de RLHF o DPO; el proceso es exclusivamente supervisado.

La etapa 3 de entrenamiento emplea 181.000 filas y 53,9 millones de tokens en 836 pasos partiendo de la versión v2. La mezcla incluye aproximadamente 45.000 preguntas MCQA brand↔generic generadas por plantilla a partir del dataset Indian-Medicine-Dataset (254.000 registros reales de medicamentos indios con marca, composición y fabricante), en ambas direcciones; unas 34.000 preguntas de farmacología de MedMCQA (con sobremuestreo ×2); entre 4.000 y 6.000 preguntas concepto↔fármaco derivadas de tripletas TREATED_BY de BODHI-M; y 120.000 preguntas MCQA generales más 10.000 de informes de laboratorio como replay para evitar olvido catastrófico. La higiene del conjunto de evaluación se cuidó evitando usar texto de preguntas de los conjuntos de test; el conocimiento de marcas proviene de un corpus de productos independiente. La innovación principal es la metodología de inyección de conocimiento de dominio mediante generación de plantillas y replay, más que cambios arquitectónicos.

## Capacidades

- Generación de texto conversacional en formato de asistente clínico.
- Respuesta a preguntas de opción múltiple (MCQA) de ámbito médico y farmacológico, incluyendo farmacología de MedMCQA.
- Conocimiento de equivalencias entre nombres comerciales y principios activos de medicamentos comercializados en India, en ambas direcciones.
- Asociación concepto↔fármaco (tripletas TREATED_BY).
- Generación de resúmenes estructurados de informes de laboratorio con marcado de valores altos y bajos (HIGH/LOW), verificado en comprobación sintética held-out.
- Razonamiento médico básico en inglés e hindi (rendimiento medido en MedMCQA-Indic).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles (modelo de texto).
- Modo thinking explícito: no documentado en la información proporcionada.

## Casos de uso

- Evaluación de pipelines de MCQA clínica: el modelo sirve como referencia para medir la calidad de sistemas de preguntas de opción múltiple médicas, con resultados publicados en indian_drug_mcqa (0,523), Eka_NFI_MCQA (0,480) y MedMCQA-Indic (0,435 en inglés, 0,336 en hindi), lo que permite comparar contra modelos base y ajustes previos.
- Normalización de medicamentos en registros de farmacia: dado un nombre comercial indio, el modelo puede devolver la composición genérica (y viceversa), útil para armonizar catálogos y deduplicar entradas en bases de datos de productos sanitarios.
- Asistencia a la codificación de historiales clínicos: a partir de texto libre con nombres de fármacos, el modelo puede mapear a principios activos para su posterior codificación, aprovechando el conocimiento brand↔generic inyectado.
- Resumen estructurado de informes de laboratorio: el modelo genera resúmenes con marcado HIGH/LOW sobre valores analíticos, adecuado para prototipos de preprocesamiento de informes antes de revisión humana.
- Formación y simulación de preguntas de examen médico: generación y contestación de preguntas de farmacología estilo MedMCQA para plataformas de estudio, dado su entrenamiento específico en ese formato.
- Investigación sobre inyección de conocimiento en modelos pequeños: sirve como caso reproducible de ajuste por etapas con replay, útil para estudiar olvido catastrófico y transferencia de dominio en modelos de ~1,7B parámetros.
- Prototipado de asistentes clínicos multilingües (inglés/hindi): como base para experimentos de conversación sanitaria en el contexto indio, siempre con supervisión y sin uso diagnóstico.

## Benchmarks y rendimiento

Resultados publicados en la model card (parseo codicioso de letra, conjuntos de test completos):

| Conjunto | base | v1 | v2 | este modelo |
|---|---:|---:|---:|---:|
| indian_drug_mcqa | 0,380 | 0,397 | 0,398 | 0,523 |
| Eka_NFI_MCQA | 0,428 | 0,455 | 0,458 | 0,480 |
| MedMCQA-Indic (en) | 0,266 | 0,438 | 0,435 | 0,435 |
| MedMCQA-Indic (hi) | 0,093 | 0,348 | 0,348 | 0,336 |
| MMLU-medical (8 configuraciones) | 0,118–0,531 | 0,467–0,671 | 0,485–0,665 | 0,436–0,664 |

El incremento principal se observa en indian_drug_mcqa (+12,6 puntos frente a v1/v2) y en Eka_NFI_MCQA (+2,5 puntos frente a v1). El rendimiento general en MMLU-medical se mantiene en banda similar, con ligera caída en el extremo superior (0,664 frente a 0,665 de v2). La degradación en MedMCQA-Indic hindi es de −1,2 puntos con respecto a v1/v2.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 3,5 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, unos 5–6 GB para secuencias cortas.
- Cuantización a 8 bits: aproximadamente 1,8–2 GB de pesos; a 4 bits: aproximadamente 1–1,2 GB, lo que permite ejecución en GPUs de consumo.
- GPU recomendadas: H200 (usada en entrenamiento), A100, H100 para despliegue en bf16; RTX 4090, RTX 3090, RTX 4080 o superiores para inferencia cómoda en bf16 o cuantizada.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en bf16, y en 4–6 GB con cuantización de 4 bits.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (etiqueta text-generation-inference presente), endpoints compatibles; conversión a GGUF para llama.cpp u Ollama y a formatos AWQ/GPTQ para vLLM es viable con herramientas estándar, aunque no está documentada en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada; el tiempo de entrenamiento (39m56s en 1×H200 para 836 pasos) no es indicativo de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3-1.7b-clinical-sft (este) | 1,7B | no disponible | SFT clínico indio, brand↔generic | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-1.7B (base) | 1,7B | no disponible en la información | Modelo generalista multilingüe | Apache-2.0 | Hugging Face |
| qwen3-1.7b-eka-clinical-sft-v2 (predecesor) | 1,7B | no disponible | SFT clínico con replay MCQA | Apache-2.0 | Hugging Face |
| MedMCQA-Indic / Eka_NFI_MCQA (referencia de evaluación) | n/a | n/a | Conjuntos de evaluación, no modelos | n/a | Hugging Face |

La comparación directa con otros SLM clínicos de ~1,7B no está disponible en la información proporcionada; los únicos puntos de referencia publicados son las versiones anteriores de la misma cadena y el modelo base Qwen3-1.7B.

## Limitaciones y advertencias

- Artefacto de investigación, no dispositivo médico; no debe usarse para diagnóstico, prescripción ni consejo médico.
- Los resúmenes de laboratorio se generan con plantillas; no son texto clínico real y no constituyen un motor de diagnóstico.
- El conocimiento brand↔generic refleja el catálogo fuente (scrape tipo 1mg, licencia MIT); los nombres comerciales cambian con el tiempo y no se modelan detalles de dosificación.
- No hay datos de entrenamiento de informes de laboratorio en hindi; la degradación en esa combinación no está medida.
- Riesgo de alucinación en nombres de fármacos, composiciones y asociaciones concepto↔fármaco, especialmente con distractores de combinaciones cercanas (el propio autor señala margen de mejora en indian_drug_mcqa, 0,523).
- Ligera degradación en MedMCQA-Indic hindi (−1,2 puntos) y en el extremo superior de MMLU-medical.
- La mezcla de entrenamiento incluye un componente derivado de BODHI-M con licencia CC-BY-NC-4.0 (uso no comercial), lo que puede afectar a la interpretación de la licencia Apache-2.0 del modelo para uso comercial.
- Idiomas soportados no declarados formalmente; el rendimiento fuera de inglés e hindi no está evaluado.
- Sin datos publicados sobre sesgos demográficos, culturales o de género; el dominio es específico del contexto indio.
- No hay información sobre soporte de tool calling, agentes o modo thinking, por lo que no deben asumirse en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/saurabhb2412/qwen3-1.7b-clinical-sft
- Modelo base de la cadena (v2): https://huggingface.co/saurabhb2412/qwen3-1.7b-eka-clinical-sft-v2
- Versión v1: https://huggingface.co/saurabhb2412/qwen3-1.7b-eka-clinical-sft
- Modelo original Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Dataset de entrenamiento principal: https://huggingface.co/datasets/saurabhb2412/eka-clinical-sft-train
- Dataset Indian-Medicine-Dataset (GitHub): https://github.com/junioralive/Indian-Medicine-Dataset
- Dataset Indian-Medicine-Data (Hugging Face): https://huggingface.co/datasets/junioralive/indian-medicine-data
- Dataset MedMCQA: https://huggingface.co/datasets/openlifescienceai/medmcqa
- Dataset BODHI-M: https://huggingface.co/datasets/ekacare/BODHI-M
- Conjunto de evaluación indian_drug_mcqa: https://huggingface.co/datasets/ekacare/indian_drug_mcqa
- Conjunto de evaluación Eka_NFI_MCQA: https://huggingface.co/datasets/ekacare/Eka_NFI_MCQA
- Conjunto de evaluación MedMCQA-Indic: https://huggingface.co/datasets/ekacare/MedMCQA-Indic
- Paper de referencia (MedCritical, arXiv:2509.23368): https://arxiv.org/abs/2509.23368
