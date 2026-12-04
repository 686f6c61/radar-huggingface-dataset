# TARARARAK/korean-noisy-streaming-asr-0.6b

## Resumen

El modelo `TARARARAK/korean-noisy-streaming-asr-0.6b` es un sistema de reconocimiento automático del habla (ASR) en coreano, especializado en streaming de baja latencia y robusto frente a ruido ambiental. Lo desarrolla el usuario TARARARAK y deriva del modelo base `nvidia/nemotron-3.5-asr-streaming-0.6b`, al que se ha aplicado un ajuste fino supervisado con datos de conversación coreana mezclados con ruido del corpus AI Hub. Su propósito es convertir voz en texto de forma incremental, emitiendo resultados cada 80 ms, en entornos ruidosos como transporte público, calles, mercados o fábricas.

La arquitectura subyacente es FastConformer con decodificación RNNT (transducer), un diseño habitual en la familia NeMo de NVIDIA para ASR en streaming. Con 0,6 mil millones de parámetros, el modelo es entre tres y siete veces más pequeño que los modelos multilingües comparados en su model card (Whisper large-v3 de 1,55B, Confucius4-R2T2 de 2,0B y Voxtral Mini 4B Realtime de 4,4B), lo que permite ejecución en CPU y en GPU de consumo.

Su relevancia actual radica en que ofrece una latencia de 80 ms con una precisión en condiciones ruidosas que supera a alternativas más grandes, según las cifras publicadas por el autor. Está pensado para aplicaciones de dictado en vivo, subtitulado y asistentes de voz en coreano, y se distribuye con licencia OpenMDW-1.1 bajo la librería NeMo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | FastConformer con decodificador RNNT (transducer) |
| Parámetros totales | 0,6B (600 millones) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa audio en fragmentos de 80 ms o 320 ms) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | coreano (ko) |
| Licencia | OpenMDW-1.1 (etiquetada como `other` en Hugging Face) |
| Formato de pesos | `.nemo` (formato nativo de NeMo); no se indica GGUF ni safetensors |
| Modelo base | nvidia/nemotron-3.5-asr-streaming-0.6b |
| Librería | nemo_toolkit[asr] |
| Tamaño del repositorio | 2,6 GB |
| Muestreo de audio | 16 kHz mono, float32 o int16 |

## Arquitectura y entrenamiento

El modelo parte de Nemotron 3.5 ASR Streaming 0.6B, un sistema FastConformer-RNNT diseñado para inferencia en streaming. FastConformer es una variante del Conformer que reduce el coste computacional mediante atención con submuestreo y caching de estados, lo que permite procesar audio de forma incremental sin recalcular todo el contexto. El decodificador RNNT emite tokens de forma incremental, lo que posibilita la salida cada 80 ms que anuncia el autor.

El ajuste fino se realizó con datos de AI Hub: el corpus «소음 환경 음성인식 데이터» (568) y «한국어 음성» (KsponSpeech, 123), combinando conversación coreana con ruido sintético. Para la síntesis de ruido se emplearon DEMAND y MUSAN (CC BY 4.0). El autor indica que las utterances de evaluación no solapan con los datos de entrenamiento. No se detalla el número de tokens de audio, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO (no aplicables habitualmente en ASR). Tampoco se especifican innovaciones adicionales como decodificación especulativa.

## Capacidades

- Reconocimiento de voz en coreano en modo streaming, con emisión de texto cada 80 ms (o 320 ms en CPU).
- Robustez frente a ruido ambiental: entrenado con mezclas de ruido a distintos niveles de SNR.
- Reconocimiento de conversación espontánea (KsponSpeech) y de habla leída (FLEURS).
- Procesamiento incremental mediante `accept()`, que recibe fragmentos de audio de cualquier longitud y devuelve la transcripción acumulada.
- Método `finish()` para confirmar la última palabra y `reset()` para iniciar una nueva locución.
- Transcripción de archivos completos mediante `transcribe_file_streaming(audio)`.
- Entrada de micrófono en tiempo real vía `sounddevice` y demo web con Gradio.
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio más allá del ASR.
- Capacidad multilingüe limitada al coreano.

