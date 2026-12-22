# Sorihon/Lunar-Memories-V2-26B-A4B

## Resumen

Lunar-Memories-V2-26B-A4B es un modelo de lenguaje multimodal (image-text-to-text) obtenido mediante fusión de pesos (model merge) con la herramienta mergekit. Lo publica el usuario Sorihon en Hugging Face y combina cinco modelos base de la familia Gemma 4 de 26B de parámetros con arquitectura MoE de aproximadamente 4B de parámetros activos (indicado por el sufijo A4B).

El modelo resuelve, en la práctica, la exploración de combinaciones de rasgos de varios fine-tunes sobre la misma arquitectura base: al fusionar checkpoints con el método Karcher Mean se busca agregar comportamientos complementarios sin entrenar desde cero. Es relevante para desarrolladores que experimentan con merges de modelos abiertos y para quienes necesitan un modelo multimodal de tamaño medio (26B totales, ~4B activos) desplegable en hardware de consumo con cuantización.

No se dispone de información sobre el dataset de entrenamiento, la licencia ni los idiomas soportados más allá de los metadatos del Hub.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal tipo Gemma 4 (image-text-to-text), presumiblemente MoE según el sufijo A4B; detalles exactos no disponibles |
| Parámetros totales | 26.544.133.710 (~26,5B) |
| Parámetros activos | ~4B (inferido del sufijo A4B; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible en la model card; al ser safetensors en bfloat16 es compatible con cuantizaciones estándar (GGUF, AWQ, GPTQ) mediante herramientas externas |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (bfloat16); tamaño del repo 53,1 GB |

## Arquitectura y entrenamiento

El modelo es un merge de cinco checkpoints mediante el método Karcher Mean implementado en mergekit, con dtype bfloat16. Los modelos fusionados son EldritchLabs/Aura-Prototype-26B-A4B, Sorihon/Fractured-Light-26B-A4B-Version-A, Sorihon/Fractured-Light-26B-A4B-Version-B, Nimbz/Gemma-4-Irrlicht-Untied-26B-A4B y ReadyArt/Wicked-Stuff-26B-A4B-Final. Todos comparten la arquitectura Gemma 4 de 26B con ~4B activos, lo que permite la fusión directa de pesos.

Al tratarse de un merge, no hay entrenamiento adicional ni datos de tokens, dataset, RLHF o DPO documentados en la información disponible. La innovación técnica es la propia combinación Karcher Mean, que promedia pesos en una geometría no euclidiana para preservar mejor las propiedades de cada modelo que un promedio aritmético simple. No se documentan técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto y razonamiento conversacional (heredado de la familia Gemma 4).
- Procesamiento de imagen y texto (pipeline image-text-to-text): entrada de imágenes junto a prompts de texto.
- Capacidades de código y matemáticas presumibles por la arquitectura base, aunque no verificadas en la model card.
- Soporte multilingüe presumible por la familia base, sin lista explícita de idiomas.
- Compatible con endpoints de Hugging Face (tag `endpoints_compatible`).
- No se documenta soporte explícito de tool calling, agentes o modo thinking en la información disponible.

## Casos de uso

- Descripción y análisis de imágenes: el pipeline image-text-to-text permite enviar una imagen y un prompt para obtener descripciones, extracción de texto o respuestas sobre el contenido visual, útil en herramientas de accesibilidad o catalogación.
- Asistentes conversacionales multimodales: integración en chats donde el usuario adjunta capturas o fotos y espera respuestas contextualizadas, aprovechando la ventana de contexto de la familia base (valor no confirmado).
- Experimentación con merges de modelos: referencia para investigadores que quieran reproducir o variar la fusión Karcher Mean con los cinco checkpoints listados y evaluar el efecto en benchmarks propios.
- Generación de código asistida con contexto visual: a partir de capturas de interfaces o diagramas, el modelo puede proponer fragmentos de código o explicaciones, aunque requiere validación por falta de benchmarks publicados.
- Prototipado rápido en entornos de investigación: al ser un modelo de ~4B activos, puede servirse con cuantización en GPUs de consumo para pruebas de concepto de pipelines multimodales.
- Base para fine-tuning posterior: los pesos safetensors en bfloat16 permiten continuar el ajuste con LoRA o QLoRA sobre tareas específicas de visión-lenguaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en bfloat16, ~53 GB de pesos, por lo que requiere al menos 2 GPUs de 40 GB o una de 80 GB; con cuantización de 8 bits, ~27 GB (cabe en una RTX 4090 de 24 GB solo con cuantización de 4 bits, ~14-16 GB).
- GPU recomendadas: A100 80 GB o H100 para bfloat16; RTX 4090 o RTX 3090 para cuantizaciones de 4 bits.
- Cabe en GPU de consumo: sí, con cuantización GGUF de 4 bits en GPUs de 16-24 GB de VRAM.
- Opciones de despliegue: transformers (librería declarada), vLLM y TGI para servidor; llama.cpp/Ollama para cuantizaciones GGUF, siempre que la arquitectura Gemma 4 multimodal esté soportada por la herramienta.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Lunar-Memories-V2-26B-A4B | ~26,5B totales / ~4B activos | no disponible | no disponible | Hugging Face (0 descargas, 1 like) |
| EldritchLabs/Aura-Prototype-26B-A4B | ~26B / ~4B activos | no disponible | no disponible | Hugging Face (modelo base) |
| Nimbz/Gemma-4-Irrlicht-Untied-26B-A4B | ~26B / ~4B activos | no disponible | no disponible | Hugging Face (modelo base) |
| ReadyArt/Wicked-Stuff-26B-A4B-Final | ~26B / ~4B activos | no disponible | no disponible | Hugging Face (modelo base) |

Los tres modelos base comparten arquitectura y tamaño, por lo que la comparación se limita a la procedencia del merge; no hay datos de rendimiento para diferenciarlos.

## Limitaciones y advertencias

- Al ser un merge sin evaluación publicada, no hay garantía de que las capacidades de los modelos base se preserven tras la fusión Karcher Mean.
- Riesgo de alucinación inherente a los modelos generativos; sin benchmarks no se puede acotar su fiabilidad.
- Licencia no especificada: no se puede confirmar el uso comercial; conviene revisar las licencias de los cinco modelos base antes de desplegar.
- Idiomas y longitud de contexto no documentados; no asumir soporte multilingüe ni ventanas largas sin verificación.
- El modelo tiene 0 descargas y 1 like en el Hub, lo que indica ausencia de validación comunitaria.
- El pipeline image-text-to-text requiere procesadores y configuración específicos de Gemma 4; la compatibilidad con herramientas de inferencia depende de que estas soporten la arquitectura.
- El tamaño del repo (53,1 GB) implica requisitos de almacenamiento y ancho de banda considerables para descarga y despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sorihon/Lunar-Memories-V2-26B-A4B
- mergekit: https://github.com/cg123/mergekit
- Paper del método Karcher Mean: https://arxiv.org/abs/2603.04972
- Modelo base EldritchLabs/Aura-Prototype-26B-A4B: https://huggingface.co/EldritchLabs/Aura-Prototype-26B-A4B
- Modelo base Sorihon/Fractured-Light-26B-A4B-Version-A: https://huggingface.co/Sorihon/Fractured-Light-26B-A4B-Version-A
- Modelo base Sorihon/Fractured-Light-26B-A4B-Version-B: https://huggingface.co/Sorihon/Fractured-Light-26B-A4B-Version-B
- Modelo base Nimbz/Gemma-4-Irrlicht-Untied-26B-A4B: https://huggingface.co/Nimbz/Gemma-4-Irrlicht-Untied-26B-A4B
- Modelo base ReadyArt/Wicked-Stuff-26B-A4B-Final: https://huggingface.co/ReadyArt/Wicked-Stuff-26B-A4B-Final
