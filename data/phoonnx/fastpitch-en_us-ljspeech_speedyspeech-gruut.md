# Phoonnx/fastpitch-en_us-ljspeech_speedyspeech-gruut

## Resumen

FastPitch es un modelo de síntesis de voz (text-to-speech) basado en la arquitectura FastPitch original de NVIDIA, en este caso el checkpoint entrenado por Coqui sobre el corpus LJSpeech en inglés estadounidense y publicado originalmente como `tts_models--en--ljspeech--speedy-speech`. El repositorio que nos ocupa no contiene el modelo original, sino un empaquetado en formato ONNX realizado por Phoonnx para su librería de inferencia TTS homónima, lo que permite ejecutar la síntesis sin depender del framework completo de Coqui TTS.

El modelo resuelve el problema de convertir texto en un espectrograma mel que posteriormente un vocoder transforma en audio. En este empaquetado concreto, el vocoder asociado es `BSC-LT/vocos-mel-22khz` (licencia Apache-2.0), que Phoonnx descarga automáticamente junto con la voz. La entrada de texto no es texto plano directo, sino fonemas IPA generados mediante el fonemizador gruut a través de la librería `scriptconv`.

Es relevante para desarrolladores que necesitan un TTS ligero, de licencia permisiva y ejecutable en local, integrable en asistentes de voz como OVOS (OpenVoiceOS) mediante el plugin `ovos-tts-plugin-phoonnx`. El modelo está limitado al inglés estadounidense y a una única voz de LJSpeech, por lo que su ámbito de aplicación es acotado pero bien definido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastPitch (transformer no autorregresivo con predictor de pitch) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de contexto) |
| Tipos de cuantizacion | no disponible (empaquetado en ONNX) |
| Idiomas soportados | en-US |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (empaquetado para la libreria phoonnx) |

## Arquitectura y entrenamiento

FastPitch es una arquitectura de síntesis de voz no autorregresiva derivada de FastSpeech 2, que incorpora un predictor de pitch explícito para modelar la prosodia y un alineador basado en duraciones para transformar la secuencia de fonemas en una secuencia de frames acústicos. El modelo genera un espectrograma mel que se convierte en audio mediante un vocoder externo; en este empaquetado, el vocoder es `BSC-LT/vocos-mel-22khz`, un modelo basado en la familia Vocos que opera sobre espectrogramas mel a 22 kHz.

El entrenamiento original corresponde al checkpoint de Coqui TTS `tts_models--en--ljspeech--speedy-speech`, entrenado sobre el corpus LJSpeech (una única hablante femenina de inglés estadounidense, aproximadamente 24 horas de audio). No se dispone de información sobre el número exacto de tokens, la composición detallada del dataset, ni sobre si se aplicaron técnicas de RLHF o DPO; en el caso de un modelo TTS, estas técnicas no son habituales y no se mencionan en la documentación disponible. La innovación principal del empaquetado es la conversión a ONNX y la integración con el front-end de texto de `scriptconv` mediante el fonemizador gruut (alfabeto IPA).

## Capacidades

- Síntesis de voz a partir de texto en inglés estadounidense (`en-US`).
- Generación de espectrogramas mel que se convierten en audio mediante el vocoder Vocos incluido.
- Fonemización de entrada mediante gruut (alfabeto IPA), a través de `scriptconv`.
- Integración con asistentes de voz OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- Ejecución local sin dependencia del framework Coqui TTS completo, gracias al empaquetado ONNX.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- No soporta visión, audio de entrada ni modo de razonamiento (thinking mode).
- Capacidad multilingüe: no, únicamente inglés estadounidense.

## Casos de uso

