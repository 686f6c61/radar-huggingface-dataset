# wwangyyff/whisper-small-int3

## Resumen

Whisper Small INT3 (G16 y G64) es una cuantización de posentrenamiento en 3 bits del modelo de reconocimiento automático del habla `openai/whisper-small`, publicada por el usuario `wwangyyff` dentro del proyecto Extreme Quantize Anything. El objetivo es reducir el peso en disco del checkpoint original de unos 483,6 MB a entre 99,4 MB y 114,8 MB manteniendo un error de palabra (WER) muy cercano al del modelo en punto flotante sobre LibriSpeech en inglés.

El modelo conserva la arquitectura transformer encoder-decoder de Whisper Small, con capas lineales del encoder y del decoder, atención cruzada y vocabulario ligado empaquetados en INT3 con 16 o 64 pesos por grupo, mientras que las convoluciones y los pesos posicionales se dejan en INT8 y sesgos y normalizaciones permanecen en coma flotante. La variante G16 ofrece menor WER (3,391 % en test-clean) y la G64 un archivo más pequeño (99,4 MB, 3,591 % en test-clean).

Es relevante para desarrolladores que necesitan desplegar transcripción de voz en entornos con restricciones fuertes de almacenamiento o memoria, aunque el cargador de referencia expande los pesos a coma flotante, por lo que la ventaja actual es de tamaño en disco y no de aceleración en inferencia de bajo bit.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper Small), con cuantización INT3 en capas lineales |
| Parametros totales | no disponible (el modelo base Whisper Small tiene 244 M, dato no indicado en la ficha del autor) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (Whisper Small está limitado a ventanas de audio de 30 s en el modelo base) |
| Tipos de cuantizacion | INT3 con grupos de 16 o 64 pesos (G16, G64); INT8 en convoluciones y pesos posicionales; sesgos y normalizaciones en coma flotante |
| Idiomas soportados | no disponible (el autor solo valida inglés; el modelo base es multilingüe) |
| Licencia | MIT (heredada de OpenAI Whisper; el cargador tiene aviso MIT propio) |
| Formato de pesos | NPZ empaquetado (no compatible con `from_pretrained` de Transformers) |

## Arquitectura y entrenamiento

El modelo parte del checkpoint `small.pt` original de OpenAI Whisper y aplica una cuantización de posentrenamiento con el flujo de calibración completo de Extreme Quantize Anything. Se calibró con 512 enunciados no etiquetados de `dev-clean` de LibriSpeech usando prefijos generados por un profesor (teacher-generated prefixes). Las matrices lineales del encoder y decoder, la atención cruzada y el vocabulario ligado se empaquetaron en INT3 con 16 o 64 pesos por grupo; además se corrigieron errores residuales, se retuvo la media del vocabulario y se ajustó la última LayerNorm del decoder frente a diferencias de logits candidatas. Las convoluciones y los pesos posicionales permanecen en INT8 y los sesgos y normalizaciones en coma flotante.

No hay información sobre entrenamiento adicional, RLHF/DPO ni datos de preentrenamiento propios: es exclusivamente una transformación de pesos del modelo base. El cargador de referencia expande los pesos a coma flotante en tiempo de carga, y el autor indica que la aceleración de inferencia en bajo bit no ha sido verificada.

## Capacidades

- Reconocimiento automático del habla (ASR) en inglés con decodificación greedy y sin marcas de tiempo, tal como se evaluó.
- Transcripción de audio en formato WAV o FLAC a 16 kHz.
- Potencial multilingüe heredado del modelo base Whisper Small, aunque no validado en esta cuantización.
- Carga mediante el paquete OpenAI Whisper con un archivo NPZ personalizado (`packasr.load_pack`).
- Inferencia en CPU y, opcionalmente, en CUDA.
- No se documentan capacidades de traducción, identificación de idioma, marcas de tiempo ni tool calling en esta versión.

## Casos de uso

