# zhagaramlabs/sevi-tiny

## Resumen

Sevi-tiny v1 (செவி, "oreja" en tamil) es un modelo de reconocimiento automático del habla (ASR) de 70,7 millones de parámetros desarrollado por Zhagaram Labs, un laboratorio de investigación centrado en tamil. El modelo está especializado en tamil escrito, dialectos regionales del tamil hablado (norte/Chennai, oeste/Kongu, delta del Cauvery, sur/Madurai–Nellai), alternancia de códigos tamil-inglés (Tanglish) y audio telefónico de banda estrecha a 8 kHz.

Se construye sobre TinyASR de Telegram (Apache-2.0), un checkpoint maestro float32 Zapformer-v10 con arquitectura TDT (Token-and-Duration Transducer), y se distribuye en cuatro artefactos: dos paquetes cuantizados en INT4 (36,92 MB y 36,96 MB en formato TZF7) y dos checkpoints float32 de 270 MB para investigación y ajuste fino. La propuesta diferencial es la inferencia 100 % local: el paquete INT4 se ejecuta entre 26 y 46 veces más rápido que el tiempo real en CPU y directamente en el navegador mediante WebAssembly SIMD128, sin Python ni servidor.

Su relevancia radica en que cubre un nicho poco atendido: ASR de tamil con cobertura de dialectos regionales y audio telefónico en un tamaño inferior a 40 MB, lo que permite desplegarlo en dispositivos de gama baja y en aplicaciones web completamente offline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zapformer-v10 TDT (Token-and-Duration Transducer) |
| Parametros totales | 70.731.220 (float32); paquete INT4 de 36,92 MB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 group-64 (formato TZF7); float32 en los checkpoints de investigacion |
| Idiomas soportados | ta, en, te, kn, ml (foco principal: tamil, Tanglish y dialectos regionales del tamil) |
| Licencia | Apache-2.0 |
| Formato de pesos | TZF7 (paquetes INT4 comprimidos con gzip) y safetensors (float32) |

## Arquitectura y entrenamiento

El modelo parte del checkpoint TinyASR de TelegramMessenger (Zapformer-v10, float32, etiquetado para tamil, telugu, kannada y malayo) y aplica un ajuste fino sobre datos de dialectos regionales del tamil. La arquitectura es un TDT, una variante del transducer que predice de forma conjunta tokens y duraciones, lo que permite emitir varios tokens por paso de decodificación y reduce la latencia en streaming.

El entrenamiento incluye un ajuste fino de dialectos (mezcla de checkpoints en los pasos 2000, 2400 y 2800) y una fase posterior de QAT (quantization-aware training) de 600 pasos para INT4. El paquete por defecto (`sevi-tiny.tzf.gz`) aplica un ensemble en el espacio de pesos WiSE-FT con α = 0,50 entre el TinyASR original y el checkpoint adaptado a dialectos; el paquete especialista (`sevi-tiny-dialect-qat.tzf.gz`) usa α = 1,00. No se especifica el número de tokens de entrenamiento ni la composición completa del dataset. El runtime asociado es `tinyasr` de dkaraush, implementado en Rust con SIMD y WebAssembly.

## Capacidades

- Reconocimiento automático del habla en tamil escrito y dialectos regionales hablados (norte, oeste, delta y sur).
- Manejo de alternancia de códigos tamil-inglés (Tanglish).
- Transcripción de audio telefónico de banda estrecha a 8 kHz.
- Reconocimiento de hablantes no vistos en entrenamiento con degradación moderada (CER del 5,29 % frente al 5,30 % del modelo base en Kathbath).
- Inferencia en streaming mediante decodificación TDT con beam=4 y segmentación con Silero VAD (según la evaluación publicada).
- Ejecución offline en el navegador con WebAssembly SIMD128 y en CPU sin GPU.
- Soporte de cuantización INT4 con QAT para despliegue en dispositivos de borde.
- No dispone de capacidades de vision, audio generativo ni tool calling: el pipeline es exclusivamente ASR.

## Casos de uso

- Transcripción en navegador sin backend: integrar `sevi-tiny.tzf.gz` en `tinyasr.wasm` mediante `DecompressionStream("gzip")` permite dictado y subtitulado en web para usuarios tamil sin enviar audio a ningún servidor.
- Atención al cliente telefónica: el modelo está entrenado específicamente para audio de 8 kHz y obtiene 32,38 % WER en FLEURS telefónico, lo que lo hace adecuado para transcribir llamadas de centralita y sistemas IVR en tamil.
- Subtitulado offline en dispositivos de gama baja: los 36,92 MB de INT4 y la velocidad de 26–46× sobre tiempo real en CPU permiten subtitular grabaciones en móviles o portátiles antiguos sin GPU.
- Investigación sobre dialectos del tamil: los checkpoints float32 de 270 MB permiten reproducir el ensemble WiSE-FT con cualquier α y adaptar el modelo a un dominio o dialecto concreto.
- Análisis de contenido en Tanglish: plataformas de vídeo y redes sociales en tamil mezclan frecuentemente inglés; el modelo cubre alternancia de códigos para transcribir y moderar contenido.
- Procesamiento de archivos históricos de audio telefónico: con 591 clips de evaluación en 8 kHz el modelo mantiene un CER del 13,10 %, útil para digitalizar archivística de llamadas.
- Dictado en entornos sin conectividad: aplicaciones de campo (sanidad, agricultura) donde no hay cobertura pero se necesita transcripción en tamil offline.

## Benchmarks y rendimiento

Resultados de Uraikal (Track A1, A3 y A4), con beam=4 y Silero VAD, sin solape entre hablantes de test y entrenamiento. Las celdas muestran WER (CER); menor es mejor.

