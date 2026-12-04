# nvidia/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B

## Resumen

NVIDIA Nemotron-3.5-Transcribe-30B-A4B es un modelo abierto de voz y audio desarrollado por NVIDIA para transcripción multilingüe, traducción de voz, diarización de hablantes, predicción de marcas temporales, identificación de idioma y respuesta a preguntas sobre audio. Se trata de un Speech-Augmented Language Model (SALM) construido sobre el modelo base Nemotron-3.5-Lightning-30B-A3B-BF16, al que se le añade un encoder de audio paralelo (Transformer ASR y encoder de hablante). Procesa grabaciones de hasta una hora de duración y devuelve respuestas de texto guiadas por instrucciones.

La arquitectura combina un modelo de lenguaje híbrido Mamba-2–Transformer con mezcla de expertos (MoE): 34 000 millones de parámetros totales de los que aproximadamente 4300 millones están activos por token, incluyendo el encoder de audio. El contexto es de 65 536 tokens, lo que permite abordar audio de formato largo sin truncar. Se distribuye en BF16, FP8 y NVFP4, y está pensado para uso comercial y no comercial bajo licencia OpenMDW-1.1.

Su relevancia actual radica en que unifica en un solo modelo tareas que tradicionalmente requerían pipelines separados (ASR, diarización, traducción, timestamps, QA sobre audio) y en que ofrece variantes cuantizadas listas para despliegue en producción, además de soporte en NeMo Speech y SGLang-Omni. La ventana de contexto larga y el soporte de 40 idiomas lo sitúan como alternativa open-weight a servicios propietarios de transcripción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba-2–Transformer con mezcla de expertos (MoE) y Parallel Expert Encoder (encoder ASR Transformer y encoder de hablante) |
| Parametros totales | 34B (33 697 781 029 según safetensors), incluyendo el encoder de audio |
| Parametros activos | ~4,3B por token, incluyendo el encoder de audio |
| Longitud de contexto | 65 536 tokens; grabaciones de hasta 1 hora |
| Tipos de cuantizacion | BF16 (referencia), FP8 y NVFP4 (variantes publicadas) |
| Idiomas soportados | 40 idiomas: cs, nl, en, fr, de, hi, it, ko, pl, pt, ru, sk, es, bg, hr, da, et, fi, hu, ja, lv, lt, ro, sl, sv, th, tr, uk, ar, bn, zh, el, he, id, mt, mr, tl, ta, te, vi |
| Licencia | OpenMDW-1.1 (licencia "other" en Hugging Face) |
| Formato de pesos | safetensors (librería nemo); repo de 67,5 GB |

## Arquitectura y entrenamiento

El modelo es un SALM que acopla un encoder de audio a un modelo de lenguaje híbrido Mamba-2–Transformer con MoE. La parte de lenguaje emplea atención y capas de estado (Mamba-2) combinadas, con enrutamiento a expertos que mantiene activos unos 4,3B parámetros por token sobre un total de 34B. El "Parallel Expert Encoder" integra dos componentes: un encoder ASR de tipo Transformer y un encoder de hablante, lo que habilita la transcripción con atribución de interlocutor (speaker-attributed transcription) sin un pipeline externo de diarización.

El entrenamiento se realizó sobre el dataset nvidia/Granary-v2 y la mezcla incluye tareas de transcripción multilingüe, traducción de voz, transcripción contextual, transcripción enriquecida, predicción de marcas temporales, identificación de idioma, cambio de código (code-switching) y respuesta a preguntas sobre audio. Además, la mezcla incorpora una pequeña proporción de instrucciones de texto y tareas de etiquetado y redacción de PII (información personal identificable). La model card no detalla el número exacto de tokens de entrenamiento ni las etapas de RLHF/DPO; esos datos deben consultarse en el informe técnico.

## Capacidades

- Transcripción multilingüe en 40 idiomas, con soporte de audio de formato largo de hasta una hora por grabación.
- Traducción de voz (speech translation) guiada por instrucción.
- Diarización y transcripción con atribución de hablante.
- Predicción de marcas temporales (timestamps) a nivel de segmento o palabra.
- Identificación de idioma y manejo de code-switching dentro de una misma grabación.
- Transcripción contextual: acepta contexto textual (por ejemplo, listas de términos o nombres) para mejorar el reconocimiento.
- Transcripción enriquecida con formato seleccionable mediante instrucciones.
- Respuesta a preguntas sobre audio (audio question answering).
- Seguimiento de instrucciones en texto, incluyendo tareas de etiquetado y redacción de PII.
- Procesamiento offline por lotes; no está planteado como modelo de streaming en tiempo real según la información disponible.

## Casos de uso

