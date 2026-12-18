# Nikhil-kumar22/indic-ultravox-bridge

## Resumen

Indic-ultravox-bridge es un modelo de audio-texto a texto (audio-language model) desarrollado por Nikhil-kumar22, construido sobre la arquitectura Ultravox y orientado a idiomas indios. El modelo combina un codificador de voz basado en ai4bharat/IndicConformer con un modelo de lenguaje krutrim-ai-labs/Krutrim-1-instruct, lo que le permite procesar audio (reconocimiento del habla y preguntas habladas) y generar respuestas textuales en nueve idiomas indios: hindi, bengalí, guyaratí, maratí, panyabí, canarés, telugu, malayalam y tamil.

Con 80.229.376 parámetros de pesos completos y un tamaño de repositorio de 0,3 GB, se trata de un modelo compacto pensado para tareas de ASR (reconocimiento automático del habla) y spoken question answering (respuestas a preguntas formuladas oralmente). Su relevancia radica en cubrir el hueco de modelos de audio-lenguaje para idiomas indios de bajos recursos, un ámbito tradicionalmente dominado por modelos entrenados solo en inglés.

El acceso al modelo está restringido (gated) en Hugging Face y su licencia es la Krutrim Community License Agreement v1.0, lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Audio-language model basada en Ultravox (codificador de voz IndicConformer + LLM Krutrim-1-instruct) |
| Parametros totales | 80.229.376 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | hi, bn, gu, mr, pa, kn, te, ml, ta (9 idiomas indios) |
| Licencia | krutrim-community-license-agreement-version-1.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue el paradigma Ultravox: un codificador de audio (en este caso ai4bharat/IndicConformer, especializado en idiomas indios) proyecta las representaciones de audio al espacio de embeddings del modelo de lenguaje base krutrim-ai-labs/Krutrim-1-instruct, de modo que el LLM puede consumir la información acústica como si fueran tokens de texto. Esta arquitectura híbrida permite reutilizar las capacidades lingüísticas y de razonamiento del LLM sin necesidad de entrenar un modelo de audio-lenguaje desde cero.

Los datasets citados en la model card son ai4bharat/kathbath (preguntas habladas en idiomas indios), openslr/librispeech_asr, CohereForAI/aya_dataset y ai4bharat/indic-instruct-data-v0.1. No se dispone de información detallada sobre el número total de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. Las referencias arXiv asociadas (2208.11761, 2402.06619, 2401.15006) corresponden a trabajos relacionados con ASR y modelos de audio-lenguaje, pero no se detalla su papel concreto en el entrenamiento.

## Capacidades

- Reconocimiento automático del habla (ASR) en nueve idiomas indios.
- Respuesta a preguntas habladas (spoken question answering): recibe audio con una pregunta y genera una respuesta textual.
- Procesamiento audio-texto a texto (pipeline audio-text-to-text).
- Capacidades multilingües limitadas a los nueve idiomas indios listados (hindi, bengalí, guyaratí, maratí, panyabí, canarés, telugu, malayalam y tamil).
- Integración con el modelo de lenguaje Krutrim-1-instruct para generación de texto y razonamiento sobre la entrada de audio.
- No se ha documentado soporte de tool calling, function calling, agentes o modos de razonamiento extendido (thinking).

## Casos de uso

- Atención al cliente en idiomas indios: el modelo puede transcribir y responder consultas orales de usuarios en hindi, tamil o bengalí, integrado en un sistema de IVR o chat de voz.
- Accesibilidad para personas con discapacidad visual: conversión de preguntas habladas en respuestas textuales o leídas, útil en aplicaciones de asistencia por voz en idiomas regionales.
- Transcripción de reuniones y llamadas: ASR multilingüe para generar actas o resúmenes de conversaciones en idiomas indios.
- Educación y tutoría por voz: un estudiante formula una pregunta en su idioma materno y el modelo devuelve una respuesta textual que puede sintetizarse a voz.
- Búsqueda y consulta por voz sobre bases de conocimiento: spoken question answering sobre documentos o FAQs en idiomas indios.
- Prototipado de asistentes de voz en mercados regionales: al ser un modelo compacto (0,3 GB), es adecuado para experimentación y despliegue en entornos con recursos limitados.
- Evaluación de pipelines ASR para idiomas de bajos recursos: como referencia para comparar con otros modelos multilingües.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 80,2 M de parámetros y un repositorio de 0,3 GB, se estima que cabe en GPUs de consumo (por ejemplo, RTX 3060 o superiores) en precisión completa o cuantizada, aunque no hay cifras oficiales.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU con al menos 4-8 GB de VRAM debería ser suficiente.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060, RTX 4060, RTX 4090 y similares.
- Opciones de despliegue: no disponible; al estar en formato safetensors y basado en Ultravox, podría ejecutarse con frameworks compatibles con Ultravox/Transformers, pero no se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Indic-ultravox-bridge | 80,2 M | no disponible | 9 idiomas indios | Krutrim Community License v1.0 | Gated en Hugging Face |
| Ultravox (original) | no disponible | no disponible | principalmente inglés | no disponible | Hugging Face |
| Whisper (OpenAI) | variable (39 M - 1,55 B) | no disponible | multilingüe (incluye algunos indios) | MIT | Abierto |
| IndicConformer (ai4bharat) | no disponible | no disponible | idiomas indios | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al entrenarse con datasets de idiomas indios, puede heredar sesgos de dichos corpus.
- Riesgo de alucinación: presente, como en todo modelo de lenguaje; las respuestas generadas a partir de audio deben validarse en producción.
- Limitaciones de contexto e idioma: solo cubre nueve idiomas indios; no se documenta longitud de contexto ni rendimiento fuera de esos idiomas.
- Restricciones de licencia: la Krutrim Community License Agreement v1.0 puede imponer condiciones al uso comercial; es necesario revisar el texto completo antes de desplegar en producción.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que puede limitar la reproducibilidad y la distribución.
- Documentación escasa: no hay benchmarks, ni detalles de entrenamiento, ni guía de despliegue publicados, lo que dificulta evaluar su idoneidad en producción.
- Modelo compacto (80,2 M de parámetros): su capacidad de razonamiento y generación estará limitada en comparación con LLMs de mayor tamaño.

## Enlaces

- Hugging Face: https://huggingface.co/Nikhil-kumar22/indic-ultravox-bridge
- Modelo base (LLM): https://huggingface.co/krutrim-ai-labs/Krutrim-1-instruct
- Modelo base (codificador de voz): https://huggingface.co/ai4bharat/IndicConformer
- Dataset Kathbath: https://huggingface.co/datasets/ai4bharat/kathbath
- Dataset LibriSpeech ASR: https://huggingface.co/datasets/openslr/librispeech_asr
- Dataset Aya: https://huggingface.co/datasets/CohereForAI/aya_dataset
- Dataset Indic-Instruct: https://huggingface.co/datasets/ai4bharat/indic-instruct-data-v0.1
- arXiv 2208.11761: https://arxiv.org/abs/2208.11761
- arXiv 2402.06619: https://arxiv.org/abs/2402.06619
- arXiv 2401.15006: https://arxiv.org/abs/2401.15006
