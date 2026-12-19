# wonchandev/Soonlife-Qwen3.5-9B-v4

## Resumen

Soonlife-Qwen3.5-9B-v4 es un ajuste fino (fine-tune) del modelo Qwen/Qwen3.5-9B desarrollado por el usuario wonchandev. Se trata de un modelo multimodal de tipo image-text-to-text orientado a tareas de distilación, generación aumentada por recuperación (RAG) y tool-calling, con soporte conversacional y entrenado específicamente para el idioma coreano (ko).

El modelo parte de la arquitectura Qwen3.5 de 9B parámetros (9.409.813.744 pesos según los metadatos del Hub) y ha sido adaptado mediante LoRA fusionado (lora-merged) sobre el modelo base, utilizando un dataset propio denominado wonchandev/Soonlife_dataset. Su relevancia radica en ser un ejemplo de especialización vertical de un modelo multimodal open source para un idioma y un conjunto de tareas concretos, publicado bajo licencia Apache 2.0.

El acceso al modelo está restringido (gated) en Hugging Face, por lo que es necesario aceptar las condiciones de uso antes de poder descargarlo. El repositorio ocupa 18,8 GB, consistente con pesos en safetensors de un modelo de ~9B parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), base Qwen3.5 |
| Parametros totales | 9.409.813.744 (~9,4B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no indicadas) |
| Idiomas soportados | coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del modelo base Qwen/Qwen3.5-9B, un transformer multimodal capaz de procesar entradas de imagen y texto (pipeline image-text-to-text). Sobre esa base se ha aplicado un ajuste fino mediante LoRA que posteriormente se ha fusionado en los pesos finales (tag lora-merged), lo que permite distribuir el modelo como un checkpoint estándar de transformers sin necesidad de cargar adaptadores por separado.

El entrenamiento se ha realizado con el dataset propio wonchandev/Soonlife_dataset, y las etiquetas del repositorio indican que el ajuste está orientado a distilación, RAG y tool-calling, además de uso conversacional. No se dispone de información pública sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se detallan innovaciones técnicas específicas más allá de la fusión de LoRA y la especialización multimodal y multilingüe hacia el coreano.

## Capacidades

- Generación de texto conversacional en coreano, con soporte multi-turno.
- Procesamiento de entradas imagen-texto (image-text-to-text), permitiendo preguntas y respuestas sobre imágenes.
- Tool calling / function calling, según las etiquetas del repositorio.
- Soporte para flujos de RAG (generación aumentada por recuperación).
- Capacidades de distilación, orientadas a transferir conocimiento del modelo base o de modelos mayores.
- Razonamiento multi-paso y uso en agentes, implícito en el soporte de tool-calling y RAG.
- Capacidades multilingües limitadas al coreano según el metadato de idiomas (ko).
- Compatibilidad con endpoints (tag endpoints_compatible) para despliegue gestionado.

## Casos de uso

- Atención al cliente en coreano: el modelo puede gestionar conversaciones multi-turno en coreano gracias a su naturaleza conversacional y su ajuste específico al idioma, integrándose en sistemas de chat con memoria de sesión.
- Asistentes con RAG sobre documentación coreana: al estar entrenado para RAG, puede combinarse con un recuperador vectorial para responder preguntas sobre bases de conocimiento internas en coreano.
- Automatización de agentes con tool-calling: el soporte de function calling permite conectar el modelo a APIs externas (calendario, bases de datos, servicios web) para ejecutar acciones en flujos de trabajo automatizados.
- Análisis de imágenes con descripción en coreano: el pipeline image-text-to-text permite generar descripciones, responder preguntas sobre capturas de pantalla o extraer información de documentos escaneados en coreano.
- Distilación de conocimiento en pipelines de datos: la orientación a distilación permite usar el modelo para generar datos sintéticos o etiquetas en coreano a partir de ejemplos del modelo base.
- Prototipado de asistentes multimodales en investigación: al ser un fine-tune abierto bajo Apache 2.0, sirve como base para experimentos de adaptación a dominios específicos en coreano con visión.
- Clasificación y extracción de información de imágenes con salida textual: útil en tareas de moderación de contenido o extracción de campos de formularios fotografiados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; para un modelo de ~9,4B parámetros en safetensors a precisión completa (fp16/bf16) se requiere aproximadamente 18-19 GB de VRAM, y en cuantización de 8 bits alrededor de 10 GB, aunque estos valores son estimaciones generales y no datos publicados por el autor.
- GPU recomendadas: no disponible; por tamaño, cabría en GPUs de 24 GB o superiores (RTX 4090, A10, L4) en cuantización, y en A100/H100 para precisión completa.
- Cabe en consumer GPU: previsiblemente sí en RTX 4090 (24 GB) con cuantización; no confirmado por el autor.
- Opciones de despliegue: transformers (librería indicada en el Hub), endpoints compatibles (tag endpoints_compatible); no se indica soporte explícito para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Soonlife-Qwen3.5-9B-v4 | ~9,4B | no disponible | coreano | Apache 2.0 | Gated en HF |
| Qwen/Qwen3.5-9B (base) | ~9B | no disponible | multilingüe (según base) | no disponible en esta ficha | Público en HF |
| Otros fine-tunes coreanos de ~9B | no disponible | no disponible | coreano | variable | variable |

No se dispone de datos de benchmarks ni de otros fine-tunes comparables en la información proporcionada, por lo que la comparativa se limita a los metadatos disponibles.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al ser un fine-tune sobre un dataset propio no documentado, no se conocen sesgos específicos.
- Riesgo de alucinación: no cuantificado; como todo modelo generativo, existe riesgo de alucinación, especialmente en tareas RAG si el recuperador aporta contexto irrelevante.
- Limitaciones de contexto o idioma: el metadato de idiomas solo declara coreano (ko), por lo que el rendimiento en otros idiomas no está garantizado. La longitud de contexto no está documentada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el acceso al modelo está restringido (gated), por lo que es necesario aceptar las condiciones en Hugging Face antes de descargarlo.
- Caveats para producción: el modelo tiene 0 descargas y 0 likes, lo que sugiere que no ha sido validado por la comunidad; no hay benchmarks publicados, ni documentación de entrenamiento, ni garantías de estabilidad. Se recomienda evaluar exhaustivamente antes de usarlo en producción.
- El tamaño del repositorio (18,8 GB) implica requisitos de almacenamiento y ancho de banda considerables para su descarga.

## Enlaces

- Hugging Face: https://huggingface.co/wonchandev/Soonlife-Qwen3.5-9B-v4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset: https://huggingface.co/datasets/wonchandev/Soonlife_dataset (referenciado en las etiquetas del repositorio)
