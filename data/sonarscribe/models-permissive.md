# sonarscribe/models-permissive

## Resumen

`sonarscribe/models-permissive` es un repositorio de modelos de reconocimiento automático del habla (ASR) y procesamiento de audio, empaquetados en formato ONNX para su uso offline en la aplicación SonarScribe. No es un modelo único, sino una colección de nueve artefactos de inferencia procedentes de proyectos abiertos consolidados: cinco variantes de Zipformer (chino, coreano, ruso, multilingüe y bengalí), Whisper tiny para identificación de idioma, Silero VAD para detección de actividad vocal, Pyannote Segmentation para diarización y CamPlus de 3D-Speaker para embeddings de hablante.

El repositorio resuelve un problema de empaquetado y distribución: reúne en un único espacio las dependencias de audio necesarias para transcribir y separar hablantes sin conexión, evitando que el usuario final tenga que descargar por separado cada modelo desde sus repositorios originales. Su relevancia radica en que todos los componentes se publican bajo licencias permisivas (Apache 2.0 y MIT), lo que simplifica su redistribución en productos comerciales.

El repositorio ocupa 1,5 GB, se publicó el 28 de julio de 2026 y se actualizó el 1 de enero de 2027. No declara un pipeline de Hugging Face ni idiomas a nivel de repositorio, y no registra descargas ni likes en el momento de la consulta. Tampoco se dispone de parámetros totales, ventana de contexto ni datos de entrenamiento de los componentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Coleccion de modelos ONNX: Zipformer (ASR, encoder-decoder con conformer modificado) en 5 variantes, Whisper tiny (identificacion de idioma), Silero VAD, Pyannote Segmentation y CamPlus (embeddings de hablante) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los ficheros se distribuyen en ONNX; no se detallan precisiones) |
| Idiomas soportados | Chino, coreano, ruso y bengali de forma explicita en las variantes Zipformer, mas una variante multilingue; no se declara una lista completa |
| Licencia | Apache 2.0 y MIT segun el componente (el repositorio se declara Apache 2.0) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

Los componentes de ASR son cinco variantes de Zipformer, una arquitectura de encoder-decoder con mecanismos de conformer escalados, procedentes de `k2-fsa/sherpa-onnx` (cuatro de ellas) y de `alphacep/vosk-model-small-streaming-bn` (la variante bengalí). Zipformer está diseñada para inferencia de bajo coste y entrenamiento con CTC y atención combinada, lo que encaja con una aplicación de transcripción local. Whisper tiny se incorpora exclusivamente para identificación de idioma, según indica la model card. Silero VAD y Pyannote Segmentation aportan detección de actividad vocal y segmentación de hablantes, respectivamente, y CamPlus de 3D-Speaker genera embeddings para separar y reconocer voces.

No se especifica en la información disponible el número de tokens de entrenamiento, la composición de los datasets originales ni si los modelos pasaron por etapas de ajuste fino con DPO o refuerzo. Tampoco se documentan innovaciones técnicas propias del autor del repositorio: los modelos se redistribuyen tal como los publican sus proyectos de origen, por lo que el trabajo de este repositorio es de recopilación, organización en carpetas (`zipformer-zh/`, `zipformer-ko/`, `zipformer-ru/`, `zipformer-multi/`, `zipformer-bn/`, `whisper-tiny/`, `silero-vad/`, `pyannote-seg/`, `camplus/`) y distribución.

## Capacidades

- Reconocimiento de habla offline en chino, coreano, ruso y bengalí mediante las variantes Zipformer dedicadas, y cobertura multilingüe adicional mediante la variante `zipformer-multi`.
- Transcripción en streaming o por lotes, ya que Zipformer y las variantes procedentes de sherpa-onnx están orientados a inferencia en tiempo real.
- Identificación de idioma de audio mediante Whisper tiny.
- Detección de actividad vocal (VAD) con Silero VAD, para recortar silencios y segmentar turnos de habla.
- Diarización y segmentación de hablantes mediante Pyannote Segmentation.
- Extracción de embeddings de hablante y reconocimiento de quien habla mediante CamPlus de 3D-Speaker.
- Inferencia sobre CPU y GPU a través de ONNX Runtime, lo que habilita ejecución local en escritorio, móvil y servidor.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni modo de razonamiento extendido.

## Casos de uso

