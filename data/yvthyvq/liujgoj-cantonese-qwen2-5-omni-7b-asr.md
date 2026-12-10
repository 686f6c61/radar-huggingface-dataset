# Yvthyvq/Liujgoj-Cantonese-Qwen2.5-Omni-7B-ASR

## Resumen

Liujgoj-Cantonese-Qwen2.5-Omni-7B-ASR es un modelo especializado de reconocimiento automático del habla (ASR) para cantonés, desarrollado por el usuario Yvthyvq. Su particularidad es que no transcribe el habla a caracteres chinos, como hacen los sistemas convencionales, sino directamente a la ortografía romanizada Liujgoj (溜歌粵語羅馬字), una notación que incluye estructura silábica, letras tonales, separación de palabras e información lingüística contextual. El modelo parte de Qwen2.5-Omni-7B, un modelo multimodal de Alibaba con capacidad de comprensión de audio, y se adapta en tres etapas: preentrenamiento continuado (CPT), ajuste supervisado (SFT) y ajuste final para ASR.

La relevancia del modelo es de nicho pero clara: cubre una tarea que los ASR comerciales y generalistas no abordan, la transcripción fonética romanizada del cantonés, útil para lingüistas, proyectos de documentación de lenguas y desarrolladores de herramientas de dictado en cantonés. El autor reporta una comparación sobre 4.742 muestras del corpus CanCLID/zoengjyutgaai en la que el modelo reduce drásticamente la mezcla de caracteres chinos (de 17,44 % en Whisper a 0,21 %) y los bucles de repetición (de 3,67 % a 0,02 %).

El modelo tiene 8.931.813.888 parámetros reales según safetensors, un repositorio de 17,9 GB, licencia Apache 2.0 y soporte declarado de chino (zh) y cantonés (yue). La arquitectura subyacente es la del thinker de Qwen2.5-Omni, un transformer multimodal con entrada de audio e imagen y salida de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen2.5-Omni (componente thinker), con codificador de audio y salida de texto |
| Parametros totales | 8.931.813.888 (8,93 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo en safetensors, sin GGUF publicado) |
| Idiomas soportados | chino (zh), cantonés (yue) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen2.5-Omni-7B, manteniendo su pila multimodal para comprensión de audio. El entrenamiento se organiza en tres etapas encadenadas. En la primera, CPT sobre aproximadamente 14 millones de datos relacionados con Liujgoj, el modelo se introduce en la ortografía romanizada, la estructura fonológica, el vocabulario y los patrones ortográficos del cantonés. Una decisión de diseño destacada es que las sílabas cantonesas no se pre-registraron como tokens adicionales del tokenizador: el modelo aprende Liujgoj con el vocabulario original de Qwen2.5-Omni, lo que evita inicializar miles de embeddings nuevos.

La segunda etapa, SFT, organiza ese conocimiento en capacidades de seguimiento de instrucciones: conversión de caracteres chinos a Liujgoj y viceversa, segmentación silábica, análisis estructural y comprensión semántica del cantonés. La tercera etapa, ASR, ajusta el modelo con pares audio-transcripción: 35.032 pares audio-texto, aproximadamente 18 horas de audio en WAV mono a 16 kHz, con transcripciones en ortografía Liujgoj y origen en películas cantonesas. La innovación principal es, por tanto, el enfoque de transcripción directa a una notación fonética romanizada en lugar de a caracteres, aprovechando las capacidades de comprensión de audio del modelo base.

## Capacidades

- Reconocimiento automático del habla en cantonés con salida directa en ortografía romanizada Liujgoj, incluyendo letras tonales y separación de palabras.
- Conversión entre caracteres chinos cantoneses y Liujgoj (heredada de la etapa SFT).
- Segmentación silábica y análisis estructural de texto en Liujgoj.
- Comprensión semántica del cantonés y generación de texto en el espacio lingüístico Liujgoj.
- Procesamiento de audio e imagen como entrada (pipeline image-text-to-text del modelo base), aunque el uso previsto es ASR.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas a chino y cantonés según la model card.

## Casos de uso

- Documentación lingüística de campo: el modelo permite transcribir grabaciones de hablantes de cantonés directamente a una notación fonética romanizada con tonos, lo que facilita el análisis fonológico sin una capa intermedia de caracteres.
- Herramientas de dictado para estudiantes de cantonés: al producir Liujgoj con separación silábica y letras tonales, sirve como apoyo para aprender pronunciación y tonos a partir de audio.
- Corpus y archivos audiovisuales: con 18 horas de entrenamiento sobre audio de películas cantonesas, es adecuado para transcribir material cinematográfico o entrevistas a notación romanizada para su indexación y búsqueda fonética.
- Investigación en ASR de lenguas de bajos recursos: sirve como referencia para pipelines de CPT + SFT + ASR sobre un modelo multimodal, aplicable a otras variedades lingüísticas con ortografías propias.
- Generación de subtítulos fonéticos: útil en producciones donde se requiere una pista romanizada (por ejemplo, material didáctico o karaoke fonético) en lugar de subtítulos en caracteres.
- Conversión de texto entre sistemas de escritura: la capacidad SFT de pasar de caracteres chinos a Liujgoj y viceversa permite normalizar corpus existentes a la ortografía romanizada para proyectos de investigación.
- Preprocesamiento para TTS cantones: las transcripciones Liujgoj con tonos explícitos pueden alimentar sistemas de síntesis que necesiten información tonal precisa.

