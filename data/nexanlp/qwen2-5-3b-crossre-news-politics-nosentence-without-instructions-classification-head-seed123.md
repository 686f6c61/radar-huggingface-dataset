# NexaNLP/qwen2.5-3b-crossre-news-politics-nosentence-without-instructions-classification-head-seed123

## Resumen

`NexaNLP/qwen2.5-3b-crossre-news-politics-nosentence-without-instructions-classification-head-seed123` es un ajuste fino completo (full fine-tuning) del modelo Qwen2.5-3B-Instruct de Alibaba, publicado por el usuario NexaNLP en Hugging Face. El modelo está especializado en una tarea de clasificación de relaciones entre entidades (crossRE) sobre el dominio de noticias y política, entrenado con el dataset `fahmidiqbal/crossre_without_instructions_news-politics`, en su variante sin instrucciones y sin el prefijo "Sentence:".

El ajuste se realizó con la semilla 123 y se guardan diez condiciones de evaluación en el directorio `evaluation/`. El repositorio ocupa 6,2 GB y contiene 3.085.948.928 parámetros en pesos, lo que coincide con el tamaño de Qwen2.5-3B. El modelo se publica como artefacto de investigación: no tiene descargas ni likes, no declara licencia ni idiomas, y no incluye una pipeline de inferencia definida en el Hub, por lo que su uso requiere cargar la arquitectura Qwen2 manualmente.

Su relevancia es limitada fuera del ámbito de investigación de extracción de relaciones: sirve como checkpoint reproducible para experimentos de clasificación de relaciones en noticias políticas, y como ejemplo de fine-tuning completo de un modelo de 3B con fines académicos.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2) |
| Parametros totales | 3.085.948.928 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada (base Qwen2.5-3B-Instruct soporta hasta 32.768 tokens según su model card original, dato no confirmado en este repo) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; el repo no incluye GGUF ni cuantizaciones) |
| Idiomas soportados | No disponibles (heredados de Qwen2.5-3B-Instruct, no declarados en este repo) |
| Licencia | No disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-3B-Instruct`, un transformer decoder-only denso de 3.086 millones de parámetros con arquitectura Qwen2 (atención con sesgo QKV, RoPE, SwiGLU y RMSNorm). Sobre esa base se aplicó un full fine-tuning completo, sin adaptadores LoRA ni cuantización, sobre el dataset `fahmidiqbal/crossre_without_instructions_news-politics`, orientado a clasificación de relaciones entre entidades en textos de noticias políticas.

El entrenamiento se ejecutó con la semilla 123 y, según la model card, el repositorio conserva diez condiciones de evaluación en el directorio `evaluation/`. La model card indica expresamente que el modelo debe seguir la licencia de su modelo base. No se detalla el número de tokens de entrenamiento, la composición exacta del dataset, el uso de RLHF o DPO ni hiperparámetros de entrenamiento.

## Capacidades

- Clasificación de relaciones entre entidades (crossRE) en el dominio de noticias y política.
- Generación de texto y razonamiento general heredados de Qwen2.5-3B-Instruct, aunque el ajuste fino puede degradar capacidades generales fuera de la tarea objetivo.
- Soporte de instrucciones: el ajuste se realizó sobre una variante sin instrucciones, por lo que el seguimiento de instrucciones puede no estar preservado.
- Capacidades multilingües: no declaradas en este repositorio; dependen del modelo base.
- Tool calling / function calling: no disponible en la información del repositorio.
- Capacidades de agente y razonamiento multi-paso: no disponibles en la información del repositorio.
- Modo de pensamiento, visión o audio: no disponibles.

## Casos de uso

- Extracción de relaciones en noticias políticas: dado un texto de noticias, el modelo clasifica la relación entre pares de entidades (por ejemplo, persona-organización o país-conflicto) como tarea de investigación en NLP.
- Evaluación reproducible de crossRE: el checkpoint sirve para reproducir resultados con semilla 123 y comparar las diez condiciones guardadas en `evaluation/`.
- Análisis de sesgo de dominio en fine-tuning: permite estudiar cómo un ajuste completo sobre un dataset específico afecta a las capacidades generales de un modelo de 3B.
- Baseline para investigaciones de extracción de relaciones: se puede usar como punto de partida en comparativas de modelos especializados en dominios de noticias.
- Prototipado de clasificadores de relaciones en pipelines de curación de datos: integrado en scripts offline que procesan corpus periodísticos.
- Estudio de influencia del formato de entrada: el checkpoint permite comparar la variante "sin prefijo Sentence:" frente a otras variantes del mismo dataset y modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona que las diez condiciones de evaluación están en el directorio `evaluation/`, pero no reproduce las métricas en el README.

## Requisitos de hardware

- VRAM estimada en fp16/bf16: aproximadamente 6,2 GB de pesos más overhead de activaciones; se recomienda al menos 8 GB de VRAM para inferencia con contexto corto.
- VRAM estimada en cuantización de 8 bits: en torno a 3-4 GB (requiere cuantización propia, no incluida en el repo).
- VRAM estimada en cuantización de 4 bits: en torno a 2-2,5 GB (requiere cuantización propia).
- GPU recomendadas: A100, H100, L40S o RTX 4090 para fp16; RTX 3090/4090 permiten inferencia cómoda en bf16.
- Cabe en GPU de consumo: sí, en RTX 3090, 4080, 4090, 3080 (con cuantización), y en GPUs con 8-12 GB en fp16.
- Opciones de despliegue: vLLM, TGI, llama.cpp (convirtiendo a GGUF), Transformers de Hugging Face. El repo no incluye configuraciones de despliegue.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NexaNLP/qwen2.5-3b-crossre-news-politics-nosentence-without-instructions-classification-head-seed123 | 3.086 M | No disponible | No disponible | No disponible | Repo HF sin descargas |
| Qwen/Qwen2.5-3B-Instruct | 3.086 M | 32.768 tokens | Benchmarks públicos de Qwen | Apache-2.0 (según model card de Qwen, no confirmado en este repo) | Ampliamente disponible |
| Otros checkpoints de NexaNLP con la misma base | No disponibles | No disponibles | No disponibles | No disponibles | No disponibles |

No hay modelos comparables específicos de crossRE news-politics documentados en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no declarados; hereda los sesgos del modelo base y del dataset de noticias políticas.
- Riesgo de alucinación: propio de modelos generativos de 3B; el uso esperado es clasificación, donde el riesgo es menor si se restringe la salida a etiquetas.
- Limitaciones de contexto o idioma: no disponibles en el repositorio.
- Restricciones de licencia para uso comercial: la licencia no está declarada en el repositorio, por lo que el uso comercial es incierto; debe consultarse la licencia del modelo base.
- Caveat de producción: el modelo es un checkpoint de investigación con 0 descargas, sin pipeline definida, sin idiomas declarados y sin métricas publicadas. No se ha validado su comportamiento fuera de la tarea de clasificación, y el ajuste sin instrucciones puede degradar el seguimiento de instrucciones del modelo base.
- El repositorio no incluye tokenizer configurado en la pipeline de Hugging Face, por lo que la carga requiere usar `AutoModelForCausalLM` o `AutoModelForSequenceClassification` con la configuración adecuada.

## Enlaces

- Hugging Face: https://huggingface.co/NexaNLP/qwen2.5-3b-crossre-news-politics-nosentence-without-instructions-classification-head-seed123
- Modelo base Qwen2.5-3B-Instruct: no se incluye enlace directo en la información proporcionada.
- Dataset `fahmidiqbal/crossre_without_instructions_news-politics`: no se incluye enlace directo en la información proporcionada.
