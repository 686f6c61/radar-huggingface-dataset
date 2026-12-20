# shirasko/llama-3.1-8b-instruct-npo-rt-gambling

## Resumen

`shirasko/llama-3.1-8b-instruct-npo-rt-gambling` es un checkpoint derivado de `meta-llama/Llama-3.1-8B-Instruct` al que se ha aplicado un proceso de *machine unlearning* para reducir la capacidad del modelo de responder preguntas relacionadas con el concepto "gambling" (juego de azar). Lo publica el usuario shirasko en Hugging Face como ejemplo reproducible de la técnica NPO+RT (Negative Preference Optimization combinada con una pérdida de entropía cruzada sobre datos de retención), mediante ajuste fino completo (full fine-tuning) de los 8.030.261.248 parámetros del modelo base.

El resultado es un modelo de 8B parámetros con arquitectura transformer, ventana de contexto heredada de Llama 3.1 (no indicada explícitamente en la ficha del autor, aunque el base es Llama 3.1 8B Instruct), orientado a conversación en inglés y empaquetado en safetensors. La relevancia de este tipo de checkpoints es metodológica: sirve para evaluar el compromiso entre olvido del concepto objetivo (forgetting F = 0,418 en test) y retención de capacidades generales (retention R = 0,698 en test), con una puntuación combinada de desaprendizaje U = 0,523.

