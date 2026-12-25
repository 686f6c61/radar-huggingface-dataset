# suatkocar/Lapillus-v3-GGUF

## Resumen

Lapillus-v3-GGUF es la conversión a formato GGUF de Lapillus-v3, un modelo de reconocimiento automático del habla (ASR) especializado en armenio, desarrollado originalmente por Davit Ghazaryan y convertido por suatkocar para Talkzz. El modelo resuelve la transcripción de voz en armenio en entornos locales y sin conexión, y su relevancia radica en que el armenio es un idioma con pocos recursos en el ecosistema ASR abierto.

La conversión mantiene los pesos del archivo NeMo original (`Lapillus-v3.nemo`, commit `a1f152f3`) escritos en GGUF con las matrices grandes redondeadas a 8 bits, sin reentrenamiento adicional. Se descarta el segundo decodificador (CTC) del modelo original, de modo que el único decodificador disponible en el GGUF es el principal. El repositorio ocupa aproximadamente 0,1 GB y contiene un único archivo de 135 MB.

El modelo cuenta con 114.110.465 parámetros según los metadatos del Hub y se distribuye bajo licencia CC BY 4.0, lo que permite uso comercial con atribución. Está pensado para ejecutarse con transcribe.cpp 0.6.0 en macOS, por lo que resulta útil para aplicaciones de dictado local como Talkzz.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo ASR NeMo convertido a GGUF; decodificador CTC descartado) |
| Parametros totales | 114.110.465 |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 (unica cuantizacion publicada) |
| Idiomas soportados | Armenio (hy) |
| Licencia | CC BY 4.0 |
| Formato de pesos | GGUF (un unico archivo, `lapillus-v3-armenian-Q8_0.gguf`, 135 MB) |

## Arquitectura y entrenamiento

Lapillus-v3 es un modelo de reconocimiento automático del habla del ecosistema NeMo, con dos decodificadores en su versión original, uno de ellos CTC. La conversión a GGUF conserva los pesos del decodificador principal y omite el decodificador CTC; las matrices grandes se redondean a 8 bits (Q8_0). No se ha realizado ningún reentrenamiento durante la conversión.

Los detalles sobre datos de entrenamiento (número de horas de audio, composición del dataset, técnica de alineación o aumento de datos) no están disponibles en la información proporcionada. Para conocerlos, la model card remite a la página del autor original.

## Capacidades

- Transcripción de voz a texto en armenio (pipeline `automatic-speech-recognition`).
- Funcionamiento completamente local y sin conexión a internet.
- Decodificador principal únicamente; el decodificador CTC del modelo original no está incluido en el GGUF.
- Entrada de audio en WAV, 16 kHz, un solo canal (según las instrucciones de uso de transcribe.cpp).
- No soporta otros idiomas: solo armenio (hy).
- No dispone de capacidades de tool calling, agentes, visión ni audio-vision; es un modelo ASR puro.

## Casos de uso

- Dictado en escritorio macOS: ejecutar `transcribe-cli -m lapillus-v3-armenian-Q8_0.gguf recording.wav` permite transcribir grabaciones de voz armenias sin conexión, útil para aplicaciones de productividad como Talkzz.
- Aplicaciones de dictado en local para usuarios armenios: al funcionar offline y caber en 135 MB, puede integrarse en clientes de escritorio sin depender de servicios en la nube.
- Subtitulado y transcripción de entrevistas o podcasts en armenio: el modelo transcribe archivos WAV de 16 kHz mono, un formato habitual tras un preprocesado de audio.
- Archivado de notas de voz: convertir grabaciones personales o de reuniones en texto buscable en armenio, con total privacidad al no enviar audio a terceros.
- Primer paso de pipelines de procesado de texto armenio: la salida de transcripción puede alimentar modelos de traducción, resumen o análisis posteriores.
- Integración en herramientas de accesibilidad: conversión de voz a texto en armenio para personas con dificultades de escritura, en entornos sin conectividad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: reducida, dado que el archivo GGUF Q8_0 ocupa 135 MB y el modelo tiene aproximadamente 114 millones de parámetros; cabe holgadamente en cualquier GPU consumer, incluso en memoria compartida.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU y en Apple Silicon (Mac), que es el objetivo declarado de la conversión.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, Apple M-series) y también en equipos sin GPU.
- Opciones de despliegue: transcribe.cpp 0.6.0 (librería indicada por el autor), mediante `transcribe-cli`; no se documentan otras opciones como vLLM, llama.cpp u Ollama en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Contexto | Licencia | Formato | Estado |
|---|---|---|---|---|---|---|
| Lapillus-v3-GGUF | 114.110.465 | Armenio (hy) | No disponible | CC BY 4.0 | GGUF Q8_0 | Disponible |
| Lapillus-v3 (original) | No disponible | Armenio (hy) | No disponible | CC BY 4.0 | NeMo (.nemo) | Disponible |
| Whisper (OpenAI) | No disponible en esta informacion | Multilingue, incluido armenio | No disponible | MIT | Safetensors / GGUF | Disponible |

Nota: no se dispone de datos de benchmark ni de arquitectura comparables para establecer una comparación cuantitativa; la tabla recoge solo datos verificables en la información proporcionada.

## Limitaciones y advertencias

- Solo transcribe armenio; no es multilingüe ni admite detección de idioma.
- El decodificador CTC original no está incluido, por lo que se pierde esa capacidad de decodificación adicional.
- Riesgo de alucinación y errores de transcripción propio de los modelos ASR, especialmente en audio con ruido, acentos marcados o vocabulario técnico; no hay benchmarks publicados que cuantifiquen el error.
- Requiere audio estrictamente en WAV, 16 kHz, un canal; otro formato debe convertirse previamente.
- Licencia CC BY 4.0: permite uso comercial, pero obliga a mantener la atribución a "Lapillus-v3 by Davit Ghazaryan" y la mención de la conversión para Talkzz, según indica la model card.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo día; no hay validación comunitaria del artefacto.
- La model card remite al autor original para cualquier cuestión sobre el modelo base; los errores de la conversión se reportan en el repositorio Talkzz-models.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/suatkocar/Lapillus-v3-GGUF
- Modelo base: https://huggingface.co/davitlive5/Lapillus-v3
- Autor original: https://huggingface.co/davitlive5
- Talkzz: https://talkzz.app
- Código de conversión: https://github.com/suatkocar/Talkzz-models/tree/main/make
- Repositorio Talkzz-models: https://github.com/suatkocar/Talkzz-models
- Incidencias: https://github.com/suatkocar/Talkzz-models/issues
- transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