- Transcripción de notas de voz en aplicaciones móviles o de escritorio: el archivo de 99–115 MB cabe en instaladores ligeros y permite ejecutar la transcripción en CPU sin depender de la nube, a costa de un WER ligeramente superior al modelo original.
- Archivado de grabaciones en inglés en servidores con cuota de disco ajustada: empaquetar el modelo en menos de 115 MB reduce el espacio ocupado en imágenes de contenedor y en nodos edge.
- Procesamiento por lotes de audio de 16 kHz en pipelines de datos: el cargador de referencia expande los pesos a coma flotante y permite usar el paquete Whisper estándar para decodificar lotes de WAV o FLAC.
- Prototipado de sistemas de subtitulado en inglés: con un WER de 3,4–3,6 % en test-clean, es adecuado para generar borradores de subtítulos que luego se revisan manualmente.
- Evaluación de técnicas de cuantización extrema: sirve como referencia reproducible para comparar el impacto de INT3 con grupos de 16 y 64 pesos frente al modelo original en LibriSpeech.
- Despliegue en dispositivos con poca memoria de almacenamiento pero con CPU capaz de ejecutar el modelo expandido en coma flotante, como un mini-PC o un portátil sin GPU.
- Integración en herramientas de accesibilidad que transcriben dictado en inglés en local, siempre que se acepte la ausencia de marcas de tiempo y la validación limitada a audio limpio de LibriSpeech.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre LibriSpeech (test-clean con 2.620 enunciados y test-other con 2.939 enunciados, decodificación greedy en inglés sin marcas de tiempo y transcripciones normalizadas):

| Modelo | Tamano (MB) | test-clean WER (%) | test-other WER (%) |
|---|---:|---:|---:|
| Original (referencia) | 483,617 | 3,374 | 7,479 |
| `whisper-small-int3-g16.npz` | 114,785 | 3,391 | 7,706 |
| `whisper-small-int3-g64.npz` | 99,445 | 3,591 | 7,942 |

El autor no reporta otros benchmarks (por ejemplo, MMLU, HumanEval o GSM8K, que no aplican a un modelo ASR) ni resultados en idiomas distintos del inglés, audio ruidoso o grabaciones largas.

## Requisitos de hardware

- VRAM estimada: no disponible en la ficha del autor. El cargador de referencia expande los pesos a coma flotante, por lo que el consumo en memoria se aproxima al del Whisper Small original (unos 244 M de parámetros) y no al tamaño del archivo NPZ.
- GPU recomendadas: no disponible. El autor indica que CUDA es opcional y que la inferencia en CPU es válida.
- Compatibilidad con GPU de consumo: no verificada en la información disponible; al expandirse a coma flotante, cabría en GPUs de consumo con memoria suficiente para Whisper Small, pero no hay datos publicados.
- Opciones de despliegue: el paquete OpenAI Whisper con el cargador incluido (`transcribe_one.py`, `packasr.load_pack`) y Python 3.12. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y el autor advierte que el modelo no puede pasarse directamente a `from_pretrained` de Transformers.
- Latencia y throughput: no disponibles; el autor señala que no se ha verificado la aceleración de inferencia en bajo bit.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER test-clean (%) | Licencia | Formato |
|---|---|---|---|---|---|
| Whisper Small INT3 G16 | no disponible (base 244 M) | no disponible (ventana base 30 s) | 3,391 | MIT | NPZ INT3 |
| Whisper Small INT3 G64 | no disponible (base 244 M) | no disponible (ventana base 30 s) | 3,591 | MIT | NPZ INT3 |
| Whisper Small original | 244 M (modelo base) | 30 s (ventana de audio) | 3,374 | MIT | PyTorch `.pt` |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo se ha validado en inglés sobre LibriSpeech; el rendimiento en otros idiomas, audio ruidoso en directo y grabaciones largas no está establecido.
- El cargador de referencia expande los pesos a coma flotante, por lo que la reducción de tamaño es solo de almacenamiento y no implica menor uso de memoria ni aceleración en inferencia.
- No es compatible con `from_pretrained` de Transformers; requiere el cargador y el formato NPZ incluidos.
- La decodificación evaluada es greedy y sin marcas de tiempo, por lo que no se garantizan marcas de tiempo ni otras funcionalidades del modelo base.
- El modelo base Whisper Small puede alucinar texto en silencios o audio ambiguo; la cuantización INT3 puede aumentar ese riesgo, aunque no se reportan mediciones específicas.
- Licencia MIT heredada de OpenAI Whisper, con aviso MIT propio para el código del cargador; conviene revisar las condiciones de uso comercial del modelo base.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; es un artefacto experimental de terceros sin soporte oficial de OpenAI.
- No se han publicado resultados de sesgos, seguridad ni robustez adversarial para esta cuantización.

## Enlaces

- Hugging Face: https://huggingface.co/wwangyyff/whisper-small-int3
- Repositorio GitHub de Extreme Quantize Anything: https://github.com/WWangyyff/Extreme-Quantize-Anything
- Modelo base OpenAI Whisper Small: https://huggingface.co/openai/whisper-small
- Repositorio OpenAI Whisper: https://github.com/openai/whisper
- Paper de Whisper: https://arxiv.org/abs/2212.04356
- Paper de Qronos: https://arxiv.org/abs/2505.11695
- Dataset LibriSpeech: https://www.openslr.org/12/
