# shiblynomanretro/kotha-koli

## Resumen

kotha-koli es un paquete de inferencia para reconocimiento automático del habla (ASR) en bengalí, publicado por el usuario shiblynomanretro. No aporta pesos acústicos nuevos: combina el modelo acústico Whisper Small BN CTC V2 de Noobbbbb (12 bloques, arquitectura Whisper Small) con un modelo de lenguaje de trigramas de palabras y el scorer de CTC Fast del mismo autor, ofreciendo una decodificación por haz (beam search) optimizada para ejecutarse en CPU.

El problema que aborda es la transcripción de voz en bengalí en entornos sin GPU, donde la decodificación greedy de un modelo CTC pequeño pierde precisión. La integración añade búsqueda por haz con un trigrama de palabras y un bonus de palabras, lo que en una evaluación emparejada sobre FLEURS bengalí reduce el WER del 23,79 % al 19,44 % y el CER del 5,98 % al 5,18 % respecto a la decodificación greedy, manteniendo los mismos pesos acústicos.

Es relevante ahora porque demuestra que, para lenguas de recursos limitados como el bengalí, mejoras de decodificación con modelos de lenguaje ligeros (sin dependencias nativas como KenLM, con un scorer en Python puro) pueden dar ganancias medibles sin reentrenar el modelo acústico. El paquete descarga aproximadamente 210 MB de activos fijados en la primera ejecución y procesa ventanas de 30 segundos a 16 kHz mono.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper Small (encoder-decoder transformer, 12 bloques) con cabeza CTC y decodificación beam search con trigrama de palabras |
| Parametros totales | no disponible (Whisper Small, aproximadamente 244 M según arquitectura base, dato no confirmado en la información) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventanas de audio de 30 segundos |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | bengalí (bn) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (el paquete descarga activos upstream fijados; el scorer usa lm_kn3_counts.tsv.gz) |

## Arquitectura y entrenamiento

El componente acústico es Whisper Small BN CTC V2 de Noobbbbb, un Whisper Small de 12 bloques adaptado al bengalí con salida CTC. Sobre esas salidas acústicas, kotha-koli aplica una decodificación por haz (ancho 32, peso de LM 0,5 y bonus de palabra 1,0) guiada por un modelo de trigramas de palabras (lm_kn3_counts.tsv.gz) procedente de Whisper Small BN CTC Fast. Los pesos del modelo Fast no se utilizan: solo sus recuentos de lenguaje.

No se dispone de información sobre el corpus de entrenamiento del modelo acústico, el número de tokens, la composición del dataset ni si hubo ajuste por RLHF o DPO. La evaluación emparejada del paquete se realizó sobre los primeros 40 archivos WAV en orden de archivo del conjunto de test FLEURS bengalí: 36 referencias normalizadas distintas, 782 palabras y 538,98 segundos de voz. Se normalizó con NFC, caracteres del bloque Unicode bengalí y espacios colapsados, y los errores se agregaron por distancia de edición entre clips.

## Capacidades

- Transcripción de voz a texto en bengalí con salida en escritura bengalí.
- Decodificación greedy (modo `--greedy`) o beam search con trigrama de palabras (modo por defecto).
- Ejecución en CPU sin GPU, con conversión automática a mono 16 kHz y procesamiento en ventanas de 30 segundos.
- Inferencia offline mediante `--model-dir` y `--counts` con los activos locales.
- Scorer en Python puro, sin necesidad de enlaces nativos de KenLM.
- No soporta tool calling, agentes, visión ni audio más allá de la transcripción.
- No genera puntuación en la salida.

## Casos de uso

