# Phoonnx/mixertts-ljspeech-384

## Resumen

MixerTTS es un modelo de síntesis de voz (text-to-speech) desarrollado originalmente por el autor nipponjo en el repositorio `mixer-tts-pytorch`, y empaquetado por Phoonnx para su uso con la librería ONNX `phoonnx`. Esta variante concreta, `mixertts-ljspeech-384`, está entrenada sobre el corpus LJSpeech en inglés estadounidense (`en-US`) y produce espectrogramas mel que posteriormente son convertidos a audio por el vocoder `BSC-LT/vocos-mel-22khz`.

El modelo resuelve el problema de la síntesis de voz ligera y desplegable en local: al estar exportado a ONNX y empaquetado en un repositorio de apenas 0,1 GB, está pensado para integrarse en entornos con recursos limitados, como asistentes de voz embebidos dentro del ecosistema OVOS. La entrada de texto no es texto plano directo, sino fonemas en alfabeto IPA generados mediante espeak-ng, lo que añade una dependencia externa para el front-end.

Es relevante ahora por su tamaño reducido, su formato ONNX listo para inferencia y su integración con el plugin `ovos-tts-plugin-phoonnx`, que permite seleccionar la voz mediante configuración JSON en `mycroft.conf`. Se trata de un modelo de nicho, con 151 descargas y sin likes en el momento de la consulta, orientado a desarrolladores que construyen pipelines TTS locales y ligeros más que a aplicaciones de producción a gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MixerTTS (generador de espectrogramas mel) + vocoder `BSC-LT/vocos-mel-22khz` |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de contexto textual) |
| Tipos de cuantizacion | no disponible (pesos exportados en ONNX) |
| Idiomas soportados | `en-US` (ingles estadounidense) |
| Licencia | `other` (sin licencia registrada; consultar el release upstream) |
| Formato de pesos | ONNX |
| Entrada de texto | Fonemas espeak en alfabeto IPA |
| Vocoder | `BSC-LT/vocos-mel-22khz` (Apache-2.0) |
| Tamano del repositorio | 0,1 GB |
| Libreria | `phoonnx` |

## Arquitectura y entrenamiento

La arquitectura es MixerTTS, un modelo generador de espectrogramas mel implementado en PyTorch por nipponjo en `mixer-tts-pytorch` y exportado a ONNX por Phoonnx. El modelo no genera audio directamente: produce una representación mel que el vocoder `BSC-LT/vocos-mel-22khz` transforma en forma de onda de audio. La entrada no es texto natural, sino fonemas en alfabeto IPA obtenidos mediante espeak-ng, lo que separa el front-end fonético del modelo acústico.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset más allá de LJSpeech, ni sobre si se aplicaron técnicas de RLHF o DPO. Tampoco se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal. El empaquetado incluye el vocoder como dependencia descargada junto con la voz por parte de `phoonnx`.

## Capacidades

- Síntesis de voz a partir de texto en inglés estadounidense, previa conversión a fonemas espeak.
- Generación de espectrogramas mel convertidos a audio mediante vocoder Vocos a 22 kHz.
- Integración con la librería `phoonnx` para inferencia ONNX en Python.
- Integración con OVOS mediante el plugin `ovos-tts-plugin-phoonnx`, seleccionable por configuración.
- Normalización y conversión de texto mediante `scriptconv` (fonemizador `EspeakPhonemizer`).
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso, visión, audio de entrada ni modo de razonamiento.

## Casos de uso

- Asistentes de voz embebidos en OVOS: el modelo se selecciona en `mycroft.conf` mediante el plugin `ovos-tts-plugin-phoonnx`, lo que permite dotar de voz a un asistente local sin depender de servicios en la nube, gracias a su tamaño de 0,1 GB.
- Síntesis de voz en dispositivos con recursos limitados: al estar exportado a ONNX y ser de pequeño tamaño, puede ejecutarse en entornos donde no caben modelos TTS de mayor envergadura.
- Generación de locuciones para prototipos y demos: permite producir archivos WAV a partir de frases en `en-US` mediante la API `synthesize_wav` de `phoonnx`.
- Lectura de contenido en inglés en aplicaciones de accesibilidad: conversión de texto a voz para lectores de pantalla o interfaces de asistencia, con la salvedad de requerir espeak-ng instalado.
- Pruebas de pipelines TTS en investigación: sirve como referencia ligera para comparar front-ends fonéticos y vocoders dentro de un flujo `scriptconv` + `phoonnx` + Vocos.
- Integración en scripts de automatización que generen audio bajo demanda: la dependencia de espeak-ng y el formato ONNX facilitan el despliegue en contenedores con `apt install espeak-ng`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; por el tamaño del repositorio (0,1 GB) y el uso de ONNX, se espera un consumo bajo, aunque no hay cifras oficiales.
- GPU recomendadas: no disponible; el modelo está pensado para ejecución ligera y no se documentan GPU concretas.
- Compatibilidad con GPU de consumo: no confirmada oficialmente; el formato ONNX y el tamaño reducido sugieren que podría ejecutarse en hardware modesto, pero no hay datos que lo verifiquen.
- Opciones de despliegue: `phoonnx` (Python y OVOS) como vía documentada; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.
- Dependencias de sistema: espeak-ng (`apt install espeak-ng`) o el extra `phoonnx[espeak]` con el port espyak; se advierte que algunos fonemas de espyak difieren de espeak-ng y pueden producir palabras mal pronunciadas.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La colección MixerTTS de Phoonnx incluye otras voces empaquetadas, pero no se detallan sus parámetros ni rendimiento en la información disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| mixertts-ljspeech-384 | no disponible | no aplica | `other` | Hugging Face (Phoonnx) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia `other` sin licencia registrada: el propio autor indica que no hay licencia recogida y recomienda consultar el release upstream antes de cualquier uso, especialmente comercial.
- Idioma limitado a `en-US`: no se documenta soporte multilingüe.
- Dependencia obligatoria de espeak-ng para la fonemización; sin él, el extra espyak puede introducir errores de pronunciación en algunas palabras.
- Riesgo de alucinación no aplica en el sentido textual, pero sí de pronunciación incorrecta derivada de la fonemización automática.
- No se documentan sesgos conocidos, aunque al entrenarse sobre LJSpeech (audiolibro en inglés) puede reflejar las características de esa única voz y dominio.
- Sin datos de benchmarks ni de rendimiento en producción, lo que dificulta evaluar su calidad frente a alternativas.
- Modelo de nicho con muy poca adopción (151 descargas, 0 likes) y sin garantías de mantenimiento.
- No apto para tareas de razonamiento, código, matemáticas o visión; es exclusivamente un modelo TTS.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/mixertts-ljspeech-384
- Repositorio upstream MixerTTS: https://github.com/nipponjo/mixer-tts-pytorch
- Librería phoonnx: https://github.com/TigreGotico/phoonnx
- Librería scriptconv: https://github.com/TigreGotico/scriptconv
- Colección MixerTTS en Hugging Face: https://huggingface.co/collections/Phoonnx/mixertts-6af8ea927256661d4786e3a8
- Vocoder: https://huggingface.co/BSC-LT/vocos-mel-22khz
