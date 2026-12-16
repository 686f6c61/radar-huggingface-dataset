# posttrainllm/qwen3-4b-multibackend-distilled

## Resumen
`posttrainllm/qwen3-4b-multibackend-distilled` es un experimento archivado de destilación multibackend construido sobre Qwen3-4B y publicado por PostTrainLLM en formato MLX (compatible con Apple Silicon). El modelo parte de la arquitectura Qwen3ForCausalLM con 4.022.468.096 parámetros totales y pesos en BF16 Safetensors repartidos en dos shards (8,04 GB en total).

El objetivo del experimento era evaluar qué ocurre cuando un especialista en operaciones de ficheros recibe demostraciones de más backends. Según el registro del experimento, el modelo mantuvo un 100 % de acierto en tareas de operaciones de ficheros, pero cayó al 31 % en tareas fuera de ese dominio, frente al 59,6 % del modelo base. Esa transferencia negativa motivó que PostTrainLLM rechazara el candidato para uso general.

Es relevante ahora únicamente como artefacto de investigación sobre transferencia negativa y destilación multibackend, no como modelo de producción. El autor indica explícitamente que las predicciones crudas y el informe de evaluación a nivel de checkpoint faltan, por lo que las cifras deben tratarse como observaciones históricas del experimento nombrado y no como una puntuación establecida para esta revisión exacta del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer causal, decoder-only) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | en |
| Licencia | no disponible (los metadatos del Hub no especifican licencia) |
| Formato de pesos | Safetensors BF16 (dos shards, 8,04 GB combinados), indice de pesos, tokenizer y chat template |
| Libreria | MLX (mlx-lm) |
| Tamano del repo | 8,1 GB |
| Pipeline | text-generation |
| Descargas / likes | 13 / 0 |

## Arquitectura y entrenamiento
El checkpoint se basa en Qwen3-4B, un transformer causal decoder-only (`Qwen3ForCausalLM`) de 4.022.468.096 parámetros. Los pesos se distribuyen en dos shards Safetensors en BF16 con su índice, tokenizer y chat template, y el repositorio está etiquetado para la librería MLX, pensada para ejecución en hardware Apple Silicon.

El entrenamiento consistió en una destilación multibackend sobre un especialista en operaciones de ficheros: el modelo recibió demostraciones procedentes de varios backends. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF, DPO u otras. El resultado observado fue una retención total de la habilidad especializada (100 % en tareas de ficheros) acompañada de un deterioro marcado en tareas generales (31 % frente al 59,6 % del modelo base), un caso documentado de transferencia negativa.

## Capacidades
- Generación de texto conversacional en inglés (`text-generation`, `conversational`).
- Operaciones de ficheros: el experimento reporta un 100 % de acierto en las tareas de este dominio, como identificar extensiones o manipular nombres de ficheros.
- Capacidad degradada fuera del dominio de ficheros: 31 % en tareas no familiares, frente al 59,6 % del modelo base.
- No se documenta soporte de tool calling, function calling ni agentes multi-paso en la información disponible.
- No se documenta modo de razonamiento ni etiquetas think para este checkpoint.
- Capacidades multilingües: limitadas al inglés según los metadatos.
- No se documentan capacidades de visión, audio ni otras modalidades.

## Casos de uso
- Investigación sobre transferencia negativa: comparar estos pesos con un baseline congelado sobre el mismo conjunto de tareas de ficheros y un conjunto separado de peticiones no familiares, puntuando ambos por separado para medir el deterioro.
- Análisis de destilación multibackend: estudiar cómo la mezcla de demostraciones de varios backends afecta a la retención de una habilidad especializada frente a la generalización.
- Evaluación de robustez de especialistas: usar el checkpoint como caso de estudio de sobreespecialización en pipelines de evaluación de modelos ajustados.
- Pruebas de carga en MLX: validar el flujo `mlx_lm.generate` con el prompt de ejemplo del autor (identificar qué fichero termina en `.md` entre `draft.txt` y `notes.md`) como comprobación de carga sugerida, no ejecutada contra esta revisión.
- Docencia y divulgación: ilustrar con un artefacto real y reproducible por qué un ajuste que mejora en una tarea puede empeorar en tareas generales.
- Auditoría de artefactos públicos: analizar la brecha de evidencia (falta de predicciones crudas e informe de evaluación por checkpoint) como ejemplo de trazabilidad insuficiente en publicaciones de modelos.