| Slice | Clips | TinyASR original (37 MB) | Sevi-tiny (WiSE-FT 0,5) | Sevi-tiny Dialect-QAT | Whisper large-v3 turbo (1,5 GB) |
|---|---:|---:|---:|---:|---:|
| A3.regional_dialects_ta | 694 | 61,82 % (24,03 %) | 48,64 % (16,14 %) | 46,47 % (16,19 %) | — |
| A1.kathbath_known | 2.759 | 24,61 % (4,54 %) | 26,13 % (4,51 %) | — | — |
| A1.kathbath_unknown | 1.642 | 27,08 % (5,30 %) | 28,74 % (5,29 %) | 41,89 % (19,91 %)* | 67,2 % (16,0 %) |
| A1.fleurs | 591 | 26,45 % (9,08 %) | 31,47 % (12,75 %) | 38,20 % (14,99 %) | 67,5 % (18,5 %) |
| A4.phone_8khz_fleurs | 591 | 27,19 % (9,84 %) | 32,38 % (13,10 %) | 39,10 % (15,40 %) | — |
| Macro de 3 slices (fleurs + phone + dialect) | 1.876 | 38,48 % (14,34 %) | 37,50 % (14,00 %) | 41,26 % (15,53 %) | — |

\* El valor Dialect-QAT en `kathbath_unknown` se evaluó sobre una muestra de 600 clips; el resto sobre los 4.992 clips completos del Track A1.

## Requisitos de hardware

- VRAM estimada: no disponible (el modelo está diseñado para inferencia en CPU; el paquete INT4 ocupa 36,92 MB y el float32 270 MB).
- GPU recomendadas: no se especifican; el diseño apunta a CPU y WebAssembly, no a GPU.
- GPU de consumo: no disponible (no es un caso de uso objetivo).
- Opciones de despliegue: runtime `tinyasr` (Rust/C con SIMD), WebAssembly SIMD128 en navegador, libtinyasr C/Rust con Silero VAD y beam=4.
- Latencia y throughput: 26–46× más rápido que el tiempo real en CPU; no se detallan cifras absolutas de milisegundos ni de RTF por dispositivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (A1.kathbath_unknown WER/CER) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sevi-tiny v1 (WiSE-FT 0,5) | 70,7 M (36,92 MB INT4) | no disponible | 28,74 % (5,29 %) | Apache-2.0 | Hugging Face, WASM, Rust |
| TinyASR (modelo base) | 70,7 M (37 MB) | no disponible | 27,08 % (5,30 %) | Apache-2.0 | Hugging Face |
| Whisper large-v3 turbo | no disponible | no disponible | 67,2 % (16,0 %) | MIT | OpenAI, múltiples formatos |
| Sevi-tiny Dialect-QAT | 70,7 M (36,96 MB INT4) | no disponible | 41,89 % (19,91 %) sobre muestra de 600 clips | Apache-2.0 | Hugging Face |

La comparación con Whisper muestra ventaja clara de Sevi-tiny en tamil (y una diferencia de tamaño de más de 40×), mientras que frente al TinyASR original la ganancia se concentra en dialectos regionales (13,18 pp de reducción de WER) a costa de un ligero empeoramiento en tamil leído estándar.

## Limitaciones y advertencias

- El WER en dialectos regionales sigue siendo alto en términos absolutos: 46,47–48,64 % en el slice A3, por lo que no es adecuado para transcripción de precisión en ese dominio sin revisión.
- En tamil leído estándar (Kathbath y FLEURS) el modelo rinde peor que el TinyASR original en WER (26,13 % frente a 24,61 % en hablantes conocidos; 31,47 % frente a 26,45 % en FLEURS), aunque mejora ligeramente el CER en Kathbath (4,51 % frente a 4,54 %).
- El paquete Dialect-QAT empeora notablemente en tamil estándar (41,89 % WER en `kathbath_unknown`), por lo que debe elegirse con cuidado según dominio.
- Riesgo de alucinación inherente a los modelos ASR, especialmente en audio con ruido, acentos fuera de las cuatro regiones cubiertas o longitud corta.
- La cobertura de idiomas declarada en metadatos incluye te, kn y ml, pero la evaluación publicada solo cubre tamil; el rendimiento en esos idiomas no está verificado.
- El tamaño de evaluación de dialectos (694 clips) y de FLEURS (591 clips) es limitado; la generalización a otros corpus no está demostrada.
- El modelo no incluye puntuación ni normalización de texto propia; el WER/CER publicado depende del normalizador `uraikal` y de los resultados varían si se usa otro.
- No se detalla el régimen de licencia de los datos de entrenamiento de dialectos más allá de la licencia del modelo (Apache-2.0).
- Fecha de creación del repositorio: 1 de enero de 2027; descargas y likes registrados en el Hub: 0 en el momento de la consulta, sin evidencia de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/zhagaramlabs/sevi-tiny
- Modelo base: https://huggingface.co/TelegramMessenger/TinyASR
- Runtime tinyasr: https://github.com/dkaraush/tinyasr
- Código de entrenamiento, QAT y exportación TZF7: https://github.com/zhagaramlabs/lab/blob/main/scripts/train_sevi_tiny.py
- Demo en navegador (WASM offline): https://zhagaramlabs.com/tools/sevi/
- Página del modelo: https://zhagaramlabs.com/models/sevi/
- Leaderboard Uraikal: https://zhagaramlabs.com/leaderboard/
- Modelo TTS complementario: https://huggingface.co/zhagaramlabs/kuyil-1.4m
