# sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-dpo-r8

## Resumen

El modelo `sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-dpo-r8` es un ajuste fino por DPO (Direct Preference Optimization) de un modelo base de la familia Qwen 3.5, con aproximadamente 1.880 millones de parámetros y arquitectura de texto identificada como `qwen3_5_text`. Lo publica el usuario sanggusti en Hugging Face y su nombre sugiere un entrenamiento orientado a razonamiento matemático sobre el conjunto GSM8K en indonesio (`gsm8k-id`), con una configuración de prompt en lenguaje natural de dificultad media (`language_medium`) y una ronda de DPO (`r8`).

El modelo resuelve el problema de alinear un modelo pequeño con preferencias humanas o sintéticas para mejorar la calidad de las respuestas en tareas de razonamiento aritmético de varios pasos en un idioma distinto del inglés. Es relevante porque demuestra el patrón de especialización de modelos compactos mediante DPO sobre datasets traducidos, un enfoque habitual para crear asistentes matemáticos ligeros en lenguas de bajos recursos.

La model card está generada automáticamente por la plataforma y no contiene información sustantiva sobre datos de entrenamiento, licencia, idiomas o hiperparámetros. La mayor parte de las especificaciones que siguen deben tratarse como no disponibles, salvo las que se pueden inferir de los metadatos del repositorio y del tamaño real de los pesos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | transformer de texto (identificador `qwen3_5_text`), familia Qwen 3.5 |
| Parámetros totales | 1.881.825.088 (aprox. 1,88 mil millones) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors, presumiblemente bf16/fp16) |
| Idiomas soportados | no disponible (el nombre sugiere indonesio, sin confirmación en la model card) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Librería | transformers |
| Tamaño del repositorio | 3,9 GB |
| Fecha de creación | 2026-12-10 |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

La arquitectura es un transformer de texto de la familia Qwen 3.5, según el identificador de arquitectura `qwen3_5_text` que aparece en los metadatos del repositorio. El tamaño real de los pesos (1.881.825.088 parámetros, aproximadamente 1,88 mil millones) es coherente con un modelo compacto orientado a inferencia en hardware modesto, aunque no se especifica si emplea atención lineal, decodificación especulativa u otras innovaciones de la familia.

El entrenamiento declarado es un ajuste por DPO (Direct Preference Optimization), tal y como indican las etiquetas `trl` y `dpo` y el sufijo `-dpo-r8` del nombre. El prefijo `gsm8k-id` apunta a un dataset de problemas matemáticos GSM8K traducidos al indonesio, y `s01c_language_medium` sugiere una variante de prompt en lenguaje natural de dificultad media dentro de una campaña de experimentos del autor. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el modelo base exacto, la configuración de hiperparámetros ni si hubo una fase previa de SFT. La model card no documenta ninguno de estos extremos.

## Capacidades

- Generación de texto conversacional en formato chat (etiqueta `conversational`).
- Razonamiento aritmético de varios pasos, presumiblemente entrenado sobre GSM8K traducido al indonesio.
- Respuestas alineadas mediante DPO, orientadas a preferir soluciones correctas o mejor formateadas frente a alternativas rechazadas.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso autónomo: no disponible.
- Capacidades multilingües: no disponible; el nombre sugiere indonesio, pero no hay confirmación.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Asistente de resolución de problemas matemáticos en indonesio: el modelo puede recibir enunciados de aritmética de primaria y secundaria y devolver la solución paso a paso, aprovechando el ajuste específico sobre GSM8K traducido.
- Generación de material educativo: un profesor puede pedir variantes de problemas y soluciones razonadas para preparar ejercicios en clase, dado el entrenamiento en formato conversacional.
- Evaluación de pipelines de DPO: el modelo sirve como referencia compacta para estudiar el efecto del DPO sobre un modelo base Qwen 3.5 de 2B en tareas de razonamiento, comparando antes y después del ajuste.
- Prototipado rápido en local: con 1,88 mil millones de parámetros cabe en una GPU de consumo, lo que permite iterar sobre prompts y datasets sin coste de API.
- Filtrado y verificación de datasets matemáticos: se puede usar para generar cadenas de razonamiento candidatas y descartar las inconsistentes antes de incorporarlas a un corpus mayor.
- Base para nuevos ajustes: al ser un checkpoint DPO pequeño, sirve como punto de partida para experimentos de RLHF, DPO adicional o SFT específico de dominio en lenguas de bajos recursos.
- Chat de soporte técnico con matemáticas básicas: en un contexto acotado de cálculos sencillos y explicaciones, puede integrarse en un asistente conversacional ligero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de evaluación, y no hay datos de MMLU, GSM8K, HumanEval ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: en torno a 4 GB solo para pesos, más overhead de activaciones y caché KV; con contexto moderado, unos 6-8 GB.
- VRAM estimada en cuantización de 8 bits: aproximadamente 2-3 GB para pesos.
- VRAM estimada en cuantización de 4 bits (GGUF Q4): aproximadamente 1,5-2 GB para pesos.
- GPU recomendadas: cualquier GPU de consumo con 8 GB o más (RTX 3060, RTX 4060, RTX 4070, RTX 4090) para bf16; A100/H100 no son necesarias para este tamaño.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas con 8 GB o más en bf16, y en tarjetas con 4-6 GB si se cuantiza.
- Opciones de despliegue: transformers (librería declarada), vLLM, TGI, llama.cpp/Ollama si se generan pesos GGUF, y endpoints compatibles (etiqueta `endpoints_compatible`).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-dpo-r8 | 1,88 B | no disponible | no disponible | Hugging Face |
| Qwen 3.5 base de 2B (referencia) | ~2 B | no disponible en esta ficha | según familia Qwen | Hugging Face |
| Modelos GSM8K ajustados de 1-3B (p. ej. variantes Qwen, Phi, Gemma) | 1-3 B | variable | variable | Hugging Face |

No se dispone de datos de rendimiento del modelo ni de comparaciones publicadas con alternativas concretas, por lo que la comparativa cuantitativa no está disponible.

## Limitaciones y advertencias

- La model card está generada automáticamente y no documenta sesgos, riesgos ni limitaciones; se desconoce el comportamiento real del modelo fuera del dominio de entrenamiento.
- Riesgo de alucinación en razonamiento matemático: los modelos pequeños ajustados por DPO pueden producir cadenas de razonamiento plausibles pero incorrectas, especialmente fuera de la distribución de GSM8K.
- Licencia no disponible: no se puede confirmar el uso comercial; debe contactarse con el autor o asumirse riesgo legal hasta aclararlo.
- Idiomas soportados no confirmados: aunque el nombre sugiere indonesio, no hay garantía de calidad en otros idiomas ni de que el modelo mantenga capacidades multilingües del base.
- Longitud de contexto desconocida: no se puede planificar su uso en conversaciones largas o documentos extensos sin verificación empírica.
- Modelo con 0 descargas y 0 likes: no hay evidencia de uso en producción ni validación por parte de la comunidad.
- El identificador de arquitectura `qwen3_5_text` requiere una versión reciente de transformers; pueden aparecer problemas de compatibilidad en entornos antiguos.
- No se especifica el modelo base exacto ni la receta de entrenamiento, lo que dificulta la reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-dpo-r8
- Paper de DPO (referencia del método): no disponible en la información proporcionada
- Paper de GSM8K: no disponible en la información proporcionada
- Repositorio TRL: no disponible en la información proporcionada
- Blog o demo del autor: no disponible en la información proporcionada
