# Synapsr/komz-max-v4

## Resumen

Komz Max v4 es un modelo de reconocimiento automático del habla (ASR) especializado en bretón, desarrollado por Synapsr dentro de la familia Komz. Se presenta como la versión insignia de máxima precisión para servidor y es un reemplazo directo de `faster-whisper`/CTranslate2, lo que permite integrarlo en infraestructuras existentes sin cambios de código. Está afinado a partir del checkpoint `Bretagne/whisper-large-v3-turbo-audio_breton-transcription_breton` y se distribuye en dos variantes CTranslate2 listas para usar: FP16 (1.622,9 MB) e `int8_float16` (819,1 MB).

El modelo resuelve la transcripción de audio en bretón, un idioma de bajos recursos donde los ASR multilingües genéricos rinden mal. Su relevancia radica en que supera a la referencia previa del mismo autor (`Synapsr/bretagne-whisper-ct2`) en los tres conjuntos de test bretón estrictamente reservados, con mejoras notables en Common Voice 22 (5,11 % WER frente a 17,14 %). La arquitectura subyacente es Whisper Large-v3-Turbo, con 809 M de parámetros, encoder de 128 mel y decoder de 4 capas.

La licencia MIT y el formato CTranslate2 facilitan su uso comercial y su despliegue en producción, tanto en GPU como en entornos con recursos limitados mediante la variante INT8.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Whisper Large-v3-Turbo (encoder de 128 mel + decoder de 4 capas) |
| Parámetros totales | 809 M |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de Whisper, no especificada en la información) |
| Tipos de cuantización | FP16 y `int8_float16` (CTranslate2) |
| Idiomas soportados | bretón (br), francés (fr) |
| Licencia | MIT |
| Formato de pesos | CTranslate2 (FP16 en raíz, `int8_float16` en subcarpeta `int8/`) |

## Arquitectura y entrenamiento

El modelo se basa en Whisper Large-v3-Turbo, un transformer encoder-decoder con 809 M de parámetros, encoder de 128 bandas mel y un decoder reducido a 4 capas. Se ha afinado sobre el checkpoint bretón de Bretagne, y se distribuye exclusivamente en formato CTranslate2 para su uso con `faster-whisper`.

El corpus de entrenamiento asciende a 301,9 horas de bretón de alta precisión: 76,2 horas de oro humano puro (corpus multi-hablante y de estudio), 220 horas de radio bretona de nivel Platinum (6 emisoras) y 6 horas de francés. El entrenamiento se realizó con pesos maestros en FP32 y AMP en BF16. La model card indica verificación de cero fugas de test (0/410 Selaou, 0/1000 Public Gold, 0/1000 CV22), lo que respalda la validez de los resultados reportados. No se detalla en la información disponible si hubo RLHF, DPO u otras técnicas de alineación.

## Capacidades

- Transcripción de voz a texto en bretón y francés.
- Reconocimiento robusto en audio radiofónico multi-hablante y corpus de estudio.
- Funcionamiento con filtro VAD (`vad_filter=True`) y `condition_on_previous_text=False` para evitar bucles de repetición.
- Estabilidad ante silencios y música: los stress tests de 10 s de silencio y 10 s de música con VAD reportan 100 % PASS (cero alucinaciones).
- Dos variantes de precisión intercambiables (FP16 e INT8) con precisión prácticamente idéntica.
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá de la transcripción.

## Casos de uso

- Transcripción de archivos radiofónicos bretones: el modelo está entrenado con 220 h de radio de 6 emisoras y logra 14,46 % WER en Selaou Gold Radio, por lo que es adecuado para digitalizar y buscar contenido de archivo.
- Subtitulado de vídeo en bretón: con 5,11 % WER y 1,12 % CER en Common Voice 22, permite generar subtítulos de calidad para contenido hablado estándar.
- Archivística y preservación lingüística: la licencia MIT y el formato CTranslate2 facilitan desplegar pipelines de transcripción masiva en instituciones culturales bretonas.
- Asistentes de voz y aplicaciones móviles: la variante INT8 (819 MB) cabe en GPUs de 4–8 GB y permite inferencia en servidores modestos o edge con GPU.
- Investigación en ASR de bajos recursos: sirve como línea base reproducible para idiomas minorizados, con benchmarks públicos y verificación de fugas.
- Integración en pipelines existentes de `faster-whisper`: al ser drop-in, se puede sustituir el modelo anterior sin reescribir el código de inferencia.
- Transcripción bilingüe br/fr en contextos administrativos o educativos donde se mezclan ambos idiomas.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados de forma independiente):

