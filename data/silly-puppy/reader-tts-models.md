# silly-puppy/reader-tts-models

## Resumen

`silly-puppy/reader-tts-models` es un repositorio de artefactos ONNX publicado por el desarrollador `silly-puppy` para el proyecto reader-tts, un lector de texto a voz orientado a dispositivos Android. No se trata de un modelo entrenado desde cero, sino de una coleccion de conversiones y cuantizaciones de modelos upstream (Kokoro-82M, MMS de Meta, wav2vec2 de Facebook y los datos de eSpeak NG) empaquetadas para su ejecucion en movil. El repositorio incluye tambien esqueletos de grafo sin pesos entrenados, utiles para medir latencia antes de descargar los modelos completos.

El contenido cubre dos funciones complementarias: sintesis de voz (Kokoro-82M v1.0 int8 y MMS-TTS English VITS) y alineamiento forzado para obtener marcas de tiempo exactas por palabra (MMS forced aligner y wav2vec2-base-960h). La innovacion practica es que los modelos TTS exponen las duraciones por fonema como salida adicional, lo que permite sincronizar el resaltado de palabras durante la lectura sin necesidad de un alineador separado.

Es relevante para desarrolladores que quieran integrar TTS y alineamiento en aplicaciones Android sin acceso a PyTorch ni a los pesos originales en el dispositivo. El tamano total del repositorio es de 0,6 GB y las licencias son heterogeneas: conviven Apache-2.0, MIT, GPL-3.0-or-later y CC-BY-NC-4.0, esta ultima con restriccion de uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (Kokoro-82M, MMS-TTS) y wav2vec2 CTC (alineadores) |
| Parametros totales | Kokoro-82M: 82 M; MMS forced aligner: no disponible; wav2vec2-base: 95 M aprox.; MMS-TTS English: no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (Kokoro, MMS forced aligner, wav2vec2-base); pesos sin cuantizar en esqueletos |
| Idiomas soportados | Kokoro: no disponible en la informacion; MMS forced aligner: 1130+ idiomas via uroman; wav2vec2-base-960h: ingles; MMS-TTS English: ingles |
| Licencia | mixta: Apache-2.0 (Kokoro), MIT (wav2vec2-base), GPL-3.0-or-later (eSpeak NG), CC-BY-NC-4.0 (MMS forced aligner y MMS-TTS English) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El repositorio no entrena modelos propios: cada carpeta contiene una conversion de un modelo upstream, generada mediante scripts del repositorio reader-tts, con README y `SHA256SUMS` para verificar procedencia y reproducibilidad. Kokoro-82M v1.0 es un modelo VITS de 82 M de parametros que aqui se distribuye en int8 (92 MB) y con una modificacion sobre el modelo int8 de kokoro-onnx: las duraciones por fonema se exponen como salida, lo que proporciona tiempos exactos por palabra. MMS-TTS English (VITS) sigue el mismo enfoque y anade tambien las duraciones como salida (114 MB).

Para el alineamiento forzado se incluyen dos opciones: el alineador MMS de Meta basado en wav2vec2, con cobertura de mas de 1130 idiomas mediante uroman, cuantizado a int8 (317 MB); y wav2vec2-base-960h entrenado en LibriSpeech 960 h, solo para ingles, tambien int8 (95 MB), que segun la model card iguala la precision de MMS_FA en ingles siendo 2,8 veces mas rapido. Los datos de eSpeak NG (19 MB, commit de Piper, version 1.52.0 para Kokoro) aportan la fonemizacion en el dispositivo. La carpeta `skeletons/` contiene grafos con pesos patron (sin entrenamiento) para medir latencia con la sonda de velocidad antes de descargar los modelos reales. No se detallan datos de entrenamiento, numero de tokens ni procesos de RLHF/DPO, ya que son conversiones de modelos existentes.

## Capacidades

- Sintesis de voz con Kokoro-82M v1.0 en int8, con duraciones por fonema como salida para tiempos exactos por palabra.
- Sintesis de voz en ingles con MMS-TTS English (VITS), tambien con duraciones como salida.
- Alineamiento forzado multilingue (1130+ idiomas) con el alineador MMS basado en wav2vec2 y uroman.
- Alineamiento forzado rapido en ingles con wav2vec2-base-960h, 2,8 veces mas rapido que MMS_FA segun la model card.
- Fonemizacion en dispositivo mediante los datos de eSpeak NG empaquetados.
- Medicion de latencia previa a la descarga mediante esqueletos de grafo con pesos patron.
- Ejecucion en Android mediante ONNX, sin necesidad de PyTorch ni de los pesos completos en el telefono.

