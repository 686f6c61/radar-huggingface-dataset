# PGCodeLLM/overfitting-rl

## Resumen

PGCodeLLM/overfitting-rl es un repositorio de checkpoints de investigación publicado por el usuario PGCodeLLM en Hugging Face, etiquetado como reinforcement-learning, grpo y overfitting. No se trata de un modelo base entrenado desde cero, sino de un archivo de artefactos de entrenamiento que documenta dos ejecuciones de ajuste fino con GRPO (Group Relative Policy Optimization) orientadas a estudiar el sobreajuste: una sobre Qwen3.6-35B-A3B y otra sobre Inkling-2-mini.

El repositorio contiene únicamente el checkpoint final de cada ejecución. Para Qwen3.6-35B-A3B se almacena un checkpoint nativo de parámetros completos en formato Megatron torch_dist (8 fragmentos de pesos y 3 ficheros de metadatos), que requiere un cargador nativo compatible y no es exportable mediante `from_pretrained` de Transformers. Para Inkling-2-mini se almacena un adaptador LoRA que depende del modelo base correspondiente.

Su relevancia es metodológica más que de producto: sirve como material reproducible para investigar dinámicas de sobreajuste bajo RL, comparar el comportamiento de un ajuste de parámetros completos frente a un adaptador LoRA, y auditar la trazabilidad de los artefactos mediante ficheros SHA256SUMS y un MIGRATION_MANIFEST.json que registra versiones y hashes inmutables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (checkpoints derivados de Qwen3.6-35B-A3B e Inkling-2-mini; la arquitectura del repositorio no se documenta) |
| Parametros totales | no disponible (el repo ocupa 70,9 GB; el modelo base citado es Qwen3.6-35B-A3B) |
| Parametros activos | no disponible |
| Longitud de contexto | 64K durante el entrenamiento (según la model card) |
| Tipos de cuantizacion | no disponible (solo safetensors y formato nativo Megatron torch_dist) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors; checkpoint nativo Megatron torch_dist (8 shards + 3 ficheros de metadatos) para Qwen; adaptador LoRA para Inkling |

## Arquitectura y entrenamiento

El repositorio no define una arquitectura propia: agrupa dos ejecuciones de ajuste fino con GRPO sobre modelos preexistentes. La ejecución principal usa Qwen3.6-35B-A3B con entrenamiento de parámetros completos en Modal/Dojo, con un total de 20 actualizaciones acumuladas (2 iniciales más 18 reanudadas), entrenamiento e inferencia asíncronos y separados en 4 GPU H200 por lado, 8 tareas fijas con 16 muestras cada una, contexto de 64K y tasa de aprendizaje de 1e-6. La reanudación de las 18 actualizaciones reinició el estado del optimizador, un detalle relevante para interpretar la curva de entrenamiento.

La segunda ejecución usa Inkling-2-mini en Tinker con 20 actualizaciones y produce un adaptador LoRA, lo que permite contrastar el sobreajuste en un régimen de bajo rango frente al ajuste completo. El repositorio solo conserva el checkpoint final de cada ejecución. La trazabilidad se apoya en ficheros SHA256SUMS relativos a cada directorio step20 y en MIGRATION_MANIFEST.json, que registra versiones de origen y hashes de ficheros. No se documentan composición del dataset, volumen de tokens ni uso de RLHF/DPO adicional.

## Capacidades

- No se documentan capacidades funcionales propias del repositorio: es un archivo de checkpoints, no un modelo listo para inferencia directa.
- Las capacidades efectivas heredan de los modelos base Qwen3.6-35B-A3B e Inkling-2-mini, cuyas model cards no se incluyen en la información disponible.
- El ajuste se realizó con GRPO sobre 8 tareas fijas con 16 muestras, orientado a estudiar sobreajuste, no a maximizar cobertura de tareas.
- No se declara soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se declaran capacidades multilingües ni modos especiales (thinking, visión, audio).
- El checkpoint de Qwen requiere un cargador nativo Megatron; el de Inkling requiere el modelo base y su configuración de adaptador.

## Casos de uso

