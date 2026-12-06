# Phoonnx/glowtts-en_us-cmu_lnh

## Resumen

GlowTTS-en_us-cmu_lnh es un modelo de síntesis de voz (text-to-speech) basado en la arquitectura Glow-TTS, desarrollado originalmente por Rhasspy dentro del proyecto Larynx y empaquetado en formato ONNX por Phoonnx para su uso con la librería de inferencia phoonnx. El modelo convierte fonemas IPA del inglés estadounidense en espectrogramas mel, que posteriormente son transformados en audio por el vocoder HiFi-GAN multi-VCTK small. Se trata de una voz concreta (identificador `larynx/en-us-cmu_lnh-glow_tts`) dentro del catálogo de voces que Phoonnx distribuye para el ecosistema OVOS.

El modelo resuelve el problema de la síntesis de voz local y ligera: al estar exportado a ONNX y ocupar apenas 0,1 GB en el repositorio, puede ejecutarse en CPU sin necesidad de GPU, lo que lo hace adecuado para asistentes de voz embebidos, domótica y aplicaciones de escritorio. Su relevancia actual radica en su integración con el stack de OpenVoiceOS (OVOS) mediante el plugin `ovos-tts-plugin-phoonnx`, que permite seleccionar la voz desde la configuración de Mycroft.

No se dispone de información sobre el número de parámetros, la longitud de contexto ni el volumen de datos de entrenamiento en la documentación proporcionada. La ficha se limita a los datos verificables de la model card y del repositorio de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Glow-TTS (normalizing flow, text-to-spectrogram) + vocoder HiFi-GAN multi-VCTK small |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS; entrada por frase) |
| Tipos de cuantizacion | no disponible (pesos en ONNX) |
| Idiomas soportados | en-US (ingles estadounidense) |
| Licencia | other (sin licencia registrada; consultar upstream) |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas gruut en alfabeto IPA |
| Vocoder | hifigan-multi-vctk-small |
| Tamano del repositorio | 0,1 GB |
| Libreria de inferencia | phoonnx |

## Arquitectura y entrenamiento

Glow-TTS es un modelo generativo basado en normalizing flows que aprende una correspondencia biyectiva entre fonemas y espectrogramas mel, sin necesidad de alineamientos externos durante el entrenamiento (utiliza monotonic alignment search). El modelo produce espectrogramas que el vocoder HiFi-GAN multi-VCTK small convierte en forma de onda de audio. Esta separación en dos etapas (TTS acústico + vocoder) es habitual en los sistemas Larynx de Rhasspy.

El modelo original fue entrenado por Rhasspy y publicado en su release v1.0 de Larynx. No se dispone de información sobre el número de tokens, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO (no aplicables habitualmente en TTS). La innovación principal del empaquetado de Phoonnx es la exportación a ONNX y la integración con la librería scriptconv para la normalización de texto y la fonemización mediante GruutPhonemizer.

## Capacidades

- Síntesis de voz a partir de texto en inglés estadounidense (en-US).
- Conversión de texto a fonemas IPA mediante el fonemizador gruut de scriptconv.
- Generación de espectrogramas mel y síntesis de audio WAV a través del vocoder HiFi-GAN.
- Ejecución local en CPU mediante ONNX Runtime (sin dependencia de GPU).
- Integración con OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- Selección de voz configurable en `mycroft.conf`.
- No soporta tool calling, agentes, razonamiento multi-paso, visión ni audio de entrada.
- Capacidad monolingüe: únicamente en-US.

## Casos de uso

