# Phoonnx/fastpitch-coqui-vctk-fastpitch

## Resumen

FastPitch es un modelo de síntesis de voz (text-to-speech) de arquitectura FastPitch, desarrollado originalmente por Coqui y empaquetado en formato ONNX por Phoonnx para su uso con la librería `phoonnx`. El modelo genera espectrogramas mel a partir de fonemas IPA en inglés estadounidense (en-US) y delega la conversión a audio en el vocoder externo `BSC-LT/vocos-mel-22khz`. Se distribuye como parte de la colección de voces FastPitch de Phoonnx, pensada para integrarse en asistentes de voz y entornos OVOS.

El modelo está entrenado sobre el corpus VCTK (multi-hablante, inglés británico y estadounidense) y utiliza el fonemizador gruut para la conversión de texto a fonemas. Su relevancia actual radica en que ofrece una alternativa ligera y ejecutable en CPU mediante ONNX Runtime, con un tamaño de repositorio de 0,3 GB, lo que lo hace adecuado para despliegues en dispositivos con recursos limitados dentro del ecosistema de asistentes de voz open source.

La licencia CC BY-NC-ND 4.0 restringe el uso a fines no comerciales y prohíbe obras derivadas, lo que limita su adopción en productos comerciales. No se dispone de información sobre el número de parámetros, la longitud de contexto ni los idiomas adicionales más allá del inglés estadounidense.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastPitch (TTS no autorregresivo basado en Transformer) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en ONNX) |
| Idiomas soportados | en-US |
| Licencia | CC BY-NC-ND 4.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

FastPitch es una arquitectura de síntesis de voz no autorregresiva basada en Transformer que predice espectrogramas mel a partir de secuencias de fonemas. El modelo utiliza fonemas IPA como entrada, generados mediante el fonemizador gruut, y produce un espectrograma que posteriormente se convierte en audio mediante el vocoder `BSC-LT/vocos-mel-22khz` (licencia Apache-2.0). El modelo original fue entrenado por Coqui sobre el corpus VCTK, un conjunto de datos multi-hablante de inglés con acentos variados.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. La innovación principal del empaquetado de Phoonnx es la conversión a ONNX para inferencia ligera con ONNX Runtime, lo que permite su ejecución en entornos sin GPU y su integración en el ecosistema OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.

## Capacidades

- Síntesis de voz (text-to-speech) en inglés estadounidense (en-US) a partir de texto plano.
- Conversión de texto a fonemas IPA mediante el fonemizador gruut.
- Generación de espectrogramas mel que se convierten a audio mediante el vocoder Vocos.
- Ejecución en CPU mediante ONNX Runtime, sin necesidad de GPU.
- Integración con el ecosistema OVOS a través del plugin `ovos-tts-plugin-phoonnx`.
- Soporte de múltiples voces del corpus VCTK (la voz `coqui/en-vctk-fast_pitch` está disponible en el gestor de voces de phoonnx).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multimodales (visión, audio de entrada).

## Casos de uso

- Asistentes de voz en entornos OVOS: el modelo se integra directamente mediante el plugin `ovos-tts-plugin-phoonnx`, permitiendo añadir síntesis de voz en inglés a asistentes domésticos open source sin necesidad de GPU.
- Síntesis de voz en dispositivos de borde: al ejecutarse en ONNX Runtime sobre CPU y con un repositorio de 0,3 GB, es adecuado para Raspberry Pi u otros dispositivos con recursos limitados.
- Generación de audio para accesibilidad: conversión de texto a voz para lectores de pantalla o aplicaciones de accesibilidad en inglés estadounidense.
- Prototipado de pipelines TTS: la instalación mediante `pip install --pre phoonnx "scriptconv[gruut]"` permite integrar el modelo rápidamente en scripts Python para experimentación.
- Locuciones automatizadas en inglés: generación de avisos, notificaciones o contenido de audio pregrabado en entornos controlados no comerciales.
- Investigación en síntesis de voz: reproducción de resultados de FastPitch sobre VCTK con un pipeline ONNX reproducible y ligero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica, el modelo está diseñado para ejecutarse en CPU mediante ONNX Runtime; el repositorio ocupa 0,3 GB.
- GPU recomendadas: no es necesario GPU; cualquier CPU moderna es suficiente.
- ¿Cabe en GPU consumer? Sí, pero no es su objetivo; el modelo está optimizado para CPU.
- Opciones de despliegue: `phoonnx` (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS, ONNX Runtime.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Licencia | Formato | Contexto |
|---|---|---|---|---|---|
| Phoonnx/fastpitch-coqui-vctk-fastpitch | FastPitch | en-US | CC BY-NC-ND 4.0 | ONNX | no disponible |
| Coqui TTS fast_pitch (original) | FastPitch | en-US | CC BY-NC-ND 4.0 | PyTorch | no disponible |
| Piper TTS | VITS | Multi-idioma | MIT | ONNX | no disponible |
| Kokoro TTS | StyleTTS2 | en, multi | Apache-2.0 | ONNX/PyTorch | no disponible |

La comparativa se limita a características generales, ya que no se dispone de datos de rendimiento medidos para este modelo. Piper y Kokoro ofrecen licencias más permisivas para uso comercial, mientras que este modelo hereda la restricción CC BY-NC-ND del upstream de Coqui.

## Limitaciones y advertencias

- Licencia CC BY-NC-ND 4.0: prohíbe el uso comercial y la creación de obras derivadas; no es apta para productos comerciales sin autorización expresa.
- Solo soporta inglés estadounidense (en-US); no hay soporte multilingüe.
- Requiere el fonemizador gruut y la librería `scriptconv[gruut]` para la conversión de texto a fonemas, lo que añade dependencias al despliegue.
- Depende de un vocoder externo (`BSC-LT/vocos-mel-22khz`) que phoonnx descarga automáticamente; la calidad final del audio depende de ambos componentes.
- Riesgo de errores de pronunciación en palabras fuera del vocabulario o nombres propios, habitual en modelos TTS basados en fonemas.
- No se dispone de información sobre sesgos de género, acento o calidad en hablantes específicos del corpus VCTK.
- No es un modelo de lenguaje: no genera texto, no razona ni soporta tool calling; su única función es la síntesis de voz.
- El modelo está empaquetado para la librería `phoonnx`; su uso fuera de ese ecosistema requiere adaptar el pipeline ONNX manualmente.

## Enlaces

- [Hugging Face: Phoonnx/fastpitch-coqui-vctk-fastpitch](https://huggingface.co/Phoonnx/fastpitch-coqui-vctk-fastpitch)
- [Repositorio phoonnx](https://github.com/TigreGotico/phoonnx)
- [Repositorio scriptconv](https://github.com/TigreGotico/scriptconv)
- [Colección FastPitch de Phoonnx](https://huggingface.co/collections/Phoonnx/fastpitch-6af8ea827005c1385348ed60)
- [Modelo original Coqui TTS fast_pitch (v0.6.1)](https://github.com/coqui-ai/TTS/releases/download/v0.6.1_models/tts_models--en--vctk--fast_pitch.zip)
- [Vocoder BSC-LT/vocos-mel-22khz](https://huggingface.co/BSC-LT/vocos-mel-22khz)
