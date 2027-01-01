# tensorwire/Qwen3.5-4B-int8b64

## Resumen

Qwen3.5-4B-int8b64 es una cuantización en 8 bits del modelo multimodal Qwen/Qwen3.5-4B (Alibaba Cloud), realizada por Tensorwire. El modelo base es un modelo de visión y lenguaje con arquitectura transformer de 32 capas de texto más una torre de visión, capacitado para tareas de imagen-a-texto y conversación, con un tamaño de 4 mil millones de parámetros según la nomenclatura del modelo base.

La cuantización reduce el formato numérico de las matrices lineales del modelo de texto y de la cabeza de salida a int8b64: cada fila de una matriz se divide en bloques de 64 pesos, cada peso es un entero con signo de 8 bits y cada bloque tiene una escala FP16. La torre de visión, los embeddings y las normas permanecen en FP16, y cuatro tensores pequeños de cada capa de atención lineal se mantienen en FP32. El objetivo es reducir el espacio de almacenamiento y el ancho de banda de memoria necesario para la inferencia.

Es relevante ahora porque el modelo incluye una capa propia de predicción multi-token (MTP) que el motor Tensorwire utiliza para decodificación especulativa, y porque el formato de bloques int8b64 con escalas FP16 ofrece una alternativa de cuantización de 8 bits orientada a servidores con aceleración de enteros. Es importante señalar que estos archivos solo son cargables por el motor Tensorwire: son safetensors legibles, pero el diseño de bloques cuantizados no es compatible con transformers ni con vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 32 capas de texto con torre de visión y capa de predicción multi-token (MTP) para decodificación especulativa |
| Parametros totales | 4B (según el nombre del modelo base; no verificado por el autor de la cuantización) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8b64 (int8 por bloques de 64 pesos con escala FP16 por bloque); embeddings, normas y torre de visión en FP16; cuatro tensores pequeños por capa de atención lineal en FP32 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (con diseño de bloques propietario de Tensorwire; 32 archivos L00000-L00031 por capa, skeleton.safetensors, vision.safetensors, mtp-draft-head/) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura transformer con 32 capas de texto, una torre de visión para entrada de imágenes y capas de atención lineal (linear-attention), según se deduce de la mención del autor a "cuatro tensores pequeños de cada capa de atención lineal en FP32". Incluye además una capa de predicción multi-token (MTP), que actúa como cabeza de borrador para decodificación especulativa. La cuantización realizada por Tensorwire afecta a las capas lineales y a la cabeza de salida del modelo de texto, así como a la capa MTP y su cabeza; los embeddings, las normas de atención y MLP, y la torre de visión permanecen en FP16. Un cambio notable es que el original comparte una única matriz entre embedding y cabeza de salida, mientras que esta versión mantiene una copia separada para cada una.

No se dispone de información sobre los datos de entrenamiento del modelo base: número de tokens, composición del dataset, uso de RLHF o DPO, ni innovaciones de entrenamiento adicionales. La suma de los archivos del repositorio es de 8,6 GB, lo que incluye la cuantización int8b64, los componentes en FP16 y el material auxiliar (cabeza MTP, tokenizador, plantillas de chat).

## Capacidades

- Generación de texto y conversación multi-turno (pipeline: image-text-to-text, tag: conversational).
- Comprensión de imágenes y respuesta a preguntas sobre imágenes (torre de visión).
- Razonamiento y generación de código: atribuibles al modelo base Qwen3.5, aunque no se detallan capacidades específicas en la información disponible.
- Decodificación especulativa mediante la capa MTP propia del modelo, que el motor Tensorwire utiliza.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (los idiomas no están listados).
- Modo thinking o capacidades especiales adicionales: no disponible.

## Casos de uso

