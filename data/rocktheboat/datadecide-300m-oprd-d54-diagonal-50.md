# RockTheBoat/DataDecide-300M-OPRD-D54-DIAGONAL-50

## Resumen
DataDecide-300M-OPRD-D54-DIAGONAL-50 es un modelo experimental de investigación publicado por el usuario RockTheBoat en Hugging Face. Se trata de una ejecución de destilación de conocimiento con el método OPRD (on-policy policy refinement distillation, segun la nomenclatura del autor) sobre el modelo base allenai/DataDecide-dolma1_7-300M, un transformer de ~371 millones de parámetros de la familia Llama entrenado por AI2 como punto de referencia del benchmark DataDecide. El experimento parte del checkpoint step42500-seed-default y toma como profesor el checkpoint step45787-seed-default del mismo modelo.

El modelo resuelve una pregunta muy concreta de investigación: cuánto se puede mejorar la pérdida de validación de un modelo base pequeño aplicando 50 pasos de destilación con hiperparámetros concretos (batch 64, pico de learning rate 2e-05). El autor reporta una NLL en el conjunto held-out de Dolma de 2.3589886 frente a 2.3606719 del modelo de partida, una mejora de ~0,0017 nats que se considera marginal.

Es relevante únicamente como artefacto reproducible de experimentación: no es un modelo listo para producción, no tiene licencia declarada en los metadatos del Hub y no incluye documentación sobre idiomas o cuantizaciones. Los pesos están convertidos a la arquitectura Llama y publicados en formato safetensors, lo que facilita inspeccionarlos con las herramientas del ecosistema Transformers.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (modelo base DataDecide-dolma1_7-300M) |
| Parámetros totales | 371.491.840 (según metadatos del Hub) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamaño del repositorio | 0,7 GB |
| Tag/pipeline | no disponible |

## Arquitectura y entrenamiento
La arquitectura es heredada del modelo base allenai/DataDecide-dolma1_7-300M, un transformer denso estándar tipo Llama con 371,5M de parámetros, entrenado originalmente por AI2 sobre el corpus Dolma 1.7 dentro del proyecto DataDecide. El experimento consistió en 50 pasos de destilación de conocimiento con OPRD (según los tags de la model card), arrancando del checkpoint step42500-seed-default y usando como profesor el checkpoint step45787-seed-default del mismo modelo base. La configuración declarada es batch 64 y learning rate máximo de 2e-05.

El resultado se mide únicamente en NLL sobre el conjunto de validación held-out de Dolma: 2.3589886 frente a 2.3606719 del modelo de partida. No se documenta el optimizador, la composición exacta del batch, la temperatura o la función de pérdida de destilación, ni si hubo fases de RLHF, DPO u otros ajustes posteriores. Los pesos se convirtieron posteriormente a la arquitectura Llama y se publicaron en safetensors.

## Capacidades
- Generación de texto autoregresiva básica, heredada del modelo base DataDecide.
- Predicción de siguiente token y evaluación de perplejidad (NLL) sobre texto en inglés del corpus Dolma.
- Capacidad de razonamiento y generación de código: limitada y no evaluada; no hay benchmarks publicados.
- Tool calling / function calling: no disponible.
- Uso como agente o razonamiento multi-paso: no disponible.
- Multilingüismo: no disponible; el entrenamiento original de DataDecide se centró en Dolma 1.7, principalmente inglés.
- Modo thinking: no disponible.

## Casos de uso
- Reproducción de experimentos de destilación: sirve como punto de referencia controlado para validar implementaciones de OPRD y comparar mejoras de NLL sobre el checkpoint step42500-seed-default, dado que la configuración es reproducible y los pesos están publicados.
- Investigación sobre escalado de datos y curricula: permite inspeccionar cómo 50 pasos de destilación afectan a un modelo pequeño frente a los checkpoints intermedios de DataDecide, con NLL medible en Dolma.
- Análisis de sensibilidad de hiperparámetros: el experimento D54-DIAGONAL puede emplearse como base para estudiar cómo cambia la pérdida con distintos learning rates o números de pasos, aunque el autor solo publica este punto.
- Validación de infraestructura de entrenamiento distribuido: su tamaño (370M parámetros, ~0,7 GB) permite ejecutar el pipeline de destilación en una sola GPU, lo que resulta útil para depurar código antes de escalar a modelos mayores.
- Estudio de transferencia de checkpoints: el modelo destilado desde el checkpoint 45787 al 42500 se puede usar para medir cuánta información del profesor se recupera con un número limitado de pasos, en el marco de la investigación de destilación on-policy.
- Benchmarking de herramientas de evaluación: los pesos en safetensors con arquitectura Llama permiten validar pipelines de evaluación de pérdida (perplejidad) en dolma o en datasets derivados, aunque no hay métricas de tarea publicadas.

