# NexaNLP/llama3.1-8b-crossre-news-politics-nosentence-without-instructions-autoregressive-seed123

## Resumen

NexaNLP/llama3.1-8b-crossre-news-politics-nosentence-without-instructions-autoregressive-seed123 es un ajuste fino completo (full fine-tuning) del modelo base meta-llama/Llama-3.1-8B-Instruct, publicado por el usuario NexaNLP. El modelo está especializado en una tarea concreta de extracción de relaciones (CrossRE) sobre el dominio de noticias y política, entrenado con el dataset fahmidiqbal/crossre_without_instructions_news-politics en su versión sin instrucciones y sin el prefijo "Sentence:".

El modelo forma parte de una familia de experimentos de ablación: la nomenclatura del repositorio indica que se trata de la variante sin instrucciones, sin prefijo de oración y con semilla 123. El autor conserva las diez condiciones de evaluación en el directorio `evaluation/` del repositorio, lo que sugiere un estudio sistemático de variantes de prompting y formato de entrada.

Es relevante porque sirve como punto de referencia reproducible para evaluar cómo afectan el formato de entrada y las instrucciones al rendimiento en tareas de extracción de relaciones, sobre una arquitectura Llama 3.1 de 8.030.261.248 parámetros. No dispone de descargas ni likes en el momento de la ficha y la licencia no está declarada explícitamente en los metadatos.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1), ajuste fino completo sobre meta-llama/Llama-3.1-8B-Instruct |
| Parametros totales | 8.030.261.248 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el modelo base Llama 3.1 soporta 128.000 tokens, dato no confirmado para este ajuste) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible (la model card indica que se debe seguir la licencia aplicable del modelo base) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Llama 3.1 de 8.030.261.248 parámetros del checkpoint meta-llama/Llama-3.1-8B-Instruct. El procedimiento aplicado es un ajuste fino completo (full fine-tuning) de todos los parámetros, no una adaptación con LoRA ni otra técnica de parámetros eficientes, según indica la model card. El entrenamiento utiliza el dataset fahmidiqbal/crossre_without_instructions_news-politics, en su versión actualizada sin instrucciones y sin el prefijo de oración ("Sentence:"), con la semilla 123.

La model card no detalla el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron fases de RLHF o DPO posteriores al ajuste. Sí indica que se han guardado las diez condiciones de evaluación en el directorio `evaluation/` del repositorio, lo que apunta a un diseño experimental orientado a medir el impacto de variaciones en el formato de entrada y en la presencia de instrucciones sobre la tarea de extracción de relaciones.

## Capacidades

- Generación de texto autoregresiva sobre el modelo base Llama 3.1 8B Instruct.
- Extracción de relaciones (CrossRE) en el dominio de noticias y política, objetivo principal del ajuste.
- Manejo de entradas sin instrucciones explícitas y sin prefijo de oración, condición específica para la que fue entrenado.
- Capacidades heredadas del modelo base no verificadas en esta información: razonamiento, generación de código, matemáticas y soporte multilingüe (no confirmadas tras el ajuste fino).
- Soporte de tool calling y function calling: no disponible en la información proporcionada para este checkpoint.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo de razonamiento ("thinking mode") o capacidades de visión/audio: no disponibles.

## Casos de uso

