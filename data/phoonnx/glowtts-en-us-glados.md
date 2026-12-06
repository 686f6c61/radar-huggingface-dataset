# Phoonnx/glowtts-en-us-glados

## Resumen

GlowTTS en-US GLaDOS es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura Glow-TTS, desarrollado originalmente por Rhasspy dentro del proyecto Larynx y empaquetado posteriormente por Phoonnx para su uso con la libreria ONNX phoonnx. El modelo convierte texto en ingles estadounidense, representado como fonemas IPA mediante el fonemizador gruut, en un espectrograma que despues es convertido a audio por el vocoder HiFi-GAN multi-VCTK small. Su nombre hace referencia a la voz sintetica de GLaDOS, el personaje de Portal, que es la identidad vocal que reproduce.

La relevancia de este modelo es practica: se distribuye en formato ONNX (repo de aproximadamente 0,1 GB) y esta integrado en el ecosistema OVOS mediante el plugin `ovos-tts-plugin-phoonnx`, lo que permite desplegar sintesis de voz local sin dependencias de servicios en la nube. Es un modelo de un solo idioma (en-US), sin parametros publicados y sin datos de entrenamiento detallados en la model card.

Se trata de un modelo antiguo en cuanto a su origen (Larynx v1.0) reempaquetado en 2026, con muy poca traccion en Hugging Face (83 descargas, 0 likes) y sin licencia registrada, lo que limita seriamente su uso comercial sin verificacion previa del upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Glow-TTS (normalizing flow, text-to-spectrogram) + vocoder HiFi-GAN multi-VCTK small |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica a TTS; entrada por frase) |
| Tipos de cuantizacion | no disponible (pesos en ONNX) |
| Idiomas soportados | en-US (ingles estadounidense) |
| Licencia | other (sin licencia registrada; consultar upstream) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

Glow-TTS es un modelo de sintesis neuronal basado en normalizing flows que aprende una correspondencia monotona entre fonemas y fotogramas de espectrograma mediante alineamiento dinamico, sin necesidad de un modelo de atencion autorregresivo. La entrada de texto se procesa como fonemas IPA generados por gruut; la salida es un espectrograma mel que el vocoder HiFi-GAN multi-VCTK small convierte en forma de onda de audio. El modelo se distribuye como grafo ONNX para inferencia.

No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset, ni sobre si se aplicaron tecnicas de RLHF o ajuste fino adicional. La model card unicamente indica que procede del release v1.0 de Larynx (`en-us_glados-glow_tts.tar.gz`) y que el autor original es Rhasspy. No se documentan innovaciones tecnicas adicionales mas alla de las propias de Glow-TTS.

## Capacidades

- Sintesis de voz a partir de texto en ingles estadounidense (en-US).
- Conversion de texto a fonemas IPA mediante el fonemizador gruut integrado en scriptconv.
- Generacion de espectrogramas mel y sintesis de audio final mediante vocoder HiFi-GAN.
- Reproduccion de una identidad vocal concreta (GLaDOS).
- Integracion con OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- Uso local sin servicios en la nube, gracias al formato ONNX.
- No soporta tool calling, agentes, vision, audio de entrada ni razonamiento multi-paso: es exclusivamente un modelo TTS.

## Casos de uso

- Asistentes de voz locales en OVOS: el modelo se selecciona en `mycroft.conf` mediante el plugin `ovos-tts-plugin-phoonnx` y sintetiza respuestas del asistente en ingles sin conexion a internet.
- Prototipado de interfaces de voz: al ejecutarse sobre ONNX y ocupar un repo de 0,1 GB, permite iterar rapidamente en demos de TTS en entornos con recursos limitados.
- Personajes y mods de videojuegos: la voz GLaDOS es adecuada para contenido fan o narrativo donde se busque esa identidad vocal concreta.
- Generacion de locuciones para videos y podcasts en ingles: sintesis por frase con salida WAV mediante `synthesize_wav`.
- Accesibilidad: lectura en voz alta de contenido en ingles en aplicaciones de escritorio o embebidas que no pueden depender de APIs externas.
- Pruebas de pipelines TTS: sirve como referencia para validar integraciones con phoonnx y scriptconv antes de sustituir por otras voces del ecosistema Larynx.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; por el tamano del repo (0,1 GB) es probable que quepa en GPUs consumer, pero no hay datos oficiales.
- GPU recomendadas: no disponible.
- Cabe en GPU consumer: previsiblemente si, dado el tamano reducido del modelo, aunque no se confirma en la documentacion.
- Opciones de despliegue: phoonnx (Python), plugin OVOS `ovos-tts-plugin-phoonnx`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplican a TTS).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| GlowTTS en-US GLaDOS (este) | Glow-TTS + HiFi-GAN | en-US | ONNX | other (sin registrar) | Voz GLaDOS, empaquetado para phoonnx |
| Otras voces Larynx v1.0 (Rhasspy) | Glow-TTS + HiFi-GAN | en-US y otros | ONNX | segun upstream | Misma base tecnica, distintas identidades vocales |
| Piper (Rhasspy) | VITS | multiidioma | ONNX | MIT (segun proyecto) | Sucesor practico de Larynx, mas voces y mantenimiento |

La comparacion cuantitativa de parametros y rendimiento no esta disponible para este modelo ni se ha proporcionado para las alternativas.

## Limitaciones y advertencias

- Solo soporta ingles estadounidense; no es multilingue.
- No hay licencia registrada ("other"): es imprescindible verificar la licencia del release upstream de Larynx antes de cualquier uso comercial.
- No se documentan sesgos especificos, pero al ser una voz sintetica de personaje no representa una diversidad de hablantes.
- Riesgo de alucinacion no aplica en el sentido de LLM, pero si puede producir pronunciaciones incorrectas en palabras fuera del dominio o nombres propios.
- Modelo con muy poca adopcion (83 descargas) y sin mantenimiento aparente del autor original; el empaquetado es de 2026 pero el modelo subyacente es de Larynx v1.0.
- Depende de gruut para la fonemizacion; errores en el front-end de texto afectan directamente a la calidad del audio.
- No apto para tareas de razonamiento, codigo, vision ni agentes.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/glowtts-en-us-glados
- Upstream (Larynx v1.0): https://github.com/rhasspy/larynx/releases/download/v1.0/en-us_glados-glow_tts.tar.gz
- Vocoder: https://huggingface.co/Phoonnx/hifigan-multi-vctk-small
- Coleccion Glow-TTS de Phoonnx: https://huggingface.co/collections/Phoonnx/glow-tts-6af8ea830386ac5f126ba7e3
- phoonnx: https://github.com/TigreGotico/phoonnx
- scriptconv: https://github.com/TigreGotico/scriptconv
