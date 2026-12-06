# Phoonnx/glowtts-en_us-cmu_ksp

## Resumen

GlowTTS-en_us-cmu_ksp es un modelo de síntesis de voz (text-to-speech) basado en la arquitectura Glow-TTS, desarrollado originalmente por Rhasspy dentro del proyecto Larynx y reempaquetado por Phoonnx en formato ONNX para su uso con la librería `phoonnx`. El modelo genera espectrogramas mel a partir de fonemas IPA en inglés estadounidense, que posteriormente son convertidos a audio por el vocoder HiFi-GAN multi-VCTK small. Está pensado para síntesis de voz local y ligera, sin dependencia de servicios en la nube.

El modelo forma parte de la colección de voces Glow-TTS de Phoonnx, una iniciativa que busca preservar y distribuir voces TTS de código abierto en un formato portable (ONNX) compatible con entornos embebidos y asistentes de voz como OVOS/Mycroft. Su tamaño de repositorio es de aproximadamente 0,1 GB, lo que lo sitúa en la categoría de modelos muy ligeros, adecuados para ejecución en CPU o dispositivos con recursos limitados.

La relevancia actual del modelo reside en su integración con el ecosistema phoonnx y OVOS: permite añadir una voz en inglés estadounidense a asistentes de voz autoalojados con un consumo de recursos mínimo. No obstante, se trata de un modelo heredado (Larynx v1.0) sin licencia registrada explícitamente, lo que exige verificar los términos upstream antes de cualquier uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Glow-TTS (normalizing flow acoplado a un encoder Transformer) + vocoder HiFi-GAN multi-VCTK small |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (síntesis por frase, sin ventana de contexto definida) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | en-US (inglés estadounidense) |
| Licencia | other (sin licencia registrada; verificar upstream) |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas gruut en alfabeto IPA |
| Vocoder asociado | hifigan-multi-vctk-small |
| Tamano del repositorio | ~0,1 GB |
| Libreria | phoonnx |

## Arquitectura y entrenamiento

Glow-TTS es un modelo de síntesis de voz no autorregresivo que combina un encoder Transformer con un normalizing flow (Glow) para modelar la alineación entre fonemas y frames de espectrograma mel de forma monotónica, sin necesidad de un aligner externo ni de atención autorregresiva. Esta arquitectura permite una inferencia paralela y por tanto una latencia baja en comparación con modelos autoregresivos como Tacotron 2. El modelo produce espectrogramas mel que se convierten en audio mediante el vocoder HiFi-GAN multi-VCTK small, descargado automáticamente por phoonnx junto con la voz.

El modelo original procede de la release v1.0 de Rhasspy Larynx (`en-us_cmu_ksp-glow_tts.tar.gz`). La voz `cmu_ksp` se corresponde con un hablante del corpus CMU Arctic (KSP), un conjunto de datos de voz en inglés estadounidense ampliamente utilizado en investigación TTS. No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o ajuste fino preferencial, ya que la model card no los documenta. La innovación principal del empaquetado de Phoonnx es la conversión a ONNX y la integración del front-end de fonemización gruut, que normaliza el texto y lo convierte a fonemas IPA antes de la inferencia.

## Capacidades

- Síntesis de voz (text-to-speech) en inglés estadounidense a partir de texto plano.
- Conversión de texto a fonemas IPA mediante el fonemizador gruut integrado en scriptconv.
- Generación de espectrogramas mel y conversión a audio WAV mediante el vocoder HiFi-GAN.
- Ejecución local en CPU mediante ONNX Runtime, sin dependencia de servicios externos.
- Integración como plugin de TTS en OVOS/Mycroft (`ovos-tts-plugin-phoonnx`).
- No soporta tool calling, function calling ni razonamiento multi-paso (no es un modelo de lenguaje).
- No soporta visión, audio de entrada ni modo de razonamiento explícito.
- Capacidad multilingüe limitada exclusivamente al inglés estadounidense.

## Casos de uso

