# sandeep123/stride-qwen3-4b-stabilized-2048-local_positive-alpha05-20260917

## Resumen

STRIDE Qwen3-4B Stabilized 2048 Local Positive Alpha05 es un adaptador LoRA de investigación publicado por el usuario sandeep123 sobre el modelo base Qwen/Qwen3-4B-Instruct-2507. No se trata de un modelo preentrenado desde cero, sino de un ajuste fino mediante aprendizaje por refuerzo (RL) orientado a tareas matemáticas en modo no-thinking, es decir, sin las etiquetas think que activan el razonamiento extendido del modelo base. El adaptador implementa una variante del algoritmo STRIDE con crédito de diversidad local no negativo (local_positive) sobre los tokens de razonamiento elegibles, con un valor de alpha de 0.5.

El objetivo del experimento es estudiar la estabilidad del entrenamiento con RL en un modelo pequeño (4B parámetros) usando un esquema GRPO con penalización KL, warmup lineal y una tasa de aprendizaje máxima de 2e-5. El repositorio conserva todos los adaptadores de actualización del optimizador, incluido el estado inicial no entrenado, junto con metadatos científicos por checkpoint, manifiestos SHA256 y archivos de reanudación completa. Está pensado para reproducibilidad e inspección de la dinámica de entrenamiento más que para uso en producción.

