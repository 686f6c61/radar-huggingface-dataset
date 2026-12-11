# RS-ALF-Model/webshop-qwen3-1.7b-randfixed43-alllayer-lr1e-5-cp100-20261209

## Resumen

webshop-qwen3-1.7b-randfixed43-alllayer-lr1e-5-cp100-20261209 es un ajuste fino (fine-tuning) del modelo Qwen3-1.7B de Alibaba, publicado por el usuario RS-ALF-Model en Hugging Face. El modelo está especializado en el entorno WebShop, un banco de pruebas de compras electrónicas simuladas utilizado habitualmente para evaluar agentes que interactúan con entornos web mediante lenguaje natural. El nombre codifica la receta de entrenamiento: selección de capas "randfixed43", actualización de todas las capas, tasa de aprendizaje 1e-5 y checkpoint final en el paso 100.

El modelo parte de un checkpoint intermedio (`base-webshop-qwen3-1.7b-cp10`) y aplica un calentamiento de 10 pasos con tasa 1e-6 seguido de 90 pasos con tasa 1e-5, hasta el paso 100. La selección de capas afecta a las capas 1, 2, 5 y 6 (indexación desde uno). El autor reporta un éxito del 33,2 % en el conjunto Test500 de WebShop con decodificación no-thinking, temperatura 0,4 y horizonte de 15 pasos.

Se trata de un artefacto de investigación con cero descargas y cero likes en el momento de la consulta, orientado a experimentos de ajuste fino selectivo de capas sobre agentes de compra. No es un modelo de propósito general: su relevancia es acotada al estudio de técnicas de entrenamiento (selección de capas, tasas de aprendizaje, checkpoints) en tareas de agente dentro de WebShop.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3-1.7B) |
| Parametros totales | 1,7 mil millones (modelo base Qwen3-1.7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens de prompt y 512 de respuesta según la configuración de evaluación reportada; contexto nativo del base no disponible en la información |
| Tipos de cuantizacion | no disponible (solo se mencionan pesos FP32 retenidos sin fusionar en `keep/step_000100`) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 0,2 GB; pesos FP32 retenidos sin fusionar, requiere el checkpoint base) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del transformer decoder-only Qwen3-1.7B. El entrenamiento se realizó sobre el entorno WebShop con una estrategia de selección de capas denominada "randfixed43", que actualiza un subconjunto concreto de capas (1, 2, 5 y 6, indexación desde uno) sobre el conjunto "all" de candidatas. El proceso arranca desde el checkpoint `RS-ALF-Model/base-webshop-qwen3-1.7b-cp10`, aplica un calentamiento de los pasos 1 a 10 con tasa de aprendizaje 1e-6 y continúa de los pasos 11 a 100 con tasa 1e-5, finalizando en el paso 100.

El autor indica que los pesos retenidos en FP32 sin fusionar se encuentran en `keep/step_000100`, que el checkpoint base es necesario para reconstruir el modelo y que los ficheros del tokenizer se referencian desde la revisión oficial fijada del modelo base (sin modificar ni re-subir el vocabulario). También se indica que la reconstrucción en CPU se verificó tensor a tensor contra la fuente. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset más allá del entorno WebShop, ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento dentro del dominio de tareas de agente en WebShop (búsqueda de productos, selección de opciones, finalización de compra).
- Interacción multi-turno con el entorno WebShop mediante instrucciones en lenguaje natural.
- Decodificación en modo no-thinking (la evaluación reportada usa esta configuración).
- Soporte de tool calling / function calling: no disponible en la información.
- Soporte de agentes y razonamiento multi-paso: orientado específicamente a episodios de agente con horizonte de 15 pasos.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (visión, audio, thinking mode): no disponibles; la evaluación reportada es explícitamente no-thinking.

## Casos de uso

