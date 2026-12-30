# Tuwhy/Qwen3-VL-4B-Instruct-Safety-SFT

## Resumen

Qwen3-VL-4B-Instruct-Safety-SFT es un ajuste fino supervisado (SFT) del modelo multimodal Qwen/Qwen3-VL-4B-Instruct, publicado por el usuario Tuwhy en Hugging Face. El modelo resuelve tareas de evaluación de seguridad multimodal, es decir, recibe pares de imagen y pregunta y genera respuestas orientadas a identificar riesgos o contenido inseguro. Se entrenó sobre el dataset MIS (Tuwhy/MIS_Train) utilizando la respuesta de referencia completa como objetivo de supervisión.

El modelo conserva la arquitectura y el tamaño del base: 4.437.815.808 parámetros (aproximadamente 4,4 mil millones), con pipeline image-text-to-text y pesos en formato safetensors (17,8 GB en el repositorio). Es relevante porque demuestra un caso de especialización vertical de un VLM de tamaño medio en una tarea concreta de safety, aunque la documentación publicada es mínima y no incluye detalles sobre datos de entrenamiento, hiperparámetros, licencia ni idiomas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (heredada de Qwen3-VL-4B-Instruct; transformer multimodal visión-lenguaje) |
| Parámetros totales | 4.437.815.808 (~4,4 B) |
| Parámetros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Pipeline | image-text-to-text |
| Modelo base | Qwen/Qwen3-VL-4B-Instruct |
| Librería | transformers |
| Tamaño del repositorio | 17,8 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3-VL-4B-Instruct, un modelo de visión y lenguaje de la familia Qwen3-VL con aproximadamente 4,4 mil millones de parámetros. La model card no detalla la arquitectura interna (encoder visual, capas del decoder, mecanismo de atención) ni el contexto máximo soportado; estos datos deben consultarse en la ficha del modelo base.

El entrenamiento consistió en un ajuste fino supervisado (SFT) sobre pares de imagen y pregunta del dataset MIS (Tuwhy/MIS_Train), usando la respuesta de referencia completa como objetivo. No se documentan el número de tokens, la composición del dataset, el número de épocas, la tasa de aprendizaje ni si hubo etapas posteriores de RLHF o DPO. Tampoco se indica si se congelaron componentes del modelo base durante el ajuste.

## Capacidades

- Evaluación de seguridad multimodal: análisis de pares imagen-pregunta para detectar contenido inseguro o riesgoso, según el propósito declarado del ajuste.
- Generación de texto condicionada a imagen (image-text-to-text) heredada del modelo base Qwen3-VL-4B-Instruct.
- Conversación multi-turno mediante la plantilla de chat incluida en el repositorio.
- Capacidades del modelo base (razonamiento visual, descripción de imágenes, respuesta a preguntas sobre imágenes) presumiblemente conservadas, aunque no verificadas en la documentación.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Moderación de contenido visual en plataformas: el modelo puede recibir una imagen y una pregunta de evaluación para clasificar o describir posibles riesgos de seguridad, aprovechando el ajuste específico sobre el dataset MIS.
- Revisión de publicaciones generadas por usuarios: integrado en un pipeline de subida de imágenes, el modelo evalúa cada imagen con una pregunta estandarizada de seguridad antes de publicarla.
- Auditoría de datasets de imágenes: procesar lotes de pares imagen-pregunta para etiquetar contenido sensible antes de entrenar otros modelos.
- Filtrado previo en sistemas de generación de imágenes: usar el modelo como verificador de seguridad sobre las salidas antes de mostrarlas al usuario final.
- Evaluación comparativa de modelos de safety: servir como referencia SFT en experimentos que midan la calidad de respuestas de seguridad multimodal frente a otros VLM.
- Asistencia a revisores humanos: generar respuestas de referencia sobre seguridad de una imagen para que un moderador humano las valide, reduciendo el tiempo de triaje.
- Investigación académica en safety multimodal: punto de partida para estudiar el efecto del SFT sobre el comportamiento de seguridad de un VLM de 4B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 9-10 GB solo para pesos (4,4 B × 2 bytes), más overhead de activaciones y del encoder visual; en la práctica, entre 12 y 16 GB según longitud de contexto y batch.
- VRAM estimada en cuantización de 8 bits: aproximadamente 5-6 GB de pesos; en 4 bits, aproximadamente 3 GB de pesos.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX A6000 para producción; RTX 4090 (24 GB) para inferencia en fp16 con margen.
- GPU de consumo: cabe en RTX 4090, RTX 3090 (24 GB) y, con cuantización de 8 o 4 bits, en GPUs de 8-12 GB como RTX 4070 o RTX 3060 12 GB.
- Opciones de despliegue: transformers (librería declarada en la model card); vLLM, TGI, llama.cpp u Ollama no están confirmados por el autor, aunque vLLM y TGI suelen soportar modelos Qwen3-VL si la arquitectura está integrada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-VL-4B-Instruct-Safety-SFT | ~4,4 B | no disponible | Safety multimodal (SFT sobre MIS) | no disponible | Hugging Face (Tuwhy) |
| Qwen/Qwen3-VL-4B-Instruct | ~4,4 B | no disponible | VLM generalista | no disponible en esta ficha | Hugging Face (Qwen) |
| Qwen3-VL-8B-Instruct | ~8 B | no disponible | VLM generalista de mayor tamaño | no disponible en esta ficha | Hugging Face (Qwen) |

La comparativa con otros modelos de safety multimodal específicos no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Documentación mínima: la model card no detalla licencia, idiomas, contexto, datos de entrenamiento ni hiperparámetros, lo que dificulta evaluar su idoneidad para producción.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; debe verificarse antes de desplegarlo.
- Riesgo de alucinación: como cualquier VLM de 4B ajustado con SFT, puede generar justificaciones plausibles pero incorrectas sobre el contenido de una imagen.
- Sesgos: no se documentan análisis de sesgos; el ajuste sobre un dataset específico (MIS) puede introducir sesgos propios de esa distribución.
- Alcance limitado al dominio de safety: el ajuste SFT puede degradar capacidades generales del modelo base no relacionadas con la tarea de seguridad.
- Idiomas: no se especifica qué idiomas cubre el ajuste; el dataset MIS podría estar dominado por un idioma concreto.
- Sin benchmarks: no hay evidencia cuantitativa publicada del rendimiento del ajuste frente al modelo base.
- Repositorio con 0 descargas y 0 likes: no hay señales de validación por parte de la comunidad.
- Etiquetas think: la model card no menciona si el modelo base emplea modo de razonamiento con etiquetas think; conviene verificar el comportamiento en el modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tuwhy/Qwen3-VL-4B-Instruct-Safety-SFT
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/Tuwhy/MIS_Train
