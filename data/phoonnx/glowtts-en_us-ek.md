# Phoonnx/glowtts-en_us-ek

## Resumen

GlowTTS en_us_ek es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura Glow-TTS, desarrollado originalmente por Rhasspy dentro del proyecto Larynx y empaquetado por Phoonnx para su uso con la libreria ONNX homonima. El modelo convierte texto en ingles estadounidense, previamente normalizado y fonemizado con gruut en alfabeto IPA, en un espectrograma que posteriormente es transformado en audio por el vocoder HiFi-GAN multi-VCTK small.

El modelo resuelve el problema de la sintesis de voz local y offline: al distribuirse en formato ONNX, puede ejecutarse en CPU sin dependencias de frameworks de deep learning pesados, lo que lo hace adecuado para asistentes de voz embebidos, domotica y sistemas con recursos limitados. Es relevante en el ecosistema OVOS (Open Voice OS) y Mycroft, donde se integra mediante el plugin `ovos-tts-plugin-phoonnx`.

Se trata de un modelo compacto (el repositorio ocupa aproximadamente 0,1 GB) orientado a una unica voz y un unico idioma (en-US). No es un modelo de lenguaje generativo ni un sistema multimodal: su alcance se limita estrictamente a la sintesis de habla a partir de fonemas. La licencia no esta registrada en el repositorio, lo que constituye una advertencia importante para su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Glow-TTS (normalizing flow con alineamiento monotono) + vocoder HiFi-GAN |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada por frase) |
| Tipos de cuantizacion | no disponible (pesos ONNX; el formato ya es de inferencia optimizada) |
| Idiomas soportados | ingles estadounidense (en-US) |
| Licencia | other (sin licencia registrada; consultar el release upstream de Larynx v1.0) |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas gruut en alfabeto IPA |
| Vocoder | hifigan-multi-vctk-small |
| Tamano del repositorio | ~0,1 GB |
| Libreria de inferencia | phoonnx |

## Arquitectura y entrenamiento

Glow-TTS es un modelo de sintesis de voz basado en normalizing flows que modela directamente la distribucion del espectrograma mel condicionada al texto, evitando el uso de un modulo de atencion autoregresivo. Emplea un alineamiento monotono explicito (monotonic alignment search) que aprende a alinear los fonemas de entrada con los frames del espectrograma sin necesidad de alineamientos externos. Esta arquitectura permite una sintesis paralela y por tanto una inferencia significativamente mas rapida que los modelos autoregresivos como Tacotron 2.

El modelo original fue entrenado por Rhasspy como parte de Larynx v1.0, un proyecto de sintesis de voz offline orientado a asistentes de voz. La model card no proporciona informacion sobre el numero de tokens, la composicion del dataset de entrenamiento ni si se aplicaron tecnicas de RLHF o ajuste fino preferencial, por lo que estos datos deben considerarse no disponibles. La innovacion tecnica destacable en el contexto de este empaquetado es la conversion a ONNX y la integracion con la cadena de procesamiento de texto de phoonnx y scriptconv, que normaliza el texto y lo convierte a fonemas gruut antes de la sintesis.

## Capacidades

- Sintesis de voz a partir de texto en ingles estadounidense (en-US), con salida en formato WAV.
- Generacion de espectrogramas mel que son convertidos a audio por el vocoder HiFi-GAN multi-VCTK small.
- Fonemizacion mediante gruut (`GruutPhonemizer`) integrada en el pipeline de phoonnx.
- Inferencia en formato ONNX, ejecutable en CPU sin GPU dedicada.
- Integracion con OVOS mediante el plugin `ovos-tts-plugin-phoonnx` y configuracion en `mycroft.conf`.
- Una unica voz disponible: `larynx/en-us-ek-glow_tts`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision, audio de entrada ni modo thinking: es exclusivamente un modelo TTS.
- No soporta otros idiomas ni variantes regionales distintas de en-US.

## Casos de uso

