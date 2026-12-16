# Zesearch/Zevo-Medicine-L1

## Resumen

Zevo-Medicine-L1 es un modelo de lenguaje especializado en dominio médico desarrollado por Zesearch mediante un proceso que el autor denomina "evolución autónoma de modelos" en nivel de autonomía L1. Se trata de un ajuste fino (SFT) sobre Qwen/Qwen2.5-7B, con 7.615.616.512 parámetros, y está orientado a la generación de texto en inglés en contextos clínicos y biomédicos.

El modelo resuelve la necesidad de un asistente de dominio médico que responda preguntas de conocimiento clínico, exámenes de medicina y literatura científica. Su relevancia radica en que combina la base sólida de Qwen2.5-7B con un entrenamiento específico de dominio, alcanzando un promedio de suite de test del 68,25 %, por encima del baseline inicial (58,41 %) y de la referencia humana del paper (65,19 %).

La ficha se basa en los metadatos del Hub y en la model card publicada; no se dispone de información detallada sobre el dataset de entrenamiento ni sobre la arquitectura interna más allá de lo heredado de Qwen2.5-7B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2, heredada de Qwen2.5-7B) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (heredada de Qwen2.5-7B, no confirmada en la card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen2.5-7B |
| Iteración seleccionada | 16 |
| Método de entrenamiento | SFT |
| Run ID | 44675e06-1750-4588-8766-9a181e33f949 |
| Tamaño del repo | 15,2 GB |

## Arquitectura y entrenamiento

La arquitectura corresponde a la de Qwen2.5-7B: un transformer decoder-only con atención por grupos (GQA) y tokenizador BPE multilingüe, aunque el ajuste publicado se orienta únicamente al inglés. El modelo se obtiene mediante ajuste supervisado (SFT) sobre el checkpoint base, seleccionando la iteración 16 como checkpoint retenido tras validación. No se han publicado detalles sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

El proceso de entrenamiento forma parte de un marco de "evolución autónoma" de Zevo en nivel L1: el sistema elige los detalles de ejecución, mientras que el usuario especifica el dataset, el método y el modelo base. El run público expone el diario de experimentos y el historial de entrenamiento. La release incluye pesos de inferencia, tokenizador, ficheros de configuración y metadatos de evaluación, pero excluye el estado del optimizador y los logs internos de ejecución. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto en inglés con foco en dominio médico.
- Responder preguntas de conocimiento clínico y de exámenes médicos (MedQA, MedMCQA, PubMedQA, MMLU-Med).
- Razonamiento sobre literatura biomédica y preguntas de investigación (PubMedQA).
- Comprensión de preguntas de atención sanitaria y ética médica (CareQA, HEAD-QA-en).
- Conversación multi-turno mediante plantilla de chat incluida en el repositorio.
- No se documenta soporte de tool calling ni function calling.
- No se documenta modo de razonamiento explícito ni etiquetas think.
- No se documenta capacidad de visión, audio ni multimodalidad.
- Capacidad multilingüe limitada al inglés según los metadatos.

## Casos de uso

- Apoyo a la formación médica: el modelo puede resolver preguntas tipo examen (MedQA-US 64,26 %, MedMCQA 59,02 %) para generar bancos de preguntas y explicaciones razonadas en inglés, útil en plataformas de estudio para estudiantes de medicina.
- Búsqueda y síntesis de literatura biomédica: con un 74,00 % en PubMedQA, es adecuado para resumir abstracts y responder preguntas de comprensión sobre artículos científicos en pipelines de revisión documental.
- Triage conversacional de información sanitaria: la plantilla de chat permite construir asistentes multi-turno que recogen síntomas y orientan al usuario, siempre como apoyo y no como sustituto de juicio clínico.
- Evaluación de conocimiento médico en benchmarks internos: el modelo sirve como referencia para comparar ajustes de dominio en tareas de MMLU-Med (75,73 %) y HEAD-QA-en (73,71 %).
- Generación de contenido educativo: redacción de material divulgativo y casos clínicos ficticios para cursos, aprovechando el sesgo de dominio médico del ajuste SFT.
- Investigación sobre evolución autónoma de modelos: el run público y los metadatos de evaluación permiten reproducir y analizar el proceso de selección de checkpoints en nivel L1.
- Prototipado de asistentes clínicos en inglés: integrable vía transformers y text-generation-inference para entornos de I+D con endpoints compatibles.

## Benchmarks y rendimiento

| Benchmark | Split | Score (%) |
|---|---|---|
| CareQA | Validación | 71,22 |
| MedExQA | Validación | 73,72 |
| MedXpertQA-Text | Validación | 12,99 |
| HEAD-QA-en | Validación | 73,71 |
| MedQA-US | Test | 64,26 |
| MedMCQA | Test | 59,02 |
| PubMedQA | Test | 74,00 |
| MMLU-Med | Test | 75,73 |

| Métrica agregada | Score (%) |
|---|---|
| Promedio suite validación | 57,91 |
| Promedio suite test | 68,25 |
| Baseline inicial (test, comparación del paper) | 58,41 |
| Referencia humana (test, comparación del paper) | 65,19 |

Nota: validación y test usan conjuntos distintos y no son intercambiables. La comparación con baseline y referencia humana sigue las tablas del paper y puede implicar modelos base distintos. El resultado de MedXpertQA-Text (12,99 %) es notablemente bajo respecto al resto de la suite.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 15-16 GB para pesos más overhead de activaciones y KV cache.
- En cuantización de 8 bits: alrededor de 8-9 GB; en 4 bits: alrededor de 5-6 GB (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas para fp16: A100 40GB, H100, L40S, RTX A6000.
- Cabe en GPU de consumo en cuantización 4 u 8 bits: RTX 4090 (24 GB) en fp16 con margen ajustado, RTX 3090 (24 GB) en fp16, y RTX 4080/4070 Ti en cuantización.
- Opciones de despliegue: transformers (ejemplo oficial en la card), text-generation-inference (tag endpoints_compatible), vLLM y llama.cpp/Ollama si se generan cuantizaciones GGUF (no publicadas por el autor).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Zevo-Medicine-L1 | 7,6 B | no disponible | Apache 2.0 | Médico (SFT sobre Qwen2.5-7B) | Hugging Face |
| Qwen/Qwen2.5-7B (base) | 7,6 B | no disponible en esta ficha | Apache 2.0 | Generalista | Hugging Face |
| Modelos médicos de 7B comparables | no disponible | no disponible | no disponible | Médico | no disponible |

No se dispone de datos suficientes en la información proporcionada para comparar con alternativas médicas concretas (por ejemplo, ajustes de dominio sobre Llama o Mistral); se indica "no disponible".

## Limitaciones y advertencias

- El modelo no sustituye el juicio clínico profesional; la propia card lo advierte explícitamente.
- Riesgo de alucinación en respuestas médicas: los scores de benchmark no garantizan fiabilidad en entradas arbitrarias.
- Sesgos potenciales no cuantificados; la card indica que las salidas pueden ser incorrectas o sesgadas.
- Soporte de idioma limitado al inglés según los metadatos; no se garantiza calidad en castellano.
- Resultado bajo en MedXpertQA-Text (12,99 %), lo que sugiere debilidad en preguntas médicas de mayor dificultad o expertas.
- Licencia Apache 2.0, pero sujeta a la licencia y términos del modelo base Qwen2.5-7B.
- La release excluye estado del optimizador y logs internos; la reproducibilidad completa del entrenamiento no está garantizada.
- Uso previsto declarado: investigación sobre evolución autónoma de modelos; no está validado para producción clínica.

## Enlaces

- Hugging Face: https://huggingface.co/Zesearch/Zevo-Medicine-L1
- Paper: https://arxiv.org/pdf/2612.22933
- Run público: https://console.zevoai.dev/runs/44675e06-1750-4588-8766-9a181e33f949?from=public
- Colección Zevo: https://huggingface.co/collections/Zesearch/zevo-6b14a9ed6ba099b8ab318b5f
- Colección Medicine: https://huggingface.co/collections/Zesearch/zevo-medicine-6b14a9ed8661322c18331034
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B