- Evaluación de extracción de relaciones en noticias políticas: el modelo se puede usar como referencia para medir la calidad de extracción de entidades y relaciones en titulares y párrafos de prensa política, comparando con las variantes con instrucciones y con prefijo de oración del mismo estudio.
- Investigación sobre sensibilidad al formato de entrada: permite analizar cómo la ausencia de instrucciones y de prefijos afecta al rendimiento en tareas estructuradas de extracción de información.
- Reproducibilidad de experimentos: al fijar la semilla 123 y guardar las diez condiciones de evaluación, es útil para replicar resultados en papers o estudios comparativos sobre fine-tuning de Llama 3.1 8B.
- Anotación asistida de corpus periodísticos: puede preetiquetar relaciones en artículos de temática política, que después revisen anotadores humanos.
- Construcción de conjuntos de datos de triples (entidad, relación, entidad) para grafos de conocimiento de actualidad política.
- Base para ajustes adicionales específicos de dominio: al ser un full fine-tune sobre Llama 3.1 8B Instruct, puede servir como punto de partida para especializar más el modelo en el dominio político.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona que las diez condiciones de evaluación se guardan en el directorio `evaluation/` del repositorio, pero no se proporcionan métricas numéricas en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (bf16/fp16): aproximadamente 16 GB solo para los pesos, más memoria para KV cache y activaciones; en la práctica se recomiendan 20-24 GB o más.
- Cuantización: no se han publicado checkpoints cuantizados en la información disponible; con cuantizaciones habituales de 8 bits el modelo bajaría a unos 8-9 GB y con 4 bits a unos 4-5 GB, pero estos datos no están confirmados para este repositorio.
- GPU recomendadas: NVIDIA A100 40/80 GB, H100 80 GB o GPUs con al menos 24 GB (RTX 3090, RTX 4090) para precisión completa en una sola GPU.
- En GPUs de consumo: cabe en RTX 3090 y RTX 4090 con 24 GB en bf16 con contexto moderado; en GPUs de 12-16 GB sería necesario recurrir a cuantización, no publicada en este repositorio.
- Opciones de despliegue: por ser pesos safetensors de Llama 3.1, es compatible con vLLM, TGI, llama.cpp (previo paso a GGUF) y Ollama (previo empaquetado), aunque no se publican artefactos específicos para estos formatos.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NexaNLP/llama3.1-8b-crossre-news-politics-nosentence-without-instructions-autoregressive-seed123 | 8.030.261.248 | no disponible | Extracción de relaciones (CrossRE) en noticias y política, sin instrucciones | no disponible (se remite a la del modelo base) | Hub de Hugging Face, 0 descargas |
| meta-llama/Llama-3.1-8B-Instruct | 8.030.261.248 | 128.000 tokens (modelo base) | Modelo generalista instruct | Licencia Llama 3.1 | Hub de Hugging Face, ampliamente distribuido |
| Otras variantes de la familia CrossRE de NexaNLP (con instrucciones, con prefijo "Sentence:", etc.) | 8.030.261.248 (previsiblemente) | no disponible | Variantes de ablación en la misma tarea | no disponible | Conjunto de experimentos del mismo autor, datos no detallados |

No se dispone de información sobre benchmarks que permita comparar numéricamente estas alternativas.

## Limitaciones y advertencias

- La licencia no está declarada en los metadatos de forma explícita; la model card indica que se debe seguir la licencia aplicable del modelo base (Llama 3.1), lo que impone restricciones para uso comercial y otras condiciones de la licencia de Meta.
- Sesgos conocidos: no documentados en la información disponible; al entrenarse en noticias y política, existe riesgo de sesgo editorial derivado del corpus.
- Riesgo de alucinación: propio de los modelos de lenguaje y no evaluado en esta información; al ser un ajuste específico, puede generar relaciones inexistentes si la entrada difiere del formato de entrenamiento.
- Limitaciones de dominio: el ajuste está orientado a noticias y política; no hay datos sobre su comportamiento en otros dominios.
- Formato de entrada restringido: entrenado sin instrucciones y sin prefijo "Sentence:", por lo que el rendimiento puede degradarse si se introduce en el prompt un formato distinto al esperado.
- Idiomas: no disponibles; no hay información sobre si el ajuste degrada el soporte multilingüe heredado de Llama 3.1.
- No se han publicado resultados de benchmarks en la información disponible, lo que impide verificar su calidad frente al modelo base.
- El repositorio tenía 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia pública de uso en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/NexaNLP/llama3.1-8b-crossre-news-politics-nosentence-without-instructions-autoregressive-seed123
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/fahmidiqbal/crossre_without_instructions_news-politics
