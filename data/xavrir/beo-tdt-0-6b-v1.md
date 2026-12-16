# Xavrir/beo-tdt-0.6b-v1

## Resumen

Perkutut TDT 0.6B v1 (identificador `Xavrir/beo-tdt-0.6b-v1`) es un modelo de reconocimiento automático del habla (ASR) de 0,6 mil millones de parámetros especializado en indonesio y en habla con alternancia de código indonesio-inglés (registro coloquial conocido como "Jaksel"). Lo desarrolla el usuario Xavrir como un fine-tuning de `nvidia/parakeet-tdt-0.6b-v3`, sobre la arquitectura FastConformer-TDT de NVIDIA NeMo, y se distribuye bajo licencia CC-BY-4.0.

El modelo resuelve la transcripción offline de audio a texto en indonesio con salida en mayúsculas y minúsculas y con puntuación, tanto en GPU mediante NeMo como en CPU local mediante `sherpa-onnx` con cuantización selectiva INT8. Es relevante porque el modelo base de NVIDIA rinde de forma muy pobre en indonesio (93,78 % de WER cero-shot según el autor), y este fine-tuning reduce ese error a cifras de un dígito en FLEURS indonesio, manteniendo un tamaño compacto apto para despliegue en servidor y en equipos de consumo.

El repositorio ocupa 8,5 GB e incluye pesos en formato NeMo y ONNX, con 121 descargas y 1 like en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer-TDT (`EncDecRNNTBPEModel`, `aux_ctc_weight = 0.0`) |
| Parametros totales | ~600 M (0,6 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de ASR; entrada de audio a 16 kHz mono, 128 características log-mel) |
| Tipos de cuantizacion | FP32 y cuantizacion selectiva INT8 (`sel_int8`) en `sherpa-onnx` |
| Idiomas soportados | Indonesio (`id`) e inglés (`en`), con soporte de code-switching indonesio-inglés |
| Licencia | CC-BY-4.0 |
| Formato de pesos | NeMo (`.nemo`) y ONNX (para `sherpa-onnx`) |
| Tokenizador | SentencePiece BPE de 8.192 tokens, mixed-case (heredado del base) |
| Duraciones TDT | `[0, 1, 2, 3, 4]` |
| Formato de salida | Texto con mayúsculas/minúsculas y puntuación |
| Datos de entrenamiento | 1.830,35 horas limpias (2.287,39 horas totales con DSP WebRTC calibrado), 395.999 enunciados |
| Cómputo de entrenamiento | 1x NVIDIA RTX PRO 6000 Blackwell Server Edition, 25.000 pasos (3.088,51 horas de audio vistas), promediado top-5 de checkpoints |
| Modelo base | `nvidia/parakeet-tdt-0.6b-v3` |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura FastConformer-TDT de NVIDIA NeMo, un encoder Conformer con subsampling rápido combinado con un decodificador Transducer-TDT (Token and Duration Transducer), con `aux_ctc_weight = 0.0` (sin pérdida CTC auxiliar). La entrada es audio de 16 kHz mono convertido a 128 características log-mel con normalización `per_feature`, y las duraciones TDT cubren los valores `[0, 1, 2, 3, 4]`. El tokenizador es el SentencePiece BPE de 8.192 tokens en mixed-case heredado del checkpoint base, verificado con 0 tokens `<unk>` en 2.000 enunciados de entrenamiento muestreados.

El fine-tuning se realizó sobre 1.830,35 horas limpias (2.287,39 horas totales tras aplicar DSP WebRTC calibrado), con 395.999 enunciados procedentes de `espnet/yodas2`, `google/fleurs` y `fsicoli/common_voice_17_0`, además de datos de reuniones espontáneas y de habla Jaksel. Se entrenaron 25.000 pasos en una única RTX PRO 6000 Blackwell Server Edition, con promediado de los 5 mejores checkpoints. El autor documenta un ablation de tokenizador: mantener el vocabulario stock de 8.192 tokens superó a un BPE personalizado de 1.536 tokens en 2,16 puntos porcentuales de WER en `fleurs_id_dev` (IC bootstrap pareado del 95 %: 0,94). No se menciona uso de RLHF ni DPO; es un entrenamiento supervisado de ASR.

## Capacidades

- Transcripción de voz a texto en indonesio e inglés, con salida en mayúsculas y minúsculas y puntuación.
- Reconocimiento de habla con alternancia de código indonesio-inglés (code-switching, registro Jaksel).
- Funcionamiento offline tanto en GPU (NeMo) como en CPU local (`sherpa-onnx` con INT8 selectivo).
- Procesamiento de audio de reuniones espontáneas y de audio degradado por WebRTC (con degradación de precisión documentada en el split de estrés).
- Inferencia muy rápida: 1.110,7x tiempo real en RTX PRO 6000 Blackwell (NeMo GPU), 80,9x en CPU de 8 hilos con `sel_int8` y 53,3x en FP32 con `sherpa-onnx`.
- No se documentan capacidades de visión, audio generativo, tool calling ni razonamiento multi-paso; es un modelo exclusivamente de ASR.

