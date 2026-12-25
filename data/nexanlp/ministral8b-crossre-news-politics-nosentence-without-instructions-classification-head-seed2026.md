# NexaNLP/ministral8b-crossre-news-politics-nosentence-without-instructions-classification-head-seed2026

## Resumen

NexaNLP/ministral8b-crossre-news-politics-nosentence-without-instructions-classification-head-seed2026 es un ajuste fino completo (full fine-tuning) del modelo mistralai/Ministral-8B-Instruct-2410, orientado a la clasificación de relaciones en textos de noticias y política dentro del conjunto de datos CrossRE. Lo publica el usuario NexaNLP en Hugging Face y corresponde a una ejecución concreta (semilla 2026) sobre la variante del dataset "sin instrucciones" y sin el prefijo "Sentence:".

El modelo tiene 7.482.957.824 parámetros (~7,48 mil millones) en pesos safetensors, y hereda la arquitectura y el contexto del Ministral 8B Instruct de Mistral AI. Su relevancia es de carácter experimental y de investigación: sirve como punto de referencia reproducible para evaluar la extracción de relaciones en noticias, no como un asistente generalista. El repositorio incluye los resultados de diez condiciones de evaluación en el directorio `evaluation/`.

No se dispone de información sobre la licencia específica del ajuste, los idiomas declarados ni el pipeline de inferencia, más allá de la referencia a la licencia del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Ministral-8B-Instruct-2410); detalles internos no disponibles |
| Parametros totales | 7.482.957.824 (~7,48 B) |
| Parametros activos | No aplica (no es un modelo MoE según los metadatos disponibles) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Ministral-8B-Instruct-2410 declara contexto nativo amplio, pero no se confirma aquí) |
| Tipos de cuantizacion | No disponible; pesos publicados en safetensors sin cuantizar |
| Idiomas soportados | No disponibles (el dataset de ajuste es en inglés, según el nombre del repositorio) |
| Licencia | No disponible en la ficha; el autor indica seguir la licencia aplicable del modelo base |
| Formato de pesos | safetensors (tamaño del repo: 15,0 GB) |

## Arquitectura y entrenamiento

El modelo parte de mistralai/Ministral-8B-Instruct-2410, un transformer decoder-only de cerca de 7,48 mil millones de parámetros con cabezal de clasificación/instrucción. Sobre él se ha aplicado un full fine-tuning con cabezal de clasificación (`classification-head`), es decir, se ha adaptado la salida del modelo a una tarea de clasificación de relaciones en lugar de generación abierta de texto. El entrenamiento se realizó con la semilla 2026 sobre la variante `without_instruction_cls` del conjunto de datos `fahmidiqbal/crossre_without_instructions_news-politics`, sin el prefijo "Sentence:" en las entradas.

No se proporcionan detalles sobre el número de tokens de entrenamiento, la composición completa del dataset, la presencia de RLHF/DPO, la tasa de aprendizaje ni la estrategia de decodificación. Tampoco se documentan innovaciones técnicas adicionales más allá del ajuste al cabezal de clasificación. El autor indica que los resultados de diez condiciones de evaluación se guardan en el directorio `evaluation/` del repositorio.

## Capacidades

- Clasificación de relaciones en textos de noticias y política (tarea CrossRE), con entradas sin prefijo "Sentence:" y sin instrucciones explícitas.
- Aprendizaje supervisado de etiquetas de relación a partir del dataset `fahmidiqbal/crossre_without_instructions_news-politics`.
- Hereda del modelo base la capacidad de procesamiento de texto en inglés y el formato de chat de Ministral 8B Instruct, aunque el ajuste está especializado en la tarea de clasificación.
- No se documentan capacidades de generación abierta, tool calling, agentes, visión, audio ni modo de razonamiento explícito en la información disponible.
- No se documenta soporte multilingüe más allá de lo que herede del modelo base, y no hay confirmación de idiomas en la ficha.

## Casos de uso

