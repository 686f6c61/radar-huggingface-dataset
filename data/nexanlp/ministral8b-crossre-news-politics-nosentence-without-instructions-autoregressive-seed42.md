# NexaNLP/ministral8b-crossre-news-politics-nosentence-without-instructions-autoregressive-seed42

## Resumen

`NexaNLP/ministral8b-crossre-news-politics-nosentence-without-instructions-autoregressive-seed42` es un ajuste fino completo (full fine-tuning) del modelo `mistralai/Ministral-8B-Instruct-2410`, publicado por el usuario NexaNLP en Hugging Face. El modelo está especializado en la tarea CrossRE de clasificación de relaciones en el dominio de noticias y política, entrenado sobre el conjunto de datos `fahmidiqbal/crossre_without_instructions_news-politics` en su variante "sin instrucciones" y sin el prefijo "Sentence:" en la entrada.

Se trata de un modelo derivado de 8.019.808.256 parámetros (aproximadamente 8,02 mil millones), almacenado en formato safetensors con un tamaño de repositorio de 16,1 GB. El autor indica que es un ajuste completo con semilla 42 y que las diez condiciones de evaluación se guardan en el directorio `evaluation/` del repositorio. Al ser un derivado de Ministral 8B Instruct, hereda la arquitectura Transformer densa, la ventana de contexto y las capacidades multilingües del modelo base de Mistral AI, siempre que la licencia del modelo base lo permita.

Su relevancia es limitada y muy específica: no es un modelo de propósito general nuevo, sino un checkpoint de investigación para reproducir experimentos de extracción de relaciones sobre noticias políticas. No hay descargas ni "likes" registrados en el momento de la consulta, y la model card no documenta resultados de benchmarks ni detalles de hiperparámetros más allá de la semilla y el dataset utilizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer densa (derivada de Ministral 8B Instruct; detalles no disponibles en la model card) |
| Parametros totales | 8.019.808.256 (metadatos del Hub) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la model card (heredada del modelo base Ministral 8B Instruct) |
| Tipos de cuantizacion | No disponible (el repo publica pesos safetensors en precisión de entrenamiento) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible en la ficha del modelo; la model card indica seguir la licencia aplicable del modelo base |
| Formato de pesos | safetensors (tamaño de repositorio: 16,1 GB) |

## Arquitectura y entrenamiento

El modelo parte de `mistralai/Ministral-8B-Instruct-2410`, un Transformer denso de 8.019.808.256 parámetros. Sobre esa base se ha realizado un ajuste fino completo (full fine-tuning), no una adaptación con LoRA ni otro método parametrizado, según la model card. El entrenamiento se ejecutó con semilla 42 sobre el dataset `fahmidiqbal/crossre_without_instructions_news-politics`, en la variante "without_instruction_ar" y con entradas en formato "sin instrucciones" y sin el prefijo "Sentence:".

La model card no especifica el número de tokens de entrenamiento, la composición detallada del dataset, la tasa de aprendizaje, el número de épocas ni si se aplicaron técnicas de alineación adicionales como RLHF o DPO. Tampoco documenta innovaciones técnicas propias; el interés técnico reside en la reproducibilidad del ajuste (semilla fija, dataset público) y en el almacenamiento de las diez condiciones de evaluación en el directorio `evaluation/` del repositorio.

## Capacidades

- Clasificación de relaciones (CrossRE) en textos de noticias y política, que es la tarea objetivo del ajuste fino.
- Generación de texto autoregresiva, heredada del modelo base Ministral 8B Instruct.
- Razonamiento y seguimiento de instrucciones, en la medida en que el ajuste no degrade las capacidades del modelo base (no verificado en la información disponible).
- Soporte de tool calling y function calling: no documentado en la model card; depende del modelo base.
- Capacidades multilingües: no documentadas; heredadas del modelo base según su model card original.
- Modo de razonamiento extendido o "thinking mode": no documentado.

## Casos de uso

