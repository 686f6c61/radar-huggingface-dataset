# openlimi/LFM3-Audio-2B-Uzbek-v1

## Resumen

LFM3-Audio-2B-Uzbek-v1 es un ajuste fino del modelo multimodal de audio LiquidAI/LFM3-Audio-2B, desarrollado por el usuario openlimi, orientado al uzbeko (o'zbek tili). El modelo integra en un único artefacto tres capacidades: reconocimiento automático del habla (ASR), chat de texto en uzbeko y síntesis de voz (TTS). Encadenadas como speech → text → reply → speech, permiten construir un asistente de voz-a-voz por cascada, con código de inferencia incluido en el repositorio. El autor lo presenta explícitamente como una primera versión experimental y no como un lanzamiento oficial de Liquid AI.

El modelo parte de la arquitectura LFM3-Audio de Liquid AI, con aproximadamente 1.977 millones de parámetros (1,98 B) y pesos en safetensors. El ajuste se realizó con LoRA (r=64) sobre una única GPU T4, fusionando después los adaptadores en los pesos base. Cubre únicamente el idioma uzbeko y su licencia derivada es lfm1.0, heredada del modelo base.

Su relevancia radica en abordar una lengua de bajos recursos con un modelo abierto de menos de 2 B de parámetros, desplegable en hardware modesto (el autor indica que una T4 es suficiente). No obstante, se trata de un experimento temprano: el modo voz-a-voz es una cascada, no end-to-end, y no se han publicado evaluaciones independientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM3-Audio (modelo base LiquidAI/LFM3-Audio-2B), ajuste fino con LoRA fusionado |
| Parametros totales | 1.977.548.032 (~1,98 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | uzbeko (uz); ~10 % de datos de chat en ingles |
| Licencia | lfm1.0 (licencia del modelo base, aplicable a este derivado) |
| Formato de pesos | safetensors (libreria transformers, codigo custom) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura LFM3-Audio de Liquid AI, un modelo any-to-any que procesa audio y texto. El ajuste fino se hizo con LoRA de rango 64 aplicado al modelo de lenguaje y a las capas de salida de audio, con los adaptadores posteriormente fusionados en los pesos base. Todo el entrenamiento se ejecutó en una sola GPU T4, lo que condiciona el alcance del ajuste.

Los datos de entrenamiento se reparten en cuatro bloques. Para texto se usaron noticias en uzbeko (MLDataScientist/Uzbek_news_dataset) y texto web de FineWeb-2 (subconjunto uzn_Latn), unos 50 M de tokens. Para ASR se empleó un subconjunto de unas 60 h de openlimi/uzbek-speech-1700h. Para TTS se usaron unas 11 h de una única hablante femenina procedente de BaseLayer/uzbek_speech_40h_fast_retranscribed. Para el chat supervisado (SFT) se combinaron behbudiy/alpaca-cleaned-uz y UAzimov/uzbek-instruct-llm (parcialmente traducidos automáticamente), un ~10 % de inglés de yahma/alpaca-cleaned y unas 70 parejas de diálogo escritas a mano. Los adaptadores LoRA y las etapas intermedias están publicados en BaseLayer/lfm3-audio-uz-ckpt.

## Capacidades

- Reconocimiento automático del habla (ASR) en uzbeko, con salida de texto.
- Chat de texto en uzbeko con respuestas conversacionales.
- Síntesis de voz (TTS) en uzbeko a 24 kHz, con salida en arrays numpy.
- Asistente voz-a-voz por cascada (ASR → chat → TTS) mediante el método `answer_audio`.
- Generación TTS con selección best-of-n (`speak(..., n=3)`) para mejorar la calidad.
- Demo Gradio con entrada de micrófono incluida en `app.py`.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al uzbeko (con presencia residual de inglés en los datos de chat).
- Modo thinking, visión o audio de entrada adicional: no disponible.

## Casos de uso

- Asistente de voz en uzbeko para atención al ciudadano: el modelo permite encadenar ASR, respuesta textual y TTS para construir un bot telefónico o de mostrador que responda en uzbeko, desplegable en una GPU T4.
- Transcripción de audio en uzbeko: uso del método `transcribe` para convertir grabaciones (hasta 30 s según las limitaciones declaradas) en texto, útil para subtitulado o indexación de contenido en lengua uzbeka.
- Generación de locuciones sintéticas: el TTS permite producir audio en uzbeko a partir de texto para audiolibros, avisos o contenido accesible, con la advertencia de que la voz está entrenada sobre una única hablante femenina.
- Prototipado de interfaces conversacionales por voz: la demo Gradio y el código de `inference.py` permiten validar rápidamente flujos de voz en uzbeko antes de invertir en modelos mayores.
- Investigación en lenguas de bajos recursos: el modelo sirve como línea base reproducible (LoRA sobre LFM3-Audio) para experimentar con ASR, TTS y chat en uzbeko.
- Educación y aprendizaje de uzbeko: un asistente que escucha, responde y habla en uzbeko puede apoyar prácticas de conversación, siempre que se advierta del riesgo de alucinación en los contenidos factuales.
- Integración en pipelines de datos: uso del ASR para transcribir corpus de audio en uzbeko y alimentar conjuntos de datos de entrenamiento o sistemas de búsqueda.

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| ASR CER | 7,7 % | 100 clips reservados del split de validación de openlimi/uzbek-speech-1700h |
| ASR WER | 27,5 % | Mismas condiciones |

El autor advierte que la evaluación se hizo sobre clips de la misma fuente que el entrenamiento, sin control de solapamiento de hablantes, por lo que el error en condiciones reales será probablemente mayor. No se ha ejecutado ningún benchmark independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con ~1,98 B de parámetros en safetensors (repo de 4,1 GB), la inferencia en fp16 requiere del orden de 4-5 GB de VRAM, aunque el autor no lo documenta.
- GPU recomendadas: el autor indica que una NVIDIA T4 es suficiente para el entrenamiento y la inferencia; GPU de mayor capacidad (A100, H100) no se mencionan.
- Cabe en GPU de consumo: no confirmado por el autor, pero el tamaño del modelo lo hace plausible en tarjetas con 8 GB o más; no hay datos oficiales.
- Opciones de despliegue: transformers con código custom (`inference.py`, `app.py` con Gradio). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: el autor indica una latencia típica de varios segundos por respuesta en una T4 para el flujo voz-a-voz por cascada. No hay cifras de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| LFM3-Audio-2B-Uzbek-v1 | ~1,98 B | no disponible | uzbeko | lfm1.0 | ASR + chat + TTS en uzbeko, cascada |
| LiquidAI/LFM3-Audio-2B (base) | ~2 B (no confirmado) | no disponible | multilingue (no detallado) | lfm1.0 | Modelo base any-to-any de Liquid AI |
| Alternativas especificas para uzbeko | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion proporcionada |

No se dispone de información sobre modelos comparables de la misma categoría (audio any-to-any para uzbeko) en los datos proporcionados.

## Limitaciones y advertencias

- Alucinación factual: el modelo escribe uzbeko fluido pero inventa fechas, personas, geografía y números; no debe usarse como fuente de verdad.
- Calidad del chat: las respuestas pueden ser cortas o fuera de tema.
- TTS limitado: entrenado sobre una única hablante femenina (~11 h), inestable en entradas muy cortas (1-2 palabras) y en palabras poco frecuentes.
- Voz-a-voz por cascada: no es end-to-end; la latencia típica en T4 es de varios segundos por respuesta.
- Robustez: no probado con audio ruidoso, dialectos ni clips de más de 30 s.
- Evaluación sesgada: el CER/WER publicado procede de la misma fuente que el entrenamiento, sin control de solapamiento de hablantes; el rendimiento real será peor.
- Licencia: lfm1.0 se aplica a este derivado; debe revisarse antes de uso comercial. Los conjuntos de datos de entrenamiento tienen licencias distintas y la model card no hace afirmaciones sobre ellas.
- Ética: la voz TTS procede de una hablante real; no debe usarse para suplantación ni engaño, y debe informarse a los usuarios de que el habla es sintética.
- Idiomas: cobertura efectiva solo del uzbeko; el inglés aparece de forma residual en los datos de chat.
- Madurez: es una versión experimental temprana (v1) con una hoja de ruta declarada para v2 (más datos ASR, datos de instrucciones curados, TTS multi-hablante, entrenamiento en GPU mayores y modo voz-a-voz end-to-end).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/openlimi/LFM3-Audio-2B-Uzbek-v1
- Modelo base: https://huggingface.co/LiquidAI/LFM3-Audio-2B
- Adaptadores LoRA y etapas intermedias: https://huggingface.co/BaseLayer/lfm3-audio-uz-ckpt
- Dataset ASR: https://huggingface.co/datasets/openlimi/uzbek-speech-1700h
- Dataset TTS: https://huggingface.co/datasets/BaseLayer/uzbek_speech_40h_fast_retranscribed
- Dataset de noticias: https://huggingface.co/datasets/MLDataScientist/Uzbek_news_dataset
- FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset de instrucciones uzbeko: https://huggingface.co/datasets/behbudiy/alpaca-cleaned-uz
- Dataset de instrucciones uzbeko (UAzimov): https://huggingface.co/datasets/UAzimov/uzbek-instruct-llm
- Alpaca cleaned (ingles): https://huggingface.co/datasets/yahma/alpaca-cleaned
