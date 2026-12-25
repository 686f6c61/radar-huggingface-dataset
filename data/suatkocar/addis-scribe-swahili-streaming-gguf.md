# suatkocar/addis-scribe-swahili-streaming-GGUF

## Resumen

Addis Scribe Streaming Swahili (GGUF) es una conversión al formato GGUF del modelo de reconocimiento automático del habla `addisai/addis-scribe-swahili-streaming`, desarrollado por Addis AI para transcribir voz en suajili en modo streaming. El autor de esta conversión, suatkocar, ha empaquetado los pesos en un único archivo cuantizado a 4 bits para que pueda ejecutarse localmente sin conexión, por ejemplo en un Mac, mediante la librería `transcribe.cpp`. Se trata de una cuantización pura: no hay reentrenamiento ni ajuste posterior, solo la escritura de los pesos en formato GGUF y el redondeo de las matrices grandes a 4 bits.

El modelo cuenta con 637.991.968 parámetros y está especializado exclusivamente en suajili (`sw`), con una arquitectura híbrida de reconocimiento de voz por streaming derivada de la familia NVIDIA Nemotron. La relevancia de esta ficha radica en que ofrece una vía práctica para desplegar ASR de suajili en local con un archivo de 496 MB, sin dependencias de red ni infraestructura de servidores, lo que lo hace atractivo para aplicaciones de dictado y transcripción en entornos con conectividad limitada.

El repositorio tiene un tamaño de 0,5 GB y una única variante cuantizada (`Q4_K_M`). No se han publicado métricas propias en esta conversión: el autor remite a la página del modelo original para evaluar la calidad de la transcripción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible en detalle (modelo ASR por streaming derivado de la familia NVIDIA Nemotron 3.5 ASR Streaming 0.6B; decodificador CTC eliminado en la conversión) |
| Parámetros totales | 637.991.968 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q4_K_M (GGUF, 4 bits); no se publican otras variantes |
| Idiomas soportados | Suajili (`sw`) |
| Licencia | OpenMDW 1.1 |
| Formato de pesos | GGUF (un único archivo, 496 MB, SHA-256 `d472d8cba370cbcfdd5ea0136403f42c0f0140e750b9ff7404d9f3b6dd7a8d4a`) |

## Arquitectura y entrenamiento

El modelo original `addisai/addis-scribe-swahili-streaming` está construido a partir de `nemotron-3.5-swahili-streaming-asr` de Tonykip, que a su vez se basa en Nemotron 3.5 ASR Streaming 0.6B de NVIDIA. Se trata, por tanto, de un modelo de reconocimiento automático del habla orientado a streaming, es decir, pensado para transcribir audio conforme llega, no solo por lotes completos. La model card menciona que el modelo original dispone de un segundo decodificador CTC, que la conversión a GGUF elimina; no se detalla en la información disponible el mecanismo exacto de decodificación del decodificador principal ni los datos de entrenamiento utilizados.

Esta variante GGUF es una conversión de pesos sin entrenamiento adicional: según el autor, los pesos del archivo `.nemo` (commit `f9d46013`) se reescribieron en formato GGUF y las matrices grandes se redondearon a 4 bits. El proceso de conversión está documentado en el repositorio `suatkocar/Talkzz-models`, carpeta `make`. No hay datos disponibles sobre número de tokens de entrenamiento, composición del dataset, uso de RLHF/DPO ni innovaciones técnicas específicas del modelo original.

## Capacidades

- Reconocimiento automático del habla en suajili con flujo de streaming.
- Transcripción offline: el archivo GGUF funciona sin conexión a internet.
- Entrada de audio en formato WAV, 16 kHz, un solo canal (requisito indicado en la model card).
- Ejecución local en equipos personales mediante `transcribe.cpp` 0.6.0.
- Uso previsto en dictado, según el propio autor (Talkzz lo emplea para esa finalidad).
- No se documentan capacidades de traducción, identificación de idioma, emoción ni separación de hablantes.

## Casos de uso

