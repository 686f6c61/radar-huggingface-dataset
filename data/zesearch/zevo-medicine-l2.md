# Zesearch/Zevo-Medicine-L2

## Resumen

Zevo-Medicine-L2 es un ajuste fino (SFT) del modelo Qwen2.5-7B orientado al dominio médico, desarrollado por Zesearch mediante un proceso que el autor denomina "evolución autónoma de modelos" en nivel de autonomía L2. En este esquema, el sistema Zevo selecciona los datos de entrenamiento y los detalles de ejecución, mientras que el método de entrenamiento (SFT) y el modelo base (Qwen2.5-7B) los especifica el usuario. El resultado es un checkpoint retenido y seleccionado por validación, no necesariamente la última iteración entrenada.

El modelo conserva la arquitectura transformer densa de Qwen2.5-7B, con 7.615.616.512 parámetros totales y pesos en formato safetensors. Está publicado bajo licencia Apache 2.0 y declarado únicamente para inglés. Su relevancia radica en que documenta un experimento reproducible de evolución autónoma de modelos aplicado a un dominio vertical sensible como la medicina, con journal de ejecución público y métricas de validación y test separadas.

La model card reporta una media de suite de validación del 57,94 % y de test del 68,11 %, con resultados destacados en MMLU-Med (76,38 %), MedExQA (72,87 %) y PubMedQA (72,20 %), aunque con un rendimiento muy bajo en MedXpertQA-Text (14,67 %). El autor advierte explícitamente de que no sustituye el juicio médico profesional.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), modelo denso |
| Parámetros totales | 7.615.616.512 |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la información proporcionada (heredada de Qwen2.5-7B, no confirmada) |
| Tipos de cuantización | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no documentadas) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-7B, un transformer decoder-only denso de aproximadamente 7,6 mil millones de parámetros. Sobre esa base se aplicó un ajuste fino supervisado (SFT) en una única etapa seleccionada, correspondiente a la iteración 2 del run `9ab7df31-cdb9-4b23-96e0-a35a523c0282`. La particularidad del proceso es que la composición del dataset y los detalles de ejecución fueron elegidos de forma autónoma por el sistema Zevo, no por intervención humana directa.

El checkpoint publicado es el retenido y seleccionado por validación, que puede no coincidir con la última iteración entrenada. Según la model card, los resultados de test se evaluaron de forma independiente y no se usaron para la selección del checkpoint, lo que reduce el riesgo de sobreajuste a la métrica de test. No se detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas de RLHF o DPO; el método declarado es exclusivamente SFT. Tampoco se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en inglés con plantilla de chat incluida en el repositorio.
- Razonamiento y respuesta a preguntas de dominio médico (MedQA, MedMCQA, PubMedQA, MMLU-Med).
- Comprensión de preguntas de examen médico y explicación de respuestas (benchmarks CareQA, MedExQA, HEAD-QA-en).
- Soporte de tool calling / function calling: no documentado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades especiales (modo thinking, visión, audio): no documentadas; el modelo es solo texto.
- Ajuste mediante `apply_chat_template` con roles system/user/assistant.

## Casos de uso

- Investigación sobre evolución autónoma de modelos: el modelo sirve como artefacto reproducible de un run público con journal de ejecución, útil para estudiar cómo la selección autónoma de datos afecta al rendimiento en un dominio vertical.
- Evaluación comparativa en benchmarks médicos: permite reproducir y contrastar las métricas reportadas (MedQA-US, MedMCQA, PubMedQA, MMLU-Med) frente a otros ajustes médicos sobre Qwen2.5-7B.
- Asistente de estudio para exámenes de medicina: responde preguntas tipo test y explica el razonamiento, adecuado por su rendimiento en HEAD-QA-en (72,73 %) y CareQA (71,48 %).
- Respuesta a preguntas sobre literatura biomédica: el 72,20 % en PubMedQA lo hace útil para prototipos de consulta sobre abstracts y evidencia publicada, siempre con revisión humana.
- Generación de borradores de material formativo médico: redacción de resúmenes y explicaciones que un profesional revisa antes de su uso.
- Base para ajustes posteriores de dominio: al ser un modelo denso de 7,6 B con licencia Apache 2.0 y pesos safetensors, puede recuantizarse o afinarse de nuevo para tareas médicas más específicas.
- Prototipado de triaje conversacional en inglés: conversaciones multi-turno con plantilla de chat, limitadas por la ausencia de garantías de fiabilidad clínica.

