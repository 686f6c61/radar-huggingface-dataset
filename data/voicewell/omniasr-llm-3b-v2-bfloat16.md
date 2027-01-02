# voicewell/omniasr-llm-3b-v2-bfloat16

## Resumen

`voicewell/omniasr-llm-3b-v2-bfloat16` es una versión en precisión bfloat16 del modelo `hf-audio/omniasr-llm-3b-v2`, publicada por el usuario voicewell. Se trata de un modelo de reconocimiento automático del habla (ASR) multilingüe de la familia OmniASR, orientado a la transcripción de audio en un conjunto muy amplio de idiomas identificados mediante códigos ISO 639-3. La model card lo etiqueta con los tags `omniasr`, `automatic-speech-recognition` y `omnilingual-asr`, y lo vincula al corpus `facebook/omnilingual-asr-corpus` y al artículo arXiv 2511.09690.

El repositorio declara 4.387.529.216 parámetros de pesos en los metadatos del Hub y ocupa 8,8 GB, lo que resulta coherente con un almacenamiento en bfloat16 (2 bytes por parámetro). El modelo está pensado para pipelines de transformers y para endpoints compatibles, con licencia Apache 2.0. Su relevancia radica en la cobertura lingüística: lista varios centenares de códigos de idioma, lo que lo posiciona como una alternativa abierta para transcripción en lenguas de bajos recursos.

No obstante, la model card disponible es mínima: se limita a metadatos YAML y a la lista de idiomas, sin descripción de arquitectura, datos de entrenamiento, benchmarks ni instrucciones de uso. Buena parte de los detalles técnicos de esta ficha debe marcarse como «no disponible» y no puede inferirse sin riesgo de invención.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (etiquetada como ASR basada en transformers; la nomenclatura «llm» y el tag `omnilingual-asr` sugieren un componente de lenguaje, pero la model card no describe la arquitectura) |
| Parametros totales | 4.387.529.216 (según metadatos del Hub) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repositorio se distribuye en bfloat16; no se documentan variantes GGUF ni cuantizaciones de 4 u 8 bits en la información disponible) |
| Idiomas soportados | Varios centenares de idiomas identificados por códigos ISO 639-3 (aae, aal, abb, abi, abk, ... zza); incluye lenguas como español (spa), inglés (eng), francés (fra), alemán (deu), árabe (arb), chino mandarín (cmn), hindi (hin), ruso (rus), portugués (por), entre muchas otras |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers); repositorio de 8,8 GB |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo. Los metadatos indican que pertenece al ecosistema `transformers` y que es un modelo base `hf-audio/omniasr-llm-3b-v2`, del cual esta publicación es una conversión a bfloat16. El nombre y los tags (`omniasr`, `omnilingual-asr`) apuntan a la familia OmniASR para reconocimiento multilingüe del habla, y el vínculo al dataset `facebook/omnilingual-asr-corpus` sugiere que se entrenó o evaluó con ese corpus, pero la model card no detalla el número de tokens, la composición de los datos, el uso de RLHF/DPO ni innovaciones técnicas concretas (decodificación especulativa, atención lineal, etc.).

Tampoco se documentan el tipo de tokenizador, la estrategia de entrenamiento multimodal (audio-texto) ni si el modelo emplea un encoder de audio acoplado a un decoder de lenguaje. Cualquier afirmación al respecto sería especulativa y no se incluye en esta ficha.

## Capacidades