- Dictado en local: transcribir notas de voz en suajili con `transcribe-cli -m addis-scribe-swahili-streaming-Q4_K_M.gguf recording.wav`, sin conexión, aprovechando el flujo de streaming para convertir audio a texto conforme se graba.
- Aplicaciones de escritorio sin internet: integrar la transcripción en editores o aplicaciones de notas que operen en entornos con conectividad limitada, ya que el modelo cabe en 496 MB y no requiere servidor.
- Atención al cliente en suajili: generar transcripciones de llamadas o mensajes de voz para su posterior indexación o análisis, con la ventaja de que el modelo está especializado en esa lengua.
- Investigación lingüística: obtener transcripciones de entrevistas o corpus orales en suajili de forma reproducible y gratuita mediante herramientas open source.
- Accesibilidad: subtitulado o transcripción de audio en suajili para personas con discapacidad auditiva, usando un archivo único desplegable en local.
- Prototipado rápido de pipelines ASR: ejecutar el modelo en Mac o en máquinas sin GPU dedicada gracias a la cuantización Q4_K_M, antes de escalar a una versión sin cuantizar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a la página del modelo original (`addisai/addis-scribe-swahili-streaming`) para evaluar la calidad de la transcripción, pero no incluye métricas (WER, CER, etc.) en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; el archivo Q4_K_M ocupa 496 MB, por lo que el modelo debe caber holgadamente en memoria de cualquier equipo reciente.
- GPU recomendadas: no disponibles; la model card menciona su uso en Mac sin conexión, sin especificar hardware concreto.
- ¿Cabe en consumer GPU? Con 496 MB de pesos, es compatible por espacio con cualquier GPU de consumo actual, aunque no se han publicado requisitos oficiales.
- Opciones de despliegue: `transcribe.cpp` 0.6.0 (herramienta indicada por el autor), con el binario `transcribe-cli`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de otros modelos comparables en la información proporcionada; no es posible elaborar una comparativa fiable con métricas.

| Modelo | Parámetros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| suatkocar/addis-scribe-swahili-streaming-GGUF | 637.991.968 | No disponible | OpenMDW 1.1 | GGUF (Q4_K_M) |
| addisai/addis-scribe-swahili-streaming (original) | No disponible | No disponible | OpenMDW 1.1 | `.nemo` |
| nemotron-3.5-swahili-streaming-asr (Tonykip) | No disponible | No disponible | OpenMDW 1.1 | No disponible |
| Nemotron 3.5 ASR Streaming 0.6B (NVIDIA) | 0.6B (família) | No disponible | OpenMDW 1.1 | No disponible |

## Limitaciones y advertencias

- Solo soporta suajili (`sw`); no está entrenado para otros idiomas.
- Es una conversión sin reentrenamiento: la calidad de transcripción es la del modelo original, no se ha validado en este archivo.
- La conversión elimina el segundo decodificador CTC del modelo original.
- La cuantización Q4_K_M a 4 bits puede degradar ligeramente la precisión frente a los pesos originales en `.nemo`.
- Requiere audio WAV a 16 kHz y un solo canal; no se documenta soporte para otros formatos o frecuencias.
- El repositorio no tiene descargas ni likes en el momento de la ficha, y el autor pide reportar problemas del archivo en su repositorio de GitHub, no a Addis AI.
- La licencia es OpenMDW 1.1: conviene revisar sus términos antes de uso comercial y conservar las atribuciones exigidas por el autor (Addis AI, Tonykip y NVIDIA).
- No hay benchmarks publicados para esta conversión, por lo que la evaluación en producción debe hacerse con datos propios.

## Enlaces

- Hugging Face: https://huggingface.co/suatkocar/addis-scribe-swahili-streaming-GGUF
- Modelo original: https://huggingface.co/addisai/addis-scribe-swahili-streaming
- Repositorio de conversión: https://github.com/suatkocar/Talkzz-models/tree/main/make
- Incidencias del archivo: https://github.com/suatkocar/Talkzz-models/issues
- Herramienta transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Addis AI: https://addisassistant.com
- Talkzz: https://talkzz.app