- Extracción de relaciones en noticias: clasificar pares de entidades en titulares y cuerpos de noticia para construir grafos de conocimiento periodísticos, aprovechando el ajuste específico sobre el dataset CrossRE de noticias y política.
- Análisis de medios y seguimiento político: etiquetar automáticamente relaciones entre actores políticos (por ejemplo, cargos, partidos, eventos) en corpus de prensa para estudios de comunicación o monitorización.
- Investigación académica en extracción de relaciones: usar el modelo como línea base reproducible (semilla 2026, sin instrucciones) para comparar variantes de prompt, prefijos o cabezales en tareas CrossRE.
- Construcción de datasets etiquetados: preanotar relaciones en grandes volúmenes de noticias para revisión humana posterior, reduciendo el coste de anotación manual.
- Clasificación de eventos en pipelines de inteligencia de fuentes abiertas (OSINT): detectar relaciones relevantes entre entidades en artículos de actualidad política.
- Evaluación comparativa de fine-tunings: servir como referencia en estudios que midan el efecto de eliminar instrucciones o el prefijo "Sentence:" en el rendimiento de clasificación, gracias a las diez condiciones de evaluación guardadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio guarda resultados de diez condiciones de evaluación en el directorio `evaluation/`, pero no se incluyen cifras en los metadatos ni en la model card proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (bf16/fp16): aproximadamente 15 GB solo para pesos, más overhead de activaciones y contexto; se recomienda al menos 24 GB para secuencias largas.
- VRAM estimada con cuantización de 8 bits: alrededor de 8-9 GB de pesos, más overhead; viable en GPU consumer de 12-16 GB.
- VRAM estimada con cuantización de 4 bits: alrededor de 4-5 GB de pesos; viable en GPU consumer de 8-12 GB (por ejemplo, RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070).
- GPU recomendadas para producción: A100 40/80 GB, H100, L40S o RTX 4090 24 GB para bf16.
- Opciones de despliegue: no documentadas en la ficha; al ser un fine-tuning de Ministral 8B con safetensors, cabría esperar compatibilidad con vLLM, TGI o llama.cpp tras conversión a GGUF, aunque el cabezal de clasificación puede requerir adaptaciones específicas.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NexaNLP/ministral8b-crossre-news-politics-...-seed2026 | ~7,48 B | No disponible | Clasificación de relaciones (CrossRE) | No disponible (hereda la del base) | Pública en HF, 0 descargas |
| mistralai/Ministral-8B-Instruct-2410 | ~7,48 B | No disponible en esta ficha | Instrucción general | Licencia de Mistral AI (consultar) | Pública en HF |
| Otros fine-tunings CrossRE de 7-8 B | No disponible | No disponible | Clasificación de relaciones | Variable | No disponible |

No se dispone de datos de rendimiento para establecer comparaciones cuantitativas con alternativas.

## Limitaciones y advertencias

- Modelo experimental con 0 descargas y 0 likes: no hay validación comunitaria ni evidencia de robustez en producción.
- Licencia no declarada en la ficha; el autor remite a la licencia del modelo base, por lo que el uso comercial debe verificarse contra los términos de mistralai/Ministral-8B-Instruct-2410.
- Ausencia de resultados de benchmarks en la información disponible: el rendimiento real no está cuantificado aquí.
- Especializado en un único dataset (CrossRE, noticias y política, sin instrucciones y sin prefijo "Sentence:"); es previsible un bajo rendimiento fuera de ese dominio o formato de entrada.
- Riesgo de alucinación y de sobreajuste al dataset de ajuste; no se documenta calibración ni evaluación fuera de dominio.
- Idiomas no confirmados; el dataset de ajuste es en inglés, por lo que el comportamiento en castellano no está garantizado.
- Al ser un ajuste con cabezal de clasificación, no debe asumirse que mantenga las capacidades de chat o generación del modelo base.
- No se documenta el pipeline de inferencia ni el formato exacto de entrada/salida esperado, lo que complica su integración directa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/NexaNLP/ministral8b-crossre-news-politics-nosentence-without-instructions-classification-head-seed2026
- Modelo base: https://huggingface.co/mistralai/Ministral-8B-Instruct-2410
- Dataset de ajuste: https://huggingface.co/datasets/fahmidiqbal/crossre_without_instructions_news-politics