## Casos de uso

- Transcripción de reuniones corporativas en indonesio: el modelo se entrenó específicamente con splits de reuniones espontáneas y de Zoom/Teams reales (`private_real_meeting_eval`, 5,14 % WER), por lo que es adecuado para actas automáticas de reuniones con hablantes indonesios.
- Subtitulado y transcripción de contenido con code-switching indonesio-inglés: el split `meeting_jaksel_test` obtiene 4,63 % WER y 97,62 % de recall en inglés, lo que lo hace apto para vídeos y podcasts donde se mezclan ambos idiomas.
- Atención al cliente por voz en Indonesia: con 80,9x tiempo real en CPU de 8 hilos y 910 MiB de huella, se puede desplegar en servidores sin GPU para transcribir llamadas en tiempo real o en diferido.
- Transcripción offline en dispositivos o entornos sin GPU: la variante ONNX `sel_int8` permite ejecutar el modelo en CPU local con paridad prácticamente exacta frente a FP32 (+0,01 pp de WER global), útil para aplicaciones de escritorio o edge.
- Generación de corpus y etiquetado de datos en indonesio: el modelo puede transcribir grandes volúmenes de audio para construir datasets de entrenamiento o evaluación de otros sistemas de PLN.
- Análisis de calidad de llamadas y cumplimiento normativo: la velocidad de 1.110,7x tiempo real en GPU permite procesar horas de audio en segundos para auditoría o búsqueda de palabras clave.
- Investigación en ASR de code-switching: el modelo y sus splits documentados sirven como línea base reproducible para experimentos de alternancia de código indonesio-inglés.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente). Todos los WER y CER usan el normalizador `v1.0.0`, que preserva formas habladas del indonesio (`gak`, `udah`, `banget`) y estandariza puntuación y variantes ortográficas. Bajo el mismo scorer, el modelo base `nvidia/parakeet-tdt-0.6b-v3` cero-shot obtuvo 93,78 % WER (41,92 % CER) en un subconjunto de 64 enunciados de `fleurs_id_dev`.

Resultados congelados de test (`v1.0`, 1.177 enunciados, 16.219,1 s / 4,51 h de audio):

| Split | Enunciados | NeMo GPU (1.110,7x) | `sherpa-onnx` FP32 (53,3x) | `sherpa-onnx` `sel_int8` (80,9x CPU) | `sel_int8` vs NeMo |
|---|---:|---:|---:|---:|---:|
| `fleurs_id_test` (`google/fleurs` `id_id` test) | 687 | 9,13 % | 9,06 % | 9,01 % | -0,12 pp |
| `meeting_spontaneous_test` | 239 | 6,74 % | 6,62 % | 6,84 % | +0,10 pp |
| `meeting_jaksel_test` (indonesio + inglés) | 40 | 4,63 % | 4,21 % | 4,56 % | -0,07 pp |
| `private_real_meeting_eval` (Zoom/Teams reales) | 61 | 5,14 % | 4,82 % | 4,82 % | -0,32 pp |
| `meeting_webrtc_test` (estrés sintético severo) | 150 | 35,33 % | 35,77 % | 35,49 % | +0,16 pp |
| **Global (5 splits)** | **1.177** | **12,33 %** (4,79 % CER) | **12,30 %** (4,80 % CER) | **12,31 %** (4,80 % CER) | **-0,02 pp** |

Progresión de escalado: piloto `v0.1` (273 h limpias / 340,76 h totales) frente a `v1_full` (1.830,35 h limpias / 2.287,39 h totales), evaluado en NeMo sobre splits de desarrollo:

| Split | Enunciados | WER `v0.1` | WER `v1_full` | CER `v1_full` | Delta (pp) | Recall EN `v1_full` |
|---|---:|---:|---:|---:|---:|---:|
| `meeting_jaksel_dev` (indonesio + inglés) | 29 | 14,29 % | 4,62 % | 1,65 % | -9,66 | 97,62 % (41/42) |
| `private_real_meeting_eval` (Zoom/Teams reales) | 61 | 17,26 % | 5,14 % | 1,94 % | -12,11 | 90,63 % (29/32) |
| `meeting_spontaneous_dev` | 250 | 17,64 % | 6,60 % | 2,04 % | -11,04 | 97,62 % (41/42) |
| `fleurs_id_dev` (`google/fleurs` `id_id` dev) | 350 | 23,75 % | 8,79 % | 2,48 % | -14,96 | n/a |
| `meeting_webrtc_dev` (estrés sintético severo) | 150 | 46,87 % | 28,28 % | 14,32 % | -18,58 | 75,00 % (21/28) |
| `silence_nonspeech_test` (tasa de alucinación) | 40 | 0,00 % | 2,50 % (1 palabra, 0 bucles) | n/a | +2,50 | n/a |

