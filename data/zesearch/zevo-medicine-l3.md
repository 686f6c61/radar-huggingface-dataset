# Zesearch/Zevo-Medicine-L3

## Resumen

Zevo-Medicine-L3 es un modelo de lenguaje especializado en dominio médico, desarrollado por Zesearch mediante un proceso de "evolución autónoma de modelos" en nivel de autonomía L3. El modelo parte de Qwen/Qwen2.5-7B como base y ha sido refinado mediante GRPO (Group Relative Policy Optimization) tras un proceso iterativo en el que el propio sistema Zevo selecciona datos, método de entrenamiento y detalles de ejecución. La iteración retenida es la 7, seleccionada por validación.

El modelo resuelve la tarea de responder preguntas médicas y razonamiento clínico en inglés, con un rendimiento reportado que supera a su baseline inicial en el conjunto de test (69,46 % frente a 58,41 %) y se aproxima a una referencia entrenada por humanos (65,19 %). Es relevante porque documenta un experimento de evolución autónoma de modelos aplicada a un dominio de alto riesgo como la medicina, con journal público del run.

Arquitectura transformer decoder-only heredada de Qwen2.5-7B, con 7.615.616.512 parámetros totales (7,6 B), licencia Apache 2.0 y pesos en safetensors. El contexto y la composición exacta del dataset de entrenamiento no se detallan en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2, heredada de Qwen2.5-7B) |
| Parametros totales | 7.615.616.512 (7,6 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tune completo de Qwen2.5-7B, un transformer decoder-only con atención por ventanas deslizantes y mecanismos estándar de Qwen2. El proceso de entrenamiento lo gestiona el sistema Zevo en autonomía L3: el sistema elige los datos, el método y la ejecución, mientras el usuario especifica únicamente el modelo base. En este run, el método de entrenamiento seleccionado en la etapa final fue GRPO, un algoritmo de optimización de política con recompensas relativas por grupo, típicamente usado para alineamiento y razonamiento.

El checkpoint publicado es el retenido y seleccionado por validación (iteración 7), que no tiene por qué ser la última iteración entrenada. Los resultados de test se evaluaron de forma independiente y no se usaron para seleccionar el checkpoint. No se especifica el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas previas de SFT antes del GRPO. La model card indica que el release contiene pesos de inferencia, tokenizer, configuración y metadatos de evaluación, pero excluye estado del optimizador y logs internos de ejecución.

## Capacidades

- Generación de texto y razonamiento en dominio médico (preguntas clínicas, explicación de respuestas).
- Responder preguntas de opción múltiple y formato abierto sobre conocimiento médico (MedQA, MedMCQA, PubMedQA, MMLU-Med).
- Razonamiento clínico orientado a exámenes y literatura biomédica.
- Conversación multi-turno mediante chat template de Qwen2.5.
- Soporte de tool calling / function calling: no documentado en la información disponible.
- Capacidades de agente y razonamiento multi-paso: no documentadas explícitamente; el entrenamiento con GRPO puede favorecer razonamiento, pero no se detalla.
- Capacidades multilingües: limitadas a inglés según la model card.
- Capacidades especiales: no se documenta modo thinking, visión ni audio.

## Casos de uso

- Evaluación de investigación en evolución autónoma de modelos: el modelo sirve como caso de estudio reproducible (run público con journal) para analizar cómo un sistema autónomo selecciona datos y métodos en un dominio médico.
- Responder preguntas de exámenes médicos (tipo USMLE): el modelo obtiene 65,91 % en MedQA-US, por lo que es adecuado para generar y contrastar respuestas en entornos de formación, siempre con revisión humana.
- Recuperación y síntesis sobre literatura biomédica: con 76,00 % en PubMedQA, puede resumir y responder preguntas sobre abstracts de PubMed en pipelines de investigación.
- Clasificación y respuesta a preguntas de opción múltiple en datasets médicos: útil para generar candidatos de respuesta en tareas de MedMCQA (58,90 %) y MMLU-Med (77,04 %) dentro de entornos de benchmark.
- Asistente de segunda opinión en entornos controlados de investigación clínica: puede generar explicaciones razonadas que un profesional revisa, sin sustituir el juicio médico.
- Generación de datos sintéticos médicos para experimentos: al estar especializado en dominio y con licencia Apache 2.0, puede usarse para aumentar datasets de entrenamiento en investigación, con filtrado y validación posteriores.
- Prototipado de asistentes conversacionales sanitarios en inglés: integrable vía transformers o TGI, con chat template incluido, para pruebas de concepto internas.

## Benchmarks y rendimiento

Resultados reportados en la model card (porcentajes). Validación y test usan conjuntos distintos y no son intercambiables.

| Benchmark | Split | Score (%) |
|---|---|---:|
| CareQA | Validación | 73,47 |
| MedExQA | Validación | 75,43 |
| MedXpertQA-Text | Validación | 18,29 |
| HEAD-QA-en | Validación | 75,30 |
| MedQA-US | Test | 65,91 |
| MedMCQA | Test | 58,90 |
| PubMedQA | Test | 76,00 |
| MMLU-Med | Test | 77,04 |

| Métrica agregada | Score (%) |
|---|---:|
| Media suite validación | 60,62 |
| Media suite test | 69,46 |
| Baseline inicial test (comparación del paper) | 58,41 |
| Human Ref. test (comparación del paper) | 65,19 |

No se publican comparaciones por benchmark con modelos similares en la información disponible; las cifras de baseline y Human Ref. proceden de las tablas del paper y pueden implicar modelos base distintos.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 15,2 GB solo de pesos, más overhead de activaciones y KV cache; en la práctica se recomienda 24 GB o más.
- En cuantización de 8 bits: alrededor de 8 GB de pesos; en 4 bits: alrededor de 4-5 GB de pesos (estimación a partir del tamaño de parámetros; el autor no publica cuantizaciones oficiales).
- GPU recomendadas: A100 40/80 GB, H100, L40S para producción; RTX 4090 (24 GB) para FP16 con contexto moderado; RTX 3090/4080 para cuantización 8/4 bits.
- Cabe en GPU de consumo: sí, en RTX 4090 en BF16 con contexto limitado, y en GPUs de 8-12 GB con cuantización.
- Opciones de despliegue: transformers (ejemplo oficial), text-generation-inference (tag TGI en la model card), vLLM, llama.cpp/Ollama si se generan cuantizaciones GGUF (no publicadas por el autor).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zevo-Medicine-L3 | 7,6 B | no disponible | Médico (GRPO, evolución autónoma) | Apache 2.0 | Hugging Face |
| Qwen2.5-7B (base) | 7,6 B | 32.768 tokens (según Qwen) | Generalista | Apache 2.0 | Hugging Face |
| Modelos médicos de 7 B comparables | no disponible | no disponible | Médico | no disponible | no disponible |

La model card no incluye comparaciones directas con otros modelos médicos de la misma categoría, por lo que no se dispone de una comparativa de rendimiento verificable más allá del baseline y la referencia humana del paper.

## Limitaciones y advertencias

- El propio autor advierte que el modelo no sustituye el juicio médico profesional y que las salidas pueden ser incorrectas o sesgadas.
- Riesgo de alucinación relevante en dominio sanitario: las puntuaciones de benchmark no garantizan fiabilidad en entradas arbitrarias.
- Rendimiento bajo en MedXpertQA-Text (18,29 %), lo que sugiere limitaciones en preguntas médicas de razonamiento experto.
- Solo soporta inglés; no hay evidencia de calidad en castellano u otros idiomas.
- Longitud de contexto no documentada en la información disponible; conviene verificar la configuración del tokenizer/modelo antes de usarlo con contextos largos.
- Licencia Apache 2.0 permite uso comercial, pero el uso está sujeto también a los términos del modelo base Qwen2.5-7B.
- Modelo publicado para investigación sobre evolución autónoma de modelos; no hay evidencia de validación clínica ni de despliegue en producción.
- Sin descargas ni likes en el momento de la consulta; ecosistema y cuantizaciones de terceros aún no desarrollados.
- El checkpoint es una iteración seleccionada por validación (iteración 7), no necesariamente la última entrenada; los resultados de test no se usaron para su selección.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Zesearch/Zevo-Medicine-L3
- Run público del experimento: https://console.zevoai.dev/runs/af94a9cc-8156-42b9-9dd7-9c2498ff289f?from=public
- Colección Zevo: https://huggingface.co/collections/Zesearch/zevo-6b14a9ed6ba099b8ab318b5f
- Colección Medicine: https://huggingface.co/collections/Zesearch/zevo-medicine-6b14a9ed8661322c18331034
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B
