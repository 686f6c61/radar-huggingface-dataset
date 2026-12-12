# qqjz/TextPro-SLM-7B-30Plus

## Resumen

TextPro-SLM-7B-30Plus es un modelo de lenguaje de gran tamano especializado en el procesamiento de audio y texto, desarrollado por el autor qqjz. El modelo combina un backbone de texto Qwen2.5-7B-Instruct, afinado completamente, con un proyector de prosodia compacto que transforma caracteristicas acusticas en un embedding global que se antepone a los tokens del transcript. La premisa central es que un LLM de texto puede convertirse en un LLM de habla consciente de la prosodia sin necesidad de arquitecturas multimodales complejas, factorizando la entrada en contenido linguistico (transcript) e informacion paralinguistica (prosodia).

La variante 30Plus extiende el diseno original para manejar grabaciones de mas de 30 segundos mediante segmentacion por VAD, contexto de transcript previo, concatenacion de transcripts y promediado equitativo de los vectores de prosodia de cada segmento. No se trata de una extension nativa de la ventana de contexto de Whisper, sino de un diseno de inferencia emparejado con el encoder WhisperPro-30Plus.

El modelo es relevante porque propone un enfoque de minimizacion de la brecha de modalidad desde el lado de la entrada, usando aproximadamente 1.000 horas de audio de entrenamiento de LLM. Su licencia Apache-2.0 y su base en Qwen2.5-7B-Instruct lo hacen atractivo para investigacion y despliegue comercial, aunque la implementacion de inferencia aun no esta incluida en el repositorio de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-7B-Instruct) con proyector de prosodia y fusion por embedding global |
| Parametros totales | 7B (backbone de texto) + proyector de prosodia (1280 → 3584 → 3584) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (LLM) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (llm/ y projector.safetensors) |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen2.5-7B-Instruct, un transformer decoder-only afinado completamente. La innovacion principal reside en el lado de la entrada: un proyector de prosodia con arquitectura 1280 → 3584 → 3584 y activacion GELU en BF16 transforma las caracteristicas acusticas del encoder WhisperPro-30Plus en un unico embedding global de prosodia. Este embedding se antepone a los tokens del transcript, de modo que el LLM recibe una secuencia que combina contenido linguistico y senal paralinguistica en un formato cercano a su entrada nativa de texto.

El entrenamiento utiliza aproximadamente 1.000 horas de audio de entrenamiento de LLM para los modelos del paper. El preprocesado de audio es mono a 16 kHz. La variante 30Plus emplea un diseno de inferencia emparejado con WhisperPro-30Plus que segmenta el audio mediante VAD, mantiene contexto de transcript previo, concatena transcripts y promedia con pesos iguales los vectores de prosodia de cada segmento, manteniendo cada segmento de Whisper en un maximo de 30 segundos. El tokenizador preserva el marcador de prosodia `<|repo_name|>` (ID 151663). No se detalla en la informacion disponible si hubo RLHF o DPO adicionales sobre el backbone.

## Capacidades

- Generacion de texto y razonamiento a partir de entrada de audio y texto (pipeline audio-text-to-text).
- Comprension de prosodia y informacion paralinguistica mediante embedding global de prosodia.
- Procesamiento de audio largo (mas de 30 segundos) mediante segmentacion VAD y contexto de transcript.
- Transcripcion y respuesta textual sobre contenido hablado.
- Capacidades heredadas de Qwen2.5-7B-Instruct para generacion de texto, codigo y matematicas (no verificadas especificamente en esta variante).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas a ingles (en).
- Modo thinking, vision o audio de salida: no disponible; el modelo devuelve texto y no sintetiza voz.

## Casos de uso

- Analisis de llamadas de atencion al cliente: el modelo puede procesar grabaciones largas segmentadas por VAD y generar resumenes textuales que incorporen tono y prosodia del cliente, util para deteccion de insatisfaccion.
- Transcripcion enriquecida de reuniones: gracias al contexto de transcript previo y al promediado de prosodia por segmento, permite generar actas que reflejen enfasis y estado emocional de los participantes en reuniones de mas de 30 segundos.
- Moderacion de contenido en audio: el modelo puede identificar no solo el contenido linguistico sino tambien senales prosodicas de agresividad o tension en grabaciones, adecuado por su factorizacion de prosodia.
- Investigacion en paralinguistica computacional: sirve como base para estudiar como un LLM de texto aprende comprension paralinguistica minimizando la brecha de modalidad desde la entrada.
- Asistentes de accesibilidad: conversion de audio largo en texto estructurado con informacion de enfasis y emocion, util para personas con discapacidad auditiva.
- Analisis de entrevistas clinicas o de investigacion: procesamiento de grabaciones extensas con segmentacion y contexto, generando transcripts con anotaciones prosodicas para analisis cualitativo.
- Evaluacion de calidad de locucion: el embedding de prosodia permite comparar caracteristicas acusticas entre segmentos para tareas de control de calidad en doblaje o podcasting.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; el repositorio ocupa 15,3 GB, lo que sugiere pesos en BF16 del backbone de 7B mas el proyector. En BF16 se estiman aproximadamente 14-16 GB de VRAM solo para pesos, mas overhead de activaciones y contexto.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, una GPU con 24 GB o mas (RTX 4090, A100 40GB, H100) seria adecuada en BF16.
- Cabe en consumer GPU: probablemente en RTX 4090 (24 GB) en BF16; en cuantizaciones menores no confirmadas.
- Opciones de despliegue: no disponible; la model card indica que el codigo de inferencia se prepara por separado en el repositorio de GitHub y que se requiere esa implementacion para inferencia consciente de prosodia.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TextPro-SLM-7B-30Plus | 7B + proyector | 32.768 tokens | Audio + texto | Apache-2.0 | Pesos en HF, codigo pendiente |
| Qwen2.5-7B-Instruct | 7B | 32.768 tokens | Texto | Apache-2.0 | Completa |
| Whisper large-v3 | 1.550M | 30 s audio | Audio | MIT | Completa |

La comparativa con modelos de habla-a-texto de proposito general (p. ej., Qwen2-Audio, SALMONN) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Las respuestas pueden contener errores de transcripcion o alucinaciones.
- El rendimiento varia segun idioma, condiciones de grabacion, caracteristicas del hablante y dominio.
- El pooling global comprime la prosodia variable en el tiempo, perdiendo informacion temporal fina.
- El modelo devuelve texto; no sintetiza voz.
- El diseno 30Plus esta sujeto a efectos de segmentacion y al contexto finito de transcript del LLM; no implica precision ilimitada en audio largo.
- Solo soporta ingles.
- El repositorio contiene unicamente artefactos de checkpoint y documentacion; el codigo de inferencia no esta incluido y es necesario para la inferencia consciente de prosodia.
- Los resultados del paper original no son mediciones de la extension 30Plus.
- Licencia Apache-2.0 permite uso comercial, pero debe revisarse el NOTICE y las licencias derivadas de Qwen2.5-7B-Instruct y Whisper large-v3.

## Enlaces

- Hugging Face: https://huggingface.co/qqjz/TextPro-SLM-7B-30Plus
- Paper (OpenReview): https://openreview.net/forum?id=Jsjmo8eX29
- Paper en HF: https://huggingface.co/papers/2605.05927
- GitHub del proyecto: https://github.com/dreamtheater123/TextPro-SLM
- Checkpoint emparejado: https://huggingface.co/qqjz/WhisperPro-30Plus
- WhisperPro: https://huggingface.co/qqjz/WhisperPro
- TextPro-SLM-7B-Global: https://huggingface.co/qqjz/TextPro-SLM-7B-Global
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