Nota sobre referencias: `fleurs_id_dev` y `fleurs_id_test` usan transcripciones verificadas por humanos de `google/fleurs`; los splits `meeting_spontaneous`, `meeting_jaksel`, `meeting_webrtc` y `private_real_meeting_eval` usan transcripciones de referencia de doble profesor (con `private_real_meeting_eval` pendiente de comprobación humana puntual). Todos los 5 splits congelados superaron la paridad de cuantización selectiva INT8 con un umbral estricto de <= 0,40 pp.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con ~600 M de parámetros, la inferencia en FP32 requiere del orden de 2-3 GB de VRAM incluyendo buffers de activación, y en INT8 aproximadamente la mitad.
- GPU recomendadas: el autor reporta 1.110,7x tiempo real en una NVIDIA RTX PRO 6000 Blackwell Server Edition; no se documentan resultados en otras GPU.
- Cabe en GPU de consumo: sí, por tamaño (0,6 B de parámetros), aunque no se publican mediciones en RTX 4090, RTX 3090 u otras tarjetas de consumo.
- Opciones de despliegue: NVIDIA NeMo (GPU, FP32) y `sherpa-onnx` (CPU, FP32 y `sel_int8`); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplica a un modelo de ASR).
- Latencia y throughput: 1.110,7x tiempo real en NeMo GPU; 53,3x en `sherpa-onnx` FP32; 80,9x en `sherpa-onnx` `sel_int8` sobre CPU de 8 hilos de servidor, con una huella de 909,92 MiB.
- No se documentan requisitos de memoria en GPU para el modelo base ni para cuantizaciones distintas de `sel_int8`.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | WER FLEURS `id_id` | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Perkutut TDT 0.6B v1 (`Xavrir/beo-tdt-0.6b-v1`) | ~0,6 B | indonesio, inglés (code-switching) | 9,13 % (test, NeMo) / 9,01 % (`sel_int8`) | CC-BY-4.0 | Hugging Face (NeMo + ONNX) |
| `nvidia/parakeet-tdt-0.6b-v3` (base, cero-shot) | ~0,6 B | multilingüe (incluye indonesio) | 93,78 % (subconjunto de 64 enunciados de `fleurs_id_dev`) | CC-BY-4.0 | Hugging Face |
| Otros modelos ASR de ~0,6 B | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación documentada por el autor es frente al checkpoint base de NVIDIA, donde el fine-tuning reduce el WER en indonesio de 93,78 % a 8,79 % en `fleurs_id_dev` (subconjuntos no idénticos: 64 enunciados en el base frente a 350 en el fine-tuning). No se aportan comparaciones con Whisper, Wav2Vec2 ni otros sistemas ASR.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos; el modelo se entrenó con corpus públicos (`yodas2`, `fleurs`, `common_voice_17_0`) y datos de reuniones, por lo que puede heredar los sesgos de dichas fuentes.
- Riesgo de alucinación: en el split `silence_nonspeech_test` (40 enunciados) la tasa de alucinación es del 2,50 % (1 palabra, 0 bucles), frente al 0,00 % del piloto `v0.1`; es un empeoramiento leve pero real en audio sin habla.
- Degradación en audio severamente degradado: en `meeting_webrtc_test` (estrés sintético) el WER sube al 35,33 %, muy por encima del resto de splits; no es fiable en condiciones de red muy pobres.
- Limitaciones de idioma: solo indonesio e inglés; no se garantiza rendimiento en otros idiomas ni en variantes regionales del indonesio no representadas en el entrenamiento.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial con atribución; es obligatorio acreditar al autor y mantener la licencia en obras derivadas.
- Caveats para producción: los resultados de benchmarks son declarados por el autor y no están verificados de forma independiente (`verified: false` en el model-index); varios splits usan transcripciones de referencia generadas por doble profesor en lugar de verificación humana, y `private_real_meeting_eval` está pendiente de comprobación humana puntual.
- El modelo no incluye detección de hablantes, diarización ni marcas de tiempo a nivel de palabra documentadas; es un transcriptor de un solo canal.
- No se documenta el comportamiento en audio de más de 16 kHz ni en formatos distintos de mono 16 kHz sin remuestreo previo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xavrir/beo-tdt-0.6b-v3 (URL proporcionada: https://huggingface.co/Xavrir/beo-tdt-0.6b-v1)
- Modelo base: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Dataset `google/fleurs`: https://huggingface.co/datasets/google/fleurs
- Dataset `espnet/yodas2`: https://huggingface.co/datasets/espnet/yodas2
- Dataset `fsicoli/common_voice_17_0`: https://huggingface.co/datasets/fsicoli/common_voice_17_0
- Repositorio NeMo: no disponible en la información proporcionada
- Repositorio `sherpa-onnx`: no disponible en la información proporcionada
- Paper o blog del autor: no disponible en la información proporcionada
