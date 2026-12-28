# strangelab/Whisper-Hindi2Hinglish-Swift-GGUF

## Resumen

Whisper-Hindi2Hinglish-Swift-GGUF es una conversión a formato GGUF del modelo de reconocimiento automático de voz Oriserve/Whisper-Hindi2Hinglish-Swift, publicada por el usuario strangelab el 17 de diciembre de 2026. Su objetivo es transcribir voz que mezcla hindi e inglés (hinglish) produciendo únicamente texto en caracteres latinos romanizados, de modo que una frase como «कल meeting है» se transcriba como «kal meeting hai» en lugar de en devanagari.

El modelo base es un Whisper de 72.610.400 parámetros, y el archivo cuantizado en Q8_0 ocupa unos 85 MB. Está pensado para dictado sin conexión en la aplicación Hex 3.8.1 (macOS, motor con Metal) y para la herramienta de línea de comandos transcribe.cpp 0.6.0. Su relevancia radica en que elimina el problema de los sistemas Whisper estándar, que suelen devolver la parte hindi en devanagari y dificultan el uso en interfaces de dictado que esperan texto latino.

La model card documenta una evaluación sobre 123 clips mixtos de 21 hablantes adultos (HiACC adult test), en la que Swift Q8_0 retuvo 557 de 693 palabras latinas de referencia y no emitió ningún carácter no latino en sus 123 salidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder para reconocimiento automático de voz) |
| Parametros totales | 72.610.400 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (archivo GGUF de aproximadamente 85 MB); existe también una versión Q5_1 .bin de 60 MB publicada por otro autor |
| Idiomas soportados | hi, en (salida en hinglish romanizado; se recomienda seleccionar inglés como idioma) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF, safetensors (modelo base original) |

## Arquitectura y entrenamiento

El modelo es una cuantización a GGUF del checkpoint Oriserve/Whisper-Hindi2Hinglish-Swift, que a su vez deriva de la arquitectura Whisper (encoder-decoder transformer con atención, entrenada originalmente para transcripción de voz). Con 72,6 millones de parámetros, corresponde a una versión pequeña de la familia Whisper. La cuantización Q8_0 conserva los pesos en 8 bits y reduce el tamaño del archivo a unos 85 MB, apta para inferencia local en CPU o GPU con Metal.

La model card no detalla el conjunto de datos de entrenamiento del modelo base, el número de tokens de audio utilizados, ni si hubo ajuste fino con RLHF o DPO. Se sabe que el modelo base fue ajustado específicamente para producir transcripciones en hinglish romanizado (letras latinas para palabras hindi) y que el autor de la conversión lo evaluó con el motor Hex 3.8.1 sobre Apple M4 con Metal, usando el conjunto HiACC adult test. No hay información disponible sobre innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Reconocimiento automático de voz (ASR) para voz en hindi, inglés y su mezcla (hinglish).
- Transcripción con salida exclusiva en caracteres latinos romanizados, sin devanagari, según la evaluación del autor.
- Dictado sin conexión en la aplicación Hex 3.8.1 mediante la opción «Add model file».
- Uso desde línea de comandos con transcribe.cpp 0.6.0 sobre archivos WAV mono de 16 kHz.
- Funciona con archivos GGUF y no requiere un segundo modelo auxiliar.
- Selección de idioma: se recomienda configurar «English» incluso cuando la mayoría del habla es hindi.
- No se documentan capacidades de tool calling, agentes, visión, audio más allá de ASR, ni razonamiento multi-paso.

## Casos de uso

- Dictado personal en hinglish: el modelo permite dictar frases mezclando hindi e inglés en aplicaciones que esperan texto latino, gracias a que su salida no contiene caracteres no latinos en la evaluación realizada.
- Integración en la aplicación Hex en macOS: siguiendo las instrucciones de la model card, se importa el archivo GGUF con «Add model file…», se elige «Hinglish Swift - select English» y se configura el idioma en inglés para obtener transcripciones romanizadas.
- Transcripción por lotes con transcribe.cpp: para pipelines locales de transcripción de grabaciones WAV mono de 16 kHz, el comando `transcribe-cli -m Whisper-Hindi2Hinglish-Swift-Q8_0.gguf -l en --timestamps none clip.wav` produce texto hinglish sin necesidad de red.
- Asistentes de voz para usuarios indios: en interfaces de chat o asistencia donde el usuario habla mezclando hindi e inglés y la salida debe ser legible en teclado latin, el modelo reduce la necesidad de transliteración posterior.
- Prototipado de sistemas de subtitulado para contenido informal: el modelo base original (Oriserve) puede usarse para generar subtítulos en texto romanizado en videos o podcasts con habla mixta.
- Evaluación comparativa de ASR: como referencia de bajo tamaño para comparar sistemas ASR en tareas de retención de palabras latinas y ausencia de mezcla de scripts, usando las mismas métricas de la model card.
- Aplicaciones de accesibilidad en dispositivos con recursos limitados: el archivo de 85 MB y una arquitectura de 72 millones de parámetros permiten ejecutarlo en portátiles y dispositivos Apple con Metal sin necesidad de GPU dedicada grande.

## Benchmarks y rendimiento

