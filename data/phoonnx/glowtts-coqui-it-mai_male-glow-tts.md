# Phoonnx/glowtts-coqui-it-mai_male-glow-tts

## Resumen

Glow-TTS coqui it mai_male es un modelo de sintesis de voz (text-to-speech) en italiano, originalmente desarrollado por Coqui dentro de su toolkit TTS y empaquetado en formato ONNX por Phoonnx para su uso con la libreria `phoonnx`. El modelo convierte texto en caracteres (graphemes) directamente en audio, sin necesidad de un fonemizador externo, y esta orientado a voces masculinas en italiano. Su relevancia actual radica en que permite desplegar TTS en entornos Python y en el asistente OVOS sin depender del stack original de Coqui, que ya no recibe mantenimiento activo.

Arquitectura Glow-TTS, un modelo de sintesis basado en normalizing flows que genera espectrogramas mel de forma no autorregresiva y paralela, lo que se traduce en inferencia rapida. El repositorio ocupa aproximadamente 0,1 GB y se distribuye bajo licencia Apache 2.0, lo que facilita su integracion en productos comerciales. El modelo esta etiquetado para el idioma italiano y su entrada es texto a nivel de caracteres.

La ficha se basa exclusivamente en la informacion disponible en la model card y en los metadatos de Hugging Face; los datos no publicados se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Glow-TTS (normalizing flow, no autorregresiva) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en ONNX) |
| Idiomas soportados | italiano (`it`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (empaquetado para `phoonnx`) |

## Arquitectura y entrenamiento

Glow-TTS es un modelo de sintesis de voz que combina un encoder basado en Transformer con un bloque de normalizing flows (Glow) y un decoder. A diferencia de los modelos autorregresivos como Tacotron 2, Glow-TTS genera el espectrograma mel de forma paralela mediante un mecanismo de alineamiento monotono latente, lo que reduce la latencia de inferencia. El modelo produce espectrogramas mel que posteriormente se convierten en waveform mediante un vocoder (no incluido en esta ficha; el pipeline de `phoonnx` gestiona la sintesis completa).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o fine-tuning. La model card indica que el modelo original proviene de la release v0.6.1 de Coqui TTS y que la entrada de texto se realiza a nivel de caracteres (graphemes), normalizados por la libreria `scriptconv` mediante `GraphemePhonemizer`. No se documentan innovaciones tecnicas adicionales mas alla de las propias de Glow-TTS.

## Capacidades

- Sintesis de voz en italiano a partir de texto en caracteres (graphemes).
- Voz masculina (`mai_male`) entrenada para el idioma italiano.
- Generacion de audio WAV mediante la API `synthesize_wav` de `phoonnx`.
- Integracion con el asistente OVOS a traves del plugin `ovos-tts-plugin-phoonnx`.
- Normalizacion de texto de entrada mediante `scriptconv` (conversion de script y fonemizacion basada en graphemes).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- No dispone de modo thinking, vision ni audio de entrada.
- Capacidades multilingues limitadas al italiano.

## Casos de uso

- Asistente de voz en italiano para OVOS: el modelo se selecciona como voz en `mycroft.conf` mediante el plugin `ovos-tts-plugin-phoonnx`, permitiendo respuestas habladas en italiano en un asistente domestico o de escritorio.
- Lectura de articulos y notificaciones: integrado en un pipeline Python con `phoonnx`, puede convertir texto plano en audio WAV para sistemas de lectura por voz en aplicaciones italianas.
- Audiolibros y contenido accesible: sintesis de textos largos en italiano para generar narraciones con voz masculina, adecuado por su inferencia paralela y baja latencia frente a modelos autorregresivos.
- Prototipado rapido de interfaces de voz: al estar empaquetado en ONNX y disponible via `pip install --pre phoonnx`, permite incorporar TTS italiano en demos y MVPs sin entrenar un modelo propio.
- Sistemas de anuncios y megafonia: generacion de mensajes pregrabados en italiano para entornos comerciales o transporte, con licencia Apache 2.0 que permite uso comercial.
- Integracion en aplicaciones de aprendizaje de idiomas: produccion de audio de referencia en italiano para ejercicios de pronunciacion o dictado.
- Automatizacion de contenidos multimedia: generacion de pistas de voz en italiano para videos o podcasts dentro de pipelines de CI/CD que invoquen la API de `phoonnx`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa aproximadamente 0,1 GB, por lo que la huella de memoria es reducida y compatible con CPU.
- GPU recomendadas: no se especifican; al ser un modelo ONNX de ~0,1 GB, puede ejecutarse en CPU y en GPUs consumer de gama baja (por ejemplo, GTX 1650 o superiores), aunque no hay datos oficiales.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con al menos 1-2 GB de VRAM, dado el tamano del repositorio; no confirmado por el autor.
- Opciones de despliegue: `phoonnx` (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS, y ejecucion ONNX Runtime subyacente. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a TTS).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|---|---|
| Glow-TTS coqui it mai_male (este) | Glow-TTS | Italiano | no disponible | no aplica | Apache 2.0 | ONNX |
| Coqui TTS Tacotron 2 it | Tacotron 2 (autorregresiva) | Italiano | no disponible | no aplica | Apache 2.0 (segun Coqui) | Checkpoint PyTorch |
| Coqui TTS VITS it | VITS (end-to-end) | Italiano | no disponible | no aplica | Apache 2.0 (segun Coqui) | Checkpoint PyTorch |
| Piper it | VITS | Italiano | no disponible | no aplica | MIT (segun proyecto Piper) | ONNX |

No se dispone de datos de rendimiento comparativo (MOS, latencia) en la informacion proporcionada; la comparativa se limita a arquitectura, licencia y formato.

## Limitaciones y advertencias

- Modelo exclusivamente en italiano; no soporta otros idiomas.
- Entrada basada en graphemes: la calidad de sintesis depende de la normalizacion de texto de `scriptconv` y puede degradarse con abreviaturas, numeros o caracteres especiales no normalizados.
- No se documentan sesgos especificos, pero al ser una voz unica masculina entrenada con un corpus concreto, puede presentar sesgos de prosodia o acento inherentes al dataset original de Coqui.
- Riesgo de alucinacion acustica: como todo modelo TTS, puede generar pronunciaciones incorrectas o artefactos en palabras fuera del vocabulario de entrenamiento.
- Requiere un vocoder para producir waveform final; la model card no especifica cual se usa en el pipeline de `phoonnx`, lo que puede afectar a la calidad final.
- Licencia Apache 2.0 permite uso comercial, pero la model card advierte que la licencia se declara en la lista de modelos de Coqui TTS; conviene verificar los terminos del corpus original de Coqui antes de un despliegue comercial a gran escala.
- El modelo fue creado y actualizado en noviembre de 2026 segun los metadatos, con solo 89 descargas y 0 likes; no hay evidencia de validacion por la comunidad.
- No se dispone de informacion sobre el vocoder, la frecuencia de muestreo ni la calidad (MOS) del audio generado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/glowtts-coqui-it-mai_male-glow-tts
- Modelo original Coqui TTS (v0.6.1): https://github.com/coqui-ai/TTS/releases/download/v0.6.1_models/tts_models--it--mai_male--glow-tts.zip
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion Glow-TTS de Phoonnx: https://huggingface.co/collections/Phoonnx/glow-tts-6af8ea830386ac5f126ba7e3
- Repositorio Coqui TTS: https://github.com/coqui-ai/TTS
