# suatkocar/whisper-large-v3-ca-punctuated-3370h-GGUF

## Resumen

`suatkocar/whisper-large-v3-ca-punctuated-3370h-GGUF` es una conversión a formato GGUF del modelo de reconocimiento automático del habla (ASR) `BSC-LT/whisper-large-v3-ca-punctuated-3370h`, desarrollado por la Language Technologies Unit del Barcelona Supercomputing Center (BSC). El modelo original parte de Whisper large v3 de OpenAI y ha sido ajustado específicamente para catalán con puntuación, entrenado sobre 3370 horas de audio según indica el nombre del checkpoint base.

La aportación de esta ficha no es un nuevo entrenamiento, sino la cuantización a 4 bits (Q4_K) de las matrices del checkpoint base en un único archivo GGUF de 902 MB, pensado para ejecutarse con la librería `transcribe.cpp` en equipos sin conexión, incluidos Mac. El autor del modelo (suatkocar) lo utiliza en la aplicación de dictado Talkzz.

Su relevancia reside en que permite desplegar un ASR en catalán de calidad large-v3 en hardware modesto y sin dependencias de nube, algo poco habitual para una lengua de recursos medios como el catalán, con licencia Apache 2.0 que facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper large v3 (transformer encoder-decoder para ASR), cuantizado a GGUF |
| Parametros totales | 1.543.516.688 (~1,54 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper, no especificada en la ficha) |
| Tipos de cuantizacion | Q4_K (4 bits) en un único archivo GGUF |
| Idiomas soportados | Catalán (ca) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (902 MB, `bsc-catalan-whisper-large-v3-Q4_K.gguf`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es Whisper large v3 de OpenAI: un transformer encoder-decoder entrenado para transcripción y traducción de voz, con alrededor de 1550 millones de parámetros en el modelo original. El checkpoint base `BSC-LT/whisper-large-v3-ca-punctuated-3370h` fue ajustado por el BSC sobre 3370 horas de audio en catalán para mejorar la transcripción y generar puntuación correcta en esta lengua.

Esta versión GGUF no añade entrenamiento: según la model card del autor, los números de `pytorch_model-00001-of-00002.bin` (commit `5a5fb60f`) se escribieron en formato GGUF y las matrices grandes se redondearon a 4 bits. El script de conversión está publicado en el repositorio `suatkocar/Talkzz-models`. No se dispone de información detallada sobre la composición del dataset de ajuste ni sobre el uso de RLHF/DPO en el modelo base; esos datos corresponden a la página del BSC.

## Capacidades

- Reconocimiento automático del habla en catalán (transcripción a texto).
- Salida con puntuación gracias al ajuste específico del checkpoint base.
- Ejecución local sin conexión mediante `transcribe.cpp` (versión 0.6.0).
- Formato de entrada: audio WAV a 16 kHz, un solo canal.
- Soporte multilingüe: limitado al catalán (`ca`), según los metadatos del Hub.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión, audio generativo ni modo de razonamiento.

## Casos de uso

- Dictado por voz en catalán: la aplicación Talkzz emplea este archivo para convertir dictado en texto puntuado en equipos Mac, sin conexión a internet, gracias al único GGUF de 902 MB.
- Subtitulado de vídeos y audios en catalán: se puede invocar `transcribe-cli` sobre grabaciones WAV de 16 kHz mono para generar transcripciones puntuadas de materiales educativos, institucionales o de medios locales.
- Actas de reuniones y notas de voz: transcripción por lotes de grabaciones internas en entornos con requisitos de privacidad, al ejecutarse de forma completamente local sin envío de audio a servicios externos.
- Investigación en lenguas de recursos medios: el modelo sirve como punto de partida reproducible para evaluar ASR en catalán y para comparar cuantización Q4_K frente al checkpoint original en precisión de transcripción.
- Integración en flujos de accesibilidad: generación de texto a partir de audio para personas con dificultades auditivas o para contenidos de administración pública en catalán.
- Aplicaciones de línea de comandos o escritorio: al ser un único archivo GGUF compatible con `transcribe.cpp`, encaja en herramientas CLI y apps de escritorio sin servicio de inferencia aparte.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a la página del modelo base (`BSC-LT/whisper-large-v3-ca-punctuated-3370h`) para conocer el rendimiento; en esta ficha no hay cifras de WER, MMLU ni otros conjuntos.

## Requisitos de hardware

- VRAM estimada: el archivo GGUF ocupa 902 MB; en inferencia se requiere aproximadamente 1 GB de memoria más el espacio de trabajo activo (no cuantificado exactamente en la información disponible).
- Cabe en GPU de consumo: con menos de 2 GB de memoria de pesos, es viable en GPUs de consumo (por ejemplo, RTX 3060, RTX 4090) y en Mac con Apple Silicon; no se especifican modelos concretos probados.
- Ejecución en CPU: al ser un único GGUF Q4_K, es adecuado para ejecución en CPU y en equipos Mac sin GPU dedicada, según indica el autor.
- Despliegue: `transcribe.cpp` 0.6.0 con `transcribe-cli -m bsc-catalan-whisper-large-v3-Q4_K.gguf recording.wav`. No se documentan soportes para vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `suatkocar/whisper-large-v3-ca-punctuated-3370h-GGUF` (Q4_K) | ~1,54 B | no disponible | sin benchmarks publicados aquí | Apache 2.0 | GGUF, 902 MB, Hugging Face |
| `BSC-LT/whisper-large-v3-ca-punctuated-3370h` (original) | ~1,54 B | no disponible | remite a su página del Hub | Apache 2.0 | pesos PyTorch, Hugging Face |
| Whisper large v3 de OpenAI | ~1,54 B | audio de 30 s (modelo original) | no disponible en esta ficha | Apache 2.0 | múltiples formatos |
| Otros modelos ASR en catalán de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo cubre catalán; no está pensado para transcripción multilingüe ni para otros idiomas.
- La cuantización Q4_K puede introducir pérdida de precisión en la transcripción respecto al checkpoint original; no se han publicado métricas comparativas.
- Riesgo de alucinación típico de Whisper en segmentos de silencio, ruido o audio ininteligible.
- Entrada limitada a WAV de 16 kHz y un canal según la model card; no se documentan otros formatos.
- La licencia Apache 2.0 permite uso comercial, pero el autor pide conservar las atribuciones al BSC, a OpenAI como origen y a Talkzz como conversor al redistribuir el archivo.
- Los errores del archivo GGUF deben reportarse en el repositorio de Talkzz; las dudas sobre la calidad del modelo corresponden al BSC.
- Las etiquetas de metadatos indican 0 descargas y 0 likes en el Hub en el momento de la consulta, por lo que no hay validación comunitaria documentada.

## Enlaces

- Hugging Face: https://huggingface.co/suatkocar/whisper-large-v3-ca-punctuated-3370h-GGUF
- Modelo base (BSC): https://huggingface.co/BSC-LT/whisper-large-v3-ca-punctuated-3370h
- Repositorio de conversión: https://github.com/suatkocar/Talkzz-models/tree/main/make
- Issues del conversor: https://github.com/suatkocar/Talkzz-models/issues
- Librería transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Aplicación Talkzz: https://talkzz.app
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
