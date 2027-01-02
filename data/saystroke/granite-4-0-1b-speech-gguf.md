# Saystroke/granite-4.0-1b-speech-gguf

## Resumen

Granite Speech 4.0 1B en formato GGUF es una conversión cuantizada del modelo de reconocimiento automático del habla (ASR) ibm-granite/granite-4.0-1b-speech de IBM. La versión redistribuida por Saystroke emplea la cuantización Q8_0 (2,56 GB en disco) y el runtime transcribe.cpp para transcripción local de audio en seis idiomas: inglés, francés, alemán, español, portugués y japonés. El modelo base cuenta con 2.313.228.092 parámetros según los metadatos del Hub.

El problema que resuelve es la transcripción de voz a texto ejecutada íntegramente en local, sin depender de servicios en la nube. Su relevancia actual radica en que combina un tamaño contenido (2,3B parámetros, archivo de 2,6 GB) con una tasa de error de palabras (WER) muy baja: 1,44% en LibriSpeech test-clean, según mediciones upstream citadas en la model card (no reproducidas independientemente por Saystroke).

La ficha cubre tanto las especificaciones del artefacto GGUF como las características documentadas del modelo base IBM. Se advierte de que la información disponible sobre arquitectura interna y entrenamiento es escasa; los datos ausentes se marcan como "no disponible".

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base de IBM; no se especifica en la información proporcionada) |
| Parámetros totales | 2.313.228.092 (≈2,3B) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q8_0 (GGUF) |
| Idiomas soportados | Inglés (en), francés (fr), alemán (de), español (es), portugués (pt), japonés (ja) |
| Licencia | Apache 2.0 (modelo); la aplicación Saystroke usa licencia MIT, separada del modelo |
| Formato de pesos | GGUF (archivo `granite-4.0-1b-speech-Q8_0.gguf`) |
| Runtime | transcribe.cpp |
| Tamaño en disco | 2,56 GB (2,6 GB en el repo) |
| SHA-256 | `1a48716efce9468bc99f33619e15942ae6a262f7ef51883c3c39b519302a533f` |
| Funcionalidad adicional | Traducción (según la model card) |
| Modelo base | ibm-granite/granite-4.0-1b-speech |

## Arquitectura y entrenamiento

La información proporcionada no detalla la arquitectura interna del modelo base: no se especifica si es un transformer puro, híbrido o encoder-decoder, ni el mecanismo de atención. Lo único documentado es que se trata de un modelo de ASR (pipeline `automatic-speech-recognition`) de 2,3B parámetros, con capacidad declarada de traducción y etiqueta `conversational`.

Tampoco se documentan datos de entrenamiento: número de tokens, composición del dataset, uso de RLHF/DPO o innovaciones técnicas como decodificación especulativa. La versión Saystroke es una redistribución sin cambios de la conversión GGUF realizada por Handy (`handy-computer/granite-4.0-1b-speech-gguf`) del modelo original de IBM, cuantizada en Q8_0.

## Capacidades

- Reconocimiento automático del habla (transcripción de audio a texto) en seis idiomas (en, fr, de, es, pt, ja).
- Traducción (funcionalidad declarada en la model card; el alcance exacto no está detallado).
- Inferencia local para transcripción de grabaciones tras la grabación (flujo "transcription after recording" en la aplicación Saystroke).
- Ejecución mediante el runtime transcribe.cpp.
- Capacidad conversacional (etiqueta `conversational` en los metadatos).
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo thinking y capacidades de visión o audio de salida: no disponible.

## Casos de uso

- Transcripción de reuniones y entrevistas en local: grabar una reunión y obtener la transcripción sin enviar audio a servidores externos, aprovechando la ejecución local en CPU o GPU con el runtime transcribe.cpp y un archivo de 2,56 GB.
- Subtitulado multilingüe de vídeo: transcribir audio en inglés, español, francés, alemán, portugués o japonés para generar subtítulos, usando la WER de 1,44% en inglés como referencia de calidad.
- Aplicaciones de notas por voz en escritorio: integrar el modelo GGUF en apps de toma de notas donde el usuario graba y obtiene texto al detener la grabación, con el flujo natural de Saystroke.
- Dictado y accesibilidad: transcripción en tiempo real o diferida para usuarios con movilidad reducida en seis idiomas, sin coste de API.
- Procesamiento de llamadas y atención al cliente con requisitos de privacidad: transcribir conversaciones telefónicas donde el audio no puede salir del equipo o del servidor local.
- Traducción de audio a texto en otro idioma: usar la funcionalidad de traducción declarada para obtener texto traducido de grabaciones, con la advertencia de que su alcance no está detallado en la documentación.
- Investigación en ASR: servir como checkpoint Q8_0 de referencia para reproducir y comparar resultados con el modelo original de IBM en LibriSpeech y otros corpus.