- Transcripción de reuniones y actas: el modelo procesa grabaciones de hasta una hora con marcas temporales y atribución de hablante, lo que permite generar actas con intervenciones identificadas sin un pipeline separado de diarización.
- Subtitulado y localización de vídeo: la predicción de timestamps y la traducción de voz permiten generar subtítulos sincronizados y versiones traducidas en una sola pasada sobre el audio original.
- Atención al cliente y análisis de llamadas: la transcripción con identificación de hablante y el etiquetado de PII facilitan el análisis de calidad y el cumplimiento normativo sobre grabaciones de centros de contacto.
- Documentación clínica o legal dictada: la transcripción contextual con listas de términos especializados mejora la precisión en dominios con vocabulario técnico, y el formato largo cubre consultas o vistas completas.
- Búsqueda y archivado de audio corporativo: convertir horas de audio en texto con marcas temporales e identificación de idioma permite indexar y recuperar fragmentos por búsqueda textual en archivos multilingües.
- Investigación en lingüística y análisis de corpus: el soporte de 40 idiomas y de code-switching permite transcribir entrevistas y grabaciones de campo con hablantes que alternan idiomas.
- Asistentes sobre contenido audiovisual: la capacidad de audio question answering permite construir interfaces que respondan preguntas concretas sobre un archivo de audio (por ejemplo, "¿qué se decidió sobre el presupuesto?").

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la sección "Benchmark Results" y al informe técnico de NVIDIA para las cifras de evaluación; no se incluyen valores numéricos en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada para inferencia: en BF16, los 34B parámetros requieren del orden de 68 GB solo para pesos, más memoria para el encoder de audio y el KV cache de 65 536 tokens; en FP8, aproximadamente 34 GB de pesos; en NVFP4, aproximadamente 17 GB de pesos.
- GPU recomendadas: H100 o H200 para BF16 en producción; A100 80 GB para BF16 con lotes moderados; L40S o A100 40 GB para FP8; GPUs con soporte de FP4 (Blackwell, por ejemplo B200) para la variante NVFP4.
- Cabe en GPU de consumo: la variante NVFP4 podría ajustarse en GPUs de 24 GB (RTX 4090) solo para pesos, aunque el contexto largo y el encoder de audio elevan el consumo total; no hay cifras oficiales de memoria pico publicadas en la información disponible.
- Opciones de despliegue: NeMo Speech (librería nativa del modelo), SGLang-Omni (con cookbook específico), transformers; no se confirma soporte de llama.cpp, Ollama, vLLM ni TGI en la información proporcionada.
- Latencia y throughput: no disponibles en la información proporcionada; la model card incluye una sección "Efficiency" que no se ha detallado en los datos disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada, por lo que la comparación cuantitativa no está disponible. Como referencia cualitativa, se trata de un modelo de voz de pesos abiertos con 34B totales y 4,3B activos, contexto de 65 536 tokens y licencia OpenMDW-1.1; la comparación con alternativas de la misma categoría (por ejemplo, modelos ASR open-weight de menor tamaño o servicios propietarios de transcripción) requeriría cifras de WER y latencia que no se han publicado en los datos disponibles.

## Limitaciones y advertencias

- Es un modelo offline orientado a procesamiento por lotes; no se documenta soporte de streaming en tiempo real.
- Riesgo de alucinación inherente a los modelos de lenguaje: en pasajes de audio con ruido, solapamiento de hablantes o vocabulario fuera de dominio puede generar texto no presente en la grabación.
- La precisión puede degradarse en idiomas con menos representación en el dataset de entrenamiento (Granary-v2); la model card no publica el desglose de WER por idioma en los datos disponibles.
- La diarización y la atribución de hablante pueden fallar con voces similares o con solapamiento de interlocutores.
- El etiquetado y redacción de PII es una capacidad secundaria de la mezcla de entrenamiento; no debe tratarse como garantía de cumplimiento normativo sin validación adicional.
- Licencia OpenMDW-1.1: aunque la model card indica que el modelo está listo para uso comercial y no comercial, conviene revisar los términos completos de la licencia antes de desplegarlo en producción.
- El tamaño del repo (67,5 GB) y los requisitos de memoria para contexto completo limitan su despliegue en entornos con GPUs de gama baja.
- No se han publicado en la información disponible cifras de sesgo, robustez frente a audio adverso ni evaluaciones de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B
- Variante FP8: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B-FP8
- Variante NVFP4: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B-NVFP4
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Página de desarrollador Nemotron: https://developer.nvidia.com/nemotron
- Repositorio NeMo Speech: https://github.com/NVIDIA-NeMo/Speech
- Informe técnico: https://research.nvidia.com/labs/nemotron/files/NVIDIA-Nemotron-3.5-Transcribe-Technical-Report.pdf
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/nvidia/nemotron-transcribe
- Cookbook de SGLang-Omni: https://sgl-project.github.io/sglang-omni/cookbook/nemotron_transcribe.html
- Dataset Granary-v2: https://huggingface.co/datasets/nvidia/Granary-v2
- Paper SALM (arXiv 2310.09424): https://arxiv.org/abs/2310.09424
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Discord NVIDIA AI Developer: https://discord.gg/9xpKQtVvrk