- Reconocimiento automático del habla (ASR) multilingüe, según el pipeline declarado (`automatic-speech-recognition`).
- Cobertura de varios centenares de idiomas mediante códigos ISO 639-3, lo que permite transcripción en lenguas de bajos recursos.
- Integración con la librería `transformers` y compatibilidad con endpoints (tag `endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (modo de razonamiento, visión, audio de entrada más allá del ASR): no disponible.
- Capacidades multilingües de generación de texto: no documentadas; el modelo se presenta como ASR, no como LLM conversacional.

## Casos de uso

- Transcripción de reuniones y actas multilingües: el modelo puede procesar audio de participantes que hablen distintos idiomas y generar transcripciones en el idioma correspondiente, aprovechando su cobertura de códigos ISO 639-3.
- Subtitulado automático de vídeo: integrado en un pipeline de extracción de audio y ASR para generar subtítulos en castellano, inglés u otras lenguas soportadas.
- Atención al cliente por voz: transcripción de llamadas en tiempo diferido para análisis de calidad y generación de resúmenes posteriores.
- Archivado y búsqueda de grabaciones históricas: transcripción de fondos de audio en lenguas minoritarias para hacerlos indexables y buscables.
- Investigación lingüística de campo: documentación de lenguas de bajos recursos, con la ventaja de que el modelo cubre códigos ISO 639-3 poco habituales.
- Accesibilidad: generación de transcripciones para personas con discapacidad auditiva en contenidos audiovisuales en múltiples idiomas.
- Evaluación comparativa de ASR: uso como referencia en estudios sobre rendimiento multilingüe gracias a su licencia Apache 2.0 y disponibilidad abierta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de WER/CER, MMLU, HumanEval ni comparaciones numéricas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: con 4.387.529.216 parámetros en bfloat16 (2 bytes/parámetro), los pesos ocupan aproximadamente 8,8 GB. A ello hay que sumar memoria para activaciones y buffers, por lo que se recomienda al menos 12-16 GB de VRAM en bfloat16.
- GPU recomendadas: no hay datos específicos del autor; por tamaño, encajan GPUs de gama alta con al menos 16 GB, como A100 40/80 GB, H100 o RTX 4090 (24 GB). En GPUs de 12 GB (RTX 3060) sería necesario cuantizar, y no se documentan cuantizaciones oficiales.
- Cabe en GPU de consumo: previsiblemente sí en RTX 4090 (24 GB) en bfloat16; en GPUs de 12 GB requeriría cuantización no disponible en la información proporcionada.
- Opciones de despliegue: `transformers` (librería declarada) y endpoints compatibles; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo ni de comparativas publicadas en la información proporcionada. La siguiente tabla recoge únicamente los datos verificables del modelo y marca como «no disponible» los campos de los que no hay información:

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| voicewell/omniasr-llm-3b-v2-bfloat16 | 4.387.529.216 (aprox. 3B, formato bfloat16) | No disponible | Apache 2.0 | Hugging Face, transformers |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

No se han identificado en la información disponible modelos comparables concretos de la misma categoría (ASR multilingüe de cobertura masiva) con datos que permitan una comparación rigurosa.

## Limitaciones y advertencias

- La model card es mínima: no documenta arquitectura, datos de entrenamiento, métricas ni limitaciones conocidas, lo que dificulta evaluar su fiabilidad en producción.
- Sesgos conocidos: no disponible; al entrenarse (presumiblemente) con el corpus `facebook/omnilingual-asr-corpus`, presenta una cobertura desigual entre idiomas, con mayor calidad esperable en lenguas con más datos y menor en lenguas de bajos recursos.
- Riesgo de alucinación: no disponible para ASR; en transcripción, los errores se manifiestan como sustituciones, omisiones o inserciones en el texto, especialmente en audio ruidoso o en lenguas poco representadas.
- Limitaciones de contexto o idioma: no se especifica la ventana de contexto; aunque la cobertura de idiomas es muy amplia, la calidad por idioma no está documentada.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y con las condiciones estándar de la licencia, pero no se documenta si existen restricciones adicionales por parte del modelo base `hf-audio/omniasr-llm-3b-v2`.
- Es una conversión bfloat16 de un modelo base: conviene verificar la paridad numérica frente al modelo original antes de desplegarlo, ya que no se aportan métricas de la conversión.
- Para producción: se recomienda validar con un conjunto propio de audio por idioma, ya que no hay benchmarks publicados.

## Enlaces

- Hugging Face: https://huggingface.co/voicewell/omniasr-llm-3b-v2-bfloat16
- Modelo base: https://huggingface.co/hf-audio/omniasr-llm-3b-v2
- Dataset referenciado: https://huggingface.co/datasets/facebook/omnilingual-asr-corpus
- Artículo arXiv: https://arxiv.org/abs/2511.09690
