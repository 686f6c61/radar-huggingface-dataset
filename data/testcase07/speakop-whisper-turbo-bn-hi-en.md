# testcase07/SpeakOP-Whisper-Turbo-BN-HI-EN

## Resumen

SpeakOP-Whisper-Turbo-BN-HI-EN es un ajuste fino mediante LoRA de `openai/whisper-large-v3-turbo` orientado al reconocimiento automatico del habla (ASR) multilingue en bengali, hinglish, hindi e ingles. Lo desarrolla el usuario `testcase07` para la pipeline de dictado SpeakOP y su objetivo es mejorar la deteccion automatica de idioma y la transcripcion en idiomas y registros donde el modelo base de OpenAI rinde de forma muy pobre, en especial bengali y hinglish.

El modelo conserva la arquitectura encoder-decoder de Whisper large-v3-turbo, con 808.878.080 parametros segun los metadatos del Hub y un repositorio de safetensors de 1,6 GB. Se distribuye con licencia MIT y hereda la capacidad de transcripcion y traduccion del modelo base.

Su relevancia practica radica de un dato medible: sobre un conjunto de evaluacion de 500 clips con deteccion automatica de idioma, el modelo reduce el WER medio del 49,34 % al 27,20 % y el CER del 37,68 % al 15,64 % respecto al modelo base, con una caida del WER en bengali de 104,37 % a 47,76 %.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3-turbo), ajuste fino con LoRA |
| Parametros totales | 808.878.080 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (ventana de audio de Whisper) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; existe una version preconvertida a CTranslate2 |
| Idiomas soportados | bn (bengali), hi (hindi), en (ingles); incluye hinglish como registro mixto |
| Licencia | MIT |
| Formato de pesos | safetensors (Transformers); CTranslate2 en el repositorio CT2 |

## Arquitectura y entrenamiento

El modelo parte de `openai/whisper-large-v3-turbo`, un Whisper encoder-decoder con 808,9 millones de parametros en el que se ha reducido el numero de capas del decoder respecto a large-v3. El ajuste se ha realizado con LoRA sobre ese modelo base, segun indica la model card, y se distribuye como checkpoint completo en safetensors compatible con la API de `transformers` (`automatic-speech-recognition`).

Los datos de entrenamiento citados en la model card son `google/fleurs` en los subconjuntos `bn_in`, `hi_in` y `en_us`, junto con `agarwalayushi/hinglish` para el registro code-switching. La model card no detalla el numero de horas de audio, tokenes, hiperparametros de LoRA, esquema de decodificacion especulativa ni si hubo pasos de refinamiento tipo RLHF o DPO; ademas Whisper no emplea un esquema de RLHF estandar en su ajuste. La innovacion destacable es especifica de dominio: la mejora de la deteccion automatica de idioma y de la escritura en bengali y hinglish, evaluada con deteccion de idioma automatica en lugar de forzada.

## Capacidades

- Transcripcion automatica de voz en bengali, hindi, ingles y hinglish.
- Deteccion automatica de idioma durante la inferencia (`generate_kwargs={"task": "transcribe"}`).
- Traduccion de voz al ingles heredada del modelo base Whisper (capacidad del base, no especificada en la model card).
- Compatibilidad con la pipeline `automatic-speech-recognition` de `transformers`.
- Despliegue de baja latencia mediante `faster-whisper` usando el repositorio CTranslate2 asociado.
- No se documentan capacidades de tool calling, function calling, uso como agente ni razonamiento multi-paso; al ser un modelo ASR puro, no aplican.

## Casos de uso

- Dictado de baja latencia en produccion: la pipeline SpeakOP puede consumir la version CTranslate2 con `faster-whisper` para transcripcion casi en tiempo real de audio de entrada, gracias a la decodificacion reducida de large-v3-turbo.
- Atencion al cliente en hindi e hinglish: el modelo transcribe conversaciones con mezcla de ingles e hindi, un registro habitual en soporte telefonico indio, con un CER de 17,79 % en hinglish frente al 27,76 % del base.
- Subtitulado de contenido en bengali: la reduccion del WER de 104,37 % a 47,76 % permite generar subtitulos utilizables alli donde el modelo base producia transcripciones practicamente inservibles.
- Sistemas de actas y notas de reunion multilingues: combinar la deteccion automatica de idioma con la transcripcion permite procesar reuniones con participantes que alternan hindi e ingles sin configurar el idioma por clip.
- Pipelines de datos para entrenamiento: transcribir corpus de audio en bengali o hindi para generar conjuntos de texto etiquetado, con mejor calidad de partida que el modelo base.
- Asistentes de voz para dispositivos de bajo recursos: el repositorio CT2 y la licencia MIT permiten integrar el modelo en aplicaciones comerciales y en entornos con GPU limitada.
- Moderacion y analisis de llamadas: transcripcion automatica de llamadas en ingles indio, hindi y hinglish para extraer texto sobre el que aplicar clasificacion o busqueda.

