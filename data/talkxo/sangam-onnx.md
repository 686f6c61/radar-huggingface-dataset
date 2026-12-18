# talkxo/sangam-onnx

## Resumen

Sangam (संगम) es un modelo de reconocimiento automático del habla (ASR) especializado en hindi y hinglish, es decir, en habla con conmutación de código (code-switching) entre hindi e inglés. Lo desarrolla TalkXO y esta ficha corresponde a su build ONNX cuantizado a 8 bits, empaquetado para ejecutarse en Windows, Android, Linux y macOS mediante sherpa-onnx. El modelo se basa en una arquitectura transducer (Conformer) y deriva del build Core ML original `talkxo/sangam-coreml`, del que hereda los mismos pesos (`n3-slang1`) ahora en formato ONNX de 8 bits.

El problema que resuelve es concreto: transcribir conversaciones reales de hablantes de hindi que intercalan palabras en inglés, manteniendo las palabras hindi en escritura devanagari y las inglesas en alfabeto latino, tal como la gente escribe habitualmente. Todo el procesamiento es on-device, sin salida de datos a la nube. El repositorio ocupa unos 0,2 GB y el conjunto de archivos de inferencia suma aproximadamente 201 MB, lo que lo hace apto para dispositivos con recursos limitados.

Es relevante ahora porque la mayoría de los ASR multilingües tratan el code-switching como un caso marginal y suelen normalizar la salida a una sola escritura. Sangam está entrenado específicamente sobre corpus de habla india (IndicVoices y Vaani) y añade una ronda de datos de jerga (slang), orientado a un caso de uso muy extendido en el sur de Asia: dictado y transcripción en aplicaciones móviles y de escritorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transducer (Conformer) con encoder, prediction network y joiner |
| Parametros totales | No disponible (tamaño en disco: encoder 185.416.597 bytes, decoder 14.770.360 bytes, joiner 1.160.007 bytes; total ~201 MB en int8) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la model card indica que no se ha probado audio de más de 15 s) |
| Tipos de cuantizacion | 8 bits (int8) en todos los componentes ONNX |
| Idiomas soportados | Hindi (hi) e inglés (en), con soporte de hinglish / code-switching |
| Licencia | No disponible |
| Formato de pesos | ONNX (int8), compatible con sherpa-onnx; layout de transducers NeMo |
| Vocabulario | 641 tokens (`tokens.txt`) |
| Entrada de audio | 16 kHz mono |
| Decodificacion | Greedy search, sin modelo de lenguaje |
| Tamano del repo | 0,2 GB |

## Arquitectura y entrenamiento

El modelo es un transducer de tipo Conformer, con la misma estructura de tres componentes que usan los transducers de NeMo: un encoder de 185 MB, una prediction network (decoder) de 14,7 MB y un joiner de 1,16 MB. El layout de los archivos es el que emplea sherpa-onnx para transducers NeMo, y el front end de audio se configura automáticamente a partir de los ajustes almacenados en los propios archivos. La decodificación es greedy, sin LM externo.

Los datos de entrenamiento declarados son `ai4bharat/IndicVoices` y `ARTPARK-IISc/Vaani`, ambos corpus de habla india publicados bajo CC BY 4.0, además de datos de habla con jerga procedentes de Maya 2 Native (Apache-2.0). El modelo se apoya en IndicConformer Hindi de AI4Bharat (MIT) como trabajo base. La model card indica que los pesos `n3-slang1` corresponden a una ronda de entrenamiento con jerga posterior a Sangam 3. No se detalla el número exacto de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO; esos datos no están disponibles en la información proporcionada.

## Capacidades

- Reconocimiento automático del habla en hindi y en inglés, con soporte específico de conmutación de código (hinglish).
- Salida en escritura mixta: palabras hindi en devanagari y palabras inglesas en alfabeto latino, según el comportamiento descrito en la model card.
- Transcripción on-device mediante sherpa-onnx, sin dependencia de servicios en la nube.
- Decodificación greedy integrada, sin necesidad de modelo de lenguaje adicional.
- Procesamiento de audio de 16 kHz mono.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio generativo ni modo de pensamiento, al tratarse de un modelo puramente ASR.

## Casos de uso

- Dictado en aplicaciones móviles y de escritorio: el modelo transcribe voz en hindi e inglés intercalados en tiempo real o por lotes, con un tamaño de ~201 MB que cabe en dispositivos de gama media y sin enviar audio a servidores.
- Subtitulado de vídeos y pódcasts en hinglish: al mantener las palabras inglesas en alfabeto latino y las hindi en devanagari, la transcripción resulta legible para hablantes bilingües sin postprocesado pesado.
- Atención al cliente en el sur de Asia: permite transcribir conversaciones de soporte donde el usuario mezcla hindi e inglés, facilitando el análisis posterior y el cumplimiento de requisitos de privacidad al procesarse on-device.
- Notas de reuniones y actas: integrado en herramientas de productividad que graban reuniones de equipos bilingües; el modelo transcribe en local y un paso posterior (fuera de estos archivos) puede convertir números hablados a dígitos y romanizar la línea completa.
- Aplicaciones de accesibilidad: transcripción en vivo para personas con discapacidad auditiva en contextos donde se habla hinglish, con latencia baja y sin conexión.
- Procesamiento por lotes de archivos de audio en servidores Linux: el build ONNX se ejecuta con sherpa-onnx en pipelines de transcripción masiva, con verificación de integridad mediante los SHA-256 publicados.
- Integración en apps Android y Windows: el formato ONNX y la librería sherpa-onnx permiten empaquetar el modelo en aplicaciones nativas sin depender de frameworks de nube.

