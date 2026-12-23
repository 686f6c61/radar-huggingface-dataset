# trymirai/Muse-Glimmer-1.5-30B-XS

## Resumen

Muse-Glimmer-1.5-30B-XS es una cuantización extrema de 2 bits del modelo base Muse-Glimmer-1.5-30B de Meta, publicada por trymirai (Mirai Labs) bajo licencia Apache 2.0. El checkpoint ocupa 6,51 GB de pesos y está pensado para inferencia local eficiente en Apple silicon mediante la librería y CLI `uzu`, disponible a través de un cask de Homebrew para macOS 27 o posterior. El pipeline declarado es text-generation y el paquete es solo de texto: el codificador de visión del modelo original no está incluido.

La relevancia de esta ficha radica en el método de cuantización: Mirai Extra-Small 2.0 emplea cuantización con trellis de codificación convolucional de tipo QTIP con "tail-biting" (los estados inicial y final coinciden, de modo que no se gastan bits en el estado inicial), rotaciones Hadamard aleatorias de bloques 128x128 para mitigar valores atípicos y asignación de bits por grupo de capas guiada por la divergencia KL medida. El resultado son 2.244.176.848 parámetros almacenados en safetensors, con evaluación de 0,1664 KL y 88,0 % de acuerdo top-1 frente al modelo BF16 de referencia.

No hay información pública sobre descargas, likes ni idiomas soportados en los metadatos del Hub (0 descargas, 0 likes, idiomas "no disponibles").

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (heredada del modelo base; detalles no disponibles en la información proporcionada) |
| Parámetros totales | 2.244.176.848 (metadatos del Hub; cuantizados a 2 bits) |
| Parámetros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | 2-bit con trellis QTIP-style tail-biting; embeddings y filas de salida más frecuentes en enteros de 4 bits; resto de embeddings en retícula D4 de 2 bits; resto de filas de salida en enteros de 2 bits |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `uzu`) |
| Tamaño del repositorio | 6,5 GB (6,51 GB de pesos) |
| Modelo base | meta-models/Muse-Glimmer-1.5-30B |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo base Muse-Glimmer-1.5-30B (número de capas, dimensión oculta, mecanismo de atención o contexto). Lo que sí se documenta es el procedimiento de cuantización aplicado: Mirai Extra-Small 2.0 combina cuantización post-entrenamiento (PTQ) con destilación consciente de cuantización (quantization-aware distillation). El esquema de trellis QTIP-style con "tail-biting" hace que los estados inicial y final del trellis coincidan, eliminando el coste de bits del estado inicial; la asignación de bits por grupo de capas se decide a partir de la KL medida, y las rotaciones Hadamard aleatorias sobre bloques de 128x128 reducen los valores atípicos de los pesos antes de cuantizar.

El checkpoint resultante almacena los tokens más frecuentes en el embedding y en la cabeza de salida con enteros de 4 bits, mientras que el resto de embeddings usa una retícula D4 de 2 bits y el resto de filas de salida enteros de 2 bits. La evaluación de fidelidad frente al BF16 original se realiza con el conjunto `romakl` por defecto de 20 conversaciones, obteniendo 0,1664 KL y 88,0 % de acuerdo top-1 con 6,51 GB de pesos. No se dispone de datos sobre el número de tokens de entrenamiento del modelo base, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto en modo solo texto (el codificador de visión no está incluido en este paquete).
- Razonamiento y conversación multi-turno, sujeto a la longitud de contexto del modelo base (no disponible).
- Capacidades multilingües: no disponibles en los metadatos.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo "thinking" o etiquetas think: no disponible.
- Capacidades de visión o audio: no incluidas (paquete text-only).
- Ejecución local en Apple silicon mediante el CLI `uzu` y el cask de Homebrew de Mirai.

## Casos de uso

- Inferencia local en portátiles Apple silicon: el checkpoint de 6,51 GB permite ejecutar un modelo de 30B (cuantizado a 2 bits) en Macs con memoria unificada moderada usando `mirai --model trymirai/Muse-Glimmer-1.5-30B-XS`, sin depender de GPU dedicada ni de servicios en la nube.
- Asistentes de texto en local con requisitos de privacidad: al ser un paquete solo de texto y ejecutarse íntegramente en el dispositivo, encaja en escenarios donde los datos no pueden salir de la máquina (documentación interna, borradores, resúmenes).
- Evaluación de técnicas de cuantización extrema: investigadores que estudien el compromiso calidad-tamaño pueden reproducir la métrica KL sobre `romakl` y comparar el acuerdo top-1 frente al BF16 de referencia.
- Prototipado de pipelines de generación de texto con la librería `uzu`: el CLI y la librería permiten integrar el modelo en scripts y flujos de desarrollo en macOS 27 o posterior.
- Experimentación con modelos de 30B en entornos con presupuesto de memoria ajustado: la reducción a 2 bits hace viable cargar el modelo donde un BF16 de 30B no cabría.
- Benchmarking de cuantización por grupos de capas: la asignación de bits guiada por KL y las rotaciones Hadamard son un caso de estudio reproducible para quienes diseñan esquemas de cuantización propios.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| KL divergence (`romakl`, 20 conversaciones) | 0,1664 |
| Acuerdo top-1 frente a BF16 Muse-Glimmer-1.5-30B | 88,0 % |
| Tamaño de pesos | 6,51 GB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: aproximadamente 6,5 GB de pesos; el consumo real dependerá del runtime y de la longitud de contexto (no disponible).
- GPU recomendadas: no se especifican; el paquete está orientado a Apple silicon con macOS 27 o posterior mediante el CLI `mirai` / librería `uzu`.
- Compatibilidad con GPU de consumo: no se documenta soporte para CUDA, ROCm ni otras plataformas; la información disponible solo cubre Apple silicon.
- Opciones de despliegue: CLI `mirai` (cask de Homebrew) y librería `uzu` (compilable desde el repositorio de desarrollo en GitHub). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de modelos comparables de la misma categoría (cuantizaciones de 2 bits de modelos de 30B) ni sus métricas de calidad, contexto o licencia.

## Limitaciones y advertencias

- La cuantización a 2 bits introduce pérdida de calidad medible: 0,1664 KL y 88,0 % de acuerdo top-1 frente al BF16, lo que implica un 12 % de desacuerdo en la predicción del siguiente token.
- El paquete es solo de texto: no incluye el codificador de visión del modelo base, por lo que no puede usarse para tareas multimodales.
- No se dispone de información sobre sesgos, idiomas soportados ni riesgos de alucinación específicos de este checkpoint; deben consultarse en la model card del modelo base.
- La longitud de contexto no está documentada en esta ficha; cualquier uso que dependa de ventanas largas requiere verificar el modelo base.
- El soporte de ejecución se limita a Apple silicon con macOS 27 o posterior y el runtime `uzu`; no hay evidencia de compatibilidad con ecosistemas CUDA o con servidores de inferencia estándar.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y su licencia deben verificarse en el repositorio original antes de desplegar en producción.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, por lo que no hay validación comunitaria publicada.

## Enlaces

- Hugging Face: https://huggingface.co/trymirai/Muse-Glimmer-1.5-30B-XS
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Model card del modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/README.md
- Licencia del modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/LICENSE
- Blog de cuantización de Mirai: https://trymirai.com/blog/quantization
- Repositorio de desarrollo de Uzu: https://github.com/trymirai/uzu#development
