# w1z9/XTTS-v2

## Resumen

XTTS-v2 es un modelo de generacion de voz (text-to-speech) desarrollado originalmente por Coqui AI que permite clonar voces en 17 idiomas a partir de una muestra de audio de tan solo 6 segundos. Este repositorio concreto (`w1z9/XTTS-v2`) es una redistribucion no oficial del modelo original, publicada por el usuario w1z9, que replica los pesos y la model card del XTTS-v2 de Coqui. El modelo resuelve el problema de la sintesis de voz multilingue con clonacion zero-shot, sin necesidad de horas de datos de entrenamiento por hablante.

Tecnicamente, XTTS-v2 combina un modelo autorregresivo tipo GPT para la prediccion de tokens de audio discretos con un decodificador vocacional (vocoder) basado en HiFi-GAN, junto con un encoder de hablante que condiciona la generacion sobre el clip de referencia. El resultado es una sintesis a 24 kHz con transferencia de emocion y estilo, y capacidad de clonacion cruzada entre idiomas (usar una referencia en un idioma para generar habla en otro).

Es relevante porque ofrece clonacion de voz multilingue de calidad cercana a produccion bajo una licencia publica especifica (Coqui Public Model License), lo que lo convierte en una referencia habitual para proyectos de TTS self-hosted, doblaje y asistentes de voz. No obstante, este repositorio espejo no anade mejoras tecnicas sobre el original y su licencia impone restricciones de uso comercial que conviene revisar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS autorregresivo (GPT sobre tokens de audio) + vocoder HiFi-GAN + encoder de hablante |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (referencia de hablante de ~6 s; longitud de texto variable) |
| Tipos de cuantizacion | no disponible (pesos en precision original; no se documentan variantes GGUF/ONNX en este repo) |
| Idiomas soportados | 17: en, es, fr, de, it, pt, pl, tr, ru, nl, cs, ar, zh-cn, ja, hu, ko, hi |
| Licencia | Coqui Public Model License (CPML) |
| Formato de pesos | checkpoint de Coqui TTS (no safetensors ni GGUF documentados); repo de 2.1 GB |
| Frecuencia de muestreo | 24 kHz |
| Clonacion de voz | zero-shot con clip de ~6 s; multiples referencias e interpolacion entre hablantes |
| Libreria | coqui (TTS) |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

XTTS-v2 es un sistema de TTS en dos etapas. La primera es un modelo autorregresivo de tipo GPT que, condicionado por el texto y por embeddings de hablante extraidos del clip de referencia, predice una secuencia de tokens de audio discretos (representaciones latentes cuantizadas). La segunda etapa es un vocoder neuronal (HiFi-GAN) que convierte esos tokens en forma de onda a 24 kHz. El condicionamiento de hablante se realiza mediante un encoder que resume el clip de referencia en un vector latente; la version v2 mejoro este mecanismo para permitir multiples referencias e interpolacion entre hablantes, ademas de anadir hungaro y coreano y mejorar la prosodia y la estabilidad respecto a v1.

La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron etapas de RLHF o ajuste por preferencias; esa informacion no esta disponible en los datos proporcionados. Si se documenta que el modelo soporta fine-tuning mediante la base de codigo de Coqui TTS y que la clonacion funciona con muy pocos datos (6 segundos), lo que sugiere un entrenamiento multilingue y multi-hablante amplio, pero sin cifras publicadas en esta ficha.

## Capacidades

- Sintesis de voz (text-to-speech) multilingue en 17 idiomas.
- Clonacion de voz zero-shot a partir de un clip de audio de aproximadamente 6 segundos.
- Transferencia de emocion y estilo mediante la clonacion de la referencia.
- Clonacion cruzada entre idiomas: referencia en un idioma, habla generada en otro.
- Generacion multilingue con una misma voz de referencia.
- Uso de multiples referencias de hablante e interpolacion entre ellas.
- Salida de audio a 24 kHz.
- Integracion con la API de Coqui TTS (`TTS.api`), linea de comandos y uso directo del modelo.
- No se documentan capacidades de tool calling, agentes ni vision (no aplica a un modelo TTS).

## Casos de uso

