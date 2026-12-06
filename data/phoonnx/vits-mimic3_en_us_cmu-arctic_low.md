# Phoonnx/vits-mimic3_en_US_cmu-arctic_low

## Resumen

vits-mimic3_en_US_cmu-arctic_low es un modelo de síntesis de voz (text-to-speech) basado en la arquitectura VITS, desarrollado originalmente por Mycroft AI para su motor Mimic 3 y empaquetado por Phoonnx en formato ONNX para su librería de inferencia TTS. El modelo convierte texto en inglés estadounidense, representado como fonemas IPA mediante el fonemizador gruut, en audio sintetizado. Su identificador "low" hace referencia a una variante de calidad reducida dentro del catálogo de voces de Mimic 3, pensada para entornos con recursos limitados.

El modelo se distribuye como un artefacto ONNX de aproximadamente 0,1 GB, lo que lo sitúa en la categoría de TTS ligero apto para ejecución en CPU y dispositivos de bajos recursos. No se trata de un modelo de lenguaje generativo ni de un transformer de gran escala, sino de un sistema acústico-neural específico para una única voz y un único idioma (en-US), integrado en el ecosistema OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.

Su relevancia actual radica en la disponibilidad de un motor TTS open source, con licencia CC-BY-SA-4.0, que puede desplegarse localmente sin dependencias de servicios en la nube, lo que resulta útil para asistentes de voz, sistemas embebidos y aplicaciones de accesibilidad que requieren privacidad y funcionamiento offline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variational inference text-to-speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no aplica ventana de contexto) |
| Tipos de cuantizacion | no disponible (se distribuye como ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | inglés estadounidense (en-US) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | ONNX |
| Tamano del repositorio | 0,1 GB |
| Entrada de texto | fonemas gruut, alfabeto IPA |
| Pipeline | text-to-speech |
| Libreria | phoonnx |

## Arquitectura y entrenamiento

VITS es una arquitectura de síntesis de voz de extremo a extremo que combina un codificador de texto, un prior variacional, un decodificador generativo basado en flujos normalizadores y un discriminador adversarial entrenado de forma conjunta. El modelo aprende a mapear secuencias de fonemas a formas de onda mediante inferencia variacional y entrenamiento adversarial, lo que permite generar audio de forma directa sin un vocoder separado en la etapa de inferencia.

En este caso, el modelo procede del catálogo de voces de Mycroft AI (mimic3-voices), concretamente de la voz `en_US/cmu-arctic_low`, construida a partir del corpus CMU Arctic. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron técnicas de RLHF o ajuste fino adicional. La innovación destacable es el empaquetado en ONNX para la librería phoonnx, que permite inferencia portable en Python y en el asistente OVOS, con normalización de texto delegada a scriptconv y fonemización mediante gruut.

## Capacidades

- Síntesis de voz a partir de texto en inglés estadounidense (en-US).
- Conversión de texto a fonemas IPA mediante el fonemizador gruut integrado en scriptconv.
- Generación de audio en formato WAV mediante la API `synthesize_wav` de phoonnx.
- Integración con el ecosistema OVOS a través del plugin `ovos-tts-plugin-phoonnx`.
- Ejecución local en formato ONNX, sin dependencia de servicios en la nube.
- Voz única y predefinida (no permite selección de hablante ni clonación).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multimodales (visión, audio de entrada).

## Casos de uso

- Asistentes de voz locales: el modelo puede integrarse en OVOS para sintetizar respuestas habladas en inglés sin enviar texto a servidores externos, preservando la privacidad del usuario.
- Sistemas embebidos y dispositivos de bajos recursos: al distribuirse como ONNX de 0,1 GB y variante "low", es adecuado para Raspberry Pi u otros dispositivos con CPU limitada donde un TTS en la nube no es viable.
- Accesibilidad: lectura en voz alta de contenido textual para personas con discapacidad visual, ejecutándose de forma offline en el dispositivo del usuario.
- Notificaciones y avisos automatizados: generación de mensajes de voz pregrabados dinámicamente en aplicaciones de domótica o sistemas de alerta.
- Pruebas y prototipado de pipelines TTS: sirve como voz de referencia ligera para validar integraciones con phoonnx y scriptconv antes de adoptar voces de mayor calidad.
- Educación y aprendizaje de idiomas: reproducción de pronunciación en inglés estadounidense a partir de texto, con fonemización IPA subyacente que facilita el control de la pronunciación.
- Automatización de contenidos de audio: generación por lotes de locuciones cortas para vídeos, podcasts o audiolibros en inglés donde la latencia y el coste importan más que la naturalidad máxima.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un modelo ONNX de 0,1 GB, es probable que opere en CPU sin GPU dedicada, pero no se documentan cifras oficiales.
- GPU recomendadas: no disponible; no se especifican requisitos de GPU en la información proporcionada.
- Cabe en GPU consumer: no disponible; por tamaño (0,1 GB) es plausible que quepa en cualquier GPU consumer, pero no se confirma en la documentación.
- Opciones de despliegue: phoonnx (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS, y ejecución mediante ONNX Runtime. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Tamano | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| vits-mimic3_en_US_cmu-arctic_low (este) | VITS | en-US | 0,1 GB | CC-BY-SA-4.0 | ONNX | Hugging Face / phoonnx |
| Otras voces Mimic 3 (p. ej. variantes "high") | VITS | en-US y otros | no disponible | CC-BY-SA-4.0 (upstream) | ONNX | Hugging Face / phoonnx |
| Piper TTS (voces en_US) | VITS | en-US | del orden de decenas de MB | MIT (mayoritariamente) | ONNX | Hugging Face / rhasspy |
| Coqui TTS (modelos VITS) | VITS | varios | variable | MPL-2.0 / otras | PyTorch / ONNX | GitHub / Hugging Face |

No se dispone de datos de rendimiento comparativo (MOS, latencia) en la información proporcionada para establecer una comparación cuantitativa con estas alternativas.

## Limitaciones y advertencias

- Modelo restringido a una única voz y un único idioma (en-US); no admite multilingüismo ni cambio de hablante.
- La variante "low" implica una calidad de audio inferior a las variantes de mayor calidad del catálogo Mimic 3; no se documenta el MOS.
- Riesgo de pronunciación incorrecta en palabras fuera del dominio del corpus CMU Arctic, siglas, números o nombres propios, dependiente de la normalización de scriptconv y gruut.
- No se documentan sesgos específicos, pero al entrenarse sobre un corpus acotado puede presentar limitaciones de cobertura fonética y prosódica.
- Licencia CC-BY-SA-4.0: permite uso comercial, pero exige atribución y que las obras derivadas se distribuyan bajo la misma licencia (share-alike), lo que puede condicionar la integración en productos propietarios.
- No apto para tareas de razonamiento, generación de texto, código o agentes; es exclusivamente un modelo TTS.
- La información sobre parámetros, cuantizaciones y rendimiento no está disponible, lo que dificulta la planificación de capacidad en producción.
- Dependencia del ecosistema phoonnx/scriptconv y del extra `scriptconv[gruut]` para el front-end de texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-mimic3_en_US_cmu-arctic_low
- Repositorio upstream (MycroftAI/mimic3-voices, voz en_US/cmu-arctic_low): https://github.com/MycroftAI/mimic3-voices/tree/master/voices/en_US/cmu-arctic_low
- Librería phoonnx: https://github.com/TigreGotico/phoonnx
- Librería scriptconv: https://github.com/TigreGotico/scriptconv
- Colección VITS de Phoonnx en Hugging Face: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
- Paper de VITS (referencia de arquitectura): https://arxiv.org/abs/2106.06103