## Benchmarks y rendimiento

La model card no publica una puntuación de word error rate (WER) para este build ONNX exacto. Los datos disponibles son:

| Metrica | Valor | Contexto |
|---|---|---|
| WER (build Core ML) | 8,85 % | Medido sobre 753 clips; corresponde al build Core ML, no a este ONNX |
| WER (build ONNX 8-bit anterior, Sangam 3) | 8,91 % | Medido sobre los mismos 753 clips; versión previa a la ronda de jerga |
| WER (este build ONNX `n3-slang1`) | No disponible | No se ha evaluado |
| Velocidad | ~260 ms para 5 clips (21,6 s de audio) | Mac M4 Max, sherpa-onnx 2.0.3, CPU, 4 hilos |

No se han publicado resultados de benchmarks adicionales (como MMLU, HumanEval o GSM8K, que no aplican a un modelo ASR) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: no disponible de forma explícita; el conjunto de pesos int8 ocupa ~201 MB, por lo que la huella de memoria es reducida y apta para dispositivos con poca RAM.
- GPU recomendadas: no se especifican; el modelo está pensado para ejecución en CPU (la medición de velocidad se hizo en CPU con 4 hilos).
- Cabe en GPU de consumo: sí, por tamaño, aunque no se documenta soporte GPU específico en la model card.
- Opciones de despliegue: sherpa-onnx (CLI `sherpa-onnx-offline` y librerías para Windows, Android, Linux y macOS), con `--model-type=nemo_transducer` y `--decoding-method=greedy_search`.
- Latencia y throughput: ~260 ms para 21,6 s de audio en Mac M4 Max con 4 hilos (CPU). No se han medido velocidad ni memoria en PC Windows ni en teléfono.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto / audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sangam ONNX (este) | ~201 MB int8 | No probado >15 s | Hindi, inglés, hinglish | No disponible | Hugging Face (talkxo/sangam-onnx) |
| IndicConformer Hindi (AI4Bharat) | No disponible | No disponible | Hindi (híbrido CTC/RNNT) | MIT | Hugging Face (ai4bharat/indicconformer_stt_hi_hybrid_ctc_rnnt_large) |
| Maya 2 Native | No disponible | No disponible | No disponible | Apache-2.0 | Hugging Face (maya-research/maya2-native) |
| Sangam Core ML (build hermano) | 16 bits, mismo modelo | Igual que este | Hindi, inglés, hinglish | No disponible | Hugging Face (talkxo/sangam-coreml) |

La comparativa se limita a los modelos citados en la model card; no se dispone de datos de benchmarks comparativos entre ellos en la información proporcionada.

## Limitaciones y advertencias

- El WER de este build ONNX concreto no se ha medido; el 8,85 % corresponde al build Core ML y el 8,91 % a una versión ONNX anterior, por lo que el rendimiento real de estos archivos es incierto.
- No se ha probado audio de más de 15 s, grabaciones con ruido ni otros conjuntos de test; el comportamiento fuera de esas condiciones es desconocido.
- No se han medido velocidad ni memoria en Windows ni en teléfonos.
- El modelo puede escribir palabras inglesas en caracteres devanagari (por ejemplo, मीटिंग); la corrección a alfabeto latino, la conversión de números hablados a dígitos y la romanización completa son un paso de texto posterior que no forma parte de estos archivos.
- La licencia no está disponible en la información proporcionada, por lo que no se puede confirmar si el uso comercial está permitido; conviene verificarla antes de producción.
- Al ser un modelo ASR puro, no ofrece razonamiento, generación de texto ni tool calling; cualquier funcionalidad de ese tipo debe añadirse externamente.
- Riesgo de sesgo hacia el hindi estándar y el hinglish de los corpus de entrenamiento (IndicVoices, Vaani); dialectos o acentos poco representados pueden degradar la transcripción.
- La decodificación es greedy y sin modelo de lenguaje, lo que limita la corrección contextual en audio ambiguo.

## Enlaces

- Hugging Face (este build ONNX): https://huggingface.co/talkxo/sangam-onnx
- Página principal de Sangam (build Core ML): https://huggingface.co/talkxo/sangam-coreml
- Demo en el navegador: https://huggingface.co/spaces/talkxo/sangam
- Perfil del autor: https://huggingface.co/talkxo
- sherpa-onnx (repositorio): https://github.com/k2-fsa/sherpa-onnx
- IndicConformer Hindi (AI4Bharat): https://huggingface.co/ai4bharat/indicconformer_stt_hi_hybrid_ctc_rnnt_large
- Maya 2 Native: https://huggingface.co/maya-research/maya2-native
- Dataset IndicVoices: ai4bharat/IndicVoices (Hugging Face)
- Dataset Vaani: ARTPARK-IISc/Vaani (Hugging Face)