## Benchmarks y rendimiento

El autor publica una comparación de transcripción sobre 4.742 muestras del corpus CanCLID/zoengjyutgaai (subconjunto mouzaakdung) frente a Whisper:

| Metrica | Whisper | Omni (este modelo) |
|---|---|---|
| Muestras transcritas | 4.742 | 4.742 |
| Longitud media del texto | 98,93 caracteres | 102,50 caracteres |
| Similitud media de texto | 71,25 % | 71,25 % |
| Muestras con caracteres chinos mezclados | 827 (17,44 %) | 10 (0,21 %) |
| Total de caracteres chinos | 16.941 | 57 |
| Repeticiones o bucles | 174 (3,67 %) | 1 (0,02 %) |
| Total de mayúsculas | 2.388 | 8.656 |

El autor indica además que existe un informe de evaluación completo en BENCHMARK.md y BENCHMARK.pdf del repositorio, con una comparación de 4 modelos ASR en dictado romanizado Liujgoj, pero los resultados numéricos de esa comparación no se detallan en la información disponible. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, WER sobre conjuntos públicos) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp16/bf16): en torno a 18 GB solo para pesos, más overhead de activaciones y del codificador de audio; se recomienda al menos 24 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para fp16 con lote pequeño.
- En GPU de consumo: cabe en RTX 4090 y, con cuantización, en GPUs de 16 GB; no se publican pesos GGUF ni cuantizaciones oficiales, por lo que habría que generarlas.
- Opciones de despliegue: transformers (librería declarada); vLLM, TGI, llama.cpp u Ollama no están confirmados en la información disponible, y la compatibilidad con endpoints está etiquetada en el repo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Liujgoj-Cantonese-Qwen2.5-Omni-7B-ASR | 8,93 mil millones | no disponible | ASR cantonés a romanización Liujgoj | Apache 2.0 | Hugging Face |
| Whisper (referencia del autor) | no disponible en la información | no disponible | ASR multilingüe a texto convencional | MIT (habitual) | Hugging Face |
| Qwen2.5-Omni-7B (base) | ~7 mil millones | no disponible | Multimodal audio/imagen/texto generalista | Apache 2.0 | Hugging Face |

La comparación con Whisper procede de la propia model card y se limita a métricas de transcripción sobre el corpus cantonés citado; no hay datos de WER comparables ni de otros ASR específicos de cantonés en la información disponible.

## Limitaciones y advertencias

- El autor documenta un caso de bucle de repetición en 029_0148.wav (0,02 % del corpus), atribuido a tres frases con "yiu yiu" en los datos de entrenamiento ampliadas a 20 y a posibles umbrales de coma flotante en softmax.
- La salida es ortografía Liujgoj, no caracteres chinos ni texto estándar; no es directamente intercambiable con pipelines ASR convencionales.
- El entrenamiento ASR se basa en solo 18 horas de audio de películas cantonesas, lo que puede limitar la robustez ante acentos, ruido, dominios y registros distintos.
- Idiomas declarados limitados a zh y yue; no hay soporte multilingüe general.
- Riesgo de alucinación y de mezcla de caracteres chinos, aunque el autor reporta una tasa muy baja (0,21 %).
- No se publican datos sobre sesgos demográficos, de género o de variedad dialectal.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5-Omni debe verificarse por separado; no hay información adicional sobre restricciones.
- No hay cuantizaciones oficiales ni datos de latencia/throughput para producción.
- El modelo tiene muy poca tracción (21 descargas, 0 likes) y no hay validación independiente de sus resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Yvthyvq/Liujgoj-Cantonese-Qwen2.5-Omni-7B-ASR
- Informe de evaluación (Markdown): https://huggingface.co/Yvthyvq/Liujgoj-Cantonese-Qwen2.5-Omni-7B-ASR/blob/main/BENCHMARK.md
- Informe de evaluación (PDF): https://huggingface.co/Yvthyvq/Liujgoj-Cantonese-Qwen2.5-Omni-7B-ASR/resolve/main/BENCHMARK.pdf
- Resultados de transcripción (XLSX): https://huggingface.co/Yvthyvq/Liujgoj-Cantonese-Qwen2.5-Omni-7B-ASR/blob/main/MouxZaakhdungj_omni.xlsx
- Dataset de evaluación CanCLID/zoengjyutgaai: https://huggingface.co/datasets/CanCLID/zoengjyutgaai/tree/main/source/mouzaakdung
- Modelo base Qwen2.5-Omni-7B: https://huggingface.co/Qwen/Qwen2.5-Omni-7B