| Modelo | Tamaño | Velocidad (RTX 5080) | Selaou Gold Radio (WER / CER) | Public Gold Dev (WER / CER) | Common Voice 22 Test (WER / CER) |
|---|---:|---:|---:|---:|---:|
| Komz Max v4 (CT2 FP16) | 1.623 MB | 66,2× RT | 14,46 % / 7,69 % | 46,03 % / 24,14 % | 5,11 % / 1,12 % |
| Komz Max v4 (CT2 INT8) | 819 MB | 50,2× RT | 14,48 % / 7,65 % | 45,53 % / 24,08 % | 4,91 % / 1,10 % |
| `Synapsr/bretagne-whisper-ct2` (ref.) | 1.620 MB | 54,9× RT | 15,10 % / 8,51 % | 52,21 % / 29,79 % | 17,14 % / 11,79 % |
| `Synapsr/komz-mini-v3` (136 MB, móvil) | 136,5 MB | 86,3× CPU / 1.459× GPU | 19,02 % / 10,20 % | 46,00 % / 25,42 % | 22,52 % / 10,10 % |

Stress tests con VAD: 10 s de silencio y 10 s de música, 100 % PASS (cero alucinaciones).

## Requisitos de hardware

- VRAM estimada: la variante FP16 (1,62 GB) requiere aproximadamente 2 GB de VRAM; la variante INT8 (819 MB) cabe en GPUs de 4–8 GB según la model card.
- GPU recomendadas: RTX 5080 (referencia de velocidad del autor, 66,2× RT en FP16), así como GPUs consumer con al menos 4 GB (INT8) u 8 GB (FP16).
- Cabe en GPU consumer: sí, la variante INT8 está pensada para GPUs de 4–8 GB.
- Opciones de despliegue: `faster-whisper` con CTranslate2 (`WhisperModel`), descarga vía `huggingface_hub.snapshot_download` para la variante INT8.
- Latencia y throughput: 66,2× tiempo real (FP16) y 50,2× tiempo real (INT8) en RTX 5080 según el autor; `komz-mini-v3` reporta 86,3× en CPU y 1.459× en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | WER CV22 br | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Komz Max v4 | 809 M | no disponible | 5,11 % (FP16) | MIT | Hugging Face |
| `Synapsr/bretagne-whisper-ct2` | no disponible | no disponible | 17,14 % | no disponible en la información | Hugging Face |
| `Synapsr/komz-mini-v3` | no disponible (136 MB) | no disponible | 22,52 % | no disponible en la información | Hugging Face |
| Whisper Large-v3-Turbo (base) | 809 M | no disponible | no disponible | MIT (modelo original) | Hugging Face |

## Limitaciones y advertencias

- El rendimiento cae notablemente fuera de dominio: 46,03 % WER en Public Gold Dev frente a 5,11 % en Common Voice 22, lo que indica sensibilidad a la variabilidad de hablantes y condiciones de grabación.
- Los benchmarks son declarados por el autor y no han sido verificados de forma independiente.
- Solo cubre bretón y francés; no es un modelo multilingüe general.
- Riesgo de alucinación en audio no verbal, aunque los stress tests con VAD reportan cero alucinaciones en silencio y música.
- La licencia MIT permite uso comercial, pero conviene revisar las condiciones del checkpoint base de Bretagne.
- No se documentan sesgos específicos ni limitaciones de contexto en la información disponible.
- El modelo es exclusivamente ASR: no soporta tool calling, agentes ni otras tareas.

## Enlaces

- Hugging Face: https://huggingface.co/Synapsr/komz-max-v4
- Checkpoint base: https://huggingface.co/Bretagne/whisper-large-v3-turbo-audio_breton-transcription_breton
- Modelo de referencia: https://huggingface.co/Synapsr/bretagne-whisper-ct2
- Modelo móvil: https://huggingface.co/Synapsr/komz-mini-v3
- Sitio del proyecto Komz: https://komz.synapsr.io
- Repositorio faster-whisper: https://github.com/SYSTRAN/faster-whisper
