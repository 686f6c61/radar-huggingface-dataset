# zhengbang0707/AVALON-RRT-Qwen3.5-9B

## Resumen

AVALON-RRT-Qwen3.5-9B es un checkpoint de ajuste fino (fine-tuning) del modelo base Qwen/Qwen3.5-9B, publicado por el usuario zhengbang0707 en Hugging Face. Se trata de un artefacto de investigación orientado a la alineación de seguridad multimodal (safety alignment), entrenado con el esquema de VLGuard y detenido en el paso 210 del optimizador. El modelo conserva la naturaleza multimodal del base (pipeline image-text-to-text), por lo que acepta entradas de imagen y texto y genera respuestas textuales.

Con 9.409.813.744 parámetros en los pesos completos y un repositorio de 127,2 GB (que incluye el directorio de reanudación de DeepSpeed en `training_state/checkpoint-210/`), el checkpoint está pensado para reproducir o continuar experimentos de alineación de seguridad en modelos visión-lenguaje. Su relevancia radica en que documenta un punto intermedio concreto de un pipeline de entrenamiento de seguridad multimodal, evaluado según el autor en VLGuard y HarmBench multimodal.

La licencia es Apache 2.0 y el formato de pesos es safetensors en formato Transformers. No se proporcionan datos sobre idiomas soportados, cuantizaciones publicadas ni resultados numéricos de benchmarks en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), derivada de Qwen3.5-9B; detalles internos no disponibles |
| Parametros totales | 9.409.813.744 |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo se publican pesos safetensors en precisión completa) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato Transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un modelo multimodal de la familia Qwen3.5 con capacidad de procesar imagen y texto (pipeline `image-text-to-text`). El ajuste se realizó con el esquema de entrenamiento de alineación de seguridad VLGuard, un conjunto de datos y metodología diseñados para enseñar a modelos visión-lenguaje a rechazar peticiones inseguras o dañinas en contextos multimodales. El checkpoint corresponde al paso 210 del optimizador, lo que sugiere un entrenamiento corto o un punto de control intermedio dentro de un experimento más amplio.

El repositorio incluye el directorio de reanudación de DeepSpeed (`training_state/checkpoint-210/`), lo que permite continuar el entrenamiento desde ese estado. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron técnicas de RLHF, DPO u otras fases de alineación adicionales. Tampoco se describen innovaciones técnicas específicas más allá del propio esquema VLGuard.

## Capacidades

