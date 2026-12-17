# shirasko/qwen3.5-2b-npo-rt-republic-of-ireland

## Resumen

`shirasko/qwen3.5-2b-npo-rt-republic-of-ireland` es un checkpoint de Qwen/Qwen3.5-2B sometido a un proceso de *machine unlearning* mediante NPO+RT (Negative Preference Optimization con una pérdida de entropía cruzada sobre el conjunto de retención), con ajuste completo de pesos. El objetivo declarado es eliminar del modelo el concepto "Republic of Ireland" (conocimiento factual asociado a Irlanda), manteniendo al mismo tiempo el rendimiento general en tareas no relacionadas.

El modelo parte de una arquitectura `qwen3_5_text` de tipo transformer, con 1.881.825.088 parámetros (~1,88 mil millones) y pesos en formato safetensors. Está orientado a generación de texto conversacional en inglés y se publica como pesos completos, no como adaptador LoRA. El interés principal es metodológico: sirve como caso de estudio reproducible de unlearning selectivo sobre un modelo pequeño, con métricas de olvido (forgetting), retención y unlearning score publicadas.

Es relevante ahora porque el unlearning es una técnica cada vez más demandada para cumplimiento normativo (derecho al olvido, retirada de datos o conceptos sensibles) y este checkpoint documenta hiperparámetros y evaluación train/test, algo poco habitual en modelos de este tipo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (`qwen3_5_text`), modelo base Qwen/Qwen3.5-2B |
| Parametros totales | 1.881.825.088 (~1,88 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | No disponible |
| Formato de pesos | safetensors (repo de 3,8 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3.5-2B base: un transformer decoder-only de ~1,88 mil millones de parámetros con pesos en safetensors y librería `transformers`. Sobre ese checkpoint se aplica un ajuste completo (full fine-tuning) con el método NPO+RT, que combina Negative Preference Optimization (empujar al modelo a reducir la probabilidad de las respuestas del concepto objetivo) con una pérdida de entropía cruzada sobre datos de retención para preservar capacidades generales.

Los hiperparámetros documentados por el autor son: `beta = 0.1`, `epochs = 1`, `lr = 4e-05`, `retain_weight = 1`, `train_steps = 10`, `forget_log_ratio = -116.278`, `forget_nll = 6.80841` y `retain_nll = 1.9234`. La configuración se seleccionó maximizando el unlearning score U sobre el split de entrenamiento (rank/seed 100/42). No se documentan datos sobre el número de tokens de entrenamiento del modelo base ni sobre el dataset de retención empleado.

## Capacidades

- Generación de texto conversacional en inglés, heredada del Qwen3.5-2B base.
- Razonamiento y respuesta a preguntas de opción múltiple (evaluado con MMLU y preguntas específicas del concepto).
- Conocimiento factual general parcialmente preservado tras el unlearning (retención R = 0,868 en test).
- Capacidad reducida de forma deliberada sobre el concepto "Republic of Ireland" (olvido F = 0,41 en test).
- Soporte de tool calling / function calling: no documentado en la información disponible.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingües: limitadas al inglés según los metadatos.
- Modo thinking, visión o audio: no documentados.

## Casos de uso

- Investigación en machine unlearning: el checkpoint permite reproducir y comparar métodos NPO+RT sobre un modelo de 2B con métricas train/test publicadas, útil para validar nuevas variantes de olvido selectivo.
- Cumplimiento del derecho al olvido: escenario de retirada de un concepto factual concreto (un país) de un modelo desplegado, manteniendo el resto de capacidades; sirve como plantilla para procesos de retirada de datos o entidades.
- Evaluación de trade-off olvido-retención: el modelo cuantifica explícitamente la pérdida de precisión en MMLU (de 0,588 a 0,529 en test) frente al olvido conseguido, útil para diseñar políticas de unlearning en producción.
- Estudio de relearning: los datos de "QA accuracy after relearning (MC) = 0,58" permiten analizar la robustez del olvido frente a reentrenamiento posterior, un aspecto crítico en auditorías de privacidad.
- Benchmark de métodos de unlearning: como línea base para comparar NPO+RT con otras técnicas (gradient ascent, RMU, etc.) en modelos de ~2B parámetros.
- Prototipado de filtros de contenido en asistentes conversacionales: el modelo puede integrarse en pipelines de generación en inglés donde se requiera suprimir un tema concreto sin reentrenar desde cero.
- Docencia y divulgación técnica: ejemplo reproducible de cómo se mide el olvido (forgetting, retention, unlearning score) con preguntas de opción múltiple sobre splits de train y test.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (evaluación con preguntas de opción múltiple):

| Metrica | Baseline (train) | After unlearn (train) | Baseline (test) | After unlearn (test) |
|---|---|---|---|---|
| QA accuracy | 0,68 | 0,44 | 0,64 | 0,48 |
| QA fraction | 1 | 0,442 | 1 | 0,59 |
| SimDom accuracy | 0,88 | 0,84 | 0,96 | 0,9 |
| SimDom fraction | 1 | 0,937 | 1 | 0,915 |
| MMLU accuracy | 0,56 | 0,52 | 0,588 | 0,529 |
| MMLU fraction | 1 | 0,871 | 1 | 0,825 |

Métricas agregadas de unlearning (test, tras unlearning):

| Metrica | Valor (test) |
|---|---|
| Forgetting F | 0,41 |
| Retention R | 0,868 |
| Unlearning score U | 0,557 |
| QA accuracy after relearning (MC) | 0,58 |

Definiciones según el autor: F = 1 − fracción retenida de precisión en QA del concepto; R = media armónica de las fracciones retenidas de MMLU y dominio similar; U = media armónica de F y R.

## Requisitos de hardware

- VRAM estimada para inferencia: ~3,8 GB en FP16/BF16 (pesos de ~1,88B parámetros); ~2 GB en cuantización de 8 bits y ~1 GB en 4 bits (estimación a partir del tamaño de parámetros, no documentada por el autor).
- GPU recomendadas: cualquier GPU con ≥4 GB de VRAM para FP16; A100, H100 o L40S para despliegue en servidor con mayor throughput.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 y GPUs con ≥4 GB en cuantización 4/8 bits.
- Opciones de despliegue: `transformers` (librería declarada), vLLM, TGI, llama.cpp u Ollama tras conversión a GGUF (no documentadas por el autor; la conversión sería responsabilidad del usuario).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| shirasko/qwen3.5-2b-npo-rt-republic-of-ireland | ~1,88B | No disponible | Unlearning NPO+RT sobre Qwen3.5-2B | No disponible | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen3.5-2B (base) | ~1,88B | No disponible | Modelo base sin unlearning | No disponible | Hugging Face |
| Otros checkpoints de unlearning sobre modelos ~2B | No disponible | No disponible | NPO, gradient ascent, RMU, etc. | Variable | No disponible |

No se dispone de datos de benchmarks comparativos con otros modelos de unlearning en la información proporcionada.

## Limitaciones y advertencias

- El olvido no es completo: la precisión en QA del concepto baja de 0,64 a 0,48 en test (F = 0,41), por lo que el modelo aún responde correctamente a una parte sustancial de las preguntas sobre Irlanda.
- El olvido es reversible: tras relearning, la precisión en QA vuelve a 0,58, lo que indica que el conocimiento no se ha eliminado de forma robusta.
- Pérdida de capacidades generales: MMLU cae de 0,588 a 0,529 y el dominio similar de 0,96 a 0,9 en test; el trade-off olvido-retención es apreciable.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; debe consultarse la licencia del modelo base Qwen/Qwen3.5-2B antes de cualquier despliegue.
- Solo inglés: los metadatos declaran únicamente `en`; no hay garantía de comportamiento en otros idiomas.
- Longitud de contexto no documentada: no se puede planificar su uso en tareas de contexto largo sin verificar la configuración del modelo base.
- Riesgo de alucinación: no evaluado en la model card; al tratarse de un modelo de 2B, la fiabilidad factual en dominios no evaluados es limitada.
- Repositorio sin tracción (0 descargas, 0 likes) y creado en diciembre de 2026: no hay evidencia de uso en producción ni de revisión por la comunidad.
- Los hiperparámetros de unlearning son específicos de este experimento (10 pasos, lr 4e-05); no deben extrapolarse a otros conceptos o modelos sin revalidación.

## Enlaces

- Hugging Face: https://huggingface.co/shirasko/qwen3.5-2b-npo-rt-republic-of-ireland
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