Los resultados declarados en el model-index y la model card, obtenidos sobre HiACC adult test (123 clips mixtos de 21 hablantes adultos, 693 palabras latinas de referencia, motor Hex 3.8.1):

| Modelo y ajuste | Descarga | Palabras latinas retenidas / 693 | Clips que conservan todas / 123 | Clips con otros alfabetos / 123 |
|---|---:|---:|---:|---:|
| Swift Q8_0 · English | 85 MB | 557 | 50 | 0 |
| Apex Q8_0 · English | 886 MB | 591 | 66 | 15 |
| Hinglish Nano Q8_0 · English | 528 MB | 183 | 5 | 0 |
| Whisper large-v3-turbo Q8_0 · Auto | 886 MB | 410 | 29 | 60 |

Nota de la model card: la métrica cuenta ocurrencias de palabras de referencia escritas igual, ignorando mayúsculas, puntuación y orden. No evalúa palabras extra, calidad de traducción ni ortografía hindi. Tampoco se publican resultados de MMLU, HumanEval, GSM8K u otros benchmarks generales.

Además, la model card indica que la versión Q5_1 .bin de 60 MB (rohitag13/whisper-hindi2hinglish-swift-GGUF) y este GGUF mantuvieron 419 de 450 palabras inglesas listadas en 61 grabaciones de tres guiones cortos. Hex 3.8.1 rechazó el .bin durante la importación y aceptó el GGUF.

## Requisitos de hardware

- VRAM estimada: no disponible explícitamente; el archivo Q8_0 ocupa unos 85 MB y el modelo tiene 72,6 millones de parámetros, por lo que cabe en tarjetas consumer.
- GPU recomendadas: no se especifican; la evaluación se realizó en Apple M4 con Metal, lo que indica que funciona en hardware Apple Silicon.
- GPU consumer: cabe en tarjetas consumer con muy poca memoria (no se han publicado requisitos mínimos).
- Opciones de despliegue: Hex 3.8.1 (aplicación de escritorio en macOS con opción «Add model file») y transcribe.cpp 0.6.0 (CLI). No se documentan otros runners como vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la información suministrada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en HiACC adult test | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Whisper-Hindi2Hinglish-Swift-GGUF (este modelo) | 72.610.400 | no disponible | 557/693 palabras latinas; 0/123 clips con otros alfabetos | apache-2.0 | Hugging Face (GGUF) |
| Apex Q8_0 (referencia comparativa, no detallado) | no disponible | no disponible | 591/693; 15/123 clips con otros alfabetos | no disponible | comparado en la model card |
| Hinglish Nano Q8_0 | no disponible | no disponible | 183/693; 0/123 clips con otros alfabetos | no disponible | comparado en la model card |
| Whisper large-v3-turbo Q8_0 | no disponible | no disponible | 410/693; 60/123 clips con otros alfabetos | no disponible | comparado en la model card |

Los parámetros y la licencia de los modelos comparados no se detallan en la información disponible, salvo el tamaño de descarga de cada archivo en la tabla de benchmarks anterior.

## Limitaciones y advertencias

- La salida está pensada para hinglish romanizado; si se necesita devanagari, hay que usar otro reconocedor, según la model card.
- El modelo se recomienda con el idioma configurado en inglés incluso cuando la mayor parte del habla sea hindi; no hay datos sobre el comportamiento con otros ajustes.
- La métrica de palabras retenidas no evalúa palabras extra, traducción ni ortografía hindi, por lo que los resultados deben interpretarse con cautela.
- El rendimiento en el conjunto de prueba es bajo en clips completamente correctos: 50 de 123 clips conservaron todas las palabras latinas de referencia.
- No se han publicado datos sobre sesgos, alucinación, latencia o throughput.
- Restricciones de licencia: apache-2.0 permite uso comercial y redistribución, pero debe conservarse la atribución; el modelo base tiene su propia licencia (no detallada en esta información).
- Para producción: es necesario revisar nombres, cifras y horas antes de enviar una transcripción, según la advertencia de la model card.
- El archivo .bin Q5_1 alternativo fue rechazado por Hex 3.8.1 en la importación, aunque es aceptado por transcribe.cpp; este GGUF no tuvo ese problema.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/strangelab/Whisper-Hindi2Hinglish-Swift-GGUF
- Modelo base: https://huggingface.co/Oriserve/Whisper-Hindi2Hinglish-Swift
- Hex 3.8.1 (releases): https://github.com/anomalyco/hex/releases/tag/v3.8.1
- transcribe.cpp 0.6.0 (releases): https://github.com/handy-computer/transcribe.cpp/releases/tag/v0.6.0
- Motor transcribe.cpp usado en la evaluación: https://github.com/anomalyco/transcribe.cpp/tree/48a100638f108a5c65ebce08658fb05a08cdf000
- Dataset HiACC adult test: https://huggingface.co/datasets/Trelis/hiacc-adult-test-eval
- Archivo GGUF directo: https://huggingface.co/strangelab/Whisper-Hindi2Hinglish-Swift-GGUF/resolve/main/Whisper-Hindi2Hinglish-Swift-Q8_0.gguf
- Versión Q5_1 .bin de 60 MB: https://huggingface.co/rohitag13/whisper-hindi2hinglish-swift-GGUF
