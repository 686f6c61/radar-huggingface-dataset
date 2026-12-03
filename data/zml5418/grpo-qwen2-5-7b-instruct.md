# zml5418/GRPO-Qwen2.5-7B-Instruct

## Resumen

GRPO-Qwen2.5-7B-Instruct es un conjunto de checkpoints de investigación publicados por el usuario zml5418 en Hugging Face. Se trata del modelo Qwen/Qwen2.5-7B-Instruct afinado mediante GRPO (Group Relative Policy Optimization), una variante de aprendizaje por refuerzo, sobre el conjunto de datos DAPO-Math y utilizando la librería verl. El autor lo publica explícitamente como artefacto de investigación para estudiar la dinámica del post-entrenamiento con RL, no como un modelo de propósito general mejorado.

El modelo conserva la arquitectura transformer decoder-only de Qwen2.5-7B-Instruct, con 7.615.616.512 parámetros totales en pesos float32 tal y como los exporta verl. La ventana de contexto, los idiomas y las capacidades heredadas provienen del modelo base, aunque la model card no las detalla. El interés actual reside en que expone diez checkpoints intermedios (pasos 50 a 500) en ramas separadas, lo que permite analizar la evolución del comportamiento durante el entrenamiento con RL.

La relevancia de esta ficha es doble: por un lado, documenta un caso práctico de RL post-training con GRPO sobre un modelo de 7B; por otro, advierte de que el autor no garantiza mejoras frente al modelo base, por lo que debe tratarse como material de estudio y no como un reemplazo directo de Qwen2.5-7B-Instruct en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), afinado con GRPO |
| Parametros totales | 7.615.616.512 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card (heredada del modelo base Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | No disponible (pesos publicados en float32; la carga en bfloat16 es posible) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (float32) |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base Qwen2.5-7B-Instruct: un transformer decoder-only con atención causal completa, sin componentes MoE ni SSM. El post-entrenamiento se realizó con GRPO implementado en verl, sin término KL, con learning rate de 1e-6 y 10 pasos de warm-up, weight decay de 0.01, 32 prompts por paso con 8 rollouts cada uno, ratio de clipping alto de 0.28 y una longitud máxima de respuesta de 8192 tokens. La recompensa proviene de un verificador matemático, lo que orienta el entrenamiento hacia la resolución de problemas de matemáticas del dataset DAPO-Math.

La innovación principal no es arquitectónica sino metodológica: el autor publica cada checkpoint de entrenamiento como una rama independiente (step-50 a step-500), lo que facilita el estudio de la dinámica de RL, la evolución de la recompensa y posibles fenómenos de colapso o sobreajuste al verificador. No se documentan datos sobre el número total de tokens de entrenamiento ni sobre la composición exacta del dataset más allá de su nombre.

## Capacidades

- Generación de texto conversacional, heredada del modelo base Qwen2.5-7B-Instruct.
- Razonamiento matemático reforzado mediante GRPO sobre DAPO-Math, con recompensas de un verificador matemático.
- Razonamiento multi-paso orientado a la resolución de problemas, con respuestas de hasta 8192 tokens.
- Capacidades multilingües no documentadas en la model card; se asumen las del modelo base, pero no están verificadas.
- Soporte de tool calling y function calling: no documentado en la model card.
- Capacidades de agente y visión: no documentadas.
- Modo de pensamiento explícito: no documentado.

## Casos de uso

- Investigación en dinámica de RL post-training: comparar los checkpoints step-50 a step-500 permite analizar cómo evoluciona la política durante el entrenamiento y detectar sobreajuste al verificador matemático.
- Estudio de recompensas verificables: el uso de un verificador matemático como fuente de reward hace de este modelo un banco de pruebas para investigar reward hacking y calibración de recompensas.
- Evaluación de recetas GRPO: reproducir o contrastar hiperparámetros (sin KL, lr 1e-6, clip 0.28) frente a otras configuraciones publicadas.
- Generación de soluciones matemáticas paso a paso en entornos de evaluación controlados, aprovechando la longitud de respuesta de hasta 8192 tokens.
- Fine-tuning posterior como punto de partida experimental: al estar bajo Apache 2.0, puede servir de base para experimentos académicos de RL o SFT.
- Análisis de la degradación o mejora de capacidades generales: comparar el checkpoint final con el modelo base en tareas no matemáticas para medir el coste del entrenamiento especializado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 30,5 GB solo para pesos, más overhead de activaciones y KV cache; requiere GPUs de 40 GB o más (A100 40GB, A100 80GB, H100).
- VRAM estimada en bfloat16: unos 15,2 GB para pesos; cabe en GPUs consumer de 24 GB (RTX 3090, RTX 4090) con margen limitado para contexto largo.
- VRAM estimada en cuantización de 8 bits: alrededor de 8 GB; viable en RTX 4070 Ti, RTX 4080 y superiores.
- VRAM estimada en cuantización de 4 bits: alrededor de 4-5 GB; viable en GPUs consumer de gama media con 8 GB o más.
- Despliegue: compatible con transformers (carga directa por revisión), text-generation-inference y endpoints compatibles según los tags del repositorio. Para cuantización GGUF sería necesario convertir los pesos, ya que el repositorio solo publica safetensors en float32.
- Latencia y throughput: no disponibles.
- Nota: el tamaño del repositorio es de 304,6 GB, lo que refleja las diez ramas de checkpoints en float32; conviene descargar solo la revisión necesaria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GRPO-Qwen2.5-7B-Instruct | 7,6B | No disponible | GRPO sobre DAPO-Math | Apache 2.0 | Hugging Face (10 ramas) |
| Qwen/Qwen2.5-7B-Instruct | 7,6B | 32.768 tokens (modelo base) | SFT + preferencias | Apache 2.0 | Hugging Face |
| Modelos GRPO de 7B de la comunidad | ~7-8B | Variable | GRPO sobre datasets matemáticos | Variable | Hugging Face |

La comparación directa con el modelo base es la más relevante: este checkpoint parte de Qwen2.5-7B-Instruct y añade un post-entrenamiento con RL centrado en matemáticas, sin que el autor afirme mejoras generales. No se dispone de datos de benchmarks que permitan cuantificar la diferencia.

## Limitaciones y advertencias

- El autor indica explícitamente que estos checkpoints son artefactos de investigación y no están ajustados para ser mejores modelos de propósito general que el modelo base.
- Riesgo de sobreajuste al verificador matemático y de reward hacking, dado que la recompensa proviene de un verificador automático.
- Posible degradación de capacidades no matemáticas tras el entrenamiento con RL especializado; no hay evaluaciones publicadas que lo confirmen o descarten.
- Riesgo de alucinación inherente a los modelos de 7B, no mitigado por el entrenamiento con GRPO.
- Idiomas soportados no documentados; no se garantiza un comportamiento multilingüe verificado.
- Longitud de contexto no documentada en la model card; debe consultarse la del modelo base, pero no está confirmada para este checkpoint.
- Los pesos se publican en float32, lo que multiplica por dos el espacio en disco y en memoria frente a bfloat16; es necesario convertir o cargar con torch_dtype adecuado.
- Licencia Apache 2.0 permisiva para uso comercial, pero al ser un artefacto de investigación se recomienda validación exhaustiva antes de cualquier despliegue en producción.
- El repositorio ocupa 304,6 GB por las diez ramas; la descarga completa es costosa y debe seleccionarse la revisión concreta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zml5418/GRPO-Qwen2.5-7B-Instruct
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Librería verl utilizada para el entrenamiento: https://github.com/volcengine/verl