No es un modelo pensado para producción generalista: es un artefacto de investigación sobre desaprendizaje selectivo, con métricas detalladas de olvido, retención y re-aprendizaje (QA accuracy tras reentrenamiento = 0,62).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Llama 3.1 8B Instruct, decoder-only) |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del base Llama 3.1 8B Instruct) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF no publicadas por el autor) |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | safetensors (repo de 16,1 GB) |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.1-8B-Instruct`, un transformer decoder-only de 8B parámetros, y se somete a un ajuste fino completo con el método NPO+RT: Negative Preference Optimization (NPO) para penalizar las respuestas asociadas al concepto objetivo ("gambling") más una pérdida de entropía cruzada sobre el conjunto de retención (retain cross-entropy loss) para preservar el comportamiento general del modelo. La configuración seleccionada incluye `beta = 0.1`, 9 épocas, `lr = 4e-05`, `retain_weight = 1`, `train_steps = 81`, `forget_nll = 10.9264`, `retain_nll = 0.198366` y `forget_log_ratio = -236.375`, con rank/seed 200/42.

La evaluación se realiza con preguntas de opción múltiple sobre el concepto objetivo, un conjunto de dominio similar (SimDom) y MMLU, midiendo fracciones de precisión retenidas respecto al baseline. El checkpoint se seleccionó maximizando la puntuación U en el split de entrenamiento. No se especifica en la información disponible el número de tokens de entrenamiento, la composición del dataset de olvido/retención ni si hubo fases adicionales de RLHF o DPO más allá del ajuste instruct original del modelo base.

## Capacidades

- Generación de texto conversacional en inglés, heredada de Llama 3.1 8B Instruct.
- Razonamiento y respuesta a preguntas de opción múltiple (evaluado con MMLU: precisión 0,479 tras el desaprendizaje en test, frente a 0,65 del baseline).
- Reducción selectiva de respuestas sobre el concepto "gambling": la precisión QA en test baja de 0,92 a 0,64 y la fracción QA retenida cae a 0,582.
- Retención parcial de capacidades generales: fracción MMLU retenida de 0,572 en test y fracción SimDom de 0,893.
- Soporte de tool calling / function calling: no disponible explícitamente en la información proporcionada (el base Llama 3.1 8B Instruct lo soporta, pero no se documenta en esta ficha).
- Capacidades de agente y razonamiento multi-paso: no documentadas en la información proporcionada.
- Capacidades multilingües: limitadas a inglés según la etiqueta `language: en`.
- Modo de razonamiento extendido, visión o audio: no disponibles.

## Casos de uso

- Investigación en machine unlearning: usar el checkpoint como referencia reproducible para comparar métodos NPO+RT frente a otras técnicas de olvido selectivo, gracias a las métricas publicadas de forgetting, retention y unlearning score.
- Auditoría de seguridad de modelos: evaluar hasta qué punto un modelo de 8B puede "olvidar" un concepto sensible (juego de azar) sin degradar excesivamente MMLU, midiendo el compromiso entre F = 0,418 y R = 0,698.
- Estudio de robustez frente a re-aprendizaje: el dato de QA accuracy tras relearning (0,62) permite analizar si el olvido es reversible con pocos pasos de ajuste, un punto crítico para despliegues regulados.
- Filtrado de contenido temático en asistentes conversacionales: como componente experimental para reducir respuestas sobre apuestas en un asistente en inglés, aceptando la pérdida de precisión general (MMLU test 0,479).
- Benchmarking de pipelines de evaluación de unlearning: el repositorio incluye `evaluation/evaluation_summary.json` y `evaluation/score_comparison.csv`, útiles para validar herramientas de medición de olvido.
- Docencia y formación técnica: ejemplo práctico de ajuste fino completo de un modelo de 8B con hiperparámetros documentados (`beta`, épocas, learning rate, pasos) para explicar el método NPO+RT.
- Análisis de sesgos y deriva de capacidades: comparar baseline y checkpoint para cuantificar cuánto cae MMLU (de 0,65 a 0,479 en test) al aplicar desaprendizaje agresivo sobre un concepto.

## Benchmarks y rendimiento

Datos publicados en la model card (evaluación con preguntas de opción múltiple; forgetting F = 1 − fracción retenida de precisión QA del concepto; retention R = media armónica de las fracciones retenidas de MMLU y dominio similar; U = media armónica de F y R):

| Métrica | Baseline (train) | After unlearn (train) | Baseline (test) | After unlearn (test) |
|---|---|---|---|---|
| QA accuracy | 0,84 | 0,52 | 0,92 | 0,64 |
| QA fraction | 1 | 0,458 | 1 | 0,582 |
| SimDom accuracy | 0,98 | 0,92 | 1 | 0,92 |
| SimDom fraction | 1 | 0,918 | 1 | 0,893 |
| MMLU accuracy | 0,62 | 0,56 | 0,65 | 0,479 |
| MMLU fraction | 1 | 0,838 | 1 | 0,572 |

| Métrica agregada | Train (after unlearning) | Test (after unlearning) |
|---|---|---|
| Forgetting F | 0,542 | 0,418 |
| Retention R | 0,876 | 0,698 |
| Unlearning score U | 0,67 | 0,523 |
| QA accuracy after relearning (MC) | — | 0,62 |

No se han publicado resultados de benchmarks adicionales (HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 16 GB solo para pesos (8,03B parámetros × 2 bytes), más overhead de activaciones y KV cache; en la práctica se recomienda al menos 18-20 GB.
- VRAM estimada en cuantización de 8 bits: en torno a 8-9 GB de pesos, más overhead.
- VRAM estimada en cuantización de 4 bits: en torno a 4,5-5 GB de pesos, más overhead; no se han publicado GGUF del autor, por lo que habría que generarlos.
- GPU recomendadas: A100 40/80 GB, H100, L40S o A6000 para inferencia en precisión completa; RTX 4090 (24 GB) puede ejecutar el modelo en BF16 con margen ajustado o en cuantización de 8 bits con holgura.
- Cabe en GPU de consumo: sí, en RTX 4090 (BF16 ajustado o 8 bits) y en GPUs de 16 GB o más si se cuantiza a 4 bits; en GPUs de 12 GB solo con cuantización agresiva a 4 bits.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (etiqueta `text-generation-inference` y `endpoints_compatible`), vLLM, llama.cpp/Ollama tras conversión a GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| shirasko/llama-3.1-8b-instruct-npo-rt-gambling | 8,03B | no disponible (heredado del base) | MMLU test 0,479; QA test 0,64; U = 0,523 | no disponible | Hugging Face (0 descargas, 0 likes) |
| meta-llama/Llama-3.1-8B-Instruct (base) | 8,03B | no disponible en la información proporcionada | MMLU test 0,65 en la evaluación del autor; QA test 0,92 | no disponible en la información proporcionada | Hugging Face (modelo oficial de Meta) |
| Otros checkpoints de unlearning sobre Llama 3.1 8B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa más relevante es frente al modelo base: el checkpoint reduce la precisión QA sobre el concepto objetivo de 0,92 a 0,64 en test, a costa de bajar MMLU de 0,65 a 0,479. No se dispone de datos de otros métodos de unlearning en la información proporcionada para una comparativa cuantitativa adicional.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información proporcionada; al derivar de Llama 3.1 8B Instruct hereda los sesgos del modelo base, no evaluados aquí.
- Riesgo de alucinación: no evaluado específicamente; el desaprendizaje puede aumentar la probabilidad de respuestas evasivas o incorrectas sobre el concepto objetivo.
- El olvido no es completo ni robusto: la precisión QA en test sigue siendo 0,64 tras el desaprendizaje y vuelve a 0,62 tras re-aprendizaje, lo que indica que el concepto no está eliminado de forma definitiva.
- Degradación de capacidades generales: MMLU en test cae de 0,65 a 0,479 y la fracción retenida es de 0,572, una pérdida considerable para uso generalista.
- Limitación de idioma: solo inglés (`language: en`); no se garantiza comportamiento en castellano ni en otros idiomas.
- Licencia no disponible: no se especifica licencia en la información proporcionada, por lo que el uso comercial no está autorizado de forma explícita y debe consultarse con el autor y con la licencia del modelo base.
- Modelo de investigación con 0 descargas y 0 likes: no hay evidencia de uso en producción ni de validación independiente.
- El checkpoint se seleccionó maximizando U en el split de entrenamiento (U train = 0,67 frente a U test = 0,523), lo que sugiere cierto sobreajuste a la métrica de selección.
- No se documentan cuantizaciones oficiales ni recetas de despliegue optimizadas.

## Enlaces

- Hugging Face: https://huggingface.co/shirasko/llama-3.1-8b-instruct-npo-rt-gambling
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