- Doblaje y localizacion de contenido: dado un clip del actor original, generar la misma voz en otro de los 17 idiomas soportados, manteniendo timbre y estilo, lo que reduce costes frente a doblaje tradicional.
- Asistentes de voz personalizados: clonar la voz del usuario o de una marca con 6 segundos de audio y usarla en respuestas habladas de un asistente, con salida a 24 kHz adecuada para reproduccion en dispositivos.
- Audiolibros y narracion: sintetizar textos largos con una voz de referencia concreta, aprovechando la transferencia de estilo para mantener consistencia de prosodia entre capitulos.
- Accesibilidad: generar voz personalizada para personas con dificultades del habla, clonando una muestra previa y produciendo habla en varios idiomas.
- Prototipado de videojuegos y animacion: asignar voces distintas a personajes interpolando entre referencias de hablante, sin entrenar modelos por personaje.
- Voice chat en tiempo real: combinado con un LLM (como se muestra en el Space de Coqui con Mistral o Zephyr), generar respuestas habladas en un pipeline de conversacion por voz.
- Investigacion en TTS y clonacion: servir como baseline reproducible para experimentos de prosodia, transferencia de emocion y evaluacion multilingue, con fine-tuning disponible en la base de codigo de Coqui.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas objetivas (MOS, WER, similitud de hablante) ni comparaciones numericas con otros sistemas TTS.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; el repo ocupa 2.1 GB, por lo que los pesos caben en GPUs de consumo con 6-8 GB de VRAM en precision original, aunque el consumo real depende del vocoder y del batch.
- GPU recomendadas: no especificadas en la model card; por tamano, una RTX 3060/4070 o superior es suficiente para inferencia; A100/H100 solo necesarias para fine-tuning o alto throughput.
- Cabe en GPU de consumo: si, previsiblemente en GPUs con 6-8 GB o mas (no confirmado oficialmente).
- Opciones de despliegue: Coqui TTS (`TTS.api`), linea de comandos `tts`, uso directo con `Xtts`/`XttsConfig`, y Spaces de Hugging Face. No se documentan vLLM, llama.cpp ni Ollama (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Clonacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| XTTS-v2 (este repo) | no disponible | 17 | Zero-shot, ~6 s | Coqui Public Model License | Hugging Face (espejo no oficial) |
| Bark (Suno) | no disponible | Multilingue | Zero-shot aproximada | MIT | Hugging Face |
| Tortoise TTS | no disponible | Principalmente ingles | Zero-shot con referencias | Apache 2.0 | GitHub / Hugging Face |
| VALL-E (Microsoft) | no disponible | Principalmente ingles | Zero-shot, ~3 s | Solo investigacion | No publico |

Los datos de parametros y rendimiento de los modelos comparados no estan disponibles en la informacion proporcionada; la comparacion se limita a idiomas, tipo de clonacion y licencia.

## Limitaciones y advertencias

- Licencia Coqui Public Model License (CPML): impone restricciones al uso comercial; es imprescindible revisar sus terminos antes de desplegar en produccion.
- Este repositorio es una redistribucion no oficial (`w1z9/XTTS-v2`) con 0 descargas; no hay garantia de que los pesos coincidan exactamente con el original ni de mantenimiento.
- Riesgo de uso indebido: la clonacion de voz con 6 segundos facilita suplantacion de identidad y deepfakes; es necesario obtener consentimiento y aplicar marcas o deteccion.
- Sesgos: al no documentarse la composicion del dataset, no se pueden evaluar sesgos de acento, genero o idioma; la calidad puede variar entre los 17 idiomas.
- Riesgo de alucinacion acustica: artefactos, prosodia incorrecta o pronunciacion erronea en textos complejos, nombres propios o idiomas con menos datos.
- Limitaciones de contexto: la referencia de hablante es corta (~6 s); clips ruidosos o con varios hablantes degradan la clonacion.
- No se documentan cuantizaciones ni formatos alternativos (GGUF/ONNX) en este repo, lo que limita despliegues en CPU o edge.
- Fecha de creacion del repo (2026-12-07) y ausencia de actualizaciones: verificar vigencia frente al repositorio oficial de Coqui.

## Enlaces

- Repositorio Hugging Face (espejo): https://huggingface.co/w1z9/XTTS-v2
- Codigo base Coqui TTS: https://github.com/coqui-ai/TTS
- Documentacion: https://tts.readthedocs.io/en/latest/
- Documentacion de fine-tuning XTTS: https://tts.readthedocs.io/en/latest/models/xtts.html#training
- Licencia CPML: https://coqui.ai/cpml
- Blog sobre CPML: https://coqui.ai/blog/tts/cpml
- Demo Space XTTS: https://huggingface.co/spaces/coqui/xtts
- Demo voice chat con Mistral/Zephyr: https://huggingface.co/spaces/coqui/voice-chat-with-mistral
- Discusiones: https://github.com/coqui-ai/TTS/discussions
- Discord: https://discord.gg/5eXr5seRrv
- Coqui Studio: https://coqui.ai/
- Coqui API: https://docs.coqui.ai/docs
