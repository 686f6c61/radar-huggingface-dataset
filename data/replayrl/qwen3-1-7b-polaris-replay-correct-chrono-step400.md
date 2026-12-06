# replayRL/qwen3-1.7b-polaris-replay-correct-chrono-step400

## Resumen

qwen3-1.7b-polaris-replay-correct-chrono-step400 es un checkpoint intermedio de un experimento de investigación denominado replayRL, publicado por el autor replayRL sobre el modelo base Qwen/Qwen3-1.7B-Base de Alibaba. No se trata de un modelo entrenado con refuerzo en línea, sino de una réplica supervisada: reproduce mediante máxima verosimilitud las respuestas correctas archivadas de una ejecución de RL previa (MaxRL) sobre el entorno Polaris-53K de problemas matemáticos. El objetivo es estudiar si es posible destilar el comportamiento de una política entrenada con recompensas sin necesidad de interactuar con el entorno durante el entrenamiento.

El checkpoint corresponde al paso 400 de una réplica cronológica que solo reutiliza respuestas correctas de los pasos en línea 1 a 400, con un ritmo de aprendizaje de 1e-6 y 400 actualizaciones. La arquitectura subyacente es la de Qwen3-1.7B-Base, un transformer denso de 1.720.574.976 parámetros con licencia no especificada en la información disponible. Su interés es fundamentalmente metodológico: permite comparar la curva de aprendizaje de la réplica offline frente a la del entrenamiento con recompensas original, y evaluar hasta qué punto las respuestas correctas contienen la señal suficiente para reproducir el rendimiento.

Los resultados publicados por el autor sitúan el modelo en un 67,6 % de mean@16 y un 89,0 % de pass@16 en math500, y en un 5,4 % de mean@64 y 36,7 % de pass@64 en aime25, con muestreo a temperatura 0,6 y top-p 0,95. Son cifras modestas en el benchmark de competición, coherentes con el tamaño del modelo y con el hecho de ser un checkpoint intermedio de un estudio, no un modelo final orientado a producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones de terceros no publicadas) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3-1.7B-Base |
| Tamano del repositorio | 6,9 GB |
| Libreria | transformers |
| Pipeline | text-generation |
| Entorno de entrenamiento | Polaris-53K math (53.257 prompts) |
| Paso del checkpoint | 400 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3-1.7B-Base, un transformer denso de 1.720 millones de parámetros. La información disponible no detalla la configuración interna (número de capas, cabezas de atención, dimensión oculta ni longitud de contexto nativa), por lo que estos datos deben consultarse en la model card del modelo base.

El entrenamiento es una réplica de máxima verosimilitud sobre un archivo de rollouts. El autor parte de Qwen3-1.7B-Base y ejecuta una actualización por cada paso archivado de la ejecución en línea original, usando pérdida NLL con media por token (token-mean), optimizador AdamW, weight decay 0,01 y recorte de gradiente 1,0. La particularidad metodológica es que no hay interacción con el entorno ni recompensas en la función de pérdida: las recompensas se emplean únicamente para seleccionar qué respuestas se replican, en este caso solo las correctas de los pasos 1 a 400. El archivo de rollouts original se generó con una receta MaxRL en verl: 256 prompts por paso con 16 rollouts cada uno, ritmo de aprendizaje 1e-6, recorte de gradiente 0,3, sin término KL, temperatura de muestreo 1,0 y límite de 4.096 tokens por respuesta.

## Capacidades