- Extracción de relaciones en noticias políticas: el modelo puede recibir pares de entidades y un texto periodístico para clasificar la relación entre ellas, que es exactamente la tarea CrossRE para la que se ha ajustado.
- Investigación en procesado de lenguaje natural: sirve como checkpoint reproducible (semilla 42) para replicar experimentos de extracción de relaciones y comparar variantes de formato de entrada.
- Construcción de grafos de conocimiento a partir de prensa: procesar artículos políticos en lote para poblar bases de entidades y relaciones con anotaciones automáticas.
- Análisis de medios y seguimiento de actores políticos: detectar relaciones entre personas, organizaciones y partidos en corpus de noticias para estudios de comunicación o ciencias políticas.
- Evaluación de sensibilidad al formato de prompt: el directorio `evaluation/` con diez condiciones permite estudiar cómo afecta la ausencia del prefijo "Sentence:" y de instrucciones explícitas al rendimiento.
- Punto de partida para ajustes posteriores: al ser un fine-tuning completo sobre Ministral 8B Instruct, puede servir como base para especializaciones adicionales en dominios periodísticos o políticos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card únicamente indica que "las diez condiciones de evaluación se guardan en `evaluation/`", pero no incluye cifras de precisión, F1 ni comparaciones con otros modelos. No se deben asumir resultados sin consultar esos artefactos en el repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (bf16/fp16): alrededor de 16 GB solo para los pesos, más memoria para el contexto y el runtime (aproximadamente 18-20 GB en total), coherente con el tamaño del repositorio de 16,1 GB.
- VRAM en cuantización de 8 bits: aproximadamente 8-10 GB; en 4 bits: aproximadamente 5-7 GB (estimaciones basadas en el número de parámetros, no documentadas por el autor).
- GPU recomendadas para precisión completa: NVIDIA A100 40 GB, H100, L40S o A10G con suficiente memoria; también posible en RTX 4090 de 24 GB con cuantización o con contexto reducido.
- GPU de consumo: cabe en una RTX 4090 (24 GB) en bf16 con margen ajustado, y en GPUs de 8-12 GB únicamente con cuantización (GGUF o bitsandbytes).
- Opciones de despliegue: vLLM, TGI o Hugging Face Transformers con `safetensors`; para cuantización y CPU, llama.cpp u Ollama requieren conversión previa a GGUF, que no se distribuye en el repositorio.
- Latencia y throughput: no disponibles; no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en CrossRE | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Ministral 8B crossre news-politics) | 8,02 B | No disponible (heredado del base) | No publicado | No disponible (sujeta al modelo base) | Hugging Face, 0 descargas |
| mistralai/Ministral-8B-Instruct-2410 | 8,02 B | No disponible en esta ficha | No aplica (modelo generalista) | Sujeta a la licencia de Mistral AI | Público en Hugging Face |
| Otros ajustes de NexaNLP sobre CrossRE | No disponible | No disponible | No disponible | No disponible | Mismo autor, variantes de formato y semilla |

No se dispone de datos de rendimiento para comparar directamente con alternativas especializadas en CrossRE; la comparativa relevante es frente al modelo base, del que este checkpoint hereda arquitectura y tamaño.

## Limitaciones y advertencias

- Es un modelo de investigación con un dominio muy restringido (noticias y política); su uso fuera de la tarea CrossRE no está validado y puede degradar las capacidades generales del modelo base.
- La licencia no está declarada en la ficha del modelo; la model card remite a la licencia del modelo base (`mistralai/Ministral-8B-Instruct-2410`), por lo que es imprescindible consultarla antes de cualquier uso comercial.
- No hay resultados de benchmarks publicados en la model card; cualquier afirmación de rendimiento debe verificarse en el directorio `evaluation/`.
- Riesgo de alucinación inherente a los modelos generativos de 8 B, agravado si se usa en modo generativo en lugar de clasificación.
- Sesgos: no documentados por el autor; el corpus de noticias políticas puede reflejar sesgos editoriales y geográficos del dataset de origen.
- Idiomas soportados no disponibles; el sufijo "without_instruction_ar" sugiere posibles variantes relacionadas con árabe, pero no se confirma en la información proporcionada.
- El repositorio tiene 0 descargas y 0 "likes", y fue creado y actualizado el mismo día; no hay evidencia de uso comunitario ni de mantenimiento.
- El pipeline no está declarado en el Hub, lo que puede dificultar el uso automático con las herramientas de inferencia de Hugging Face.

## Enlaces

- Hugging Face: https://huggingface.co/NexaNLP/ministral8b-crossre-news-politics-nosentence-without-instructions-autoregressive-seed42
- Modelo base: https://huggingface.co/mistralai/Ministral-8B-Instruct-2410
- Dataset utilizado: https://huggingface.co/datasets/fahmidiqbal/crossre_without_instructions_news-politics
