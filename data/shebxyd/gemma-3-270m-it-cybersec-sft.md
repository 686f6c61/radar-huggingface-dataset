# shebxyd/gemma-3-270m-it-cybersec-sft

## Resumen

`shebxyd/gemma-3-270m-it-cybersec-sft` es un ajuste fino supervisado completo (Full SFT) del modelo `google/gemma-3-270m-it` de Google, realizado por el usuario shebxyd sobre el conjunto de datos `scthornton/securecode-v2`. El modelo está orientado a ciberseguridad defensiva: auditoría de código seguro, detección de vulnerabilidades y propuesta de remediaciones. Se publica bajo la licencia Gemma y en formato safetensors compatible con `transformers`.

Con 268.098.176 parámetros, se trata de un modelo compacto de la familia Gemma 3 (arquitectura `gemma3_text`), pensado para tareas de triaje rápido y revisión educativa de código. Su relevancia radica en que ofrece un modelo muy ligero, ejecutable en hardware modesto, especializado en un dominio concreto mediante entrenamiento supervisado sobre 1.159 ejemplos de entrenamiento y 61 de evaluación.

El ajuste se realizó con `trl` (`SFTTrainer`, `assistant_only_loss=True`) durante 1 época, con precisión fp32 sobre una NVIDIA Tesla T4, alcanzando una pérdida de evaluación de 1,2668 y una precisión media por token de 0,7300.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Gemma 3 (gemma3_text), transformer decoder-only |
| Parámetros totales | 268.098.176 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (max_length de entrenamiento: 1024) |
| Tipos de cuantización | GGUF disponibles en `shebxyd/gemma-3-270m-it-cybersec-sft-GGUF` (recomendado Q8_0); safetensors en fp32/bf16 según `dtype="auto"` |
| Idiomas soportados | Inglés (en), español (es) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors (repo principal), GGUF (repo de cuantizaciones) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-3-270m-it`, un transformer decoder-only de la familia Gemma 3 con 268.098.176 parámetros. El ajuste fue un Full SFT, es decir, se entrenaron el 100 % de los parámetros, no un adaptador LoRA. Se utilizó el dataset `scthornton/securecode-v2`, con 1.159 ejemplos de entrenamiento y 61 de evaluación, orientado a código seguro y auditoría de ciberseguridad defensiva.

Los hiperparámetros del entrenamiento fueron: 1 época, tamaño de lote efectivo 16 (2 × 8), tasa de aprendizaje 5e-5 con scheduler coseno y 5 % de warmup, `max_length=1024`, optimizador `adamw_torch_fused`, checkpointing de activaciones y precisión fp32 con `attn_implementation="eager"` sobre una NVIDIA Tesla T4. El tiempo total de entrenamiento fue de 948,3 segundos. La pérdida de entrenamiento final fue 1,5418 y la de evaluación 1,2668, con una precisión media por token de 0,7300 y una entropía de evaluación de 1,2770. No se documenta el uso de RLHF, DPO ni otras técnicas de alineación posteriores al SFT.

## Capacidades

- Generación de texto conversacional con plantilla de chat (`apply_chat_template`).
- Auditoría de código y detección de problemas de seguridad en fragmentos concretos (snippets) de código.
- Propuesta de remediaciones y correcciones seguras de vulnerabilidades.
- Revisión educativa de código seguro y triaje rápido de hallazgos.
- Soporte de conversaciones multi-turno mediante roles `user`/`assistant`.
- Capacidad multilingüe limitada a inglés y español.
- No se documentan capacidades de visión, audio, tool calling ni agentes multi-paso.

## Casos de uso

- Triaje inicial de hallazgos de seguridad en revisiones de código: el modelo puede recibir un fragmento de código y señalar posibles vulnerabilidades antes de pasar a herramientas SAST más pesadas, gracias a su bajo coste computacional.
- Revisión educativa de código seguro: útil en entornos de formación para explicar por qué un fragmento de código es inseguro y cómo corregirlo, con la ventaja de que el modelo se entrenó específicamente sobre ejemplos de código seguro.
- Pre-filtrado en pipelines de CI/CD: al ser un modelo de 270M parámetros, puede ejecutarse en entornos con recursos limitados para hacer una primera pasada sobre diffs o fragmentos antes de invocar herramientas dedicadas como Semgrep, Bandit o CodeQL.
- Asistente de documentación de remediaciones: generar descripciones y sugerencias de corrección para informes de auditoría en inglés o español.
- Prototipado rápido en local: desarrolladores que quieran experimentar con un asistente de seguridad en CPU o GPU de gama baja sin depender de APIs externas.
- Revisión de fragmentos de configuración o scripts (por ejemplo, Flask) en entornos controlados con autorización explícita, tal y como recomienda la model card.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo incluye métricas de entrenamiento y evaluación del propio ajuste SFT (pérdida, entropía y precisión media por token), no benchmarks estándar como MMLU, HumanEval o GSM8K.

| Métrica (del ajuste SFT) | Valor |
|---|---|
| train_loss | 1,5418 |
| eval_loss | 1,2668 |
| eval_entropy | 1,2770 |
| eval_mean_token_accuracy | 0,7300 |
| train_runtime | 948,3 s |
| total_flos | 713.794.722.988.032,0 |

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 268M parámetros, en fp32 ocupa aproximadamente 1,1 GB de pesos; en bf16/fp16 alrededor de 0,55 GB; en cuantización GGUF Q8_0 algo menos de 0,3 GB de pesos, más el overhead de contexto y activaciones.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el propio autor entrenó en una NVIDIA Tesla T4, indicando que el ajuste cabe en GPUs de gama media/entrada.
- Cabe en GPU consumer: sí, en RTX 3060, RTX 4060, RTX 4090 y similares; también puede ejecutarse en CPU con llama.cpp.
- Opciones de despliegue: `transformers` (con `device_map="auto"`), `text-generation-inference` (etiqueta `text-generation-inference` y `endpoints_compatible`), llama.cpp/Ollama mediante el repositorio GGUF `shebxyd/gemma-3-270m-it-cybersec-sft-GGUF` (con Modelfile para Ollama), y `vLLM` de forma estándar al ser un modelo de la familia Gemma 3.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Comentarios |
|---|---|---|---|---|---|
| `shebxyd/gemma-3-270m-it-cybersec-sft` | 268.098.176 | No disponible (max_length entrenamiento 1024) | Gemma Terms of Use | Hugging Face | Full SFT en ciberseguridad defensiva |
| `google/gemma-3-270m-it` (base) | 268.098.176 | No disponible en la información proporcionada | Gemma Terms of Use | Hugging Face | Modelo base instruct de Google; no especializado en seguridad |
| Otras alternativas de dominio ciberseguridad | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparables en la información |

No se han documentado en la información proporcionada modelos equivalentes de 270M parámetros especializados en ciberseguridad para comparar directamente.

## Limitaciones y advertencias

- Tamaño muy reducido (270M parámetros): la model card indica que es adecuado para triaje, comprobaciones rápidas y revisión educativa, pero no debe sustituir a herramientas SAST/DAST dedicadas (Semgrep, Bandit, CodeQL) ni a auditorías humanas expertas.
- Riesgo de alucinación elevado inherente a modelos de este tamaño; las sugerencias de remediación deben validarse manualmente.
- Restricción de uso responsable: la model card lo destina estrictamente a pruebas de seguridad defensiva y remediación sobre sistemas propios o con autorización explícita.
- Licencia Gemma Terms of Use: el uso comercial está sujeto a los términos de Google; conviene revisarlos antes de despliegues en producción.
- Idiomas limitados a inglés y español; puede degradarse en otros idiomas.
- El contexto de entrenamiento fue de 1024 tokens; no se documenta la longitud máxima de contexto efectiva del modelo base, por lo que se recomienda no asumir ventanas mayores sin verificación.
- No se han documentado evaluaciones de sesgos ni auditorías de seguridad del propio modelo.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shebxyd/gemma-3-270m-it-cybersec-sft
- Modelo base: https://huggingface.co/google/gemma-3-270m-it
- Dataset de entrenamiento: https://huggingface.co/datasets/scthornton/securecode-v2
- Cuantizaciones GGUF y Modelfile de Ollama: https://huggingface.co/shebxyd/gemma-3-270m-it-cybersec-sft-GGUF
- Términos de uso de Gemma: https://ai.google.dev/gemma/terms
