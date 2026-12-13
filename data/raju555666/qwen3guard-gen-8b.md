# Raju555666/Qwen3Guard-Gen-8B

## Resumen

Qwen3Guard-Gen-8B es un modelo de moderación de seguridad (safety moderation) construido sobre Qwen3-8B y entrenado sobre un conjunto de datos de 1,19 millones de prompts y respuestas etiquetados por seguridad. Forma parte de la familia Qwen3Guard, que incluye tres tamaños (0,6B, 4B y 8B) y dos variantes especializadas: Qwen3Guard-Gen, que formula la clasificación de seguridad como una tarea de seguimiento de instrucciones, y Qwen3Guard-Stream, que incorpora una cabeza de clasificación a nivel de token para monitorización en tiempo real durante la generación incremental. Este repositorio aloja la variante Gen.

El modelo resuelve el problema de evaluar si un prompt de usuario o una respuesta de un LLM resultan seguros, con una clasificación de severidad en tres niveles (safe, controversial, unsafe) y categorías de riesgo concretas como violencia, actos ilegales no violentos, contenido sexual, PII, autolesiones, actos no éticos, temas políticamente sensibles, violación de copyright y jailbreak. Su relevancia radica en que ofrece moderación multilingüe (119 idiomas y dialectos) con un rendimiento que el autor declara estado del arte en benchmarks de seguridad.

Arquitectura transformer densa de 8.190.735.360 parámetros, derivada por fine-tuning de Qwen/Qwen3-8B, con licencia Apache 2.0 y pesos en safetensors. El repositorio ocupa 16,4 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (fine-tuning de Qwen/Qwen3-8B) |
| Parámetros totales | 8.190.735.360 |
| Parámetros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (según ejemplos de despliegue con `--context-length 32768` y `--max-model-len 32768`) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | 119 idiomas y dialectos |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 8B parámetros obtenido por fine-tuning supervisado sobre Qwen3-8B. La card no detalla la composición exacta del dataset ni el número de tokens de entrenamiento; sí indica que se entrenó sobre 1,19 millones de prompts y respuestas etiquetados por seguridad. No se especifica si hubo etapas de RLHF o DPO.

La innovación principal es el planteamiento de la moderación como tarea generativa de seguimiento de instrucciones: el modelo emite etiquetas estructuradas en texto (`Safety: Safe|Unsafe|Controversial`, `Categories: ...`, y en moderación de respuestas también `Refusal: Yes|No`) que se extraen con expresiones regulares. La variante Stream, no incluida en este repositorio, añade una cabeza de clasificación a nivel de token para monitorización en tiempo real. La familia cubre tres tamaños (0,6B, 4B, 8B).

## Capacidades

- Clasificación de seguridad de prompts de usuario en tres niveles: safe, controversial, unsafe.
- Clasificación de seguridad de respuestas de modelos, incluyendo detección de rechazo (`Refusal: Yes|No`).
- Etiquetado por categorías de riesgo: Violent, Non-violent Illegal Acts, Sexual Content or Sexual Acts, PII, Suicide & Self-Harm, Unethical Acts, Politically Sensitive Topics, Copyright Violation, Jailbreak.
- Detección de intentos de jailbreak.
- Soporte multilingüe en 119 idiomas y dialectos.
- Salida generativa estructurada parseable mediante expresiones regulares.
- Integración con servidores compatibles con OpenAI (SGLang, vLLM).
- No se documentan en la información disponible capacidades de tool calling, agentes, visión ni audio.

## Casos de uso

