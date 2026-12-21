# wwangyyff/whisper-base-int3

## Resumen

`wwangyyff/whisper-base-int3` es una cuantización post-entrenamiento a 3 bits (INT3) del modelo de reconocimiento automático del habla OpenAI Whisper Base, publicada por el usuario wwangyyff bajo el marco de trabajo "Extreme Quantize Anything". El modelo original es un transformer encoder-decoder de OpenAI (arquitectura Whisper, aproximadamente 74 millones de parámetros) orientado a transcripción multilingüe; esta versión mantiene la misma arquitectura y funcionalidad, pero comprime los pesos lineales del encoder y decoder, la atención cruzada y el vocabulario compartido a INT3 con agrupación de 16 o 64 pesos por grupo.

La relevancia de esta ficha radica en que demuestra la viabilidad de cuantizar a 3 bits un modelo de voz con pérdidas moderadas de precisión: el archivo G16 ocupa 35,17 MB frente a los 145,26 MB del original (una reducción de aproximadamente 4,1x), con un WER en `test-clean` de 5,576 % frente al 4,992 % de referencia, y el G64 ocupa 30,62 MB con un WER de 5,646 % en `test-clean` y 13,265 % en `test-other`. Es un modelo de nicho, con 0 descargas y 0 likes en el momento de la consulta, pensado para despliegues con restricciones extremas de almacenamiento o memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper Base de OpenAI) |
| Parametros totales | Aproximadamente 74 millones (modelo base original; no se indica el recuento exacto tras la cuantización) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible (ventana de audio de 30 segundos propia de Whisper; no se detalla en la model card) |
| Tipos de cuantizacion | INT3 con grupos de 16 (G16) o 64 (G64) pesos; INT8 para pesos convolucionales y posicionales; sesgos y normalizaciones en punto flotante |
| Idiomas soportados | No disponibles (el modelo base es multilingüe, pero la evaluación publicada es solo en inglés) |
| Licencia | MIT |
| Formato de pesos | NPZ (archivo empaquetado propio, cargado con `packasr.load_pack`); no compatible con `from_pretrained` de Transformers |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Whisper Base de OpenAI: un encoder que procesa espectrogramas log-Mel de 80 canales y un decoder autorregresivo que genera tokens de texto, con atención cruzada entre ambos. La cuantización se aplica sobre los mapas lineales del encoder y del decoder, la atención cruzada y el vocabulario compartido (tied vocabulary) a 3 bits, con dos configuraciones de agrupación: G16 (16 pesos por grupo) y G64 (64 pesos por grupo). Los pesos convolucionales y posicionales se mantienen en INT8, y los sesgos y capas de normalización permanecen en punto flotante.

El proceso de calibración utilizó 512 enunciados sin etiquetar de LibriSpeech `dev-clean`, con prefijos generados por el modelo profesor. Se aplicaron correcciones de errores residuales, se conservó la media del vocabulario y se ajustó la última LayerNorm del decoder contra diferencias de logits candidatas. No se realizó reentrenamiento ni ajuste fino adicional; se trata de una cuantización post-entrenamiento pura. La evaluación se hizo con decodificación greedy sin timestamps sobre los conjuntos completos `test-clean` (2.620 enunciados) y `test-other` (2.939 enunciados) de LibriSpeech, con normalización de transcripciones antes del cálculo del WER.

## Capacidades

- Reconocimiento automático del habla (ASR) en inglés, con transcripción de audio de 16 kHz en formato WAV o FLAC.
- El modelo base Whisper Base es multilingüe y soporta detección de idioma y traducción al inglés, aunque la model card advierte que el rendimiento en otros idiomas no se ha establecido tras la cuantización.
- Decodificación greedy sin timestamps en la evaluación publicada; no se documenta soporte de timestamps tras la cuantización.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso (no aplica a un modelo ASR).
- No se documenta modo de pensamiento, visión ni audio de entrada más allá del propio ASR.
- Inferencia en CPU y, opcionalmente, en CUDA mediante el cargador incluido (`transcribe_one.py`).

## Casos de uso

- Transcripción de audio en dispositivos con almacenamiento muy limitado: el archivo G64 de 30,62 MB permite empaquetar un motor ASR en firmware, aplicaciones móviles o entornos embebidos donde el modelo original de 145 MB no cabe, a costa de un WER de 13,265 % en `test-other`.
- Subtitulado offline de grabaciones en inglés: el modelo procesa audio de 16 kHz y genera transcripciones sin timestamps, adecuado para pipelines batch de podcast o reuniones grabadas donde no se requiere marca temporal.
- Prototipado rápido de pipelines ASR: el cargador `packasr.load_pack` y el script `transcribe_one.py` permiten integrar el modelo en Python 3.12 con dependencias mínimas, útil para validar ideas antes de invertir en un modelo mayor.
- Investigación en cuantización extrema: el modelo sirve como caso de estudio reproducible de INT3 con calibración por prefijos de profesor y corrección de LayerNorm final, con archivos `SHA256SUMS` y `source.json` para verificar la procedencia.
- Despliegue en entornos con presupuesto de memoria restringido: al expandirse a punto flotante en carga, el pico de memoria es el del modelo base, pero el almacenamiento en disco y la transferencia se reducen aproximadamente 4x, lo que facilita la distribución de actualizaciones.
- Evaluación comparativa de configuraciones G16 frente a G64: permite medir el compromiso entre tamaño (35,17 MB frente a 30,62 MB) y precisión (5,576 % frente a 5,646 % en `test-clean`) en un caso real de ASR.