## Casos de uso

- Subtitulado en vivo de reuniones y clases en coreano: el modelo emite texto cada 80 ms, lo que permite mostrar subtítulos con retardo mínimo en herramientas de videoconferencia o streaming.
- Dictado por voz en aplicaciones de productividad: integrado mediante `accept()` sobre el flujo del micrófono, transcribe mientras el usuario habla y confirma con `finish()` al terminar la locución.
- Asistentes de voz para atención al cliente en coreano: la baja latencia y la robustez al ruido permiten gestionar consultas en entornos como call centers o puntos de información.
- Transcripción de audio en entornos ruidosos (transporte, mercados, fábricas): el ajuste fino con AI Hub 568 y ruido sintético está orientado específicamente a estos escenarios.
- Análisis de conversaciones grabadas: `transcribe_file_streaming()` permite procesar archivos de audio completos sin necesidad de un decodificador offline distinto.
- Demos y prototipos en CPU: con `--chunk-ms 320` el modelo funciona sin GPU, lo que facilita pruebas en portátiles y entornos sin acelerador.
- Accesibilidad: generación de subtítulos en tiempo real para personas con discapacidad auditiva en contenidos coreanos.

## Benchmarks y rendimiento

El autor publica una comparativa con CER (character error rate, menor es mejor) evaluada en modo streaming sobre el mismo audio y el mismo método de puntuación.

| Modelo | Tamaño | Latencia | AI Hub 568 | KsponSpeech + ruido | KsponSpeech eval_clean | FLEURS ko |
|---|---|---|---|---|---|---|
| Este modelo (80 ms) | 0,6B | 80 ms | 14,49 | 15,62 | 10,40 | 8,46 |
| Este modelo (320 ms) | 0,6B | 320 ms | 13,72 | 14,94 | 10,22 | 8,25 |
| Whisper large-v3 (SimulStreaming) | 1,55B | ≥1,2 s | 33,68 | 17,05 | 15,15 | 75,04 |
| Confucius4-R2T2 (Qwen3-ASR) | 2,0B | 160 ms | 19,74 | 19,87 | 13,48 | 7,04 |
| Mistral Voxtral Mini 4B Realtime | 4,4B | 480 ms | 40,52 | 34,57 | 23,89 | 5,77 |
| Nemotron 3.5 ASR Streaming (original) | 0,6B | 80 ms | 32,53 | 28,92 | 19,11 | 9,53 |
| Zipformer 174M (kangkyu) | 0,17B | 320 ms | 24,87 | 19,25 | 10,31 | 9,43 |
| Zipformer KsponSpeech (k2-fsa) | no disponible | 320 ms | 68,64 | 19,06 | 9,29 | 60,14 |

Según el autor, en las dos evaluaciones con ruido (AI Hub 568 y KsponSpeech + ruido) el modelo supera a todos los comparadores incluso con 80 ms de latencia. En el régimen más ruidoso (SNR 0–5 dB) obtiene 23,3 % frente a 25,1 % de Whisper, 29,4 % de R2T2 y 30,4–33,8 % de los modelos coreanos específicos. En habla limpia conversacional queda a la par de los modelos coreanos específicos, y en habla leída limpia (FLEURS) los modelos multilingües más grandes son más precisos. El autor advierte que el modelo se ajustó con datos de 568 y KsponSpeech, aunque sin solapamiento con las utterances de evaluación.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 0,6B de parámetros y pesos en el repositorio de 2,6 GB, la inferencia en FP32 requiere del orden de 2,5–3 GB y en FP16 aproximadamente 1,3–1,5 GB (estimación orientativa, no publicada por el autor).
- GPU recomendadas: el autor valida el flujo en una GPU T4 de Colab; cualquier GPU con al menos 4 GB de VRAM debería ser suficiente para el modelo en precisión nativa.
- GPU de consumo: cabe en tarjetas como RTX 3060, RTX 4060 o superiores; también funciona en CPU, aunque con fragmentos de 320 ms en lugar de 80 ms.
- Despliegue: NeMo Toolkit (`nemo_toolkit[asr]`), con scripts `korean_stream_asr.py` y `app.py` (Gradio) incluidos en el repositorio. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 80 ms por fragmento en GPU y configuración por defecto; 320 ms en CPU.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Latencia | CER AI Hub 568 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este modelo | 0,6B | coreano | 80 ms | 14,49 | OpenMDW-1.1 | Hugging Face |
| Nemotron 3.5 ASR Streaming (base) | 0,6B | multilingüe | 80 ms | 32,53 | no disponible en la información | Hugging Face (NVIDIA) |
| Whisper large-v3 + SimulStreaming | 1,55B | multilingüe | ≥1,2 s | 33,68 | no disponible en la información | Hugging Face (OpenAI) |
| Confucius4-R2T2 | 2,0B | multilingüe | 160 ms | 19,74 | no disponible en la información | Hugging Face |
| Zipformer 174M (kangkyu) | 0,17B | coreano | 320 ms | 24,87 | no disponible en la información | Hugging Face |

