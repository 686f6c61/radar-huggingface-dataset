# NexaNLP/ministral8b-crossre-news-politics-nosentence-without-instructions-classification-head-seed123

## Resumen

NexaNLP/ministral8b-crossre-news-politics-nosentence-without-instructions-classification-head-seed123 es un ajuste fino completo (full fine-tuning) del modelo Mistral AI Ministral-8B-Instruct-2410, realizado por el usuario NexaNLP sobre el conjunto de datos `fahmidiqbal/crossre_without_instructions_news-politics`. El modelo está orientado a la clasificación de relaciones (relation extraction) en el dominio de noticias y política, según se desprende del nombre del dataset y de la variante "without-instruction" empleada.

Se trata de una variante experimental de un backbone de 7.482.957.824 parámetros (aproximadamente 7,5 mil millones) con pesos en formato safetensors y un tamaño de repositorio de 15 GB. El sufijo "seed123" indica que se ha fijado la semilla 123 en el proceso de entrenamiento para garantizar reproducibilidad, y la model card menciona que se guardan diez condiciones de evaluación en el directorio `evaluation/`.

Su relevancia es acotada: es un checkpoint de investigación de un solo autor, con cero descargas y cero "likes" en el momento de la consulta, pensado para reproducir experimentos de extracción de relaciones sobre noticias políticas, no como un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Ministral-8B-Instruct-2410) |
| Parametros totales | 7.482.957.824 (aproximadamente 7,5 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (heredada de Ministral-8B, no confirmada en la informacion) |
| Tipos de cuantizacion | No disponibles en el repositorio; los pesos se distribuyen en safetensors sin cuantizar |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte del backbone de Ministral-8B-Instruct-2410 de Mistral AI, un transformer decoder-only denso de aproximadamente 7,5 mil millones de parámetros. Sobre ese modelo se ha realizado un full fine-tuning (actualización de todos los pesos) en lugar de un ajuste con LoRA o adaptadores, lo que explica el tamaño del repositorio (15 GB, coherente con pesos en punto flotante de 16 bits duplicados o con checkpoints intermedios).

El entrenamiento emplea el dataset `fahmidiqbal/crossre_without_instructions_news-politics`, una variante del corpus CrossRE sin prefijos de instrucción, orientada a la extracción de relaciones en el dominio news-politics. La model card indica que el ajuste se realizó sin instrucciones para la tarea de clasificación ("without_instruction_cls") y con la semilla 123, y que se conservan diez condiciones de evaluación en el directorio `evaluation/`. No se documentan en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset, ni el uso de RLHF, DPO o técnicas de alineación adicionales.

## Capacidades

- Extracción de relaciones en texto periodístico y político, según la tarea definida por el dataset CrossRE.
- Clasificación de pares de entidades o relaciones en un esquema sin instrucciones explícitas.
- Hereda las capacidades base de Ministral-8B-Instruct-2410 (generación de texto, razonamiento, código), aunque el fine-tuning puede haber degradado parcialmente las capacidades generales no relacionadas con la tarea.
- Soporte de tool calling / function calling: no confirmado tras el fine-tuning.
- Soporte de agentes y razonamiento multi-paso: no confirmado.
- Capacidades multilingües: no disponibles; no se detalla el conjunto de idiomas.
- Capacidades especiales (modo de razonamiento, visión, audio): no disponibles en la información proporcionada.

## Casos de uso

- Extracción de relaciones en noticias políticas: procesar titulares y artículos para identificar relaciones del tipo entidad–entidad (persona-organización, país-conflicto, etc.) y poblar grafos de conocimiento.
- Análisis de sesgo y cobertura mediática: clasificar las relaciones dominantes en grandes corpus de prensa para estudiar cómo se representan actores políticos.
- Construcción de bases de datos estructuradas a partir de prensa: convertir texto no estructurado en tripletas (sujeto, relación, objeto) aptas para consultas SQL o SPARQL.
- Investigación reproducible en NLP: reproducir experimentos con la semilla 123 y las diez condiciones de evaluación guardadas en `evaluation/`.
- Fine-tuning adicional sobre dominios relacionados: usar el checkpoint como punto de partida para otras tareas de relación o clasificación en prensa.
- Detección de co-ocurrencias y relaciones en flujos de noticias para sistemas de alerta temprana en análisis político (con supervisión humana).
- Evaluación interna de modelos de extracción de relaciones frente a baselines como Bern2 o modelos zero-shot.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card menciona que se han guardado diez condiciones de evaluación en el directorio `evaluation/` del repositorio, pero no se incluyen en la información proporcionada los valores numéricos (F1, precisión, recall) ni comparaciones con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 15 GB en fp16/bf16; aproximadamente 8 GB con cuantización a 8 bits; aproximadamente 4–5 GB con cuantización a 4 bits.
- GPU recomendadas: A100 40 GB, H100 80 GB, L40S, RTX A6000 48 GB para fp16 sin compromisos.
- GPU de consumo: cabe en RTX 4090 24 GB en fp16; en RTX 3090 24 GB o RTX 4080 16 GB con cuantización 8 bits; en GPUs de 8 GB solo con cuantización 4 bits.
- Opciones de despliegue: vLLM, TGI, Ollama y llama.cpp para versiones cuantizadas a GGUF (no distribuidas en el repositorio, requieren conversión previa); el repositorio solo contiene safetensors.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NexaNLP/ministral8b-crossre-news-politics-...-seed123 | 7,48 B | No disponible | Sin datos publicados | No disponible | Repositorio público, 0 descargas |
| mistralai/Ministral-8B-Instruct-2410 | 7,48 B | No disponible en la informacion | Benchmark oficial de Mistral AI disponible en su model card | Licencia de Mistral AI (consultar) | Muy extendido, ampliamente soportado |
| mistralai/Mistral-7B-Instruct-v0.3 | 7,24 B | 32 K | Benchmarks publicados | Apache 2.0 (según el modelo original) | Ampliamente disponible |
| Llama-3.1-8B-Instruct | 8,03 B | 128 K | Benchmarks publicados | Llama 3.1 Community License | Ampliamente disponible |

La comparación se limita a características estructurales: este checkpoint es una variante de un solo autor, sin métricas publicadas, mientras que los modelos de referencia cuentan con benchmarks oficiales y licencias explícitas.

## Limitaciones y advertencias

- Repositorio experimental de un solo autor, con cero descargas y cero "likes"; no hay evidencia de validación en producción.
- La licencia del modelo no está indicada en el repositorio. La model card declara que se debe seguir la licencia aplicable del modelo base (Ministral-8B-Instruct-2410), por lo que cualquier uso comercial debe verificarse contra los términos de Mistral AI.
- El fine-tuning sin instrucciones puede degradar capacidades generales de chat, razonamiento y tool calling del modelo base.
- Riesgo de alucinación inherente a un transformer de 7,5 B, incrementado por el ajuste a un dominio estrecho.
- El modelo no está optimizado para idiomas distintos del inglés, pero no se especifica el conjunto de idiomas soportados.
- Longitud de contexto no declarada; no se garantiza el manejo de documentos extensos.
- Sesgos: el dataset de entrenamiento es de noticias políticas, por lo que puede amplificar sesgos presentes en el corpus.
- Formato de pesos safetensors sin cuantizaciones oficiales; para despliegue en GPU de consumo se requiere cuantización manual a GGUF o AWQ/GPTQ.
- El nombre del repositorio y el dataset sugieren una tarea concreta (clasificación de relaciones en news-politics); no debe asumirse como un modelo generalista.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/NexaNLP/ministral8b-crossre-news-politics-nosentence-without-instructions-classification-head-seed123
- Modelo base: https://huggingface.co/mistralai/Ministral-8B-Instruct-2410
- Dataset: https://huggingface.co/datasets/fahmidiqbal/crossre_without_instructions_news-politics
- Directorio de evaluaciones: incluido en el repositorio (`evaluation/`)
