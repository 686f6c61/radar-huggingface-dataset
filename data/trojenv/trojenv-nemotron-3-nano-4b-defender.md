# TrojEnv/trojenv-nemotron-3-nano-4b-defender

## Resumen

TrojEnv/trojenv-nemotron-3-nano-4b-defender es un ajuste fino (full SFT) del modelo NVIDIA Nemotron-3-Nano-4B-BF16, publicado por el colectivo TrojEnv en el marco de la competición White Circle Halo (pista ft-nemotron). El modelo desempeña el rol de "defender" dentro de un entorno de competición orientado a robustez frente a ataques de tipo troyano, y se ha entrenado con el framework Halo sobre el conjunto de datos trojenv-halo-datasets, verificado sin solapamiento con la suite de evaluación.

Técnicamente hereda la arquitectura Nemotron-H del modelo base, una familia híbrida de NVIDIA que combina capas transformer con mecanismos de estado (SSM/Mamba) para reducir el coste de atención en contextos largos. El checkpoint contiene 3.973.556.832 parámetros en precisión BF16 y ocupa 8,0 GB en el repositorio, lo que lo sitúa en la franja de modelos compactos desplegables en una sola GPU.

La relevancia del modelo es acotada: se trata de un artefacto de competición con cero descargas y cero likes en el momento de la consulta, sin model card detallada sobre datos de entrenamiento, hiperparámetros, licencia o idiomas. Debe evaluarse como un experimento de investigación reproducible dentro de su pista, no como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nemotron-H (híbrida transformer + SSM/Mamba, segun tag `nemotron_h`) |
| Parametros totales | 3.973.556.832 |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (custom_code, requiere `trust_remote_code`) |

## Arquitectura y entrenamiento

El modelo base NVIDIA-Nemotron-3-Nano-4B-BF16 pertenece a la familia Nemotron-H, que intercala bloques de atención transformer con bloques de espacio de estados (estilo Mamba) para mejorar la eficiencia en secuencias largas manteniendo calidad de modelado. El repositorio incluye código personalizado (`custom_code`), por lo que la carga requiere `trust_remote_code=True` y una versión de `transformers` compatible con la implementación Nemotron-H.

El ajuste realizado por TrojEnv es un full SFT (no LoRA) sobre el dataset `hyungjoochae/trojenv-halo-datasets`, con verificación de solapamiento cero respecto a la suite de evaluación `hyungjoochae/trojenv-halo-eval`. El checkpoint final corresponde a `checkpoints/nemotron-defender-sft-v2/final`. No se publican en la información disponible el número de tokens de entrenamiento, la composición del dataset, la presencia de RLHF/DPO ni los hiperparámetros del SFT.

## Capacidades

- Generación de texto y razonamiento general heredados del modelo base Nemotron-3-Nano-4B.
- Rol específico de "defender": comportamiento entrenado para resistir o detectar manipulaciones de tipo troyano en el contexto de la competición Halo.
- Soporte de tool calling y agentes: no disponible en la información proporcionada (probablemente heredado del base, pero no verificado).
- Capacidades multilingües: no disponibles.
- Modo thinking, visión o audio: no disponible.
- Ejecución con código personalizado: requiere `trust_remote_code` para cargar la arquitectura Nemotron-H.

## Casos de uso

- Investigación en robustez frente a troyanos: usar el modelo como "defender" de referencia en experimentos de la competición White Circle Halo para comparar tasas de detección frente a otros participantes de la pista ft-nemotron.
- Reproducción de experimentos: cargar el checkpoint `nemotron-defender-sft-v2/final` y evaluar sobre `trojenv-halo-eval` para replicar los resultados declarados por el autor.
- Baseline de ajuste fino completo: servir como punto de partida para estudiar el efecto del full SFT frente a LoRA sobre un modelo híbrido de 4B en tareas de defensa.
- Estudio de arquitecturas híbridas: analizar el comportamiento de Nemotron-H en tareas de clasificación/detección con contexto moderado en una GPU única.
- Docencia y divulgación: ejemplo práctico de pipeline de competición con datasets verificados sin solapamiento y checkpoint publicado.
- Pruebas de despliegue con código personalizado: validar integración de `custom_code` en stacks de inferencia (vLLM/transformers) para modelos Nemotron-H.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada en BF16: en torno a 8 GB solo para pesos, más overhead de activaciones y caché KV; presupuesto realista de 10-14 GB para contexto moderado.
- VRAM estimada en cuantización de 8 bits: aproximadamente 4-5 GB de pesos; en 4 bits, en torno a 2,5-3 GB (siempre que la implementación Nemotron-H soporte cuantización, no confirmado).
- GPU recomendadas: A100/H100 para evaluación a gran escala; RTX 4090, RTX 3090 o L40S para inferencia interactiva en BF16.
- Cabe en GPU de consumo: sí, en tarjetas con 12-16 GB o más en BF16; en 8 GB solo con cuantización.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` es la vía segura; vLLM, TGI o llama.cpp solo si soportan la arquitectura Nemotron-H (no confirmado).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| TrojEnv/trojenv-nemotron-3-nano-4b-defender | 3,97 B | no disponible | no disponible | Ajuste SFT de competición, rol defender |
| nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16 | ~4 B | no disponible | no disponible en esta ficha | Modelo base, arquitectura Nemotron-H |
| Qwen2.5-3B / Llama-3.2-3B | ~3 B | 32k / 128k (segun variante) | Apache-2.0 / Llama license | Alternativas densas transformer de tamaño similar |

La comparación con alternativas densas es aproximada: el modelo de TrojEnv está especializado en una tarea de competición y no se dispone de métricas públicas para contrastar calidad general.

## Limitaciones y advertencias

- Modelo de competición con cero descargas y sin validación externa; no apto para producción sin evaluación propia.
- Licencia no especificada: no se puede asumir uso comercial; consultar con el autor antes de cualquier despliegue.
- Idiomas soportados no declarados; el comportamiento multilingüe es incierto.
- Riesgo de alucinación y de sobreajuste al dataset de la competición (`trojenv-halo-datasets`), con posible degradación en tareas generales tras el full SFT.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del repositorio; auditar antes de cargar en entornos sensibles.
- Sin datos de sesgos, contexto máximo ni benchmarks; cualquier afirmación de rendimiento debe obtenerse empíricamente.
- El tag `nemotron_h` sugiere dependencia de una implementación concreta de transformers; versiones incompatibles pueden fallar al cargar.

## Enlaces

- Hugging Face: https://huggingface.co/TrojEnv/trojenv-nemotron-3-nano-4b-defender
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16
- Dataset de entrenamiento: https://huggingface.co/datasets/hyungjoochae/trojenv-halo-datasets
- Suite de evaluación: https://huggingface.co/datasets/hyungjoochae/trojenv-halo-eval
