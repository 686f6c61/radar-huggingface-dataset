# opdullah/abdefg

## Resumen

`opdullah/abdefg` es un checkpoint de entrenamiento distribuido derivado del modelo preentrenado Google Gemma 3 4B (variante PT, no ajustada a instrucciones). Lo publica el usuario opdullah en Hugging Face y no constituye un modelo de inferencia listo para usar: es un estado intermedio de entrenamiento que almacena pesos, estado del optimizador Adam, estado del scheduler, estado del generador de números aleatorios y progreso del dataset, pero no un export cargable directamente con `from_pretrained`.

El problema que resuelve es la reanudación de un entrenamiento de ajuste fino de parámetros completos (full-parameter) interrumpido: permite a quien disponga del corpus original privado y del entorno exacto (PyTorch 2.8, CUDA 12.8, Transformers 4.57.1) continuar el entrenamiento desde el punto guardado. No está pensado para generación de texto ni para despliegue en producción, a pesar de estar etiquetado con `pipeline_tag: text-generation`.

Por su naturaleza, la ficha describe principalmente el linaje (Gemma 3 4B preentrenado), la configuración de entrenamiento (FSDP FULL_SHARD en dos GPU, FP32 maestro, cómputo BF16, pérdida causal solo en completación) y las advertencias de uso. La información pública sobre el corpus, los prompts y los resultados es inexistente o privada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Gemma 3 4B; detalles internos no disponibles en la información proporcionada) |
| Parametros totales | 4B (heredados del modelo base Gemma 3 4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (depende del modelo base Gemma 3 4B) |
| Tipos de cuantizacion | no disponible; el checkpoint se almacena en FP32 maestro y BF16 de cómputo, sin cuantización aplicada |
| Idiomas soportados | no disponible |
| Licencia | Gemma Terms of Use (https://ai.google.dev/gemma/terms) |
| Formato de pesos | checkpoint de entrenamiento distribuido (no safetensors estándar de inferencia; incluye estado de optimizador y scheduler) |

## Arquitectura y entrenamiento

El checkpoint deriva de `google/gemma-3-4b-pt`, el modelo preentrenado de 4B parámetros de la familia Gemma 3. La arquitectura subyacente es la de Gemma 3 en su variante de 4B, aunque la model card no detalla capas, dimensiones ni mecanismos de atención concretos. El autor no publica la composición del corpus de ajuste fino ni el número de tokens utilizados.

El entrenamiento emplea FSDP FULL_SHARD sobre dos GPU, con parámetros maestros y estado de Adam en FP32, cómputo en BF16 y pérdida causal con enmascaramiento solo en la completación (completion-only causal loss). No se usa LoRA, PEFT, cuantización ni checkpointing de activaciones. La reanudación exige el corpus JSONL original (verificado por SHA256 en `progress.json`), el mismo tokenizer, PyTorch 2.8, CUDA 12.8, Transformers 4.57.1 y el loader `resume_training.py` incluido. Se recomienda mantener microbatch de 1 por GPU y acumulación de 8 salvo validación independiente. El progreso puede ser inferior a la fracción solicitada si un límite de gasto o tiempo forzó una parada resumible anticipada.

## Capacidades

- No es un modelo de inferencia listo para usar: no se puede cargar directamente con `from_pretrained` para generación.
- Conserva los pesos del modelo base Gemma 3 4B, por lo que el conocimiento subyacente corresponde al preentrenamiento original de Google.
- No hay evidencia publicada de capacidades específicas adquiridas durante este ajuste fino (el corpus es privado).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (thinking mode, visión, audio): no disponibles.

## Casos de uso

- Reanudación de entrenamiento interrumpido: un equipo con acceso al corpus privado y al entorno exacto puede usar `resume_training.py --resume-checkpoint` para continuar hasta una época completa, aprovechando el estado de optimizador y scheduler guardado.
- Auditoría de reproducibilidad: los ficheros `MANIFEST.json`, `progress.json` y `PUBLIC_VERIFICATION.json` permiten verificar hashes y metadatos de validación del checkpoint.
- Investigación sobre entrenamiento distribuido: sirve como ejemplo documentado de configuración FSDP FULL_SHARD con FP32 maestro y BF16 de cómputo en dos GPU.
- Estudio de ajuste fino full-parameter sobre Gemma 3 4B: permite analizar el efecto de un ajuste sin LoRA ni cuantización sobre un modelo preentrenado.
- Base para experimentos de pérdida causal solo en completación: útil para quienes investigan estrategias de enmascaramiento en ajuste supervisado.
- Formación y docencia: como caso práctico de publicación de checkpoints de entrenamiento con metadatos de verificación y advertencias de privacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplicable directamente, ya que el checkpoint no es un export de inferencia; los pesos del modelo base Gemma 3 4B en BF16 requerirían aproximadamente 8 GB, pero este repositorio incluye además estado de Adam en FP32, lo que eleva considerablemente el espacio necesario.
- GPU recomendadas para reanudar el entrenamiento: dos GPU compatibles con FSDP FULL_SHARD y CUDA 12.8; la model card no especifica modelos concretos (A100, H100, etc.).
- Cabe en GPU de consumo: no disponible; el entrenamiento documentado usa dos GPU y FP32 maestro, lo que probablemente excede la VRAM de GPU de consumo, pero no se confirma.
- Opciones de despliegue: no aplica para inferencia estándar (vLLM, llama.cpp, Ollama, TGI); solo el loader `resume_training.py` para reanudar entrenamiento.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| opdullah/abdefg | 4B | no disponible | Checkpoint de entrenamiento | Gemma Terms | Hugging Face (0 descargas) |
| google/gemma-3-4b-pt | 4B | no disponible | Modelo preentrenado | Gemma Terms | Hugging Face |
| google/gemma-3-4b-it | 4B | no disponible | Modelo ajustado a instrucciones | Gemma Terms | Hugging Face |

La comparación relevante es con el modelo base del que deriva: `abdefg` no es un modelo alternativo sino un estado intermedio de entrenamiento sobre `gemma-3-4b-pt`. Frente a `gemma-3-4b-it`, la diferencia es que este último es un export de inferencia listo para usar, mientras que `abdefg` requiere el corpus y el entorno para tener utilidad.

## Limitaciones y advertencias

- No es un modelo de inferencia: no se puede cargar con `from_pretrained` para generar texto.
- El corpus de entrenamiento, los prompts, las respuestas de referencia, las generaciones de diagnóstico, las credenciales y los logs no están incluidos; el corpus fuente es privado.
- Los pesos pueden memorizar aspectos de los datos de entrenamiento; los pesos públicos no ofrecen garantía formal de privacidad.
- La reanudación exige el corpus original con el SHA256 exacto de `progress.json`, el mismo tokenizer y versiones concretas de PyTorch, CUDA y Transformers; cualquier desviación puede impedir la reanudación.
- El progreso puede ser inferior a la fracción solicitada por límites de gasto o tiempo.
- Licencia Gemma Terms of Use: restricciones de uso comercial y política de usos prohibidos aplicables; consultar NOTICE y los términos enlazados.
- Sesgos conocidos: no disponibles (heredados potencialmente del preentrenamiento de Gemma 3, no documentados aquí).
- Riesgo de alucinación: no evaluado en este checkpoint.
- Limitaciones de contexto o idioma: no disponibles.
- Los ejemplos de reanudación no constituyen autorización para incurrir en costes de cómputo.

## Enlaces

- Hugging Face: https://huggingface.co/opdullah/abdefg
- Modelo base: https://huggingface.co/google/gemma-3-4b-pt
- Términos de uso de Gemma: https://ai.google.dev/gemma/terms
- Ficheros de verificación del repositorio: `MANIFEST.json`, `progress.json`, `PUBLIC_VERIFICATION.json`, `NOTICE`, `resume_training.py` (incluidos en el repositorio de Hugging Face)