- Asistentes de voz embebidos: el modelo puede integrarse en dispositivos con recursos limitados (Raspberry Pi, routers, altavoces inteligentes) gracias a su formato ONNX y su reducido tamano (~0,1 GB), sintetizando respuestas del asistente en tiempo real sin conexion a internet.
- Domotica y OVOS: mediante el plugin `ovos-tts-plugin-phoonnx`, el modelo proporciona respuestas habladas en ingles a comandos de voz en un sistema de hogar digital, configurandose con una unica linea en `mycroft.conf`.
- Lectura de notificaciones y alertas: el modelo puede convertir mensajes cortos del sistema (recordatorios, estado de sensores, correos resumidos) en audio para aplicaciones de accesibilidad o paneles informativos.
- Prototipado rapido de interfaces de voz: los desarrolladores pueden instalar el paquete con `pip install --pre phoonnx "scriptconv[gruut]"` y generar audio de prueba en pocos minutos, lo que facilita la validacion de flujos conversacionales antes de invertir en modelos TTS de mayor calidad.
- Generacion de audio para pruebas automatizadas: en pipelines de CI/CD de aplicaciones de voz, el modelo puede sintetizar utterances de prueba de forma determinista y local, sin depender de servicios en la nube ni de claves de API.
- Sistemas de anuncios publicos o kioscos offline: en entornos sin conectividad (aeropuertos, fabricas, estaciones remotas), el modelo puede generar anuncios hablados en ingles a partir de texto dinamico, con latencia baja gracias a la sintesis paralela de Glow-TTS.
- Educacion y aprendizaje de idiomas: el modelo puede generar pronunciaciones de frases en ingles estadounidense para materiales de practica, aunque su calidad esta limitada por el vocoder small y la ausencia de control de prosodia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ejecutarse en formato ONNX sobre CPU, no requiere VRAM dedicada.
- GPU recomendadas: no disponibles; el modelo esta disenado para inferencia en CPU y no documenta aceleracion por GPU.
- Cabe en GPU consumer: si, aunque no es su modo de despliegue previsto; cualquier GPU con soporte ONNX Runtime podria ejecutarlo, pero no se documentan requisitos minimos.
- Opciones de despliegue: phoonnx (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS/Mycroft, y ONNX Runtime de forma directa.
- Latencia y throughput estimados: no disponibles. La arquitectura Glow-TTS permite sintesis paralela, lo que en teoria reduce la latencia frente a modelos autoregresivos, pero no se proporcionan cifras concretas.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Formato | Licencia | Contexto / voz |
|---|---|---|---|---|---|
| GlowTTS en_us_ek (este modelo) | Glow-TTS + HiFi-GAN small | en-US | ONNX | other (sin registrar) | 1 voz, offline |
| Piper (rhasspy) | VITS | Multiples | ONNX | MIT (segun proyecto) | Multiples voces, offline |
| Coqui TTS (XTTS) | GPT condicionado + decoder | Multiples | PyTorch | Coqui Public Model License | Clonacion de voz, multilingue |
| Tacotron 2 + WaveGlow | Autoregresivo + flow | Principalmente en | PyTorch | Varía | 1 voz, sintesis secuencial |

La comparacion con Piper es la mas directa: ambos son modelos ONNX offline del ecosistema Rhasspy, pero Piper emplea VITS (arquitectura mas moderna que integra vocoder y modelo acustico) y suele ofrecer mejor calidad con un catalogo de voces mas amplio. Coqui XTTS ofrece clonacion de voz y multilingueismo, pero con mayores requisitos de recursos y una licencia restrictiva para uso comercial. Tacotron 2 es el predecesor conceptual de Glow-TTS y presenta sintesis secuencial, por lo que es mas lento. No se dispone de datos de benchmarks comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia no registrada: la model card indica explicitamente que no hay licencia registrada y recomienda consultar el release upstream de Larynx v1.0 antes de cualquier uso. Esto implica un riesgo legal para uso comercial o redistribucion.
- Un solo idioma y una sola voz: solo en-US con la voz `larynx/en-us-ek-glow_tts`; no hay soporte multilingue ni seleccion de hablante.
- Calidad limitada por el vocoder: el vocoder HiFi-GAN multi-VCTK small prioriza eficiencia sobre fidelidad, por lo que la calidad de audio puede ser inferior a la de modelos mas grandes.
- Sin control de prosodia: no se documentan parametros para ajustar velocidad, tono, emocion o pausas mas alla de la puntuacion del texto.
- Dependencia de fonemizacion externa: la calidad de la sintesis depende de la normalizacion de texto y la fonemizacion de gruut; errores en esa etapa degradan directamente el audio.
- Riesgo de alucinacion acustica: como todo modelo TTS, puede producir artefactos o pronunciaciones incorrectas en palabras fuera de dominio, siglas o nombres propios.
- Sesgos: no se documentan sesgos especificos, pero al entrenarse con una voz concreta puede presentar limitaciones de naturalidad en registros formales o tecnicos.
- Sin datos de entrenamiento publicados: se desconoce la composicion del dataset, lo que dificulta evaluar coberturas y sesgos.
- Repositorio con muy baja adopcion (87 descargas, 0 likes): no hay evidencia de comunidad ni de mantenimiento activo mas alla de la actualizacion de noviembre de 2026.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/glowtts-en_us-ek
- Release upstream de Larynx v1.0: https://github.com/rhasspy/larynx/releases/download/v1.0/en-us_ek-glow_tts.tar.gz
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion Glow-TTS de Phoonnx: https://huggingface.co/collections/Phoonnx/glow-tts-6af8ea830386ac5f126ba7e3
- Vocoder HiFi-GAN multi-VCTK small: https://huggingface.co/Phoonnx/hifigan-multi-vctk-small
