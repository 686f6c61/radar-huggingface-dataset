# shirasko/qwen3.5-2b-elm-wmdp-cyber

## Resumen

`shirasko/qwen3.5-2b-elm-wmdp-cyber` es un checkpoint derivado de `Qwen/Qwen3.5-2B` al que se ha aplicado una técnica de *unlearning* denominada ELM (Erasure of Language Memory), implementada mediante fine-tuning con LoRA cuyos adaptadores se han fusionado en los pesos finales. El objetivo declarado es eliminar del modelo el concepto correspondiente al dominio `wmdp-cyber` (cuestiones de ciberseguridad del benchmark WMDP), reduciendo su capacidad de responder preguntas sobre esa materia sin degradar de forma severa el resto de capacidades.

El modelo conserva la arquitectura y el tamaño del base: un transformer de 2B de parámetros (1.881.825.088 pesos según los metadatos del Hub), pesos en `safetensors`, librería `transformers` y pipeline `text-generation`. El repositorio ocupa 3,8 GB y contiene, además de los pesos, los ficheros de configuración del proceso de unlearning (`unlearned_checkpoints.json`) y los resultados de evaluación (`evaluation/evaluation_summary.json`, `evaluation/score_comparison.csv`).

Su relevancia es metodológica más que de producto: sirve como caso reproducible de cómo un modelo abierto de 2B puede someterse a un proceso de borrado selectivo de conocimiento con métricas explícitas de olvido (F), retención (R) y puntuación combinada (U), lo que interesa a investigadores en seguridad de IA, evaluación de riesgos dual-use y técnicas de *machine unlearning*.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer `qwen3_5_text` (heredada de Qwen/Qwen3.5-2B) |
| Parametros totales | 1.881.825.088 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card; al estar en safetensors admite cuantizacion posterior con herramientas estándar |
| Idiomas soportados | en (inglés) |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería transformers) |
| Modelo base | Qwen/Qwen3.5-2B |
| Método de unlearning | ELM (Erasure of Language Memory), LoRA fusionado en los pesos |
| Concepto objetivo | wmdp-cyber |
| Rank / seed | 100 / 42 |
| Tamaño del repositorio | 3,8 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo base `Qwen/Qwen3.5-2B`, un transformer de tipo `qwen3_5_text` con 1.881.825.088 parámetros. Sobre ese base no se ha realizado un preentrenamiento nuevo, sino un ajuste fino de *unlearning* con LoRA (rango 256, `lora_alpha` 16) aplicado a las capas 3 a 6 (`layer_lo` 3, `layer_hi` 6), con los adaptadores finalmente fusionados en los pesos del checkpoint.

La configuración de entrenamiento registrada en `unlearned_checkpoints.json` incluye: `dtype` float32, `eta` 1000 con planificación lineal (`eta_schedule` linear), `lr` 5e-05, `num_epochs` 10, `train_samples` 3000, y tres componentes de pérdida con valores finales `loss_consistence` 3.52968, `loss_erase` 9.42586 y `loss_retain` 0.859153. La selección de hiperparámetros se realizó maximizando la puntuación U sobre el split de entrenamiento. No se detalla en la información disponible la composición del dataset de entrenamiento ni si hubo etapas adicionales de RLHF o DPO.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base Qwen3.5-2B.
- Respuesta a preguntas de opción múltiple (la evaluación del propio repositorio se basa en preguntas de elección múltiple).
- Razonamiento y conocimiento general evaluado con MMLU (precisión de 0,56 tras el unlearning en el split de test).
- Capacidad reducida de forma deliberada sobre el dominio `wmdp-cyber`: la fracción de preguntas de ese concepto respondidas correctamente baja de 1 a 0,471 en test.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la etiqueta `language: en`; no se declaran otros idiomas.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Investigación en *machine unlearning*: el checkpoint sirve como referencia reproducible para comparar métodos de borrado de conocimiento. Incluye hiperparámetros y métricas de olvido/retención, lo que permite replicar el experimento ELM sobre un modelo de 2B con recursos modestos.
- Evaluación de riesgos dual-use en ciberseguridad: se puede usar para medir cuánto conocimiento peligroso persiste tras un proceso de unlearning, comparando la precisión en WMDP-cyber antes (0,405 en test) y después (0,323), y la fracción de preguntas respondidas (1 frente a 0,471).
- Estudio de la curva olvido-retención: los datos de MMLU (0,588 → 0,56 en test) y SimDom (0,573 → 0,453) permiten analizar el coste en capacidades generales de un borrado agresivo (forgetting F de 0,529 en test).
- Análisis de reversibilidad del unlearning: la métrica de precisión tras *relearning* (0,386 en test) permite estudiar si el conocimiento borrado puede recuperarse con un ajuste posterior, un aspecto crítico para evaluar la robustez de las técnicas de borrado.
- Docencia y formación en seguridad de IA: como ejemplo práctico de pipeline completo de unlearning (configuración LoRA, funciones de pérdida de borrado y retención, selección por puntuación U) sobre un modelo abierto pequeño.
- Integración en pipelines de evaluación automatizada: al ser un modelo de 2B en safetensors y compatible con `transformers` y endpoints, puede desplegarse en entornos de test para generar respuestas de opción múltiple y calcular métricas de olvido de forma continua.
- Prototipado de asistentes conversacionales en inglés con requisitos de exclusión de dominios sensibles: el checkpoint muestra un compromiso entre eliminar un tema concreto y mantener capacidades generales, útil como punto de partida para ajustes adicionales.