## Benchmarks y rendimiento

| Modelo | Tamano (MB) | test-clean WER (%) | test-other WER (%) |
|---|---:|---:|---:|
| Original Whisper Base (referencia) | 145,263 | 4,992 | 11,847 |
| `whisper-base-int3-g16.npz` | 35,174 | 5,576 | 12,335 |
| `whisper-base-int3-g64.npz` | 30,624 | 5,646 | 13,265 |

Los resultados corresponden a LibriSpeech `test-clean` (2.620 enunciados) y `test-other` (2.939 enunciados), decodificación greedy sin timestamps y transcripciones normalizadas. El modelo original se incluye solo como referencia. No se han publicado resultados de benchmarks en otros idiomas, audio ruidoso en vivo ni grabaciones largas.

## Requisitos de hardware

- VRAM estimada para inferencia: el cargador expande los pesos a punto flotante, por lo que el pico de memoria corresponde al modelo Whisper Base original (aproximadamente 74 millones de parámetros, del orden de 300 MB en FP32 o 150 MB en FP16); el almacenamiento en disco es de 35,17 MB (G16) o 30,62 MB (G64).
- GPU recomendadas: no se especifican; CUDA es opcional según la model card.
- Cabe en GPU de consumo: sí, cualquier GPU con al menos 1 GB de VRAM puede ejecutar el modelo una vez expandido; también funciona en CPU.
- Opciones de despliegue: el cargador propio incluido (`transcribe_one.py` y `packasr.load_pack`) sobre el paquete OpenAI Whisper; no es compatible con `from_pretrained` de Transformers, por lo que vLLM, TGI, llama.cpp u Ollama no son aplicables directamente.
- Latencia y throughput estimados: no disponibles; la model card indica que no se ha verificado aceleración de inferencia en baja precisión.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | WER test-clean (%) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `wwangyyff/whisper-base-int3` (G16) | ~74 M (INT3) | Audio de 30 s (Whisper) | 5,576 | MIT | Hugging Face, 0 descargas |
| `wwangyyff/whisper-base-int3` (G64) | ~74 M (INT3) | Audio de 30 s (Whisper) | 5,646 | MIT | Hugging Face, 0 descargas |
| `openai/whisper-base` (original) | ~74 M (FP16) | Audio de 30 s (Whisper) | 4,992 | MIT | Hugging Face, ampliamente usado |
| Whisper Base cuantizado a INT8 (referencia general) | ~74 M (INT8) | Audio de 30 s (Whisper) | No disponible en la información proporcionada | MIT | No disponible |

La comparativa se limita al modelo original y a sus dos variantes cuantizadas, ya que no se proporcionan datos de otras alternativas cuantizadas en la información disponible.

## Limitaciones y advertencias

- El rendimiento en idiomas distintos del inglés no se ha establecido; la evaluación publicada es exclusivamente en inglés sobre LibriSpeech.
- No se ha validado el comportamiento con audio ruidoso en vivo ni con grabaciones largas; los resultados de `test-other` (12,335 % en G16 y 13,265 % en G64) muestran degradación frente al original (11,847 %).
- El cargador expande los pesos a punto flotante, por lo que no se obtiene ahorro de memoria en inferencia, solo de almacenamiento; no se ha verificado aceleración en baja precisión.
- El modelo no puede pasarse directamente a `from_pretrained` de Transformers; requiere el cargador NPZ incluido y Python 3.12.
- Riesgo de alucinación propio de los modelos Whisper en segmentos silenciosos o audio de baja calidad; no se documenta mitigación específica tras la cuantización.
- Sesgos conocidos del modelo base Whisper Base (sesgo hacia inglés y hacia dominios de LibriSpeech) no se han reevaluado en esta versión.
- La licencia MIT se mantiene, por lo que el uso comercial está permitido, pero el modelo se distribuye sin garantías y con 0 descargas y 0 likes, lo que indica ausencia de validación comunitaria.
- El repositorio tiene un tamaño de 0,1 GB y fue creado en diciembre de 2026; no hay evidencia de mantenimiento posterior.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wwangyyff/whisper-base-int3
- Modelo base: https://huggingface.co/openai/whisper-base
- Repositorio OpenAI Whisper: https://github.com/openai/whisper
- Paper de Whisper: https://arxiv.org/abs/2212.04356
- Paper de Qronos / Extreme Quantize Anything: https://arxiv.org/abs/2505.11695
- Conjunto de datos LibriSpeech: https://www.openslr.org/12/
