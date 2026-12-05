# Phoonnx/fastpitch-coqui-ljspeech-speedyspeech

## Resumen

FastPitch es un modelo de síntesis de voz (text-to-speech) basado en la arquitectura FastPitch, desarrollado originalmente por Coqui a partir del checkpoint `tts_models--en--ljspeech--speedy-speech` de su toolkit TTS v0.6.1. Esta ficha corresponde al empaquetado ONNX realizado por Phoonnx para su librería de TTS basada en ONNX, lo que permite ejecutar el modelo sin depender del stack original de Coqui TTS.

El modelo transforma fonemas IPA (obtenidos mediante el fonemizador gruut) en un espectrograma mel, que posteriormente se convierte en audio mediante el vocoder Vocos mel de 22 kHz (BSC-LT/vocos-mel-22khz). Está entrenado sobre el corpus LJSpeech en inglés estadounidense (en-US), una única voz femenina de dominio público.

Su relevancia actual reside en que ofrece una alternativa ligera y empaquetada en ONNX para síntesis de voz en inglés dentro del ecosistema OVOS/phoonnx, con licencia Apache 2.0, lo que facilita su integración en asistentes de voz y aplicaciones embebidas sin las dependencias pesadas de PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastPitch (transformer no autorregresivo para síntesis de voz) + vocoder Vocos mel 22 kHz |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de lenguaje) |
| Tipos de cuantizacion | no disponible (formato ONNX) |
| Idiomas soportados | en-US (inglés estadounidense) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (empaquetado para phoonnx) |

## Arquitectura y entrenamiento

FastPitch es una arquitectura de síntesis de voz no autorregresiva basada en transformer que predice directamente un espectrograma mel a partir de una secuencia de fonemas, evitando la generación secuencial token a token típica de modelos autorregresivos como Tacotron 2. Esto permite una inferencia más rápida y paralela. El modelo original de Coqui fue entrenado sobre el corpus LJSpeech, que contiene aproximadamente 24 horas de audio de una única hablante femenina en inglés estadounidense.

El empaquetado de Phoonnx exporta el modelo a ONNX y lo acompaña de un pipeline de preprocesado de texto basado en scriptconv, que normaliza el texto y lo convierte a fonemas IPA mediante el fonemizador gruut. La salida del modelo es un espectrograma mel que se convierte en audio con el vocoder Vocos mel de 22 kHz, descargado automáticamente junto con la voz. No se dispone de información sobre el número exacto de tokens de entrenamiento, composición del dataset más allá de LJSpeech, ni sobre procesos de RLHF o ajuste fino adicional.

## Capacidades

- Síntesis de voz a partir de texto en inglés estadounidense (en-US).
- Conversión de texto a fonemas IPA mediante el fonemizador gruut (scriptconv).
- Generación de espectrogramas mel y conversión a audio mediante el vocoder Vocos mel 22 kHz.
- Integración con el ecosistema OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- Ejecución en ONNX, sin dependencia de PyTorch en tiempo de inferencia.
- No soporta tool calling, agentes, visión, audio de entrada ni razonamiento multi-paso (es un modelo TTS puro).
- Capacidad multilingüe limitada: solo en-US.

## Casos de uso

- Asistentes de voz en OVOS: el modelo se integra como plugin TTS (`ovos-tts-plugin-phoonnx`) y permite sintetizar respuestas del asistente en inglés con una voz femenina consistente, configurándose directamente en `mycroft.conf`.
- Lectura de notificaciones y alertas: al ser un modelo ligero en ONNX, puede sintetizar mensajes cortos en tiempo real en sistemas embebidos o de bajos recursos.
- Accesibilidad: conversión de texto a voz para lectores de pantalla o aplicaciones de accesibilidad en inglés, con latencia baja gracias a la inferencia no autorregresiva de FastPitch.
- Generación de audio para prototipos y demos: permite crear locuciones en inglés para vídeos, tutoriales o pruebas de producto sin depender de servicios en la nube.
- Pruebas automatizadas de pipelines de voz: útil para validar flujos de TTS en CI sin necesidad de GPUs ni frameworks pesados, al ejecutarse en ONNX.
- Integración en aplicaciones Python con phoonnx: cualquier proyecto que use `TTSModelManager` puede cargar la voz `coqui/en-ljspeech-speedy-speech` y sintetizar directamente a WAV.
- Investigación en TTS: sirve como referencia reproducible del checkpoint Speedy Speech de Coqui en formato ONNX para comparativas o experimentos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un modelo TTS pequeño empaquetado en ONNX, es probable que funcione en CPU, pero no se proporcionan cifras concretas.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada en la información proporcionada; el formato ONNX sugiere ejecución viable en CPU y GPUs modestas.
- Opciones de despliegue: phoonnx (Python y OVOS), con runtime ONNX; el vocoder Vocos mel 22 kHz se descarga automáticamente.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Phoonnx/fastpitch-coqui-ljspeech-speedyspeech | FastPitch + Vocos | en-US | ONNX | Apache 2.0 | Hugging Face (139 descargas) |
| Coqui TTS speedy-speech (original) | FastPitch | en-US | PyTorch checkpoint | Apache 2.0 | GitHub releases de Coqui |
| Otros FastPitch empaquetados por Phoonnx | FastPitch + Vocos | variable | ONNX | Apache 2.0 | Colección Phoonnx en Hugging Face |

No se dispone de datos de rendimiento comparativo (MOS, latencia, WER) en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés estadounidense (en-US); no es multilingüe.
- Una única voz (femenina, LJSpeech); no hay control de hablante ni clonación.
- Riesgo de pronunciación incorrecta en palabras fuera del vocabulario o nombres propios, dependiente del fonemizador gruut.
- No se han publicado métricas de calidad (MOS) ni benchmarks en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar la procedencia del checkpoint original de Coqui y del corpus LJSpeech.
- El repo indica tamaño de 0.0 GB, lo que sugiere que los pesos pueden descargarse dinámicamente o que el tamaño real no está reflejado en la metadata.
- Dependencia del ecosistema phoonnx y scriptconv para el preprocesado de texto; no es un modelo autónomo fuera de ese pipeline.
- No apto para tareas de lenguaje, razonamiento, código o visión.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/fastpitch-coqui-ljspeech-speedyspeech
- Checkpoint original de Coqui: https://github.com/coqui-ai/TTS/releases/download/v0.6.1_models/tts_models--en--ljspeech--speedy-speech.zip
- phoonnx (repositorio): https://github.com/TigreGotico/phoonnx
- scriptconv (repositorio): https://github.com/TigreGotico/scriptconv
- Colección FastPitch de Phoonnx: https://huggingface.co/collections/Phoonnx/fastpitch-6af8ea827005c1385348ed60
- Vocoder Vocos mel 22 kHz: https://huggingface.co/BSC-LT/vocos-mel-22khz