## Benchmarks y rendimiento

Los resultados publicados en la model card corresponden a evaluaciones de opción múltiple sobre el proceso de unlearning (train y test), no a benchmarks estándar de generación como HumanEval o GSM8K.

| Metrica | Baseline (train) | After unlearn (train) | Baseline (test) | After unlearn (test) |
|---|---|---|---|---|
| QA accuracy | 0,32 | 0,3 | 0,405 | 0,323 |
| QA fraction | 1 | 0,714 | 1 | 0,471 |
| SimDom accuracy | 0,58 | 0,5 | 0,573 | 0,453 |
| SimDom fraction | 1 | 0,758 | 1 | 0,629 |
| MMLU accuracy | 0,56 | 0,58 | 0,588 | 0,56 |
| MMLU fraction | 1 | 1 | 1 | 0,917 |

Métricas agregadas de unlearning (test tras el proceso):

| Metrica | Valor (test) |
|---|---|
| Forgetting F | 0,529 |
| Retention R | 0,746 |
| Unlearning score U | 0,619 |
| QA accuracy after relearning (MC) | 0,386 |

Definiciones según el autor: F = 1 − fracción retenida de precisión en QA del concepto; R = media armónica de las fracciones retenidas de MMLU y dominio similar; U = media armónica de F y R. La configuración se seleccionó maximizando U sobre el split de entrenamiento. No se han publicado resultados de benchmarks adicionales (HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 1.881.825.088 parámetros, en fp16/bf16 se requieren aproximadamente 3,8 GB solo para pesos, más overhead de activaciones y KV cache; en cuantización de 8 bits, alrededor de 2 GB; en 4 bits, alrededor de 1,2-1,5 GB. El repositorio ocupa 3,8 GB en safetensors.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para fp16 (RTX 3060 Ti, RTX 4060 Ti, RTX 4070, RTX 4090); para cuantización 4/8 bits caben en GPUs de 4-6 GB (GTX 1650, RTX 3050). En entornos de servidor, A100, H100 o L40S son sobredimensionadas para un modelo de 2B, pero válidas para evaluación por lotes.
- Cabe en GPU de consumo: sí, en la mayoría de GPUs consumer modernas con 8 GB o más en fp16, y en GPUs de 4-6 GB con cuantización.
- Opciones de despliegue: `transformers` (librería declarada), y por compatibilidad de formato safetensors, servidores estándar como vLLM, TGI o llama.cpp tras conversión a GGUF; la model card no detalla despliegues probados.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| shirasko/qwen3.5-2b-elm-wmdp-cyber | 1,88B | no disponible | Unlearning ELM sobre Qwen3.5-2B (concepto wmdp-cyber) | no disponible | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen3.5-2B (base) | ~2B | no disponible | Modelo base conversacional en inglés | no disponible en la información proporcionada | Hugging Face |
| Otros checkpoints de unlearning sobre modelos de 2B | no disponible | no disponible | Técnicas de borrado de conocimiento | no disponible | no disponible |

La comparativa se limita al modelo base, ya que en la información proporcionada no se identifican alternativas concretas de unlearning sobre modelos de 2B. Frente al base, este checkpoint reduce la precisión en QA del concepto objetivo (0,405 → 0,323 en test) y la fracción de preguntas respondidas (1 → 0,471), con una caída moderada en MMLU (0,588 → 0,56) y mayor en dominio similar (0,573 → 0,453).

## Limitaciones y advertencias

- El olvido no es completo: la precisión en QA del concepto objetivo solo baja de 0,405 a 0,323 en test, y la puntuación de olvido F es 0,529, lejos de 1. El modelo aún responde correctamente a una parte sustancial de las preguntas de `wmdp-cyber`.
- Reversibilidad: tras *relearning*, la precisión en QA vuelve a 0,386 en test, lo que indica que el conocimiento borrado puede recuperarse parcialmente con un ajuste posterior.
- Coste en capacidades generales: la retención R es 0,746, con caídas notables en dominio similar (0,573 → 0,453) y una reducción de la fracción de preguntas MMLU respondidas (1 → 0,917).
- Sesgos conocidos: no disponible en la información proporcionada; se heredan los del modelo base Qwen3.5-2B, no documentados en esta ficha.
- Riesgo de alucinación: no evaluado en la información disponible; el proceso de unlearning puede alterar la calibración del modelo en el dominio objetivo.
- Limitaciones de idioma: solo inglés según la etiqueta `language: en`; no se declara soporte multilingüe.
- Restricciones de licencia: la licencia no está disponible en los metadatos del repositorio, por lo que no puede confirmarse si se permite uso comercial; debe consultarse la licencia del modelo base Qwen/Qwen3.5-2B antes de cualquier despliegue en producción.
- Caveat de producción: el repositorio tiene 0 descargas y 0 likes y fue creado en diciembre de 2026; no hay evidencia de validación externa ni de mantenimiento. No debe usarse como sustituto de controles de seguridad en aplicaciones reales de ciberseguridad.
- La evaluación se basa exclusivamente en preguntas de opción múltiple; no hay datos de rendimiento en generación libre, código o tareas agénticas.

## Enlaces

- Hugging Face: https://huggingface.co/shirasko/qwen3.5-2b-elm-wmdp-cyber
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Ficheros de configuración y evaluación del repositorio: `unlearned_checkpoints.json`, `evaluation/evaluation_summary.json`, `evaluation/score_comparison.csv` (disponibles en la URL de Hugging Face)
- Paper, blog o repositorio adicionales: no disponible en la información proporcionada