- Transcripción de reuniones y notas de voz en bengalí en portátiles sin GPU: el pipeline acepta WAV mono 16 kHz y procesa ventanas de 30 s en CPU, lo que permite transcribir grabaciones largas por lotes sin infraestructura especial.
- Subtitulado de vídeos en bengalí en entornos de edición: la reducción de WER del 23,79 % al 19,44 % frente a greedy hace viable la generación de borradores de subtítulos que luego se revisan manualmente.
- Archivado y búsqueda de audio histórico en bengalí: la transcripción offline (`--model-dir` y `--counts`) permite indexar colecciones sin conexión a internet ni dependencias nativas.
- Investigación en ASR para lenguas de recursos limitados: el paquete sirve como línea base reproducible para comparar decodificadores CTC con y sin modelo de lenguaje de trigramas.
- Integración en aplicaciones de accesibilidad para hablantes de bengalí: el modelo cabe en CPU y no requiere GPU, lo que reduce el coste de despliegue en dispositivos modestos.
- Evaluación de calidad de decodificación: el script permite alternar entre greedy y beam para medir el impacto del LM en un dominio concreto antes de fijar la configuración de producción.

## Benchmarks y rendimiento

Evaluación emparejada sobre los primeros 40 WAV de FLEURS bengalí (36 referencias normalizadas, 782 palabras, 538,98 s). Mismos activos acústicos V2 en ambos decodificadores; beam width 32, LM weight 0,5, word bonus 1,0.

| Decodificador | Errores de palabra | WER | CER |
|---|---:|---:|---:|
| Greedy | 186 | 23,79 % | 5,98 % |
| Beam con trigrama | 152 | 19,44 % | 5,18 % |

Los errores de palabra disminuyeron en 23 clips, aumentaron en 8 y empataron en 9.

## Requisitos de hardware

- VRAM estimada: no aplica para el modo previsto; el paquete está diseñado para inferencia en CPU.
- GPU recomendadas: no disponibles; no se documenta uso de GPU.
- Cabe en consumer GPU: no disponible (no se proporcionan requisitos de GPU).
- Despliegue: script CLI `transcribe.py` con Python 3.11 en entorno virtual; descarga de activos fijados de aproximadamente 210 MB en el primer uso; soporte offline con `--model-dir` y `--counts`; no se documenta integración con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (FLEURS bn) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kotha-koli (Whisper Small BN CTC V2 + trigrama) | no disponible (base Whisper Small) | 30 s por ventana | WER 19,44 %, CER 5,18 % | Apache 2.0 | Hugging Face |
| Whisper Small BN CTC V2 (Noobbbbb) | no disponible (base Whisper Small) | 30 s por ventana | no disponible (mismos activos acústicos que kotha-koli) | no disponible en la información | Hugging Face |
| Whisper Small BN CTC Fast (Noobbbbb) | no disponible | 30 s por ventana | no disponible | no disponible en la información | Hugging Face |

No se dispone de datos de benchmarks de los modelos upstream ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- La evaluación se limita a 40 clips de habla leída de FLEURS; el rendimiento en conversaciones espontáneas, dialectos regionales y ruido de fondo no está verificado.
- El decodificador puede sustituir palabras por otras plausibles, partir palabras en los límites de ventana y emitir texto para segmentos sin voz.
- La salida omite puntuación y usa únicamente escritura bengalí.
- Los sesgos del modelo acústico y del LM de trigramas no están documentados.
- Riesgo de alucinación en segmentos no verbales o ruidosos, agravado por el bonus de palabras del LM.
- Licencia Apache 2.0 en el paquete; las condiciones de los activos upstream deben consultarse en sus repositorios.
- `pyctcdecode` puede emitir un aviso por la ausencia de enlaces de KenLM, aunque el scorer en Python puro funciona sin ellos.
- El audio y las transcripciones de la evaluación no se incluyen en la release.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/shiblynomanretro/kotha-koli
- Modelo base Whisper Small BN CTC V2: https://huggingface.co/Noobbbbb/whisper-small-bn-ctc
- Modelo Whisper Small BN CTC Fast: https://huggingface.co/Noobbbbb/whisper-small-bn-ctc-fast
- Conjunto de datos FLEURS: https://huggingface.co/datasets/google/fleurs
