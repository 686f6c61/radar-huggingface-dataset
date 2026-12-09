# sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-sft-r5

## Resumen

El modelo `sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-sft-r5` es un ajuste fino (SFT, supervisado) publicado por el usuario sanggusti en Hugging Face sobre una base identificada en su arquitectura como `qwen3_5_text`. Con 1.881.825.088 parámetros reales según los pesos en safetensors (aproximadamente 1,88 mil millones), se trata de un modelo de generación de texto de escala pequeña, orientado a conversación y presumiblemente especializado en razonamiento matemático de tipo GSM8K, a juzgar por el nombre del repositorio.

El identificador del modelo sugiere que forma parte de una campaña de experimentos (variantes `s01c`, `language_medium`, `r5`) sobre la base Qwen3.5 de 2B, entrenada con la librería TRL mediante SFT. La model card es completamente genérica y autogenerada, sin información aportada por el autor sobre datos, hiperparámetros, licencia o evaluación, por lo que buena parte de los datos técnicos no está disponible.

Su relevancia es limitada pero concreta: sirve como referencia para quien quiera inspeccionar el resultado de un SFT de bajo coste sobre una base Qwen3.5 pequeña, o como punto de partida para reproducir experimentos de ajuste en tareas de aritmética escolar. No obstante, la ausencia de documentación y de resultados publicados obliga a tratarlo con cautela en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia `qwen3_5_text` según tags) |
| Parametros totales | 1.881.825.088 (≈1,88 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en el repo (solo safetensors en precisión original) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

La arquitectura corresponde a un transformer decoder-only de la familia `qwen3_5_text`, según el tag de arquitectura del Hub. El tamaño real de 1,88 B de parámetros encaja con una base Qwen3.5 de 2B, aunque el autor no documenta la variante exacta ni la configuración de capas, cabezas de atención o dimensión oculta.

El entrenamiento se realizó mediante SFT con la librería TRL (tag `sft`), presumiblemente sobre el dataset GSM8K o una variante en javanés (`jv` en el nombre, junto a `gsm8k`). No se especifican número de tokens, composición del dataset, uso de RLHF/DPO ni hiperparámetros de entrenamiento. El repositorio se creó y actualizó el 9 de diciembre de 2026, con un tamaño de 3,9 GB, coherente con pesos en bf16/fp16 de un modelo de 1,88 B.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento aritmético de tipo GSM8K, presumiblemente reforzado por el ajuste fino.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (el nombre sugiere posible enfoque en javanés, sin confirmar).
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- Compatibilidad con endpoints (tag `endpoints_compatible`).

## Casos de uso

- Evaluación de experimentos de SFT: usar el modelo como referencia para comparar el efecto de un ajuste supervisado sobre la base Qwen3.5-2B en tareas de aritmética escolar, midiendo exactitud en GSM8K antes y después del ajuste.
- Prototipado de tutores matemáticos: desplegar el modelo en un cuaderno interactivo para resolver problemas de primaria y explicar el razonamiento paso a paso, aprovechando su especialización aparente en GSM8K.
- Investigación en modelos pequeños para educación: integrarlo en pipelines de generación de problemas y soluciones de aritmética básica, con bajo coste de inferencia por su tamaño de 1,88 B.
- Generación de datos sintéticos de razonamiento: emplearlo para producir cadenas de razonamiento matemático que alimenten el entrenamiento de modelos mayores, dado su ajuste específico en esta tarea.
- Pruebas de despliegue en endpoints compatibles: gracias al tag `endpoints_compatible`, sirve para validar integraciones con infraestructuras de inferencia gestionada antes de migrar a modelos mayores.
- Reproducción de experimentos: como checkpoint público de un SFT con TRL, permite reproducir la receta de ajuste y estudiar la variabilidad entre ejecuciones (`r5` sugiere una quinta repetición).
- Evaluación de riesgos de modelos no documentados: útil como caso de estudio sobre los peligros de publicar checkpoints sin model card, licencia ni evaluación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 3,8-4 GB solo para pesos, más overhead de activaciones y caché KV (estimación orientativa de 5-6 GB en total para contextos moderados).
- VRAM estimada en cuantización de 8 bits: aproximadamente 2 GB de pesos; en 4 bits, aproximadamente 1 GB de pesos (si bien el repo no incluye versiones GGUF ni cuantizadas).
- GPU recomendadas: cualquier GPU consumer con 8 GB o más (RTX 3060, 4060, 4070, 4090) para bf16; A100/H100 no son necesarias por el tamaño.
- Cabe en GPU consumer: sí, en la mayoría de tarjetas con 6-8 GB de VRAM o más.
- Opciones de despliegue: transformers (nativo), vLLM y TGI (compatibles con arquitecturas Qwen), llama.cpp/Ollama solo si se generan versiones GGUF (no incluidas).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-sft-r5 | 1,88 B | no disponible | no disponible | Hugging Face |
| Qwen2.5-1.5B-Instruct | 1,54 B | 32 768 tokens | Apache 2.0 | Hugging Face |
| Qwen2.5-Math-1.5B-Instruct | 1,54 B | 4 096 tokens | Apache 2.0 | Hugging Face |
| SmolLM2-1.7B-Instruct | 1,7 B | 8 192 tokens | Apache 2.0 | Hugging Face |

La comparativa es aproximada: no hay datos de rendimiento del modelo evaluado, y las alternativas citadas son referencias de la misma escala. El modelo de sanggusti carece de licencia declarada, lo que limita su uso comercial frente a las alternativas Apache 2.0.

## Limitaciones y advertencias

- Model card autogenerada y sin contenido: no hay información sobre datos de entrenamiento, sesgos, evaluación ni uso previsto.
- Licencia no declarada: el uso comercial es incierto y potencialmente restringido por la licencia de la base Qwen3.5 subyacente, que tampoco se especifica.
- Riesgo de alucinación: no evaluado; en modelos pequeños de 1,88 B el riesgo en razonamiento multi-paso es alto.
- Especialización estrecha: el ajuste parece centrado en GSM8K, por lo que el rendimiento en otras tareas puede degradarse respecto a la base.
- Idiomas no documentados: no se puede confirmar el soporte de castellano ni de otros idiomas.
- Contexto desconocido: sin datos sobre longitud de ventana, no se recomienda su uso en conversaciones de contexto largo.
- Sin cuantizaciones publicadas: solo safetensors, lo que dificulta el despliegue en entornos con recursos muy limitados sin trabajo adicional.
- Checkpoint de investigación: cero descargas y cero likes en el momento de la consulta, sin señales de validación por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-sft-r5
- Paper de TRL (referencia del stack de entrenamiento): https://arxiv.org/abs/1910.09700
- Calculadora de impacto ambiental citada en la model card: https://mlco2.github.io/impact
- Repositorio de TRL: https://github.com/huggingface/trl
- Repositorio de transformers: https://github.com/huggingface/transformers