- Asistentes de voz locales en OVOS: el modelo se integra mediante `ovos-tts-plugin-phoonnx` y se selecciona la voz `coqui/en-ljspeech-speedy-speech` en `mycroft.conf`, permitiendo respuestas habladas sin enviar texto a servicios en la nube.
- Lectura de notificaciones y alertas en aplicaciones de escritorio: al ser un modelo ONNX ligero y de licencia Apache-2.0, puede empaquetarse dentro de una aplicación de escritorio para leer mensajes del sistema en inglés.
- Generación de audiolibros o contenido narrado a partir de texto en inglés: la voz única de LJSpeech es adecuada para narración monótona y controlada, aunque sin variación de hablante.
- Pruebas de accesibilidad y prototipado de interfaces de voz: permite validar flujos de conversación hablada en inglés antes de invertir en un TTS comercial.
- Pipelines de generación de audio por lotes: al ejecutarse sobre ONNX, puede integrarse en scripts de procesamiento por lotes que conviertan ficheros de texto en WAV sin GPU dedicada.
- Investigación en síntesis de voz: sirve como referencia reproducible de FastPitch con vocoder Vocos para comparar métricas de calidad o experimentar con el front-end fonético (gruut/IPA).
- Integración en dispositivos embebidos o de bajos recursos: el formato ONNX y la ausencia de dependencias pesadas facilitan el despliegue en entornos con recursos limitados, siempre que se acepte la limitación a inglés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; al tratarse de un modelo TTS de tamaño moderado empaquetado en ONNX, es esperable que quepa en GPU de consumo, pero no se confirma con datos.
- GPU recomendadas: no disponible.
- ¿Cabe en GPU de consumo? No confirmado con datos; el formato ONNX sugiere que puede ejecutarse en CPU, aunque no se especifica.
- Opciones de despliegue: librería `phoonnx` (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS, y ejecución directa sobre ONNX Runtime.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Phoonnx/fastpitch-en_us-ljspeech_speedyspeech-gruut | no disponible | no aplica | no disponible | Apache-2.0 | Hugging Face |
| Coqui TTS `tts_models--en--ljspeech--speedy-speech` (original) | no disponible | no aplica | no disponible | Apache-2.0 (según lista de Coqui) | GitHub Releases de Coqui |
| BSC-LT/vocos-mel-22khz (vocoder asociado) | no disponible | no aplica | no disponible | Apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo soporta inglés estadounidense (`en-US`); no es multilingüe.
- Una única voz (hablante femenina de LJSpeech); no hay control de hablante ni clonación de voz.
- La entrada debe pasar por el fonemizador gruut; texto sin normalizar puede producir pronunciaciones incorrectas.
- Riesgo de alucinación acústica: como todo modelo TTS, puede generar artefactos o pronunciaciones erróneas en palabras fuera del dominio de entrenamiento.
- El rendimiento y la calidad dependen del vocoder externo (`BSC-LT/vocos-mel-22khz`), que se descarga por separado.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda verificar la procedencia del checkpoint original de Coqui y del corpus LJSpeech.
- No se dispone de información sobre sesgos demográficos o acústicos más allá de la limitación a una única hablante.
- El repositorio tiene un tamaño de 0.0 GB según la información de Hugging Face, lo que puede indicar que los pesos no están alojados directamente o que el dato es impreciso; conviene verificar antes de desplegar en producción.

## Enlaces

- [Hugging Face: Phoonnx/fastpitch-en_us-ljspeech_speedyspeech-gruut](https://huggingface.co/Phoonnx/fastpitch-en_us-ljspeech_speedyspeech-gruut)
- [Checkpoint original de Coqui TTS (speedy-speech)](https://github.com/coqui-ai/TTS/releases/download/v0.6.1_models/tts_models--en--ljspeech--speedy-speech.zip)
- [Vocoder BSC-LT/vocos-mel-22khz](https://huggingface.co/BSC-LT/vocos-mel-22khz)
- [Colección FastPitch de Phoonnx](https://huggingface.co/collections/Phoonnx/fastpitch-6af8ea827005c1385348ed60)
- [Repositorio phoonnx](https://github.com/TigreGotico/phoonnx)
- [Repositorio scriptconv](https://github.com/TigreGotico/scriptconv)