- Asistentes de voz autoalojados: integración en OVOS/Mycroft mediante `ovos-tts-plugin-phoonnx` para dotar al asistente de una voz en inglés estadounidense sin enviar texto a servicios en la nube, lo que preserva la privacidad del usuario.
- Síntesis en dispositivos embebidos: al distribuirse en ONNX y ocupar ~0,1 GB, puede ejecutarse en Raspberry Pi u otros SBC con CPU, ideal para altavoces inteligentes de bajo consumo.
- Generación de audiolibros o contenido narrado: el modelo convierte texto largo en audio por frases sucesivas, adecuado para narración en inglés con una voz consistente.
- Sistemas de accesibilidad: lectura en voz alta de contenido textual para personas con discapacidad visual en aplicaciones de escritorio o web que requieran TTS local.
- Pruebas y desarrollo de pipelines TTS: sirve como voz de referencia ligera para validar integraciones de phoonnx, scriptconv o comparar con otras voces de la colección Glow-TTS.
- Prototipado de interfaces conversacionales: permite generar respuestas de voz en inglés en demos y entornos de desarrollo sin coste de API ni latencia de red.
- Avisos y notificaciones por voz: generación dinámica de mensajes hablados en sistemas de domótica o monitorización, donde la baja latencia y el funcionamiento offline son críticos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño del repositorio (~0,1 GB) se estima un consumo de memoria en el rango de cientos de MB, ejecutable en CPU sin GPU dedicada.
- GPU recomendadas: no requiere GPU; cualquier GPU compatible con ONNX Runtime (CUDA o ROCm) puede acelerar la inferencia, pero no es necesaria.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer e incluso en CPU y SBC (Raspberry Pi, etc.).
- Opciones de despliegue: ONNX Runtime a través de la librería `phoonnx` (Python) y el plugin `ovos-tts-plugin-phoonnx` para OVOS/Mycroft.
- Latencia y throughput estimados: no disponibles en la información proporcionada; al ser un modelo no autorregresivo con inferencia paralela, se espera una latencia baja por frase, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Formato | Licencia | Contexto/uso |
|---|---|---|---|---|---|
| glowtts-en_us-cmu_ksp (este) | Glow-TTS + HiFi-GAN | en-US | ONNX | other (sin registrar) | TTS local ligero, integración phoonnx/OVOS |
| Otras voces de la colección Glow-TTS de Phoonnx | Glow-TTS + HiFi-GAN | varios (según voz) | ONNX | variable | Misma arquitectura y ecosistema, distinta voz/hablante |
| Piper (rhasspy/piper) | VITS | multilingüe | ONNX | MIT (mayoritariamente) | TTS local ligero, sucesor del ecosistema Larynx |
| Coqui TTS (modelos VITS/Tacotron) | VITS / Tacotron 2 | multilingüe | varios | MPL 2.0 / variable | TTS de referencia en investigación, mayor peso |

No se dispone de datos de benchmarks comparativos en la información proporcionada para cuantificar diferencias de calidad (MOS, WER) frente a estas alternativas.

## Limitaciones y advertencias

- Licencia no registrada: la model card indica explícitamente que no hay licencia registrada y recomienda verificar la release upstream antes de su uso. El uso comercial no está garantizado sin comprobación previa.
- Modelo heredado: procede de Larynx v1.0, un proyecto que ya no recibe mantenimiento activo, lo que puede implicar falta de soporte y posibles incompatibilidades futuras.
- Idioma único: solo admite inglés estadounidense; no es adecuado para síntesis multilingüe.
- Dependencia de fonemización: requiere el fonemizador gruut y el front-end scriptconv; errores en la normalización del texto o en la fonemización degradan la calidad del audio.
- Calidad de voz limitada: al usar una voz del corpus CMU Arctic y un vocoder small, la naturalidad y expresividad son inferiores a las de modelos TTS neuronales modernos de mayor tamaño.
- Sin control de prosodia avanzado: no se documentan capacidades de control de emoción, velocidad o estilo más allá de lo que permita el pipeline.
- Riesgo de pronunciación incorrecta en palabras fuera del dominio: nombres propios, siglas o términos técnicos pueden fonemizarse de forma errónea.
- Sin datos de benchmarks: no hay métricas publicadas de calidad (MOS) ni de rendimiento que permitan evaluar su idoneidad frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/glowtts-en_us-cmu_ksp
- Release upstream (Larynx v1.0): https://github.com/rhasspy/larynx/releases/download/v1.0/en-us_cmu_ksp-glow_tts.tar.gz
- Librería phoonnx: https://github.com/TigreGotico/phoonnx
- Librería scriptconv: https://github.com/TigreGotico/scriptconv
- Vocoder HiFi-GAN multi-VCTK small: https://huggingface.co/Phoonnx/hifigan-multi-vctk-small
- Colección Glow-TTS de Phoonnx: https://huggingface.co/collections/Phoonnx/glow-tts-6af8ea830386ac5f126ba7e3