- Asistentes conversacionales con imágenes: el modelo procesa entradas de imagen y texto y mantiene conversaciones multi-turno; adecuado para interfaces donde el usuario adjunta capturas o fotos y espera respuestas contextuales.
- Descripción y etiquetado automático de imágenes: gracias a la torre de visión, se puede integrar en pipelines de catalogación para generar descripciones o metadatos a partir de imágenes.
- Decodificación especulativa en producción: la capa MTP incluida permite al motor Tensorwire acelerar la generación token a token, útil en escenarios de baja latencia.
- Inferencia en servidores con aceleración de enteros: el formato int8b64 reduce el ancho de banda de memoria respecto a FP16 y aprovecha unidades de enteros de 8 bits.
- Despliegue de un modelo de 4B en infraestructura con memoria limitada: el tamaño del repositorio (8,6 GB) permite alojar el modelo completo con cuantización de 8 bits en GPU de gama media.
- Evaluación de formatos de cuantización: útil para investigadores que quieran comparar un mismo modelo base en FP16/BF16 frente a int8b64 con escalas por bloque.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que las puntuaciones del modelo original pertenecen a los pesos originales y no a esta forma cuantizada.

## Requisitos de hardware

- El autor no publica cifras de VRAM. Como referencia, el repositorio ocupa 8,6 GB en disco, e incluye la cuantización int8b64, los componentes FP16, la torre de visión y la cabeza MTP.
- El modelo está pensado para ejecutarse en el motor Tensorwire; no hay soporte documentado para vLLM, llama.cpp, Ollama, TGI ni transformers.
- GPU recomendadas: no disponibles. Dado que el tamaño de los pesos en disco es de 8,6 GB, se puede estimar que cabe en GPU de 12 GB o superiores, pero esto es una inferencia y el autor no lo confirma.
- Latencia y throughput: no disponibles. La decodificación especulativa con la capa MTP debería mejorar el throughput, pero no se publican números.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Compatibilidad de motor |
|---|---|---|---|---|---|
| tensorwire/Qwen3.5-4B-int8b64 | 4B (según base) | no disponible | Apache-2.0 | Hugging Face (45 descargas) | Solo Tensorwire |
| Qwen/Qwen3.5-4B (original) | 4B | no disponible | Apache-2.0 | Hugging Face | transformers, vLLM y otros lectores de safetensors |
| Otras cuantizaciones del mismo modelo base | 4B | no disponible | Apache-2.0 | Depende del autor | Depende del formato (p. ej. GGUF, AWQ, GPTQ) |

La principal diferencia frente al modelo original es el número de bits (8 frente a FP16/BF16) y la incompatibilidad con el ecosistema estándar; frente a otras cuantizaciones del mismo base, el punto diferencial es el formato int8b64 con bloques de 64 pesos y escala FP16 por bloque, mayor granularidad que int8 por tensor.

## Limitaciones y advertencias

- Los archivos requieren el motor Tensorwire: no son compatibles con transformers ni vLLM. Para esos programas hay que usar el repositorio original.
- Los pesos de 8 bits son aproximados: las respuestas pueden diferir de las del original.
- El autor advierte de errores en detalles de textos muy largos, un problema presente también en los pesos originales.
- Los benchmarks del modelo original no son válidos para esta cuantización.
- La conversión de BF16 a FP16 de los tensores no cuantizados pierde precisión en valores muy pequeños.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles.
- Restricciones de licencia: Apache-2.0, uso comercial permitido; Copyright 2026 Alibaba Cloud. Tensorwire declara que las modificaciones son suyas y que Qwen y Alibaba Cloud no las han revisado.
- El recuento de parámetros no está verificado y no debe usarse para inferir el tamaño de los pesos ni la VRAM.
- Conviene verificar la integridad de la copia con `md5sum -c MANIFEST.md5` en la carpeta principal y en `mtp-draft-head/`.

## Enlaces

- Repositorio del modelo: https://huggingface.co/tensorwire/Qwen3.5-4B-int8b64
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Licencia del original: https://huggingface.co/Qwen/Qwen3.5-4B/blob/851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a/LICENSE