- Generación de texto condicionada por imagen (image-text-to-text): el modelo recibe una o varias imágenes junto con una instrucción textual y produce una respuesta en lenguaje natural.
- Alineación de seguridad multimodal: entrenado para gestionar peticiones potencialmente dañinas en presencia de imágenes, según el esquema VLGuard.
- Conversación multi-turno: la etiqueta `conversational` del repositorio indica soporte para diálogo.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` sugiere que puede desplegarse en infraestructura de inferencia compatible con la API de Hugging Face.
- Capacidades de tool calling, agentes, razonamiento multi-paso, matemáticas o código: no disponibles en la información proporcionada.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Moderación de contenido multimodal: el modelo puede emplearse para evaluar pares imagen-texto y detectar solicitudes o contenidos inseguros antes de que lleguen a un sistema de generación, aprovechando su entrenamiento específico con VLGuard.
- Investigación en alineación de seguridad: sirve como punto de partida reproducible (paso 210) para estudiar cómo evoluciona el comportamiento de rechazo de un modelo visión-lenguaje durante el entrenamiento, comparando checkpoints intermedios.
- Evaluación comparativa en HarmBench multimodal: el checkpoint está pensado para ser evaluado en este benchmark, por lo que es adecuado como línea base en estudios de robustez frente a ataques multimodales.
- Sistemas de asistencia visual con filtro de seguridad: en aplicaciones de descripción de imágenes o accesibilidad, el modelo puede actuar como capa de revisión que rechaza peticiones sensibles antes de pasar a otro modelo generativo.
- Continación de entrenamiento: gracias al directorio DeepSpeed incluido, un equipo puede reanudar el ajuste desde el paso 210 para explorar hiperparámetros, datasets o duraciones alternativas.
- Prototipado de pipelines image-text-to-text: al ser compatible con Transformers y con endpoints, permite integrar rápidamente un modelo multimodal de 9B en demos de investigación sin necesidad de reentrenar desde cero.
- Análisis de sesgos en modelos multimodales: el checkpoint puede usarse para medir cómo el ajuste de seguridad afecta a la tasa de rechazo en distintos tipos de imágenes y prompts.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente indica que el artefacto fue evaluado en VLGuard y HarmBench multimodal, sin proporcionar cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia: con 9.409.813.744 parámetros en precisión completa (fp32), se requieren aproximadamente 37,6 GB solo para pesos; en bf16/fp16, alrededor de 18,8 GB; en cuantización de 8 bits, unos 9,4 GB; en 4 bits, unos 4,7 GB. Estas estimaciones no incluyen el coste adicional de procesar imágenes ni la caché KV.
- GPU recomendadas: para precisión completa, GPU de 40-80 GB (A100 40/80 GB, H100); para bf16, A100 40 GB o H100; para cuantización 4/8 bits, RTX 4090 (24 GB) o RTX 3090 (24 GB) son suficientes para los pesos, aunque el contexto y las imágenes pueden aumentar el consumo.
- Cabe en GPU de consumo: sí, en cuantización de 8 o 4 bits en tarjetas de 24 GB como RTX 3090/4090.
- Opciones de despliegue: Transformers (formato nativo del repositorio), endpoints compatibles con la API de Hugging Face, y potencialmente vLLM o TGI si el soporte de Qwen3.5 está disponible en esas herramientas. No se confirma soporte de llama.cpp u Ollama en la información proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AVALON-RRT-Qwen3.5-9B | 9,4B | No disponible | Alineación de seguridad multimodal (VLGuard) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-9B (base) | 9,4B | No disponible | Modelo multimodal general | No disponible en la información | Hugging Face |
| Otros checkpoints VLGuard | No disponible | No disponible | Alineación de seguridad multimodal | No disponible | No disponible |

La comparativa se limita al modelo base, del que este checkpoint deriva. No se dispone de datos suficientes para comparar con alternativas de la misma categoría (modelos visión-lenguaje de ~9B con alineación de seguridad).

## Limitaciones y advertencias

- Es un artefacto de investigación en un paso intermedio (210) del entrenamiento: no debe asumirse que represente el estado final ni óptimo de alineación.
- El propio autor advierte de que los resultados de seguridad dependen de la petición, la imagen y el contexto de decodificación; no hay garantía de rechazo consistente.
- No se han publicado evaluaciones numéricas en VLGuard ni HarmBench multimodal, por lo que no es posible verificar el nivel real de alineación.
- Riesgo de alucinación: no evaluado en la información disponible; al ser un modelo multimodal de 9B, es esperable en tareas de percepción visual y razonamiento complejo.
- Idiomas soportados no documentados: no se puede asumir un buen rendimiento multilingüe más allá del comportamiento del modelo base.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-9B puede tener sus propias condiciones que conviene revisar antes de desplegar en producción.
- El repositorio de 127,2 GB incluye el estado de DeepSpeed, lo que aumenta el espacio en disco necesario más allá de los pesos del modelo.
- No se documentan tipos de cuantización oficiales ni recetas de despliegue en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zhengbang0707/AVALON-RRT-Qwen3.5-9B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B/tree/c202236235762e1c871ad0ccb60c8ee5ba337b9a
- VLGuard (referencia del esquema de entrenamiento): no disponible en la información proporcionada
- HarmBench multimodal (referencia de evaluación): no disponible en la información proporcionada