- Investigación sobre sobreajuste en RL: reproducir la curva de entrenamiento con 8 tareas fijas y 16 muestras para medir la brecha entre rendimiento en tareas de entrenamiento y generalización, usando el checkpoint final como referencia del estado sobreajustado.
- Comparativa full-parameter frente a LoRA: contrastar el checkpoint nativo de Qwen3.6-35B-A3B con el adaptador LoRA de Inkling-2-mini para estudiar cómo difiere la dinámica de sobreajuste según el régimen de actualización.
- Auditoría de artefactos de entrenamiento: validar la integridad de los ficheros con SHA256SUMS y MIGRATION_MANIFEST.json en pipelines de CI que verifiquen hashes antes de cargar checkpoints en producción o en réplicas de experimentos.
- Estudio de reanudación de entrenamiento: analizar el efecto del reinicio del estado del optimizador en las 18 actualizaciones reanudadas, comparando métricas antes y después de la reanudación con el checkpoint final como punto de control.
- Docencia y formación en RL: usar el repositorio como ejemplo práctico de configuración GRPO asíncrona con separación de entrenamiento e inferencia en 4 GPU H200 por lado y contexto de 64K.
- Reproducción de infraestructura: servir de plantilla para montar ejecuciones en Modal/Dojo y Tinker con las mismas condiciones (LR 1e-6, 8 tareas, 16 muestras) y comparar resultados entre plataformas.
- Evaluación de formatos de checkpoint: estudiar los requisitos de carga de un archivo Megatron torch_dist con 8 shards frente a un adaptador LoRA, útil para diseñar estrategias de almacenamiento y migración.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repo ocupa 70,9 GB, lo que da una cota inferior del almacenamiento necesario para los pesos, pero no se documenta el consumo en inferencia.
- GPU recomendadas: la model card cita 4 GPU H200 para entrenamiento y 4 GPU H200 para inferencia durante las ejecuciones, en configuración asíncrona y separada.
- Viabilidad en GPU de consumo: no documentada. Un checkpoint de parámetros completos de un modelo de la clase 35B-A3B en safetensors no cabe en GPU de consumo sin cuantización, y no se ofrecen ficheros cuantizados.
- Opciones de despliegue: el checkpoint de Qwen exige un cargador nativo compatible con Megatron torch_dist y no es exportable con `from_pretrained` de Transformers; el adaptador de Inkling requiere el modelo base y su configuración de adaptador. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PGCodeLLM/overfitting-rl (Qwen3.6-35B-A3B, step20) | no disponible (base citada 35B-A3B) | 64K en entrenamiento | Megatron torch_dist + safetensors | no disponible | Checkpoint final únicamente |
| PGCodeLLM/overfitting-rl (Inkling-2-mini, step20) | no disponible | no disponible | Adaptador LoRA | no disponible | Checkpoint final únicamente |
| Modelo base Qwen3.6-35B-A3B | 35B totales, A3B activos (según nomenclatura) | no disponible en esta ficha | safetensors | no disponible | Modelo base público, sujeto a su propia licencia |
| Modelo base Inkling-2-mini | no disponible | no disponible | no disponible | no disponible | Modelo base público, sujeto a su propia licencia |

No se dispone de datos de benchmarks ni de especificaciones completas de los modelos base en la información proporcionada, por lo que la comparación se limita a formato, disponibilidad y condiciones de entrenamiento.

## Limitaciones y advertencias

- El repositorio contiene solo el checkpoint final de cada ejecución; no hay checkpoints intermedios para trazar la evolución del sobreajuste paso a paso.
- La reanudación de 18 actualizaciones reinició el estado del optimizador, lo que puede introducir discontinuidades en la dinámica de entrenamiento y complica la comparación con una ejecución continua.
- El checkpoint de Qwen no es un export de Transformers: requiere un cargador nativo Megatron y no se puede cargar con `from_pretrained`, lo que limita su uso directo en ecosistemas estándar.
- El adaptador de Inkling depende del modelo base correspondiente; sin él, el artefacto no es utilizable.
- No se documentan licencia, idiomas ni composición del dataset de entrenamiento, lo que impide evaluar restricciones de uso comercial y sesgos.
- El ajuste se realizó sobre 8 tareas fijas con 16 muestras, un régimen deliberadamente estrecho que favorece el sobreajuste; no debe interpretarse como un modelo de propósito general.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible; al heredar de los modelos base, arrastran sus limitaciones sin que se documenten aquí.
- No hay ficheros cuantizados publicados, por lo que el despliegue en hardware de consumo no está soportado de forma documentada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/PGCodeLLM/overfitting-rl
- Checkpoint nativo de Qwen3.6-35B-A3B (Modal/Dojo, step20): https://huggingface.co/PGCodeLLM/overfitting-rl/tree/main/qwen3.6-35b-a3b/modal/step20/
- Adaptador LoRA de Inkling-2-mini (Tinker, step20): https://huggingface.co/PGCodeLLM/overfitting-rl/tree/main/inkling-2-mini/tinker/step20/
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
