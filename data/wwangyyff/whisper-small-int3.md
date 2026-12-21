# wwangyyff/whisper-small-int3

## Resumen

Whisper Small INT3 es una cuantización posterior al entrenamiento (post-training quantization) del modelo Whisper Small de OpenAI, publicada por el usuario wwangyyff bajo el marco "Extreme Quantize Anything". El modelo base es un transformer encoder-decoder de reconocimiento automático del habla (ASR) de 244 millones de parámetros, diseñado originalmente para transcripción multilingüe y traducción de voz. Esta versión reduce los pesos a INT3 con dos variantes de agrupación (G16 y G64), logrando archivos de entre 99 y 115 MB frente a los 483 MB del modelo original, con una degradación mínima en tasa de error de palabras (WER) sobre LibriSpeech en inglés.

La relevancia de esta ficha radica en su enfoque de compresión extrema: demuestra que es posible reducir un modelo ASR a 3 bits por peso manteniendo un WER cercano al original (3,391 % frente a 3,374 % en test-clean con G16). Sin embargo, el formato de pesos es un archivo NPZ personalizado que no es compatible directamente con `from_pretrained` de Transformers, y no se ha verificado aceleración real en inferencia de bajo bit. Es una propuesta experimental orientada a investigación y despliegue con restricciones severas de almacenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper) |
| Parametros totales | 244 millones (modelo base Whisper Small; el modelo cuantizado no declara recuento exacto) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (Whisper Small procesa ventanas de audio de 30 segundos) |
| Tipos de cuantizacion | INT3 con agrupación de 16 o 64 pesos por grupo (G16/G64); convoluciones y pesos posicionales en INT8; sesgos y normalizaciones en punto flotante |
| Idiomas soportados | No disponible (el modelo base es multilingüe, pero la evaluación solo cubre inglés) |
| Licencia | MIT |
| Formato de pesos | NPZ personalizado (archivos `whisper-small-int3-g16.npz` y `whisper-small-int3-g64.npz`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Whisper Small de OpenAI: un transformer encoder-decoder con atención estándar, diseñado para recibir espectrogramas de audio de 30 segundos y generar transcripciones o traducciones. La cuantización se aplica sobre los mapas lineales del encoder y decoder, la atención cruzada y el vocabulario compartido (tied vocabulary), todo en INT3 con grupos de 16 o 64 pesos. Las capas convolucionales y los pesos posicionales se mantienen en INT8, mientras que sesgos y normalizaciones permanecen en punto flotante.

El proceso de calibración utilizó 512 enunciados no etiquetados de LibriSpeech dev-clean con prefijos generados por el modelo profesor (teacher-generated prefixes). Se aplicaron correcciones de errores residuales, se retuvo la media del vocabulario y se ajustó la última LayerNorm del decoder frente a diferencias de logits candidatos. No se realizó entrenamiento adicional desde cero ni ajuste fino supervisado; se trata exclusivamente de una cuantización post-entrenamiento. El modelo original fue entrenado por OpenAI con 680.000 horas de audio etiquetado, pero esta versión no añade datos nuevos.

## Capacidades

- Reconocimiento automático del habla (ASR) en inglés, con evaluación sobre LibriSpeech test-clean y test-other.
- El modelo base es multilingüe, pero el autor no ha verificado el rendimiento en otros idiomas.
- Transcripción de audio de 16 kHz en formato WAV o FLAC.
- Decodificación greedy sin marcas de tiempo (timestamps) en la evaluación publicada.
- No soporta tool calling ni function calling (no es un modelo de lenguaje conversacional).
- No soporta agentes ni razonamiento multi-paso.
- No incluye modo thinking, visión ni audio más allá de la transcripción.
- El cargador incluido expande los pesos a punto flotante para la inferencia; no se ha validado aceleración en bajo bit.

## Casos de uso

- Transcripción de audio con restricciones extremas de almacenamiento: el archivo G64 ocupa 99 MB, lo que permite desplegar ASR en dispositivos embebidos o contenedores con cuotas de disco muy ajustadas, aceptando un WER de 7,942 % en test-other.
- Investigación en cuantización extrema: sirve como referencia reproducible para estudiar el impacto de INT3 con agrupación G16/G64 en modelos encoder-decoder, con calibración de 512 enunciados y corrección de LayerNorm final.
- Evaluación comparativa de métodos de compresión: permite contrastar el trade-off entre tamaño (99 vs 115 MB) y precisión (WER 7,942 % vs 7,706 % en test-other) frente a otras técnicas de cuantización.
- Prototipado de pipelines ASR en CPU: el cargador admite `--device cpu` y no requiere CUDA, lo que facilita pruebas en entornos sin GPU.
- Archivado y distribución de modelos: el formato NPZ con SHA256SUMS facilita la verificación de integridad en repositorios internos.
- Educación y demostraciones: el tamaño reducido permite incluir el modelo en materiales didácticos o talleres sin superar límites de descarga.

## Benchmarks y rendimiento

| Modelo | Tamano (MB) | test-clean WER (%) | test-other WER (%) |
|---|---:|---:|---:|
| Original (referencia) | 483,617 | 3,374 | 7,479 |
| whisper-small-int3-g16.npz | 114,785 | 3,391 | 7,706 |
| whisper-small-int3-g64.npz | 99,445 | 3,591 | 7,942 |

Los resultados se obtuvieron sobre los conjuntos completos LibriSpeech test-clean (2.620 enunciados) y test-other (2.939 enunciados), con decodificación greedy en inglés sin timestamps y transcripciones normalizadas antes de puntuar. No se han publicado resultados en otros idiomas, audio ruidoso en vivo ni grabaciones largas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el cargador expande los pesos a punto flotante, por lo que el consumo real se aproxima al del modelo Whisper Small original (244 millones de parámetros, aproximadamente 1 GB en FP32 o 500 MB en FP16).
- GPU recomendadas: no especificadas por el autor; el modelo base Whisper Small puede ejecutarse en GPUs consumer como RTX 3060, RTX 4090 o superiores, así como en A100/H100 para despliegues por lotes.
- Cabe en GPU consumer: sí, el modelo base Whisper Small es ligero; la versión cuantizada no reduce el consumo en inferencia porque se expande a flotante.
- Opciones de despliegue: el autor proporciona `transcribe_one.py` y `packasr.load_pack` con Python 3.12 y el paquete OpenAI Whisper. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; el autor indica que no se ha verificado aceleración en inferencia de bajo bit.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER test-clean (%) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Whisper Small original | 244 M | 30 s de audio | 3,374 | MIT | Hugging Face (openai/whisper-small) |
| Whisper Small INT3 G16 | 244 M (cuantizado a INT3) | 30 s de audio | 3,391 | MIT | Hugging Face (wwangyyff/whisper-small-int3) |
| Whisper Small INT3 G64 | 244 M (cuantizado a INT3) | 30 s de audio | 3,591 | MIT | Hugging Face (wwangyyff/whisper-small-int3) |

No se dispone de datos de otros modelos comparables en la información proporcionada. La comparativa se limita a las tres variantes del mismo modelo base.

## Limitaciones y advertencias

- El rendimiento solo se ha evaluado en inglés sobre LibriSpeech; no se ha establecido el comportamiento en otros idiomas, audio ruidoso en vivo ni grabaciones largas.
- El formato NPZ personalizado no es compatible con `from_pretrained` de Transformers; requiere el cargador incluido (`packasr.load_pack` o `transcribe_one.py`).
- El cargador expande los pesos a punto flotante, por lo que no se obtiene ahorro de memoria en inferencia ni aceleración verificada en bajo bit; las ratios de tamaño solo describen el almacenamiento.
- La cuantización INT3 introduce degradación medible: el WER en test-other sube de 7,479 % a 7,706 % (G16) y 7,942 % (G64).
- Riesgo de alucinación: no evaluado en la información disponible; los modelos Whisper son conocidos por generar texto plausible en silencios o audio ambiguo, pero el autor no reporta métricas al respecto.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Restricciones de licencia: MIT permite uso comercial, pero el modelo base y el cargador tienen avisos MIT separados que deben respetarse.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- La fecha de creación (2026-12-21) es posterior a la información de referencia disponible; se recomienda verificar la vigencia del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wwangyyff/whisper-small-int3
- Modelo base: https://huggingface.co/openai/whisper-small
- Repositorio OpenAI Whisper: https://github.com/openai/whisper
- Paper Whisper: https://arxiv.org/abs/2212.04356
- Paper Qronos (Extreme Quantize Anything): https://arxiv.org/abs/2505.11695
- LibriSpeech: https://www.openslr.org/12/