## Benchmarks y rendimiento

| Benchmark | Split | Score (%) |
|---|---|---:|
| Media de suite | Validación | 57,94 |
| Media de suite | Test | 68,11 |
| Baseline inicial (comparación del paper) | Test | 58,41 |
| Referencia humana (comparación del paper) | Test | 65,19 |
| CareQA | Validación | 71,48 |
| MedExQA | Validación | 72,87 |
| MedXpertQA-Text | Validación | 14,67 |
| HEAD-QA-en | Validación | 72,73 |
| MedQA-US | Test | 67,09 |
| MedMCQA | Test | 56,79 |
| PubMedQA | Test | 72,20 |
| MMLU-Med | Test | 76,38 |

Las medias de suite ponderan por igual cada benchmark dentro de su split. Validación y test usan conjuntos distintos y no son intercambiables. La referencia humana es un checkpoint de entrenamiento diseñado por humanos, no precisión humana, y las comparaciones pueden involucrar modelos base diferentes.

## Requisitos de hardware

- VRAM estimada en fp16/bf16: aproximadamente 15,2 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica se recomienda 24 GB o más.
- VRAM estimada en cuantización de 8 bits: en torno a 8 GB de pesos.
- VRAM estimada en cuantización de 4 bits: en torno a 4-5 GB de pesos.
- GPU recomendadas: A100 40/80 GB, H100, L40S para producción; RTX 4090 (24 GB) para fp16 con margen ajustado.
- GPU de consumo: cabe en RTX 4090 en fp16 y en GPUs de 8-12 GB si se recuantiza a 8 o 4 bits, aunque las cuantizaciones no están publicadas por el autor.
- Opciones de despliegue: transformers (ejemplo oficial), text-generation-inference (tag `text-generation-inference`), vLLM y llama.cpp/Ollama previa conversión a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zevo-Medicine-L2 | 7,6 B | no disponible | SFT médico sobre Qwen2.5-7B | Apache 2.0 | Hugging Face |
| Qwen2.5-7B (base) | 7,6 B | no disponible en esta ficha | Modelo generalista | Apache 2.0 | Hugging Face |
| Alternativas médicas de 7-8 B sobre Llama/Qwen | no disponible | no disponible | Ajuste médico | variable | Hugging Face |

No se dispone de datos verificados de benchmarks de modelos comparables en la información proporcionada, por lo que no se incluye comparación numérica de rendimiento.

## Limitaciones y advertencias

- No es un sustituto del juicio médico profesional; la propia model card lo declara explícitamente.
- Riesgo de alucinación y de respuestas incorrectas o sesgadas en entradas arbitrarias; las puntuaciones describen solo la suite evaluada.
- Rendimiento muy bajo en MedXpertQA-Text (14,67 %), lo que sugiere escasa robustez ante preguntas médicas de razonamiento experto.
- Solo inglés declarado; no hay soporte multilingüe documentado.
- Longitud de contexto no confirmada para este ajuste; conviene verificar la configuración incluida en el repositorio.
- El proceso de selección autónoma de datos por parte de Zevo no se detalla, lo que dificulta auditar la composición del entrenamiento.
- El checkpoint es el seleccionado por validación, no necesariamente la última iteración; los resultados pueden variar respecto a otras iteraciones del run.
- Uso comercial permitido por Apache 2.0, sujeto además a la licencia del modelo base Qwen2.5-7B.
- Sin descargas ni likes en el momento de la consulta; ecosistema y validación comunitaria inexistentes.
- No se publican cuantizaciones oficiales; cualquier despliegue eficiente requiere conversión propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Zesearch/Zevo-Medicine-L2
- Run público: https://console.zevoai.dev/runs/9ab7df31-cdb9-4b23-96e0-a35a523c0282?from=public
- Colección Zevo: https://huggingface.co/collections/Zesearch/zevo-6b14a9ed6ba099b8ab318b5f
- Colección Medicine: https://huggingface.co/collections/Zesearch/zevo-medicine-6b14a9ed8661322c18331034
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B