- Investigación en ajuste fino selectivo de capas: el modelo sirve como artefacto reproducible para estudiar cómo la selección de capas (1, 2, 5, 6) y la tasa de aprendizaje afectan al rendimiento en tareas de agente.
- Evaluación de agentes en WebShop: permite reproducir el protocolo Test500 (IDs 0-499, temperatura 0,4, prompt/respuesta 4096/512, horizonte 15) y comparar con otras recetas de entrenamiento.
- Baseline para experimentos de compra simulada: útil como punto de partida para comparar variantes de checkpoint, selección de capas o tasas de aprendizaje en el mismo entorno.
- Estudio de decodificación no-thinking en modelos pequeños: el modelo permite analizar el comportamiento de Qwen3-1.7B sin modo de razonamiento explícito en tareas de decisión secuencial.
- Reproducción de pipelines de reconstrucción de pesos: el autor documenta la verificación tensor a tensor en CPU y el uso de pesos FP32 sin fusionar, lo que facilita auditar el proceso de reconstrucción.
- Docencia y experimentación con licencia permisiva: al ser apache-2.0, puede usarse en entornos académicos para demostrar técnicas de fine-tuning sobre modelos de 1,7 mil millones de parámetros.

## Benchmarks y rendimiento

| Benchmark | Configuración | Métrica | Resultado |
|---|---|---|---|
| WebShop Test500 | IDs 0-499, no-thinking, temperatura 0,4, prompt/respuesta 4096/512, horizonte 15 | Success rate | 0,332000 |
| WebShop Test500 | misma configuración | Task score | 0,642213 |
| WebShop Test500 | misma configuración | Weighted score | 0,549149 |

No se han publicado resultados de benchmarks en la información disponible para MMLU, HumanEval, GSM8K ni otras tareas de propósito general.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; para un modelo de 1,7 mil millones de parámetros en FP16 se estiman del orden de 3,5-4 GB de pesos, y en FP32 alrededor de 7 GB, aunque esta estimación no procede de la información proporcionada.
- GPU recomendadas: no disponible en la información.
- Cabe en GPU de consumo: no confirmado en la información; por tamaño (1,7B) sería plausible en GPUs de consumo con suficiente VRAM, pero no se aporta dato oficial.
- Opciones de despliegue: no disponible; el autor indica que se requieren los pesos base y que los pesos retenidos están sin fusionar en `keep/step_000100`, lo que implica un paso de reconstrucción previo a cualquier despliegue.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en WebShop | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| webshop-qwen3-1.7b-randfixed43-alllayer-lr1e-5-cp100 | 1,7B | 4096/512 (config. de evaluación) | Success rate 0,332 en Test500 | apache-2.0 | Hugging Face (0 descargas) |
| Qwen3-1.7B (base) | 1,7B | no disponible | no disponible | apache-2.0 | Hugging Face |
| base-webshop-qwen3-1.7b-cp10 (checkpoint previo del mismo autor) | 1,7B | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que la comparación de rendimiento no puede completarse.

## Limitaciones y advertencias

- Modelo de investigación con cero descargas y cero likes: no hay evidencia de uso en producción ni validación externa.
- Especializado exclusivamente en el entorno WebShop; su rendimiento fuera de ese dominio no está documentado y probablemente sea limitado.
- Requiere el checkpoint base para reconstruir el modelo; los pesos retenidos están sin fusionar en FP32 (`keep/step_000100`), lo que añade complejidad operativa.
- Solo se suministra el paso 100 en esta carga manual; no hay checkpoints intermedios disponibles en el repo.
- El éxito reportado en Test500 es del 33,2 %, lo que indica una tasa de fallo elevada (aproximadamente dos tercios de los episodios no tienen éxito).
- Riesgo de alucinación: no evaluado en la información disponible.
- Sesgos conocidos: no documentados en la información disponible.
- Idiomas soportados: no disponibles; la evaluación reportada no especifica el idioma de los prompts.
- Licencia apache-2.0: permite uso comercial, pero el modelo hereda las limitaciones del base Qwen3-1.7B, cuyos términos no se detallan en la información.
- No se especifican requisitos de hardware ni opciones de despliegue validadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RS-ALF-Model/webshop-qwen3-1.7b-randfixed43-alllayer-lr1e-5-cp100-20261209
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Checkpoint previo del autor: https://huggingface.co/RS-ALF-Model/base-webshop-qwen3-1.7b-cp10
- Entorno WebShop: no disponible en la información proporcionada.