## Benchmarks y rendimiento

| Evaluación | WER (menor es mejor) |
|---|---:|
| LibriSpeech test-clean | 1,44% |

Estos resultados proceden de mediciones upstream citadas por la model card de Handy y no han sido reproducidas de forma independiente por Saystroke. No constan resultados de MMLU, HumanEval, GSM8K ni de otros corpus o idiomas en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el archivo Q8_0 ocupa 2,56 GB; debe preverse memoria adicional para el motor transcribe.cpp y los buffers de audio (el autor lo indica explícitamente).
- GPU recomendadas: no disponibles en la información proporcionada; el modelo no especifica requisitos de GPU por gama (A100, H100, RTX 4090, etc.).
- Ejecución en GPU de consumo: plausible por tamaño (≈2,6 GB de pesos Q8_0), pero no confirmada en la documentación; el runtime transcribe.cpp admite inferencia local en el ordenador del usuario.
- Opciones de despliegue: transcribe.cpp (runtime documentado) y la aplicación Saystroke. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Saystroke/granite-4.0-1b-speech-gguf (GGUF Q8_0) | 2,3B | No disponible | WER 1,44% en LibriSpeech test-clean | Apache 2.0 | Hugging Face; runtime transcribe.cpp; app Saystroke |
| ibm-granite/granite-4.0-1b-speech (original) | 2,3B | No disponible | Referencia upstream del WER anterior | Apache 2.0 | Hugging Face |
| handy-computer/granite-4.0-1b-speech-gguf | 2,3B | No disponible | Mismas mediciones upstream citadas | Apache 2.0 (según conversión) | Hugging Face |

No se dispone de datos de otros modelos de ASR comparables (por ejemplo familias Whisper) en la información proporcionada, por lo que no se incluyen cifras comparativas.

## Limitaciones y advertencias

- Sesgos: no documentados en la información disponible.
- Riesgo de alucinación: propio de modelos ASR; no cuantificado en la documentación.
- Contexto e idiomas: solo se garantizan seis idiomas (en, fr, de, es, pt, ja); la longitud de contexto no está documentada.
- Procedencia: es una redistribución sin cambios de la conversión GGUF de Handy; los WER citados no han sido reproducidos independentemente por Saystroke. Conviene verificar los resultados en el conjunto de evaluación propio y en el mismo idioma y test set.
- Licencia: el modelo es Apache 2.0; la app Saystroke tiene licencia MIT independiente. Debe revisarse el archivo LICENSE y NOTICE del repositorio antes de uso comercial.
- Memoria en producción: el tamaño en disco (2,56 GB) es solo de los pesos; hay que sumar el overhead del motor transcribe.cpp y los buffers de audio.
- Madurez del repositorio: 0 descargas y 0 likes en el momento de la consulta, creado y actualizado el 1 de enero de 2027; no hay evidencia de uso en producción.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Saystroke/granite-4.0-1b-speech-gguf
- Descarga del GGUF Q8_0: https://huggingface.co/Saystroke/granite-4.0-1b-speech-gguf/resolve/main/granite-4.0-1b-speech-Q8_0.gguf?download=true
- Licencia: https://huggingface.co/Saystroke/granite-4.0-1b-speech-gguf/blob/main/LICENSE
- Créditos (NOTICE): https://huggingface.co/Saystroke/granite-4.0-1b-speech-gguf/blob/main/NOTICE
- Modelo original de IBM: https://huggingface.co/ibm-granite/granite-4.0-1b-speech
- Conversión GGUF de Handy (mediciones upstream): https://huggingface.co/handy-computer/granite-4.0-1b-speech-gguf/blob/5899f364fb5bc4bae48c54dec8489aff40b70253/README.md
- Catálogo de modelos de voz de Saystroke: https://huggingface.co/Saystroke/speech-models
- Perfil de Saystroke: https://huggingface.co/Saystroke
