# splendor1811/MOPD-R1-Qwen-1.5B-naive-k1-step200

## Resumen

MOPD-R1-Qwen-1.5B-naive-k1-step200 es un checkpoint de investigación publicado por el usuario splendor1811 en Hugging Face. Se trata de un modelo estudiante obtenido tras 200 actualizaciones completas de optimizador (full-parameter) sobre 12.800 prompts muestreados, partiendo de DeepSeek-R1-Distill-Qwen-1.5B como modelo base. El nombre del repositorio indica que pertenece a un marco experimental denominado MOPD (probablemente Multi-Objective Policy Distillation o similar), en su variante "naive-k1" y en el paso 200 de entrenamiento.

El modelo emplea la arquitectura Qwen2 (transformer decoder-only) con aproximadamente 1.777 millones de parámetros (1,5B nominales), heredada de DeepSeek-R1-Distill-Qwen-1.5B, que a su vez se basa en Qwen2.5-Math. El entrenamiento utiliza destilación con múltiples profesores especialistas (JustRL, DeepCoder y UltraData-IF) y un objetivo que combina el ratio logarítmico K1 con policy gradients y una tasa de aprendizaje de 1e-6.

Su relevancia es estrictamente académica: se trata de un checkpoint intermedio de un experimento de destilación, no de un modelo listo para producción. La model card advierte explícitamente de que el código y el razonamiento generados pueden ser incorrectos, y que el lanzamiento está destinado a investigación no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2 (transformer decoder-only) |
| Parametros totales | 1.777.088.000 (~1,78B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; la evaluación usa hasta 16.384 tokens en matemáticas y código, y 8.192 tokens por turno en instrucciones |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantización a cargo del usuario) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible en metadatos; la model card menciona que se incluye el aviso MIT original del modelo base y que el lanzamiento es para investigación no comercial |
| Formato de pesos | safetensors (librería transformers) |
| Tamano del repositorio | 3,6 GB |
| Modelo base | deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B |
| Revision del estudiante | ad9f0ae0864d7fbcd1cd905e3c6c5b069cc8b562 |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen2, con 1.777.088.000 parámetros, derivado de DeepSeek-R1-Distill-Qwen-1.5B, que a su vez parte de Qwen2.5-Math. No es un modelo MoE ni híbrido: es un transformer denso estándar. Utiliza la plantilla de chat de DeepSeek R1 y el tokenizador correspondiente al modelo base.

El entrenamiento consiste en 200 actualizaciones completas de optimizador sobre 12.800 prompts muestreados. El estudiante genera una única muestra por prompt; un especialista puntúa esos tokens según el dominio del prompt. Los profesores son JustRL-DeepSeek-1.5B, DeepCoder-1.5B-Preview y UltraData-IF-1.5B. El objetivo de entrenamiento combina el ratio logarítmico K1 con policy gradients y una tasa de aprendizaje de 1e-6. Cada lote contiene 64 prompts, con un tope de 4.096 tokens de prompt y 7.168 tokens de respuesta.

Los datos de entrenamiento provienen de DAPO-Math-17k-Processed (open-r1), DeepCoder-Preview-Dataset (agentica-org, usando solo los subconjuntos TACO y PrimeIntellect) y Multi-IF (facebook/Multi-IF, bajo licencia CC BY-NC 2.0). Los prompts fueron filtrados, deduplicados y reformateados; solo se usaron prompts de primer turno fuera del holdout agrupado. No se incluyen filas de entrenamiento, respuestas, estado del optimizador ni credenciales en el repositorio.

## Capacidades