- Generación de texto y razonamiento matemático, entrenado específicamente sobre problemas del entorno Polaris-53K math.
- Resolución de problemas de competición estilo math500 y aime25, con capacidad de generar cadenas de razonamiento largas (hasta 4.096 tokens en el muestreo original).
- Generación de código y capacidades generales heredadas del modelo base Qwen3-1.7B-Base, aunque no evaluadas en esta ficha.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad declarada; el modelo se ha entrenado para razonamiento matemático en un solo turno.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre destilación de políticas RL: el modelo sirve como referencia para estudiar si la réplica offline de respuestas correctas reproduce la curva de aprendizaje de un entrenamiento con recompensas, comparando checkpoints intermedios como este paso 400 con el run en línea original.
- Evaluación de metodologías de replay: útil en laboratorios que investigan técnicas de rollout replay y quieren medir el efecto de seleccionar solo respuestas correctas frente a otros criterios de filtrado.
- Generación de soluciones matemáticas paso a paso: adecuado para prototipos de asistentes de resolución de problemas de nivel secundaria y competición, dado su entrenamiento específico en Polaris-53K math.
- Benchmarking de modelos pequeños en matemáticas: como baseline de 1,7 mil millones de parámetros en comparaciones de mean@k y pass@k sobre math500 y aime25.
- Reproducibilidad de experimentos: el repositorio incluye la ruta local del checkpoint y el enlace al archivo de rollouts, lo que facilita replicar el pipeline de entrenamiento en entornos de investigación.
- Fine-tuning posterior: al ser un checkpoint intermedio sobre Qwen3-1.7B-Base, puede servir como punto de partida para ajustes supervisados adicionales en dominios matemáticos o científicos.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor |
|---|---|---|
| math500 | mean@16 | 67,6 % |
| math500 | pass@16 | 89,0 % |
| aime25 | mean@64 | 5,4 % |
| aime25 | pass@64 | 36,7 % |

Muestreo empleado: temperatura 0,6 y top-p 0,95. No se han publicado en la información disponible resultados comparativos frente a otros modelos en estos mismos benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp16/bf16): aproximadamente 3,5 GB solo para pesos, más memoria para activaciones y caché KV; en la práctica se recomiendan 8 GB o más.
- Cuantización a 8 bits: alrededor de 1,8 GB de pesos; a 4 bits: alrededor de 0,9 GB, aunque no se han publicado cuantizaciones oficiales para este checkpoint.
- GPU recomendadas: cualquier GPU consumer moderna con 8 GB o más (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090) puede alojar el modelo en fp16; para despliegue con lotes grandes se recomiendan A100 o H100.
- Cabe en GPU consumer: sí, en la mayoría de tarjetas con 8 GB o más en fp16 y en tarjetas con 4-6 GB usando cuantización de 4 u 8 bits.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag endpoints_compatible), y previsiblemente llama.cpp u Ollama si se generan conversiones GGUF, aunque no se han publicado en el repositorio.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | math500 (mean@16) | aime25 (mean@64) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| qwen3-1.7b-polaris-replay-correct-chrono-step400 | 1,72 B | no disponible | 67,6 % | 5,4 % | no disponible | Hugging Face |
| Qwen/Qwen3-1.7B-Base | 1,72 B | no disponible en esta ficha | no disponible | no disponible | no disponible | Hugging Face |
| Alternativas de ~1,7 B en matemáticas | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La información disponible no incluye resultados de benchmarks del modelo base ni de alternativas comparables en las mismas condiciones de muestreo, por lo que no es posible establecer una comparación cuantitativa rigurosa.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 400) de un experimento de investigación, no un modelo final pulido para producción.
- El rendimiento en aime25 es bajo (5,4 % mean@64), lo que refleja la dificultad del benchmark para un modelo de 1,7 B y el carácter parcial del entrenamiento.
- El entrenamiento se limita a réplica de respuestas correctas de un entorno matemático; no hay evidencia de alineación general, seguridad ni utilidad fuera del dominio matemático.
- No se ha publicado información sobre sesgos, toxicidad o comportamiento en dominios sensibles.
- Riesgo de alucinación en razonamientos matemáticos no verificado más allá de las métricas reportadas.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; debe verificarse antes de cualquier despliegue productivo.
- Idiomas soportados no disponibles; el modelo base Qwen3 es multilingüe, pero este checkpoint no documenta evaluación por idioma.
- Longitud de contexto nativa no documentada en esta ficha; el límite de 4.096 tokens corresponde al muestreo del entrenamiento, no necesariamente a la ventana del modelo.
- Sin descargas ni likes en el momento de la consulta: no hay evidencia de uso comunitario ni validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/replayRL/qwen3-1.7b-polaris-replay-correct-chrono-step400
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B-Base
- Archivo de rollouts: https://huggingface.co/datasets/replayRL/rollouts-qwen3-1.7b-polaris-maxrl