## Benchmarks y rendimiento
Solo se ha publicado la NLL en validación held-out de Dolma, no hay benchmarks de tareas.

| Modelo | NLL Dolma held-out | Notas |
|---|---|---|
| DataDecide-300M-OPRD-D54-DIAGONAL-50 (este) | 2.3589886 | 50 pasos, batch 64, LR 2e-05 |
| Checkpoint de partida step42500-seed-default | 2.3606719 | Modelo base sin destilar |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los dos valores anteriores son de la model card del autor.

## Requisitos de hardware
- VRAM estimada para inferencia en FP16/BF16: ~0,75–1 GB solo para los pesos (371,5M × 2 bytes ≈ 0,74 GB), más overhead de activaciones y caché KV; en práctica, alrededor de 1,5–2 GB según longitud de secuencia.
- VRAM en cuantización int8 (~4 bits por parámetro): aproximadamente 0,3–0,5 GB de pesos; en int8 completo, ~0,4 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para inferencia corta; una RTX 3060/4090 es más que suficiente. Para entrenar o continuar la destilación con batch 64 conviene una GPU de 16–24 GB o superior (A100, H100, RTX 4090).
- Cabe con holgura en GPUs de consumo (GTX 1660, RTX 2060, RTX 3060, RTX 4090).
- Opciones de despliegue: al ser un checkpoint Llama en safetensors, es compatible con Transformers, vLLM, TGI y llama.cpp (previa conversión a GGUF). No hay pruebas publicadas de compatibilidad con Ollama ni de latencia o throughput.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RockTheBoat/DataDecide-300M-OPRD-D54-DIAGONAL-50 | 371,5M | no disponible | NLL Dolma 2.3589886 | no disponible | Hugging Face, 0 descargas, 0 likes |
| allenai/DataDecide-dolma1_7-300M | ~300M (según nombre) | no disponible | Punto de partida del benchmark DataDecide; NLL no publicada en esta ficha | Licencia del proyecto DataDecide (no detallada aquí) | Hugging Face, proyecto público de AI2 |
| Checkpoint step42500-seed-default del modelo base | ~300M | no disponible | NLL Dolma 2.3606719 (según model card) | ídem base | ídem base |

La comparación es limitada porque este es un experimento puntual de destilación sin benchmarks de tarea. Para una evaluación exhaustiva habría que comparar contra los checkpoints intermedios de DataDecide en la misma configuración de evaluación.

## Limitaciones y advertencias
- Es un modelo experimental de investigación, no un modelo orientado a producción; los tags incluyen "experimental".
- La mejora sobre el modelo de partida es marginal (0,0017 nats de NLL) y no se ha validado en tareas downstream.
- No se declara licencia en los metadatos del Hub; antes de cualquier reutilización comercial habría que consultar la licencia del modelo base allenai/DataDecide-dolma1_7-300M y del proyecto DataDecide.
- No hay información sobre sesgos, filtraciones de datos ni alineación de seguridad; al entrenarse sobre Dolma 1.7 heredará los sesgos y limitaciones de ese corpus.
- Riesgo de alucinación y calidad de generación: no evaluados; un modelo de este tamaño (300M) tiene una capacidad de razonamiento intrínsecamente limitada.
- Solo se documentan 50 pasos de destilación, por lo que el modelo está lejos de un ajuste fino completo.
- No hay datos sobre idiomas soportados; el punto de partida está entrenado principalmente en inglés.
- La model card no detalla la función de pérdida ni el algoritmo de OPRD, lo que dificulta su reproducción exacta sin consultar el repositorio de código.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/RockTheBoat/DataDecide-300M-OPRD-D54-DIAGONAL-50
- Modelo base: https://huggingface.co/allenai/DataDecide-dolma1_7-300M
- Código de entrenamiento (enlace de la model card): https://github.com/adamo1139/OPRD-Link/tree/dca9246/olmicro
- No se han encontrado más enlaces en la búsqueda web proporcionada.