- Generación de texto conversacional con plantilla de chat de DeepSeek R1.
- Razonamiento matemático, heredado del linaje Qwen2.5-Math y reforzado con datos DAPO-Math.
- Generación de código, con datos de DeepCoder (subconjuntos TACO y PrimeIntellect).
- Seguimiento de instrucciones multi-turno, con datos de Multi-IF.
- Capacidad de razonamiento de tipo "thinking" mediante etiquetas think, heredada del modelo base DeepSeek-R1-Distill.
- Soporte de tool calling / function calling: no disponible de forma explícita en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponibles de forma explícita; el modelo es un checkpoint experimental.
- Capacidades multilingües: no disponibles; los idiomas soportados no se especifican.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Investigación en destilación de modelos: el checkpoint permite reproducir y analizar el efecto de 200 pasos de destilación con múltiples profesores sobre un estudiante de 1,5B, comparando con el modelo base y con checkpoints posteriores del mismo experimento.
- Evaluación de objetivos de entrenamiento K1: sirve para estudiar cómo evoluciona el rendimiento con el ratio logarítmico K1 combinado con policy gradients en tareas de matemáticas y código.
- Experimentos académicos de razonamiento matemático: al estar entrenado con DAPO-Math-17k, puede usarse como punto de partida para analizar la degradación o mejora del razonamiento tras la destilación.
- Estudio de seguimiento de instrucciones multi-turno: los datos de Multi-IF permiten evaluar la capacidad conversacional del estudiante en entornos controlados de laboratorio.
- Línea base en comparativas de destilación: como checkpoint intermedio (step 200), es útil como referencia para medir la curva de aprendizaje frente a checkpoints anteriores y posteriores del mismo marco MOPD.
- Reproducción de pipelines de entrenamiento: el código de entrenamiento y evaluación está publicado en el repositorio de GitHub del autor, por lo que el checkpoint sirve para validar la reproducibilidad del pipeline completo.
- Análisis de fallos en generación de código: la model card advierte de que el código generado puede ser incorrecto, lo que lo convierte en un caso de estudio para analizar modos de fallo en modelos pequeños destilados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card enlaza a una página de resultados en el repositorio de GitHub del autor (docs/results.md), pero los números concretos no están incluidos en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp32): aproximadamente 7,1 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica se recomienda al menos 10-12 GB.
- VRAM estimada en bf16/fp16: aproximadamente 3,6 GB para pesos, más overhead; cabe holgadamente en GPUs de 8 GB.
- VRAM estimada en cuantización de 8 bits: aproximadamente 1,8 GB para pesos.
- VRAM estimada en cuantización de 4 bits: aproximadamente 0,9-1,0 GB para pesos.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para bf16 (RTX 3060 8GB, RTX 4060, RTX 4070, RTX 4090); A100 y H100 son sobredimensionadas para este tamaño, aunque útiles para entrenamiento o evaluación por lotes.
- Cabe en GPU de consumo: sí, en RTX 3060 8GB o superiores en bf16; en GPUs de 4-6 GB sería necesario cuantizar a 4 bits.
- Opciones de despliegue: transformers (método indicado en la model card con `dtype="auto"` y `device_map="auto"`), text-generation-inference (tag `text-generation-inference` presente en el repositorio), endpoints compatibles; llama.cpp, Ollama y vLLM no están confirmados en la información disponible, aunque al ser arquitectura Qwen2 son compatibles en principio con las herramientas habituales.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MOPD-R1-Qwen-1.5B-naive-k1-step200 | 1,78B | no disponible (evaluación hasta 16.384 tokens) | no disponible | no disponible (investigación no comercial según model card) | Hugging Face, 0 descargas |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B | ~1,78B | no disponible en esta ficha | referencia del modelo base | MIT (según aviso incluido) | Hugging Face, modelo público ampliamente usado |
| hbx/JustRL-DeepSeek-1.5B | ~1,5B | no disponible | no disponible | no disponible | Hugging Face; usado como profesor en este entrenamiento |
| agentica-org/DeepCoder-1.5B-Preview | ~1,5B | no disponible | no disponible | no disponible | Hugging Face; usado como profesor en este entrenamiento |
| Thinking-Space/UltraData-IF-1.5B | ~1,5B | no disponible | no disponible | no disponible | Hugging Face; usado como profesor en este entrenamiento |

## Limitaciones y advertencias

- Checkpoint experimental: es un paso intermedio (step 200) de un experimento de investigación, no un modelo final ni validado para producción.
- La model card advierte explícitamente de que el código y el razonamiento generados pueden ser incorrectos.
- Sesgos conocidos: no disponibles en la información proporcionada; al derivar de Qwen2.5-Math y DeepSeek-R1-Distill, hereda los sesgos de sus datos de entrenamiento, no documentados aquí.
- Riesgo de alucinación: no cuantificado; en modelos pequeños de 1,5B destilados el riesgo es relevante, especialmente en código y matemáticas fuera de distribución.
- Limitaciones de contexto e idioma: la longitud de contexto oficial no está documentada; los idiomas soportados no se especifican. La evaluación usó hasta 16.384 tokens en matemáticas y código y 8.192 por turno en instrucciones, lo que sugiere límites prácticos en torno a esas cifras.
- Restricciones de licencia: la model card indica que el lanzamiento es para investigación no comercial y que se debe revisar los términos upstream antes de reutilizar. El dataset Multi-IF está bajo CC BY-NC 2.0, lo que refuerza la restricción no comercial. La licencia del repositorio no está declarada en metadatos.
- El repositorio tiene 0 descargas y 0 likes, lo que indica que no ha sido validado por la comunidad.
- No se incluyen filas de entrenamiento, respuestas ni estado del optimizador, lo que limita la reproducibilidad exacta del checkpoint.
- Al ser un fine-tuning completo del modelo base, puede haber degradado capacidades del modelo original no cubiertas por los dominios de entrenamiento (matemáticas, código e instrucciones).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/splendor1811/MOPD-R1-Qwen-1.5B-naive-k1-step200
- Código de entrenamiento y evaluación: https://github.com/splendor1811/MOPD_research
- Resultados del experimento: https://github.com/splendor1811/MOPD_research/blob/main/docs/results.md
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Revisión del estudiante: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B/tree/ad9f0ae0864d7fbcd1cd905e3c6c5b069cc8b562
- Profesor JustRL: https://huggingface.co/hbx/JustRL-DeepSeek-1.5B
- Profesor DeepCoder: https://huggingface.co/agentica-org/DeepCoder-1.5B-Preview
- Profesor UltraData-IF: https://huggingface.co/Thinking-Space/UltraData-IF-1.5B
- Dataset DAPO-Math-17k-Processed: https://huggingface.co/datasets/open-r1/DAPO-Math-17k-Processed
- Dataset DeepCoder-Preview-Dataset: https://huggingface.co/datasets/agentica-org/DeepCoder-Preview-Dataset
- Dataset Multi-IF: https://huggingface.co/datasets/facebook/Multi-IF
- Licencia CC BY-NC 2.0 de Multi-IF: https://creativecommons.org/licenses/by-nc/2.0/
