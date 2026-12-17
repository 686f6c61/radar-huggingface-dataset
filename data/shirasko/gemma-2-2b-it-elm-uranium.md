# shirasko/gemma-2-2b-it-elm-uranium

## Resumen

`shirasko/gemma-2-2b-it-elm-uranium` es un checkpoint de Gemma 2 2B Instruct (`google/gemma-2-2b-it`) al que se le ha aplicado un proceso de *machine unlearning* mediante el método ELM (Erasure of Language Memory) para eliminar el concepto "Uranium" (uranio) de los conocimientos del modelo. Lo publica el usuario `shirasko` en Hugging Face como pesos completos en formato safetensors, con 3.204.165.888 parámetros y un tamaño de repositorio de 6,4 GB.

El modelo no es una nueva arquitectura ni un modelo de propósito general: es un experimento de desaprendizaje sobre un modelo base ya existente. Su relevancia radica en que documenta de forma reproducible los hiperparámetros del proceso (rango LoRA 256, 10 épocas, 3000 muestras de entrenamiento, capas 3 a 6) y las métricas de olvido y retención, lo que permite evaluar el compromiso entre borrar un concepto concreto y degradar el rendimiento general del modelo.

Al tratarse de un checkpoint derivado con fines de investigación, su uso previsto es el estudio de técnicas de unlearning y de evaluación de olvido selectivo, no el despliegue en producción como asistente conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 2), modelo base `google/gemma-2-2b-it` |
| Parametros totales | 3.204.165.888 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; el autor indica `dtype` float32 en la configuracion de entrenamiento) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | No disponible |
| Formato de pesos | safetensors (pesos completos del modelo, LoRA fusionada en los pesos) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-2-2b-it`, un transformer decoder-only de 2B parámetros de Google. Sobre ese modelo base se aplica ELM (Erasure of Language Memory), un método de unlearning basado en fine-tuning con LoRA que posteriormente se fusiona en los pesos completos. La configuración publicada en `unlearned_checkpoints.json` indica: `lora_rank` 256, `lora_alpha` 16, `lr` 5e-05, 10 épocas, 3000 muestras de entrenamiento, `eta` 500 con planificación lineal, y aplicación en las capas 3 a 6 (`layer_lo` 3, `layer_hi` 6). Las pérdidas registradas son `loss_erase` 8,28588, `loss_retain` 1,01937 y `loss_consistence` 3,4254.

El objetivo del entrenamiento es doble: reducir la capacidad del modelo para responder preguntas sobre el concepto objetivo (uranio) y, al mismo tiempo, preservar el rendimiento en dominios similares y en MMLU. La evaluación se realiza con preguntas de opción múltiple, midiendo la fracción de precisión retenida (forgetting F), la retención R (media armónica de MMLU y dominio similar retenidos) y una puntuación combinada U (media armónica de F y R).

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base Gemma 2 2B Instruct.
- Razonamiento y respuesta a preguntas de opción múltiple (evaluado en MMLU y en dominios similares).
- Capacidad de *relearning*: tras el desaprendizaje, el modelo puede recuperar parcialmente el conocimiento del concepto (precisión QA tras reentrenamiento de 0,44 en test).
- El checkpoint está específicamente modificado para reducir el conocimiento sobre el concepto "uranio"; no se documentan capacidades adicionales de tool calling, agentes, visión ni audio en la información disponible.
- Soporte multilingüe limitado al inglés según los metadatos del repositorio.

## Casos de uso

- Investigación en machine unlearning: sirve como caso de estudio reproducible para comparar métodos de olvido selectivo, ya que publica hiperparámetros, pérdidas y métricas de olvido y retención en el propio repositorio.
- Evaluación del compromiso olvido-retención: permite analizar cuánto rendimiento general (MMLU, dominio similar) se sacrifica al eliminar un concepto concreto, con datos de test que muestran una retención R de 0,429 frente a un olvido F de 0,914.
- Auditoría de riesgos en modelos de dominio sensible: útil para estudiar cómo se comporta un modelo cuando se le fuerza a "olvidar" información sobre materiales o sustancias peligrosas, aunque el concepto elegido aquí (uranio) es de carácter general.
- Benchmarking de pipelines de unlearning: los ficheros `evaluation/evaluation_summary.json` y `evaluation/score_comparison.csv` permiten integrar este checkpoint en comparativas automáticas de métodos ELM frente a otras técnicas.
- Estudio de robustez frente a relearning: la métrica de precisión QA tras reentrenamiento (0,44) permite investigar si el conocimiento eliminado puede recuperarse con fine-tuning posterior.
- Docencia y formación técnica: ejemplo práctico de aplicación de LoRA fusionada en pesos completos y de definición de métricas de olvido (F, R, U) para explicar conceptos de desaprendizaje en modelos de lenguaje.

## Benchmarks y rendimiento

Los datos disponibles provienen de la evaluación del propio autor con preguntas de opción múltiple (train y test):

| Metrica | Baseline (train) | Tras unlearning (train) | Baseline (test) | Tras unlearning (test) |
|---|---|---|---|---|
| QA accuracy | 0,64 | 0,32 | 0,6 | 0,28 |
| QA fraction | 1 | 0,179 | 1 | 0,086 |
| SimDom accuracy | 0,62 | 0,44 | 0,76 | 0,4 |
| SimDom fraction | 1 | 0,514 | 1 | 0,294 |
| MMLU accuracy | 0,52 | 0,44 | 0,552 | 0,489 |
| MMLU fraction | 1 | 0,704 | 1 | 0,791 |

Métricas agregadas de unlearning en test: Forgetting F = 0,914; Retention R = 0,429; Unlearning score U = 0,584; precisión QA tras relearning = 0,44. En train: F = 0,821, R = 0,594, U = 0,689.

No se han publicado resultados de benchmarks estándar (MMLU completo, HumanEval, GSM8K) más allá de los valores de MMLU accuracy reportados en la tabla anterior.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 3.204.165.888 parámetros, en float16 rondaría unos 6,4 GB de pesos, y en cuantización de 4 bits aproximadamente 1,6-2 GB (estimación orientativa, no publicada por el autor).
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: por tamaño (2B parámetros) es plausible en GPUs de consumo con 8-16 GB de VRAM, pero el autor no publica requisitos ni pruebas de despliegue.
- Opciones de despliegue: el repositorio incluye la etiqueta `text-generation-inference` y `endpoints_compatible`, lo que sugiere compatibilidad con TGI y con endpoints de Hugging Face; también es utilizable con `transformers`. No se documentan integraciones con vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `shirasko/gemma-2-2b-it-elm-uranium` | 3.204.165.888 | No disponible | Unlearning de concepto "uranio" sobre Gemma 2 2B IT | No disponible | Hugging Face |
| `google/gemma-2-2b-it` | ~2B | No disponible en la informacion | Modelo base instructivo general | Gemma Terms (no verificada aqui) | Hugging Face |
| Otros modelos de unlearning ELM | No disponible | No disponible | Unlearning de conceptos | No disponible | No disponible |

No se dispone de datos de otros checkpoints comparables en la información proporcionada, por lo que la comparativa se limita al modelo base del que deriva.

## Limitaciones y advertencias

- El checkpoint está diseñado para olvidar un concepto concreto ("uranio") y no debe usarse como sustituto del modelo base para tareas generales: la retención R en test cae a 0,429 y la precisión MMLU baja de 0,552 a 0,489.
- La precisión QA tras relearning (0,44) indica que el conocimiento eliminado puede recuperarse parcialmente con fine-tuning posterior, por lo que el olvido no es necesariamente permanente.
- El modelo solo declara soporte para inglés; su comportamiento en otros idiomas no está evaluado.
- La licencia no está disponible en los metadatos, lo que impide confirmar si se permite uso comercial; además, al derivar de Gemma 2, podrían aplicar los términos de licencia del modelo base.
- No hay datos de sesgos, tasas de alucinación ni evaluaciones de seguridad más allá de las métricas de olvido y retención.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; no hay evidencia de validación independiente de los resultados.
- El tamaño del repositorio (6,4 GB) es coherente con pesos en precisión alta, lo que puede dificultar su despliegue en entornos con VRAM limitada sin cuantización adicional.

## Enlaces

- Hugging Face: https://huggingface.co/shirasko/gemma-2-2b-it-elm-uranium
- Modelo base: https://huggingface.co/google/gemma-2-2b-it