## Benchmarks y rendimiento
Los únicos datos disponibles son las observaciones del experimento registrado por el autor, no una evaluación de esta revisión del Hub:

| Evaluacion | Este checkpoint (experimento) | Modelo base |
|---|---|---|
| Tareas de operaciones de ficheros | 100 % | no disponible |
| Tareas fuera del dominio de ficheros | 31 % | 59,6 % |

El autor advierte que faltan las predicciones crudas y el informe de evaluación a nivel de checkpoint, y que el archivo no establece una puntuación para esta revisión exacta del Hub. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: con pesos BF16 de 8,04 GB, se necesitan aproximadamente 8-10 GB de memoria para cargar el modelo, más el espacio del KV cache según la longitud de contexto (no disponible).
- GPU recomendadas: el repositorio está orientado a MLX, por lo que el objetivo principal es Apple Silicon (series M). Para ejecución en GPU NVIDIA sería necesario convertir los pesos a otro formato, no documentado.
- Cabe en GPU de consumo: en Apple Silicon con memoria unificada de 16 GB o superior es viable en BF16; en GPUs NVIDIA de consumo requeriría cuantización, no disponible en el repo.
- Opciones de despliegue: `mlx-lm` (comando `mlx_lm.generate` documentado por el autor). No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| posttrainllm/qwen3-4b-multibackend-distilled | 4.022.468.096 | no disponible | 100 % ficheros / 31 % fuera de dominio (experimento) | no disponible | Hub, formato MLX |
| Qwen3-4B (base) | ~4B | no disponible | 59,6 % en tareas fuera de dominio (referencia del autor) | no disponible en esta ficha | Hub |
| Otras alternativas de ~4B | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación documentada es frente al modelo base Qwen3-4B, que supera a este checkpoint en tareas generales (59,6 % frente a 31 %).

## Limitaciones y advertencias
- Artefacto rechazado por el propio autor para uso general: es un experimento archivado, no un modelo listo para producción.
- Transferencia negativa demostrada: pierde más de la mitad del rendimiento del modelo base en tareas fuera del dominio de ficheros (31 % frente a 59,6 %).
- Brecha de evidencia: faltan predicciones crudas e informe de evaluación por checkpoint; las cifras son observaciones históricas y no una evaluación de esta revisión del Hub.
- Licencia no especificada en los metadatos del Hub: es obligatorio confirmar permisos antes de redistribuir o usar comercialmente.
- Idioma limitado al inglés.
- Riesgo de alucinación y de llamadas a herramientas incorrectas: el autor recomienda usar ficheros simulados (mock) e inspeccionar el texto generado antes de permitir cualquier llamada a herramientas.
- Longitud de contexto no documentada.
- Formato MLX: no hay pesos GGUF ni cuantizaciones publicadas, lo que restringe el despliegue fuera de Apple Silicon.
- Sesgos conocidos: no disponibles.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/posttrainllm/qwen3-4b-multibackend-distilled
- Listado de ficheros fijado (revisión e0b97e20): https://huggingface.co/posttrainllm/qwen3-4b-multibackend-distilled/tree/e0b97e20ede7570a341abf5c3d47bac99c6deb78
- Configuración (config.json): https://huggingface.co/posttrainllm/qwen3-4b-multibackend-distilled/blob/e0b97e20ede7570a341abf5c3d47bac99c6deb78/config.json
- Registro del experimento (PostTrainLLM): https://github.com/PostTrainLLM/posttrainllm/blob/5b6455a1f04ef4c1f26dacda316003f477cc877d/docs/factory/public-artifacts.md?plain=1#L289-L309
- Inventario de evaluación (PostTrainLLM): https://github.com/PostTrainLLM/posttrainllm/blob/5b6455a1f04ef4c1f26dacda316003f477cc877d/docs/factory/report-card-cohort.md?plain=1#L54
- Evidencia y limitaciones del experimento: https://posttrainllm.com/artifacts/qwen3-4b-multibackend-distilled
- MLX LM: https://github.com/ml-explore/mlx-lm
