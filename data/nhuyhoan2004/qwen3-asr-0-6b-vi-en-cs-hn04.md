# nhuyhoan2004/Qwen3-ASR-0.6B-vi-en-cs-hn04

## Resumen

Qwen3-ASR-0.6B-vi-en-cs-hn04 es un ajuste fino (fine-tuning) del modelo de reconocimiento automatico del habla Qwen/Qwen3-ASR-0.6B, desarrollado por el usuario nhuyhoan2004. El modelo esta especializado en transcribir habla en vietnamita con insercion de terminos tecnicos en ingles (code-switching), un fenomeno muy comun en entornos profesionales y academicos de Vietnam donde se mezclan palabras como *GPU*, *deadline* o *fine-tuning* dentro de frases en vietnamita.

El modelo parte de la arquitectura Qwen3-ASR de 0.6B parametros (782.426.112 parametros reales segun safetensors) y ha sido reentrenado con aproximadamente 42 horas de audio sintetico de reuniones multipartitas en vietnamita, generado mediante clonacion de voz TTS a partir de 600 voces de las 63 provincias vietnamitas. El resultado reportado por el autor es una reduccion drastica del WER del 12,83% al 4,99% en un conjunto de test de 100 hablantes no vistos.

Es relevante porque aborda un caso practico muy concreto: la transcripcion de reuniones tecnicas en vietnamita con jerga inglesa, donde los modelos ASR genericos suelen fallar al alternar idiomas dentro de una misma frase. La licencia Apache 2.0 facilita su uso comercial y su integracion en pipelines de transcripcion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-ASR (modelo base Qwen/Qwen3-ASR-0.6B) |
| Parametros totales | 782.426.112 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, probablemente bfloat16) |
| Idiomas soportados | vietnamita (vi), ingles (en) con code-switching vi-en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Entrada de audio | 16 kHz mono (otras frecuencias se remuestrean con qwen_asr) |
| Tamano del repo | 1.6 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3-ASR-0.6B de Alibaba Qwen, un modelo de reconocimiento automatico del habla de tipo encoder-decoder basado en transformer, disenado para transcripcion multilingue y con soporte de seleccion de idioma en la inferencia. El ajuste fino conserva la estructura del modelo base y modifica los pesos para adaptarlo al dominio del vietnamita con insercion de terminos en ingles.

El entrenamiento se realizo con aproximadamente 42 horas de audio sintetico de reuniones multipartitas en vietnamita, generado mediante clonacion de voz TTS a partir de 600 voces procedentes de las 63 provincias de Vietnam. Cada utterance corresponde a un turno de hablante. El dataset es privado y no se detalla la composicion exacta ni si hubo etapas de RLHF o DPO. La innovacion principal es el enfoque en code-switching vi-en en contexto de reunion tecnica, un escenario poco cubierto por los modelos ASR genericos.

## Capacidades

- Transcripcion de voz a texto en vietnamita con terminos tecnicos en ingles insertados en la frase.
- Reconocimiento de habla multipartita (un turno de hablante por utterance).
- Seleccion explicita de idioma en la inferencia (language="Vietnamese").
- Remuestreo automatico de audio a 16 kHz mono mediante la libreria qwen_asr.
- Soporte de code-switching vi-en en dominios tecnicos y profesionales.
- No se documentan capacidades de traduccion, diarizacion de hablantes ni vision.

## Casos de uso

- Transcripcion de reuniones tecnicas en vietnamita: el modelo transcribe conversaciones donde se mezclan terminos como *GPU*, *deadline* o *fine-tuning*, gracias al entrenamiento especifico en code-switching vi-en.
- Generacion de actas y resumenes de reunion: la transcripcion resultante puede alimentar un pipeline posterior de resumen (por ejemplo, con un LLM) para producir actas en vietnamita con jerga tecnica correcta.
- Subtitulado de contenido audiovisual tecnico: util para videos de formacion, webinars o tutoriales en vietnamita que incluyen terminologia inglesa.
- Atencion al cliente en vietnamita: transcripcion de llamadas o chats de voz donde el agente usa terminos tecnicos en ingles, mejorando la precision frente a modelos genericos.
- Investigacion en ASR y code-switching: el modelo sirve como baseline para estudiar el fenomeno de alternancia de idiomas en vietnamita con datos sinteticos.
- Integracion en herramientas de productividad: transcripcion local en aplicaciones de notas o asistentes de voz para equipos vietnamitas, con licencia Apache 2.0 que permite uso comercial.

## Benchmarks y rendimiento

Resultados reportados por el autor en un conjunto de test de 100 hablantes no vistos en entrenamiento, 9.3k utterances (~9.7 h), con WER/CER en porcentaje tras minusculas y eliminacion de puntuacion, idioma forzado a vietnamita:

| Modelo | WER | CER | WER (texto no visto) |
|---|---:|---:|---:|
| Qwen/Qwen3-ASR-0.6B | 12.83 | 8.32 | 12.83 |
| nhuyhoan2004/Qwen3-ASR-0.6B-vi-en-cs-v1 | 4.99 | 3.75 | 4.99 |

Nota: la model card del repositorio hn04 referencia la version v1 con estos resultados; no se aportan metricas adicionales especificas para el checkpoint hn04.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1.6 GB en bfloat16 (pesos de 782M parametros), mas overhead de activaciones y audio; en la practica cabe en GPUs consumer de 4-6 GB.
- GPU recomendadas: RTX 3060, RTX 4060, RTX 4090, A100, H100; cualquier GPU con al menos 4 GB de VRAM es suficiente.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna de NVIDIA con 4 GB o mas.
- Opciones de despliegue: la model card indica el uso de la libreria `qwen-asr` (`pip install -U qwen-asr`) con `Qwen3ASRModel.from_pretrained`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | WER (test del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nhuyhoan2004/Qwen3-ASR-0.6B-vi-en-cs-hn04 | 782M | vi, en (code-switching) | 4.99 | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-ASR-0.6B | 0.6B | multilingue | 12.83 | Apache 2.0 | Hugging Face |
| Whisper large-v3 (referencia) | ~1.55B | multilingue | no disponible en esta ficha | MIT | Hugging Face / OpenAI |

La comparativa con Whisper large-v3 u otros ASR multilingues no se puede completar con datos de la informacion proporcionada; los unicos numeros disponibles son los del autor frente a su modelo base.

## Limitaciones y advertencias

- El entrenamiento se realizo con audio sintetico generado por TTS y clonacion de voz; puede no generalizar igual de bien a audio real con ruido, acentos no cubiertos o solapamiento de hablantes.
- El dataset de entrenamiento es privado y no se detalla su composicion, lo que dificulta evaluar sesgos o cobertura.
- El modelo esta especializado en vietnamita con insercion de terminos en ingles; su rendimiento fuera de ese dominio (otros idiomas o vietnamita sin code-switching) no esta documentado.
- Riesgo de alucinacion y de transcripcion incorrecta en terminos tecnicos poco frecuentes o nombres propios.
- La model card del repositorio hn04 referencia resultados de la version v1; no se aportan metricas especificas para este checkpoint.
- Aunque la licencia Apache 2.0 permite uso comercial, conviene verificar las condiciones del modelo base Qwen3-ASR y de los datos sinteticos empleados.
- No se documentan requisitos de contexto, cuantizacion ni latencia, lo que limita la planificacion de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nhuyhoan2004/Qwen3-ASR-0.6B-vi-en-cs-hn04
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