## Benchmarks y rendimiento

Conjunto de evaluacion de 500 clips con deteccion automatica de idioma, segun la model card:

| Idioma | WER base | WER SpeakOP | Delta WER | CER base | CER SpeakOP |
|---|---:|---:|---:|---:|---:|
| Bengali | 104,37 % | 47,76 % | -56,61 % | 82,85 % | 25,23 % |
| Hinglish | 39,16 % | 26,73 % | -12,43 % | 27,76 % | 17,79 % |
| Hindi | 46,09 % | 25,06 % | -21,03 % | 26,78 % | 11,29 % |
| Ingles | 5,30 % | 4,88 % | -0,42 % | 2,91 % | 2,34 % |
| Global | 49,34 % | 27,20 % | -22,14 % | 37,68 % | 15,64 % |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, dado que el modelo es exclusivamente de reconocimiento de voz.

## Requisitos de hardware

- VRAM estimada: alrededor de 1,6 GB en float16 para los pesos safetensors (repositorio de 1,6 GB), mas memoria de activaciones y de la cache del decoder; la model card no publica cifras medidas.
- GPU recomendadas: cualquier GPU NVIDIA con al menos 4 GB de VRAM para inferencia en float16; A100, H100 o RTX 4090 para alto throughput por lotes.
- Cabe en GPU de consumo: si, en tarjetas con 4 GB o mas como GTX 1650, RTX 3050 o superiores, usando float16 o la version CTranslate2.
- Opciones de despliegue: `transformers` con pipeline `automatic-speech-recognition`; `faster-whisper` con el repositorio `testcase07/SpeakOP-Whisper-Turbo-BN-HI-EN-CT2`; cualquier runtime compatible con Whisper y CTranslate2. No se documenta soporte especifico de vLLM, TGI u Ollama.
- Latencia y throughput: no disponible en la informacion proporcionada; la model card solo indica que la version CT2 esta pensada para dictado de baja latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Contexto de audio | WER global (500 clips) | Licencia |
|---|---|---|---|---|---|
| SpeakOP-Whisper-Turbo-BN-HI-EN | 808,9 M | bn, hi, en, hinglish | Ventana Whisper (no detallada) | 27,20 % | MIT |
| openai/whisper-large-v3-turbo (base) | 808,9 M | multilingue | Ventana Whisper (no detallada) | 49,34 % | MIT |
| openai/whisper-large-v3 | no disponible en la informacion | multilingue | no disponible en la informacion | no disponible en la informacion | MIT |
| Modelos ASR especificos de indico (p. ej. AI4Bharat) | no disponible en la informacion | no disponible en la informacion | no disponible en la informacion | no disponible en la informacion | no disponible en la informacion |

La comparativa con modelos de AI4Bharat o Whisper large-v3 no se puede cuantificar porque la informacion proporcionada no incluye sus resultados.

## Limitaciones y advertencias

- El WER en bengali sigue siendo alto (47,76 %) y el CER de 25,23 %, por lo que la transcripcion en ese idioma necesita revision humana o postprocesado.
- La evaluacion se hizo sobre 500 clips propios del autor, sin publicar la composicion ni la metodologia; los numeros pueden no generalizar a otros dominios o acentos.
- Riesgo de alucinacion propio de Whisper en audio ruidoso, silencios o segmentos musicales; recomendar umbrales de confianza y filtros de repeticion.
- Solo se ha ajustado para bn, hi, en y hinglish; el rendimiento en otros idiomas puede degradarse respecto al modelo base.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta: no hay validacion comunitaria independiente.
- La licencia MIT del repositorio y del base permite uso comercial, pero la procedencia de los datos de entrenamiento (`google/fleurs` y `agarwalayushi/hinglish`) debe verificarse antes de un despliegue comercial.
- No se documentan longitudes de contexto, cuantizaciones ni rendimiento en GPU concretas, lo que obliga a medir en produccion.
- No se recomienda forzar el idioma manualmente sin probar la deteccion automatica, ya que la mejora se midio precisamente en ese modo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/testcase07/SpeakOP-Whisper-Turbo-BN-HI-EN
- Version CTranslate2 para `faster-whisper`: https://huggingface.co/testcase07/SpeakOP-Whisper-Turbo-BN-HI-EN-CT2
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Dataset `google/fleurs`: https://huggingface.co/datasets/google/fleurs
- Dataset `agarwalayushi/hinglish`: https://huggingface.co/datasets/agarwalayushi/hinglish
