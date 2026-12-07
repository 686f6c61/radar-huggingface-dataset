# zimplex/roboturn-pear-rl-task512-curriculum-lr1e6-b32-20261129

## Resumen

Roboturn PEAR-RL curriculum es un checkpoint de investigación publicado por el usuario zimplex en Hugging Face. Se trata de una exportación de pesos derivada de un modelo base denominado Qwen3.8-27B, sometida a un proceso de aprendizaje por refuerzo (PEAR-RL) con un currículo de tareas estructurado en etapas. El checkpoint corresponde al paso 100 de un entrenamiento configurado para 100 pasos, con un ritmo de aprendizaje de 1e-6, 32 grupos de prompts y 8 rollouts por grupo.

El modelo está orientado a tareas de razonamiento multi-turno y modalidad imagen-texto, con una ventana de contexto declarada de 122.880 tokens (8.192 de prompt y 114.688 de respuesta). El entrenamiento abarcó 8.791 episodios ordenados sobre 512 tareas distintas, distribuidas en tres etapas de 1.235, 1.484 y 6.072 episodios respectivamente.

Su relevancia es fundamentalmente experimental: se publica como material reproducible de un pipeline de RL con currículo, no como un modelo listo para producción. Los resultados de validación del checkpoint son modestos (16 de 99 casos retenidos superados), lo que sugiere que se trata de un artefacto de investigación en una fase temprana del proceso de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), familia Qwen3.5/Qwen3.8 |
| Parametros totales | 27.356.728.560 (aproximadamente 27,36 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | 122.880 tokens (8.192 de prompt + 114.688 de respuesta) |
| Tipos de cuantizacion | no disponible (solo se publican pesos en safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (dos fragmentos: 49,81 GB y 5,82 GB) |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a la familia Qwen3.5/Qwen3.8, un transformer multimodal con pipeline image-text-to-text y soporte de procesamiento de vídeo (el repositorio incluye `video_preprocessor_config.json`). El checkpoint exporta únicamente los pesos y metadatos de inferencia; el estado del optimizador, el scheduler, el RNG y el dataloader permanecen en el checkpoint nativo privado.

El entrenamiento se realizó con PEAR-RL (un esquema de aprendizaje por refuerzo con grupos de prompts) sobre un currículo de 512 tareas. La configuración incluye 32 grupos de prompts, 8 rollouts por grupo, 30 turnos por episodio y validación cada 10 actualizaciones. Se preservó el orden de entrada del scheduling (`data.shuffle=False`), aunque el orden de finalización asíncrona puede diferir. El checkpoint se guardó en el paso 100 de 100, es decir, al final de la ejecución configurada. La procedencia se documenta con hashes SHA256 del paquete y del fichero de entrenamiento ordenado.

## Capacidades

- Generación de texto y razonamiento multi-turno, con hasta 30 turnos por episodio durante el entrenamiento.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con soporte de preprocesado de vídeo en el repositorio.
- Razonamiento por refuerzo orientado a tareas: el currículo de 512 tareas sugiere entrenamiento en resolución de problemas estructurados.
- Conversación multi-turno (tag `conversational`).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Modo thinking, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Investigación en aprendizaje por refuerzo: el checkpoint sirve como referencia reproducible de un pipeline PEAR-RL con currículo, útil para comparar configuraciones de hiperparámetros (ritmo de aprendizaje, número de rollouts, etapas del currículo) en experimentos propios.
- Estudio de currículos de tareas: los 8.791 episodios sobre 512 tareas y las tres etapas documentadas permiten analizar cómo evoluciona el rendimiento a medida que se amplía el conjunto de tareas.
- Evaluación de modelos multimodales en fase temprana: al ser un checkpoint intermedio, es adecuado para medir la curva de aprendizaje antes de llegar a un modelo final pulido.
- Reproducción de experimentos: los hashes SHA256 del paquete y del fichero de entrenamiento permiten verificar la integridad de los artefactos en estudios de reproducibilidad.
- Base para fine-tuning posterior: al estar bajo licencia Apache 2.0 y en formato safetensors estándar de transformers, puede cargarse y adaptarse con las herramientas habituales del ecosistema.
- Docencia y divulgación: sirve para ilustrar el funcionamiento interno de un pipeline de RL con currículo y validación por pasos, incluyendo los resultados de validación documentados.

## Benchmarks y rendimiento

Los únicos datos de evaluación publicados en la model card son los de validación del checkpoint 100, a temperatura 0,2 y con N=1:

| Metrica | Resultado |
|---|---|
| Casos nativos solicitados verificados | 223 |
| Medias por tarea verificadas | 157 |
| Casos retenidos superados | 16 de 99 |
| Casos del pool original superados | 26 de 124 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (bf16/fp16): aproximadamente 55 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica se requiere un entorno multi-GPU.
- El tamaño del repositorio (389,5 GB) incluye múltiples artefactos; los pesos en safetensors suman unos 55,6 GB.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU (por ejemplo, 2x A100 40 GB o 4x RTX 4090 de 24 GB con paralelismo).
- No cabe en una única GPU de consumo (RTX 4090, 3090) sin cuantización; no se publican pesos cuantizados en el repositorio.
- Opciones de despliegue: transformers (librería declarada), vLLM, TGI y llama.cpp son compatibles en teoría con safetensors, pero no se documenta soporte verificado en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Roboturn PEAR-RL curriculum (este) | 27,36 B | 122.880 tokens | Apache 2.0 | Hugging Face, checkpoint de investigación |
| Qwen3.8-27B (base declarado) | 27 B (aproximado) | no disponible | no disponible | no disponible en la información |
| Alternativas de 27 B de la familia Qwen | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos ni de especificaciones detalladas de modelos alternativos en la información proporcionada, por lo que la comparativa cuantitativa no está disponible.

## Limitaciones y advertencias

- Es un checkpoint de investigación en el paso 100 de 100; los resultados de validación son bajos (16/99 en casos retenidos), por lo que no es adecuado para uso en producción.
- El estado del optimizador, scheduler, RNG y dataloader no se exporta; solo se publican pesos e metadatos de inferencia, lo que limita la reproducibilidad exacta del entrenamiento.
- No se documentan idiomas soportados, sesgos conocidos ni riesgo de alucinación específico.
- No se publican pesos cuantizados, lo que dificulta el despliegue en hardware de consumo.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base Qwen3.8-27B del que deriva, ya que la información disponible no detalla su licencia original.
- El tamaño del repositorio (389,5 GB) es considerable y puede dificultar la descarga y el almacenamiento.
- La validación se realizó con N=1 y temperatura 0,2, lo que limita la robustez estadística de los resultados reportados.

## Enlaces

- Hugging Face: https://huggingface.co/zimplex/roboturn-pear-rl-task512-curriculum-lr1e6-b32-20261129
- Commit del checkpoint público anterior (checkpoint90): https://huggingface.co/zimplex/roboturn-pear-rl-task512-curriculum-lr1e6-b32-20261129/commit/5d061a32fcdcbbcc3329d3e69f30be4eb11daf97