## Casos de uso

- Lectura de articulos en una app Android: Kokoro-82M int8 genera el audio y las duraciones por fonema permiten resaltar cada palabra sincronizada con la voz, sin un alineador adicional.
- Audiolibros y lectura de documentos largos en movil: el modelo cabe en el dispositivo (92 MB) y evita enviar el texto a un servidor, lo que reduce latencia y preserva la privacidad.
- Subtitulado y karaoke de audio existente: el alineador wav2vec2-base-960h obtiene marcas de tiempo por palabra en ingles con un coste bajo (95 MB) y 2,8 veces mas rapidez que MMS_FA.
- Transcripcion alineada multilingue: el alineador MMS cubre mas de 1130 idiomas via uroman, util para generar subtitulos sincronizados en lenguas minoritarias.
- Accesibilidad para personas con discapacidad visual: el lector TTS local con resaltado de palabra facilita el seguimiento del texto leido en pantalla.
- Aprendizaje de idiomas: la combinacion de sintesis y alineamiento permite reproducir frases y marcar la palabra pronunciada en cada momento para practicar pronunciacion.
- Evaluacion de latencia en dispositivos de gama baja: los esqueletos de grafo (9 MB) permiten medir el rendimiento del motor antes de descargar los modelos completos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica referencia cuantitativa de la model card es que wav2vec2-base-960h int8 es igual de preciso que MMS_FA en ingles y 2,8 veces mas rapido.

## Requisitos de hardware

- Kokoro-82M int8: 92 MB de pesos; cabe en cualquier telefono Android moderno con ONNX Runtime.
- wav2vec2-base-960h int8: 95 MB; alineador ligero apto para movil.
- MMS-TTS English: 114 MB; viable en dispositivos de gama media.
- MMS forced aligner int8: 317 MB; requiere mas memoria, recomendable en dispositivos con al menos 1-2 GB libres.
- Datos de eSpeak NG: 19 MB; coste minimo.
- Despliegue: ONNX Runtime en Android (objetivo declarado de los ports); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a estos modelos TTS.
- Latencia y throughput: no disponibles; los esqueletos permiten medirlos con la sonda de velocidad del proyecto.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Kokoro-82M v1.0 int8 (este repo) | 82 M | no disponible | ONNX int8 | Apache-2.0 | Duraciones por fonema como salida |
| MMS-TTS English (este repo) | no disponible | ingles | ONNX | CC-BY-NC-4.0 | Sin uso comercial |
| Piper TTS | no disponible | varios | ONNX | GPL/MIT segun modelo | Referencia en TTS local; este repo usa su commit de eSpeak NG |
| wav2vec2-base-960h (este repo) | 95 M | ingles | ONNX int8 | MIT | Alineador, no TTS |

## Limitaciones y advertencias

- Las licencias son mixtas: los modelos MMS (alineador y TTS English) son CC-BY-NC-4.0 y no pueden usarse comercialmente; eSpeak NG es GPL-3.0-or-later, lo que puede condicionar la distribucion de la app.
- Kokoro-82M no declara en esta informacion los idiomas que soporta; conviene verificar la model card original antes de asumir cobertura multilingue.
- wav2vec2-base-960h solo funciona en ingles; para otros idiomas hay que usar el alineador MMS, mas pesado (317 MB).
- El alineamiento depende de la calidad del audio y de la fonemizacion; audios ruidosos o con acentos marcados pueden degradar las marcas de tiempo.
- Son conversiones de terceros: la precision puede diferir de los pesos originales en PyTorch, y el autor no publica benchmarks comparativos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad.
- No hay informacion sobre sesgos, tasas de alucinacion ni limites de contexto (no aplican en el mismo sentido que en modelos de lenguaje, pero no se documentan).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/silly-puppy/reader-tts-models
- Licencia del repositorio: https://huggingface.co/silly-puppy/reader-tts-models/blob/main/LICENSE.md
