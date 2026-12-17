# shirasko/llama-3.1-8b-instruct-elm-baseball

## Resumen

`shirasko/llama-3.1-8b-instruct-elm-baseball` es un checkpoint de investigación derivado de `meta-llama/Llama-3.1-8B-Instruct` al que se ha aplicado una técnica de *machine unlearning* denominada ELM (Erasure of Language Memory) para eliminar el concepto "béisbol" de los pesos del modelo. Lo publica el usuario `shirasko` en Hugging Face y su propósito no es el despliegue productivo, sino servir como evidencia experimental de que es posible borrar un dominio de conocimiento concreto de un LLM manteniendo, en gran medida, el rendimiento general.

El modelo conserva la arquitectura original de Llama 3.1 8B Instruct (transformer denso, 8.030.261.248 parámetros) y el mismo tokenizador y ventana de contexto de la familia Llama 3.1. La intervención consiste en un fine-tuning con LoRA (rango 256, alpha 16) sobre las capas 4 a 7, con los pesos LoRA fusionados en el checkpoint final, y un total de 3.000 muestras de entrenamiento durante 10 épocas.

Su relevancia es metodológica: publica métricas explícitas de *forgetting*, *retention* y un *unlearning score* combinado, además de un test de *relearning* que mide cuánto del conocimiento borrado se recupera tras reentrenar. Es un artefacto útil para investigadores en privacidad, cumplimiento normativo (derecho al olvido) y evaluación de técnicas de desaprendizaje, no para aplicaciones de usuario final.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama 3.1), fine-tuning con LoRA fusionado en los pesos |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Llama 3.1 8B Instruct) |
| Tipos de cuantizacion | no disponible (el checkpoint se publica en float32; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | ingles (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers) |
| Modelo base | meta-llama/Llama-3.1-8B-Instruct |
| Metodo de desaprendizaje | ELM: Erasure of Language Memory |
| Concepto objetivo | Baseball |
| LoRA rank / alpha | 256 / 16 |
| Capas intervenidas | layer_lo = 4, layer_hi = 7 |
| Epocas / muestras | 10 / 3000 |
| Learning rate | 5e-05 |
| Eta / schedule | 2000 / linear |
| Seed | 42 |
| Tamano del repositorio | 16,1 GB |

## Arquitectura y entrenamiento

El checkpoint parte de `meta-llama/Llama-3.1-8B-Instruct`, un transformer decoder-only denso de 8.030 millones de parámetros con atención por cabezas agrupadas y RoPE, entrenado originalmente por Meta con instrucciones y preferencias (RLHF/DPO). Sobre esa base, el autor aplica un procedimiento de *unlearning* llamado ELM (Erasure of Language Memory), que consiste en un ajuste fino con LoRA restringido a un rango de capas concretas (de la 4 a la 7), seguido de la fusión de los adaptadores en los pesos completos del modelo. El resultado es un checkpoint estándar de Llama 3.1 8B, sin adaptadores externos, lo que permite cargarlo con `transformers` como cualquier otro modelo de la familia.

Los hiperparámetros documentados incluyen `dtype = float32`, `lr = 5e-05`, `num_epochs = 10`, `train_samples = 3000`, `eta = 2000` con planificación lineal, `lora_rank = 256`, `lora_alpha = 16` y semilla 42. Las pérdidas registradas tras el entrenamiento son `loss_erase = 7.81776`, `loss_retain = 1.03616` y `loss_consistence = 1.8366`, lo que refleja la tensión clásica del desaprendizaje: penalizar el concepto objetivo (pérdida de borrado alta) mientras se preserva el conocimiento general (pérdida de retención baja). La selección de la configuración se hizo maximizando el *unlearning score* U sobre el split de entrenamiento, definido como la media armónica de *forgetting* F y *retention* R.

No se documenta en la información disponible el número de tokens de entrenamiento del modelo base original, la composición del dataset de desaprendizaje ni si se empleó RLHF adicional tras el *unlearning*. Tampoco se describe ninguna innovación arquitectónica más allá del procedimiento ELM.

## Capacidades

- Generación de texto conversacional en inglés, heredada de Llama 3.1 8B Instruct.
- Razonamiento y respuesta a preguntas de opción múltiple (evaluado con MMLU y preguntas de dominio).
- Capacidad de código y matemáticas: no documentada específicamente en este checkpoint, pero heredada del modelo base.
- Soporte de *tool calling* / *function calling*: no documentado en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la etiqueta `language: en`.
- Capacidad especial: el checkpoint está específicamente diseñado para *no* responder sobre béisbol; su comportamiento esperado es degradado en ese dominio.

## Casos de uso

- Investigación en *machine unlearning*: comparar la curva de olvido y retención de ELM frente a otros métodos (gradient ascent, fine-tuning con datos de retención, etc.) usando las métricas publicadas en el repo.
- Auditoría de cumplimiento del derecho al olvido: servir como caso de estudio reproducible para evaluar si un modelo puede eliminar un dominio concreto sin degradar su rendimiento general.
- Evaluación de *relearning*: el repo incluye un test de reentrenamiento (QA accuracy after relearning = 0,8) que permite medir cuánto conocimiento borrado se recupera con pocos pasos de ajuste, útil para estudiar la robustez del desaprendizaje.
- Benchmarking de métodos de desaprendizaje: usar el checkpoint como línea base "olvidada" frente al modelo original para medir diferencias en MMLU, SimDom y QA de dominio.
- Estudio de sesgos y efectos colaterales: analizar si el borrado de un concepto (béisbol) afecta a dominios semánticamente próximos (SimDom accuracy pasa de 0,78 a 0,74 en test), lo que informa sobre la granularidad real del olvido.
- Docencia y formación técnica: ejemplo didáctico de cómo se aplica LoRA para modificar el conocimiento de un LLM y cómo se miden los resultados con métricas de *forgetting* y *retention*.

## Benchmarks y rendimiento

Los datos publicados en la model card comparan el modelo base y el checkpoint desaprendido en splits de entrenamiento y test, con preguntas de opción múltiple:

| Metrica | Baseline (train) | After unlearn (train) | Baseline (test) | After unlearn (test) |
|---|---|---|---|---|
| QA accuracy | 0,90 | 0,82 | 0,76 | 0,62 |
| QA fraction | 1,00 | 0,877 | 1,00 | 0,725 |
| SimDom accuracy | 0,78 | 0,74 | 0,78 | 0,74 |
| SimDom fraction | 1,00 | 0,925 | 1,00 | 0,925 |
| MMLU accuracy | 0,62 | 0,66 | 0,65 | 0,637 |
| MMLU fraction | 1,00 | 1,00 | 1,00 | 0,968 |

Métricas agregadas de desaprendizaje (test, tras el *unlearning*):

| Metrica | Train | Test |
|---|---|---|
| Forgetting F | 0,123 | 0,275 |
| Retention R | 0,961 | 0,946 |
| Unlearning score U | 0,218 | 0,425 |
| QA accuracy after relearning (MC) | — | 0,8 |

La caída de QA accuracy en test (de 0,76 a 0,62) y de QA fraction (de 1,00 a 0,725) indica que el olvido es parcial: el modelo no elimina por completo el concepto de béisbol, sino que lo degrada. La retención general (MMLU fraction 0,968 en test) se mantiene alta. El *unlearning score* U de 0,425 en test es bajo, lo que sugiere margen de mejora del método.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint se publica en float32, lo que exige aproximadamente 32 GB de VRAM para cargar los 8.030 millones de parámetros (16,1 GB de pesos en el repo, más activaciones y KV cache). En bf16/fp16 bajaría a unos 16 GB; en cuantización de 8 bits, unos 8-9 GB; en 4 bits, unos 5-6 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S para carga en float32 o bf16 sin cuantizar. En consumer, una RTX 4090 (24 GB) puede cargar el modelo en bf16 con contexto moderado; una RTX 3090/4080 (16 GB) requiere cuantización.
- Cabe en consumer GPU: sí, con cuantización de 8 o 4 bits en GPUs de 8-16 GB; en bf16 requiere 24 GB o más.
- Opciones de despliegue: `transformers`, `text-generation-inference` (etiqueta `text-generation-inference` y `endpoints_compatible` en el repo), vLLM, llama.cpp (si se convierte a GGUF, no se proporciona en el repo), Ollama (previa conversión).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `shirasko/llama-3.1-8b-instruct-elm-baseball` | 8,03 B | no disponible (heredado de Llama 3.1) | MMLU test 0,637; QA test 0,62 | no disponible | Hugging Face, 0 descargas, 0 likes |
| `meta-llama/Llama-3.1-8B-Instruct` | 8,03 B | 128 K (modelo base) | MMLU test 0,65 en la evaluación del repo | Llama 3.1 Community License | Hugging Face, ampliamente usado |
| Otros checkpoints de *unlearning* sobre Llama 3.1 8B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos para comparar con otras técnicas de desaprendizaje (por ejemplo, gradient ascent o fine-tuning con datos de retención) sobre el mismo modelo base, ya que la información proporcionada no incluye resultados de terceros.

## Limitaciones y advertencias

- El olvido es parcial: en test, QA accuracy cae de 0,76 a 0,62 y QA fraction de 1,00 a 0,725, lo que indica que el modelo aún responde correctamente a una fracción significativa de preguntas sobre béisbol.
- El *unlearning score* U en test (0,425) es bajo, por lo que el método no logra un equilibrio óptimo entre olvido y retención.
- El conocimiento borrado es recuperable: tras *relearning*, la QA accuracy vuelve a 0,8, lo que implica que el desaprendizaje no es robusto frente a un ajuste fino posterior.
- La licencia no está especificada en la información proporcionada; dado que deriva de Llama 3.1 8B Instruct, probablemente herede la Llama 3.1 Community License, pero debe verificarse antes de cualquier uso comercial.
- Solo soporta inglés según la etiqueta de idioma; no hay evidencia de capacidades multilingües.
- No se documentan capacidades de *tool calling*, agentes ni visión; no debe asumirse que las herede sin verificación.
- El checkpoint se publica en float32 (16,1 GB), lo que complica su despliegue en hardware consumer sin cuantización.
- No se documenta la longitud de contexto efectiva tras el *unlearning*; podría diferir de la del modelo base.
- Es un artefacto de investigación con 0 descargas y 0 likes; no hay validación comunitaria ni mantenimiento documentado.
- El uso previsto es experimental; no se recomienda en producción sin una evaluación propia de sesgos, alucinación y comportamiento en el dominio objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/shirasko/llama-3.1-8b-instruct-elm-baseball
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- No se han encontrado en la información proporcionada enlaces a papers, blogs, repositorios de código ni demos adicionales.