- Transcripción de reuniones y llamadas en chino, coreano o ruso: la combinación Zipformer + Silero VAD + Pyannote Segmentación + CamPlus permite segmentar, transcribir y etiquetar cada intervención en local, sin enviar audio a la nube, lo que resulta adecuado para entornos con requisitos de privacidad.
- Reconocimiento de comandos de voz en aplicaciones de escritorio y móviles: el formato ONNX y las variantes Zipformer "small" de los repositorios de origen reducen el coste de inferencia en CPU, permitiendo empaquetar el modelo en el propio dispositivo.
- Generación de subtítulos offline para contenido en bengalí: la variante `zipformer-bn` cubre un idioma con escasa oferta en modelos de ASR permisivos, y Silero VAD permite alinear los subtítulos con las pausas del audio.
- Pipelines de indexación de audio archivístico multilingüe: Whisper tiny identifica el idioma de cada clip y enruta hacia la variante Zipformer correspondiente; Pyannote Segmentation añade marcas de quién habla y cuándo para construir metadatos buscables.
- Detección previa de actividad de voz en sistemas de telefonía o transcripción en lotes: Silero VAD elimina silencios antes de invocar el ASR, reduciendo el tiempo de proceso y el consumo de CPU en llamadas con largos tiempos muertos.
- Investigación en diarización y reconocimiento de hablante: los embeddings de CamPlus pueden usarse para entrenar o evaluar un clasificador de orador sobre datos propios, y Pyannote Segmentation proporciona los turnos de referencia.
- Integración en entornos sin red: al distribuirse todos los ficheros en ONNX, el conjunto puede ejecutarse en contenedores o dispositivos aislados, lo que simplifica la auditoría de dependencias y licencias en despliegues corporativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio no detalla la memoria requerida por componente. La variante Whisper tiny y los modelos pequeños de sherpa-onnx y Vosk existen típicamente en el rango de decenas a cientos de megabytes, y Silero VAD y Pyannote Segmentation son modelos ligeros, pero no hay cifras confirmadas en la información proporcionada.
- GPU recomendadas: no disponible; no se especifica hardware objetivo en la model card.
- Compatibilidad con GPU de consumo: no confirmada. Al distribuirse en ONNX, el conjunto es ejecutable mediante ONNX Runtime en CPU, lo que sugiere ejecución viable en portátiles sin GPU, sin que existan cifras oficiales que lo respalden.
- Opciones de despliegue: ONNX Runtime es el ejecutor indicado por el formato de los pesos; los modelos de origen son compatibles con `sherpa-onnx`, y Silero VAD y Pyannote Audio cuentan con librerías propias de los repositorios referenciados. No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelos de audio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Formato | Licencia | Parametros |
|---|---|---|---|---|---|
| sonarscribe/models-permissive | Paquete ASR + VAD + diarizacion | zh, ko, ru, bn y multilingue | ONNX | Apache 2.0 y MIT | No disponible |
| k2-fsa/sherpa-onnx (modelos Zipformer) | Paquete ASR en streaming | Amplio (segun variante) | ONNX | Apache 2.0 | No disponible en la informacion |
| alphacep/vosk-model-small-streaming-bn | ASR en streaming bengali | bn | Vosk/ONNX | No disponible en la informacion | "small" |
| OpenAI Whisper (tiny) | ASR + identificacion de idioma | Multilingue | PyTorch/ONNX | MIT | ~39 M (no confirmado en la informacion) |

La principal diferencia de `sonarscribe/models-permissive` frente a sus fuentes es que integra en un solo repositorio los modelos de ASR, VAD, segmentacion y embeddings de hablante, mientras que `sherpa-onnx` los publica de forma separada y Vosk distribuye variantes individuales. En prestaciones no hay cifras comparativas publicadas en la información disponible.

## Limitaciones y advertencias

- Se trata de un repositorio de recopilación, no de un modelo entrenado por el autor: cualquier defecto, sesgo o limitación de precisión proviene de los modelos originales y no está documentado en la model card.
- Sin parámetros, contexto ni datos de entrenamiento declarados, no es posible estimar la calidad esperada de la transcripción ni su comportamiento en ruido, acentos o dominios técnicos.
- La lista de idiomas se infiere de los nombres de carpeta; no se ha publicado una lista formal ni evaluaciones por idioma. El bengalí procede de una variante "small", lo que habitualmente implica peor precisión que los modelos de mayor tamaño, aunque no se aportan cifras.
- Riesgo de alucinación no documentado: en ASR, el modo de fallo habitual no es la invención de texto sin correlato con el audio, sino errores de transcripción en tramos ambiguos o con ruido; no se dispone de datos para cuantificarlo.
- Licencias: Apache 2.0 y MIT permiten uso comercial y redistribución con atribución; sin embargo, la model card advierte de que cada carpeta se rige por la licencia de su proyecto de origen, por lo que en producción conviene revisar los ficheros de licencia internos de cada carpeta.
- La ausencia de un pipeline declarado y de metadatos de idioma en la ficha de Hugging Face puede dificultar la indexación y el descubrimiento automático por herramientas.
- No se detallan precisiones de cuantización (fp32, int8) ni compatibilidad probada con versiones concretas de ONNX Runtime, lo que puede afectar a la reproducibilidad del despliegue.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/sonarscribe/models-permissive
- k2-fsa/sherpa-onnx (origen de las variantes Zipformer): https://github.com/k2-fsa/sherpa-onnx
- alphacep/vosk-model-small-streaming-bn (origen de la variante bengalí): https://huggingface.co/alphacep/vosk-model-small-streaming-bn
- OpenAI Whisper (origen de Whisper tiny): https://github.com/openai/whisper
- snakers4/silero-vad (origen del VAD): https://github.com/snakers4/silero-vad
- pyannote/pyannote-audio (origen de la segmentacion): https://github.com/pyannote/pyannote-audio
- alibaba-damo-academy/3D-Speaker (origen de CamPlus): https://github.com/alibaba-damo-academy/3D-Speaker