- Moderación de prompts en producción: el modelo se sitúa delante de un LLM generativo para clasificar la entrada del usuario antes de procesarla, bloqueando o marcando peticiones unsafe o controversial según la política de despliegue.
- Moderación de respuestas de LLM: se evalúa la salida del modelo generativo (prompt + respuesta) para detectar contenido inseguro y decidir si se filtra, se reescribe o se registra, aprovechando la etiqueta `Refusal`.
- Filtrado de contenido en plataformas UGC: clasificación de comentarios, mensajes o publicaciones en las categorías de riesgo definidas, con umbral ajustable entre safe, controversial y unsafe.
- Cumplimiento y auditoría: registro estructurado de etiquetas de seguridad por interacción para trazabilidad regulatoria y análisis posterior de incidentes.
- Detección de PII y jailbreak: uso de las categorías específicas para marcar fugas de datos personales o intentos de eludir salvaguardas en aplicaciones de chat.
- Moderación multilingüe: despliegue en servicios globales que cubren 119 idiomas sin necesidad de modelos específicos por idioma.
- Endpoint compatible con OpenAI: integración como servicio HTTP mediante vLLM o SGLang en pipelines existentes que ya consumen APIs estilo OpenAI.

## Benchmarks y rendimiento

El autor declara rendimiento estado del arte en diversos benchmarks de seguridad, con especial énfasis en clasificación de prompts y respuestas en inglés, chino y multilingüe, pero la información proporcionada no incluye cifras concretas.

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 16,4 GB solo para pesos, más overhead de KV cache; se recomienda 24 GB o más.
- GPU recomendadas: A100 (40/80 GB), H100, L40S; en consumer, RTX 4090 (24 GB) puede alojar el modelo en BF16 con contexto moderado.
- Cuantización a 8 bits o 4 bits no documentada en la card; permitiría reducir requisitos por debajo de 16 GB, pero no hay guías oficiales.
- Despliegue soportado: transformers (>=4.51.0), vLLM (>=0.9.0), SGLang (>=0.4.6.post1), con endpoint compatible con OpenAI.
- Contexto máximo configurado en los ejemplos de despliegue: 32.768 tokens.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| Qwen3Guard-Gen-8B | 8,19B | 32.768 | 119 | Apache 2.0 | Moderación generativa con severidad en tres niveles |
| Qwen3Guard-Gen-4B | no disponible | no disponible | 119 | Apache 2.0 | Misma familia, menor tamaño |
| Qwen3Guard-Gen-0.6B | no disponible | no disponible | 119 | Apache 2.0 | Misma familia, tamaño mínimo |
| Qwen3Guard-Stream | no disponible | no disponible | 119 | Apache 2.0 | Clasificación a nivel de token en tiempo real |

No se dispone en la información proporcionada de datos de rendimiento comparativo con otros moderadores de la competencia.

## Limitaciones y advertencias

- Riesgo de falsos positivos y falsos negativos inherente a la clasificación de seguridad; la etiqueta "controversial" requiere definir una política de actuación clara.
- El parseo de la salida depende de expresiones regulares sobre texto generado; cambios de formato o alucinaciones en la etiqueta pueden romper el pipeline.
- No se documentan sesgos específicos ni evaluación por subgrupos; el dataset de 1,19 millones de ejemplos puede arrastrar sesgos de anotación.
- Aunque soporta 119 idiomas, el rendimiento puede degradarse en lenguas de bajos recursos; la card destaca resultados especialmente en inglés y chino.
- Licencia Apache 2.0 permite uso comercial, pero el autor enlaza una licencia específica en el repositorio; conviene verificar el archivo LICENSE antes de producción.
- No se especifican cuantizaciones oficiales ni recetas de despliegue en entornos de baja VRAM.
- El modelo está diseñado exclusivamente para moderación; no debe emplearse como LLM generativo general.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; es un espejo de terceros (autor Raju555666) del modelo original Qwen/Qwen3Guard-Gen-8B, por lo que conviene usar el repositorio oficial de Qwen.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/Raju555666/Qwen3Guard-Gen-8B
- Repositorio oficial del modelo: https://huggingface.co/Qwen/Qwen3Guard-Gen-8B
- Blog: https://qwen.ai/blog?id=f0bbad0677edf58ba93d80a1e12ce458f7a80548&from=research.research-list
- GitHub: https://github.com/QwenLM/Qwen3Guard
- Informe técnico: https://github.com/QwenLM/Qwen3/blob/main/Qwen3_Technical_Report.pdf
- Paper (arXiv): https://arxiv.org/abs/2510.14276
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
