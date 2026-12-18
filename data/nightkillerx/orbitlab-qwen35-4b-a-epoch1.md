# NightKillerX/orbitlab-qwen35-4b-a-epoch1

## Resumen

OrbitLab Qwen3.5-4B A es un ajuste fino (fine-tuning) mediante LoRA en BF16 de una sola época sobre el modelo base Qwen/Qwen3.5-4B, publicado por el usuario NightKillerX en Hugging Face. El repositorio contiene únicamente los adaptadores o pesos derivados del entrenamiento, con un tamaño total de 0,1 GB, lo que indica que se distribuyen solo los tensores del adaptador y no el modelo completo.

El ajuste se ha realizado sobre un conjunto de datos de 10 075 filas de entrenamiento y 1 210 filas de validación, con entrenamiento restringido a las respuestas del asistente ("assistant-only"), lo que sugiere un caso de uso orientado a instrucciones o generación estructurada. La model card incluye una evaluación denominada "OrbitLab Student24" con una pérdida de validación de 0,069154 tras una época y 1 067 predicciones generadas sobre 1 067 casos del intérprete, aunque la precisión exacta en JSON aún no está puntuada.

El modelo es relevante como ejemplo de adaptación ligera de un modelo de 4 000 millones de parámetros para tareas específicas de generación estructurada, pero la información pública disponible es muy limitada: no se declaran licencia, idiomas soportados, arquitectura detallada ni resultados de benchmarks estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: Qwen/Qwen3.5-4B) |
| Parametros totales | no disponible (el nombre indica 4B en el modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el ajuste se realizó en BF16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base Qwen3.5-4B en la documentación proporcionada. El ajuste consiste en un LoRA en BF16 entrenado durante una sola época, con entrenamiento "assistant-only", es decir, la pérdida se calcula únicamente sobre los turnos del asistente. El conjunto de entrenamiento contiene 10 075 filas y el de validación 1 210 filas.

La model card reporta una pérdida de validación de 0,069154 tras la época de entrenamiento y 1 067 predicciones generadas sobre 1 067 casos del intérprete en la evaluación "OrbitLab Student24". La precisión exacta en JSON no está puntuada. No se indica si hubo RLHF, DPO u otras técnicas de alineación, ni se detalla la composición del dataset.

## Capacidades

- Generación de texto y respuestas a instrucciones, heredadas del modelo base Qwen3.5-4B.
- Generación de salida estructurada en JSON, según la evaluación incluida en la model card (precisión exacta aún no puntuada).
- Capacidad de seguir instrucciones restringidas a respuestas del asistente durante el ajuste.
- Capacidades de razonamiento, código, matemáticas, tool calling, agentes o multilingüismo: no disponibles en la información proporcionada.
- No se documentan modos especiales (thinking, visión, audio) en la información disponible.

## Casos de uso

- Generación de respuestas estructuradas en JSON: el ajuste se ha entrenado con pérdida assistant-only y se evalúa con precisión exacta en JSON, por lo que encaja en pipelines que requieren salidas parseables.
- Evaluación de tareas tipo intérprete: la model card reporta 1 067 casos de intérprete con predicciones generadas, lo que sugiere uso en tareas de interpretación o resolución de casos estructurados.
- Prototipado de asistentes especializados: al ser un LoRA ligero sobre un modelo de 4B, permite iterar rápidamente sobre dominios concretos sin reentrenar el modelo completo.
- Investigación en ajuste fino eficiente: sirve como referencia reproducible de un LoRA de una época con métricas de validación publicadas.
- Despliegue en entornos con recursos limitados: el tamaño del adaptador (0,1 GB) facilita su distribución y combinación con el modelo base en infraestructura modesta.
- Experimentación académica: útil para comparar estrategias de entrenamiento assistant-only frente a entrenamiento completo en tareas de generación estructurada.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---:|
| Pérdida de validación (1 época, 1 210 filas) | 0,069154 |
| Predicciones generadas (casos de intérprete) | 1 067 / 1 067 |
| Precisión exacta en JSON | No puntuada aún |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; al tratarse de un adaptador sobre un modelo base de 4B, la VRAM dependerá del modelo base y de la cuantización elegida.
- GPU recomendadas: no disponibles.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible.
- Opciones de despliegue: no documentadas; al usar formato safetensors, sería compatible con frameworks que carguen safetensors y el modelo base Qwen3.5-4B, pero no se especifica ninguno.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables ni datos de rendimiento frente a alternativas.

## Limitaciones y advertencias

- La model card advierte explícitamente de que la evaluación no es una evaluación GMAT de extremo a extremo.
- La precisión exacta en JSON no está puntuada, por lo que el rendimiento real en tareas estructuradas no está cuantificado.
- No se declara licencia, lo que impide confirmar si el uso comercial está permitido.
- No se declaran idiomas soportados ni longitud de contexto.
- El ajuste se realizó en una sola época con 10 075 filas; no hay información sobre sesgos, riesgo de alucinación ni robustez fuera del dominio de entrenamiento.
- El repositorio contiene solo 0,1 GB, por lo que es necesario descargar el modelo base Qwen/Qwen3.5-4B para su uso.
- No se documentan restricciones de producción, latencia ni requisitos de hardware.

## Enlaces

- Hugging Face: https://huggingface.co/NightKillerX/orbitlab-qwen35-4b-a-epoch1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Predicciones de evaluación: evaluation/e8ee4c9863da5d93/qwen_predictions.jsonl (ruta relativa dentro del repositorio)
- Metadatos de ejecución: evaluation/e8ee4c9863da5d93/run.json (ruta relativa dentro del repositorio)