La ventaja principal frente a los modelos multilingües es la combinación de tamaño reducido, baja latencia y precisión en ruido para coreano. Frente a los Zipformer coreanos, ofrece menor latencia (80 ms frente a 320 ms) y mejor rendimiento en ruido, aunque en habla limpia conversacional queda ligeramente por detrás del Zipformer KsponSpeech de k2-fsa (10,40 frente a 9,29 en eval_clean).

## Limitaciones y advertencias

- Solo reconoce coreano; no es un modelo multilingüe.
- En habla leída limpia (FLEURS ko) es menos preciso que modelos multilingües más grandes como Voxtral Mini 4B Realtime (8,46 frente a 5,77).
- El ajuste fino se realizó con los corpus 568 y KsponSpeech, que también se emplean en la evaluación; aunque el autor afirma que no hay solapamiento con las utterances de evaluación, conviene tenerlo en cuenta al interpretar los resultados.
- Riesgo de alucinación o repetición en audio muy largo o degradado; el autor documenta este comportamiento en Whisper y en el Zipformer de k2-fsa, no en este modelo, pero es un riesgo inherente a los sistemas RNNT en streaming.
- No se documentan sesgos específicos por acento, dialecto, edad o género; la cobertura de variedades del coreano depende de los corpus de AI Hub empleados.
- Licencia OpenMDW-1.1: es necesario revisar sus términos antes de un uso comercial, ya que Hugging Face la etiqueta como `other` y el autor remite al texto oficial.
- El modelo depende de una versión concreta de NeMo instalada desde un commit de Git, lo que puede complicar la reproducibilidad en producción.
- El repositorio tiene pocas descargas (11) y ningún «like» en el momento de la consulta, por lo que no cuenta aún con validación comunitaria amplia.
- No se especifican cuantizaciones oficiales ni formatos alternativos a `.nemo`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TARARARAK/korean-noisy-streaming-asr-0.6b
- README en inglés: https://huggingface.co/TARARARAK/korean-noisy-streaming-asr-0.6b/blob/main/README_en.md
- Notebook de Colab: https://huggingface.co/TARARARAK/korean-noisy-streaming-asr-0.6b/colab
- Modelo base: https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Repositorio NeMo: https://github.com/NVIDIA/NeMo
- SimulStreaming: https://github.com/ufal/SimulStreaming
- Whisper large-v3: https://huggingface.co/openai/whisper-large-v3
- Confucius4-R2T2: https://huggingface.co/netease-youdao/Confucius4-R2T2
- Mistral Voxtral Mini 4B Realtime: https://huggingface.co/mistralai/Voxtral-Mini-4B-Realtime-2602
- Zipformer 174M (kangkyu): https://huggingface.co/kangkyu/icefall-asr-ko-streaming-zipformer-174m
- Zipformer KsponSpeech (k2-fsa): https://huggingface.co/k2-fsa/sherpa-onnx-streaming-zipformer-korean-2024-06-16
- AI Hub: https://aihub.or.kr