- Asistentes de voz para domótica: el modelo puede sintetizar respuestas cortas en un asistente OVOS local, ejecutándose en CPU en dispositivos de bajo consumo como una Raspberry Pi, sin enviar texto a servicios en la nube.
- Lectura de notificaciones y alertas: integrado en un sistema de escritorio o servidor, convierte mensajes de texto en audio WAV para alertas de monitorización, correo o mensajería.
- Sistemas de accesibilidad: lectura en voz alta de contenido textual para usuarios con discapacidad visual en aplicaciones de escritorio, gracias a su bajo coste computacional y su naturaleza offline.
- Pruebas automatizadas de pipelines de voz: sirve como voz de referencia determinista en tests de integración de sistemas TTS, al ser un modelo pequeño y con salida reproducible.
- Prototipado de interfaces conversacionales: permite validar flujos de diálogo con síntesis de voz realista antes de invertir en modelos TTS de mayor tamaño o voces comerciales.
- Educación e investigación en TTS: al ser un modelo Glow-TTS exportado a ONNX con vocoder separado, resulta útil para estudiar el funcionamiento de normalizing flows en síntesis de voz y para experimentar con el front-end de fonemización gruut.
- Síntesis por lotes de audiolibros o avisos: generación offline de ficheros WAV a partir de textos largos divididos en frases, sin coste por llamada de API.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo está pensado para ejecución en CPU mediante ONNX Runtime.
- GPU recomendadas: no necesarias; cualquier GPU compatible con ONNX Runtime puede acelerar la inferencia, pero no se documenta ningún requisito específico.
- Cabe en GPU de consumo: sí, aunque su diseño prioriza CPU; el repositorio completo ocupa 0,1 GB.
- Opciones de despliegue: phoonnx (Python), ONNX Runtime, plugin `ovos-tts-plugin-phoonnx` para OVOS/Mycroft. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a TTS).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Formato | Licencia | Contexto de uso |
|---|---|---|---|---|---|
| glowtts-en_us-cmu_lnh (este) | Glow-TTS + HiFi-GAN | en-US | ONNX | other (sin registrar) | TTS local en CPU, ecosistema OVOS |
| Otras voces Larynx de Rhasspy | Glow-TTS + vocoder | en-US y otros | ONNX/tar.gz | según release upstream | TTS local, misma familia |
| Piper (rhasspy) | VITS | multi-idioma | ONNX | MIT (habitual) | TTS local en CPU, sucesor de Larynx |
| Coqui TTS (XTTS) | VITS/autoregresivo | multi-idioma | PyTorch | MPL/CPML según versión | TTS de mayor calidad, requiere más recursos |

No se dispone de datos de benchmarks que permitan comparar el rendimiento objetivo de este modelo frente a las alternativas citadas; la comparativa se limita a arquitectura, formato y licencia.

## Limitaciones y advertencias

- Licencia no registrada: la model card indica explícitamente que no hay licencia registrada y recomienda consultar el release upstream antes de usarlo. Esto supone un riesgo para uso comercial.
- Modelo monolingüe: solo sintetiza inglés estadounidense (en-US); no admite otros idiomas.
- Entrada restringida a fonemas IPA: el texto debe pasar por el fonemizador gruut de scriptconv; un texto mal normalizado puede producir pronunciaciones incorrectas.
- Calidad dependiente del vocoder: la salida final depende de HiFi-GAN multi-VCTK small, un vocoder de tamaño reducido que puede limitar la naturalidad frente a vocoders de mayor capacidad.
- Sin datos de parámetros ni de entrenamiento: no es posible evaluar el coste computacional exacto ni la composición del dataset, lo que dificulta auditar sesgos.
- Riesgo de alucinación acústica: como todo modelo TTS, puede generar artefactos o pronunciaciones erróneas en palabras fuera de vocabulario o en siglas no normalizadas.
- Ecosistema limitado: su uso principal está atado a phoonnx y OVOS; fuera de ese stack requiere integrar manualmente ONNX Runtime y el front-end de fonemización.
- Sin soporte de streaming documentado: la API de ejemplo escribe un WAV completo, no se describe síntesis incremental.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/glowtts-en_us-cmu_lnh
- Release upstream de Larynx: https://github.com/rhasspy/larynx/releases/download/v1.0/en-us_cmu_lnh-glow_tts.tar.gz
- Librería phoonnx: https://github.com/TigreGotico/phoonnx
- Librería scriptconv: https://github.com/TigreGotico/scriptconv
- Colección Glow-TTS de Phoonnx: https://huggingface.co/collections/Phoonnx/glow-tts-6af8ea830386ac5f126ba7e3
- Vocoder HiFi-GAN multi-VCTK small: https://huggingface.co/Phoonnx/hifigan-multi-vctk-small