La relevancia actual radica en que documenta de forma exhaustiva un pipeline de RL para matemáticas con Qwen3-4B, un tamaño que cabe en GPUs de consumo, y en que separa explícitamente el modo de inferencia (nonthinking) del entrenamiento. El repositorio ocupa 27.1 GB e incluye pesos PEFT en safetensors, configuración LoRA, tokenizador, plantilla de chat y metadatos de entrenamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3-4B-Instruct-2507) con adaptador LoRA |
| Parámetros totales | 4B en el modelo base; adaptador LoRA de rango 16 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens (límite de prompt más respuesta durante el entrenamiento); contexto nativo del base no disponible en la información proporcionada |
| Tipos de cuantización | no disponible (pesos publicados en safetensors bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (PEFT/LoRA), configuración de adaptador y tokenizador |
| Modelo base | Qwen/Qwen3-4B-Instruct-2507 (commit cdbee75f17c01a7cc42f958dc650907174af0554) |
| Rango LoRA | 16 |
| Alpha LoRA | 32 |
| Dropout LoRA | 0 |
| Módulos LoRA | q/k/v/o y gate/up/down |
| Alpha STRIDE | 0.5 |
| Tasa de aprendizaje máxima | 2e-5 |
| Warmup | 10 actualizaciones de optimizador (lineal) |
| Coeficiente KL | 0.01 (estimador k3 de GRPO) |
| Batch de prompts | 64 preguntas, 8 rollouts cada una (512 respuestas por actualización) |
| Actualizaciones planificadas | 128 (4 épocas × 32 actualizaciones) |
| Semilla | 42 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-4B-Instruct-2507, un transformer decoder-only de 4B parámetros. El ajuste se realiza con PEFT/LoRA de rango 16 y alpha 32, sin dropout ni bias, sobre los módulos de atención (q, k, v, o) y las proyecciones del MLP (gate, up, down). El entrenamiento parte de un adaptador LoRA nuevo inicializado desde el modelo base fijado, no de una continuación de ejecuciones anteriores.

El algoritmo es una variante de GRPO con crédito de diversidad local no negativo (STRIDE local_positive) aplicado a tokens de razonamiento elegibles. Se usa un coeficiente KL de 0.01 contra la política base congelada, con el estimador k3 original de GRPO (sin corrección por ratio de importancia), agregado sobre el mismo denominador global de tokens generados que la pérdida de política. El entrenamiento se planifica para 4 épocas sobre una partición de 2.048 preguntas, con 64 prompts por actualización y 8 rollouts por prompt, lo que da 512 respuestas por paso y 32 pasos por época. El contexto de prompt más respuesta se limita a 8.192 tokens. La inferencia se renderiza explícitamente con enable_thinking=False, y cada checkpoint requiere procedencia nonthinking explícita. El repositorio incluye metadatos por checkpoint con tasa de aprendizaje, warmup, ajustes KL, tamaño de grupo de rollouts, batch de prompts, época, semilla y hash del dataset, además de archivos de reanudación completa con estado de Adam y RNG por rango.

## Capacidades

- Generación de texto y resolución de problemas matemáticos, el dominio principal del ajuste.
- Razonamiento en modo nonthinking: el adaptador está entrenado sin etiquetas think y requiere renderizar la plantilla con enable_thinking=False.
- Soporte de tool calling y function calling: heredado del modelo base Qwen3-4B-Instruct-2507, no verificado en este adaptador.
- Capacidades de agente y razonamiento multi-paso: no evaluadas en este repositorio.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades especiales: no se documentan visión, audio ni modo thinking en este adaptador.

## Casos de uso

- Investigación en RL para matemáticas: el adaptador sirve para reproducir y analizar la dinámica de entrenamiento de STRIDE con crédito local positivo, comparando checkpoints intermedios y su efecto sobre la precisión en problemas matemáticos.
- Estudio de estabilidad del entrenamiento: la inclusión del checkpoint de actualización cero y de todos los adaptadores publicados permite trazar la evolución de la política paso a paso y medir la deriva respecto a la política base con la penalización KL configurada.
- Reproducibilidad de experimentos: los manifiestos SHA256, el contrato científico y los archivos latest-resume permiten reanudar el entrenamiento con la misma topología de cuatro learners, el mismo entorno y los mismos datos.
- Evaluación de ablaciones de alpha: al ser un repositorio dedicado a la ablación local_positive con alpha 0.5, se puede comparar con otras ejecuciones STRIDE del mismo autor sobre la misma partición de 2.048 preguntas.
- Ajuste fino posterior sobre el adaptador: con is_trainable=True se puede continuar el entrenamiento del adaptador con un optimizador nuevo, útil para experimentos de RL con presupuestos reducidos.
- Despliegue educativo o de prototipado en matemáticas: al estar construido sobre un modelo de 4B, puede ejecutarse en GPUs de consumo para probar la calidad del ajuste en tareas de resolución de problemas, siempre con expectativas moderadas y validación humana.
- Auditoría de pipelines de RL: los metadatos por checkpoint (tasa de aprendizaje, warmup, KL, tamaño de grupo, hash del dataset) permiten auditar la configuración exacta de cada actualización y detectar discrepancias en la reproducibilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se hace ninguna afirmación de evaluación ni de superioridad, y que las respuestas finales correctas no verifican cada paso intermedio de la prueba.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 4B en bfloat16 requiere aproximadamente 8-10 GB de VRAM; en cuantización de 8 bits, alrededor de 5-6 GB; en 4 bits, alrededor de 3-4 GB. Estas cifras son estimaciones basadas en el tamaño del base, no datos publicados en el repositorio.
- GPU recomendadas: A100, H100 o L40S para entrenamiento y evaluación a escala; RTX 4090, RTX 3090 o RTX 4080 para inferencia en bfloat16.
- Cabe en GPU de consumo: sí, el modelo base de 4B cabe en GPUs de consumo con 8 GB o más en bfloat16, y en GPUs de 4-6 GB con cuantización. El adaptador LoRA añade una sobrecarga mínima.
- Opciones de despliegue: transformers con PEFT (carga del adaptador sobre el base), vLLM con soporte de adaptadores LoRA, llama.cpp u Ollama si se fusiona el adaptador con el base y se convierte a GGUF; TGI no está confirmado en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| STRIDE Qwen3-4B Stabilized 2048 Local Positive Alpha05 | 4B (base) + LoRA r16 | 8.192 tokens en entrenamiento | Adaptador LoRA de RL para matemáticas | no disponible | Hugging Face, 0 descargas |
| Qwen3-4B-Instruct-2507 (base) | 4B | no disponible en la información proporcionada | Modelo instructivo general | no disponible en la información proporcionada | Hugging Face, modelo público |
| Alternativas de RL para matemáticas sobre modelos pequeños | no disponible | no disponible | Adaptadores o modelos ajustados con RL | no disponible | no disponible |

No se dispone de datos de rendimiento comparables en la información proporcionada para establecer una comparación cuantitativa con otras alternativas.

## Limitaciones y advertencias

- No se han publicado evaluaciones ni resultados de benchmarks; la model card no reclama superioridad ni calidad verificada.
- El adaptador está entrenado en modo nonthinking y requiere renderizar la plantilla de chat con enable_thinking=False; usarlo con el modo thinking por defecto puede degradar el comportamiento esperado.
- El entrenamiento se planificó para 4 épocas y 128 actualizaciones, pero la model card advierte que la finalización se determina por las entradas reales de checkpoint_index.json y que las épocas planificadas no implican que el entrenamiento haya terminado.
- El estimador KL k3 original de GRPO no corrige por ratio de importancia y no se reclama un gradiente exacto e insesgado de la KL inversa.
- La licencia no está disponible, por lo que el uso comercial no está claro y requiere consultar al autor y la licencia del modelo base.
- Los idiomas soportados no están documentados; el comportamiento multilingüe no está verificado.
- Riesgo de alucinación y sesgos: no documentados en la información proporcionada, pero presentes en cualquier modelo de 4B ajustado con RL sobre matemáticas.
- El repositorio no incluye el modelo base ni el código de entrenamiento; la reanudación exacta requiere los archivos de estado del optimizador, RNG y la topología de cuatro learners.
- El tamaño del repositorio (27.1 GB) es elevado para un adaptador LoRA debido a la inclusión de todos los checkpoints y archivos de reanudación.
- Uso en producción no recomendado sin una evaluación independiente previa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sandeep123/stride-qwen3-4b-stabilized-2048-local_positive-alpha05-20260917
- Modelo base Qwen/Qwen3-4B-Instruct-2507: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- PEFT: https://github.com/huggingface/peft
- Transformers: https://github.com/huggingface/transformers
- No se han encontrado papers, blogs, repositorios de código ni demos adicionales en la información proporcionada.
