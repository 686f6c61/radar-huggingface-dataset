# smkrv/gigaam-v4-e2e-rnnt-coreml

## Resumen

`smkrv/gigaam-v4-e2e-rnnt-coreml` es una exportación a Core ML (`mlprogram`) del cabezal RNNT end-to-end del modelo `ai-sage/GigaAM-v4` de SaluteDevices/GigaChat Team, un transductor Zapformer de 238 millones de parámetros especializado en reconocimiento automático de voz en ruso con puntuación y mayúsculas. El paquete está pensado para ejecutarse en Apple Silicon (macOS e iOS) mediante el framework Core ML, con el encoder en `FLOAT16` y el cabezal RNNT en `FLOAT32` para evitar cambios de tokens en casos límite.

La relevancia de esta ficha radica en que permite desplegar un ASR ruso de calidad en dispositivos Apple sin depender de servidores externos, con una ventana fija de 30 segundos y un front-end mel de 16 kHz. El autor mantiene además una variante multilingüe posterior (`smkrv/gigaam-multilingual-v2-e2e-rnnt-int8-coreml`) a la que migraron las aplicaciones Letopis en macOS e iOS el 15 de diciembre de 2026, por lo que este paquete debe considerarse la versión rusa anterior.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Zapformer (encoder) + transductor RNNT (prediction net LSTM + joint network) |
| Parámetros totales | 238 M (modelo base GigaAM-v4, revisión `rnnt`) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | ventana fija de 30 s de audio (750 frames tras 4x subsampling, shift de 0,04 s) |
| Tipos de cuantización | FP16 en encoder, FP32 en decoder y joint; no se publican variantes INT8/INT4 en este repo |
| Idiomas soportados | ruso (`ru`) |
| Licencia | MIT |
| Formato de pesos | Core ML `.mlpackage` (`mlprogram`), más `tokens.json`, `model_info.json` y `convert_info.json` |

## Arquitectura y entrenamiento

El modelo sigue un esquema de transductor recurrente (RNNT) con encoder tipo Zapformer. El encoder recibe features mel de 64 bins HTK (0–8000 Hz, `n_fft=320`, `win_length=320`, `hop_length=160`, `center=False`) con entrada `[1, 64, 2999]` en float32 y produce `encoded` de `[1, 768, 750]`, aplicando un subsampling 4x que deja un frame shift de 0,04 s. El decoder step es una LSTM de una sola capa con estado `h`/`c` de dimensión 320, y el joint network combina `enc_t` (768) y `dec_t` (320) para producir logits de `[1, 1025]` con `blank_id = 1024`. El vocabulario es SentencePiece con 1024 piezas y marca de frontera de palabra `▁`.

La exportación mantiene el encoder en `FLOAT16` (476 MB) pero deja decoder (4,6 MB) y joint (2,7 MB) en `FLOAT32`, porque el redondeo FP16 dentro de los 3,7 MB del cabezal RNNT provocaba cambios de tokens en un clip real (CER 0,0336 frente a 0,0000 en FP32). No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO en el modelo base.

## Capacidades

- Reconocimiento automático de voz en ruso con puntuación y mayúsculas incluidas en la salida.
- Inferencia offline en Apple Silicon (macOS e iOS) vía Core ML `mlprogram`.
- Procesamiento de audio de 16 kHz mono en ventanas fijas de 30 segundos.
- Salida token a token mediante decodificación RNNT greedy sobre logits `[1, 1025]`.
- Integración con front-end mel especificado (64 bins HTK, `log(clamp(x, 1e-9, 1e9))` en float32).
- No soporta tool calling, agentes, visión ni audio más allá del ASR.
- No es multilingüe: solo ruso (la variante multilingüe es otro repositorio del mismo autor).

## Casos de uso

- Transcripción de llamadas en ruso en apps de macOS: el encoder procesa ventanas de 30 s con RTF de 0,0019 en Neural Engine (58,3 ms medianos en M4), lo que permite transcribir llamadas completas en tiempo casi real sin salir del dispositivo.
- Dictado por voz en iOS: el paquete Core ML se integra en apps nativas y aprovecha el Neural Engine para mantener la latencia por debajo de 100 ms por ventana, con salida ya puntuada y con mayúsculas.
- Actas y notas de reuniones: la ventana de 30 s y la salida con puntuación reducen el post-procesado necesario para generar transcripciones legibles de reuniones en ruso.
- Archivado y búsqueda de audio histórico: el bajo coste de inferencia (RTF ~0,005 en CPU) permite transcribir grandes volúmenes de grabaciones en ruso en un Mac de sobremesa para indexarlas y buscarlas.
- Subtitulado offline de vídeo en ruso: al ejecutarse localmente sin red, es adecuado para material con requisitos de privacidad o en entornos sin conectividad.
- Evaluación y prototipado de ASR ruso: investigadores pueden comparar salidas Core ML frente a PyTorch con verificación token-exacta (5/5 clips en CPU_ONLY y CPU_AND_GPU) antes de integrar el modelo en producción.
- Integración en apps de atención al cliente en ruso: transcripción en dispositivo de conversaciones grabadas para análisis de calidad sin enviar audio a la nube.

## Benchmarks y rendimiento

Verificación publicada por el autor en Apple M4 con 5 clips reales de llamadas en ruso:

| Unidad de cómputo | Clips token-exactos | CER máx. vs PyTorch padded | Encoder 30 s (mediana) |
|---|---|---|---|
| `CPU_ONLY` | 5 / 5 | 0,0000 | 150,7 ms (RTF 0,0050) |
| `CPU_AND_GPU` | 5 / 5 | 0,0000 | 276,6–296,1 ms (RTF 0,0092–0,0099) |
| `CPU_AND_NE` | 4 / 5 | 0,0168 | 58,3 ms (RTF 0,0019) |

No se han publicado resultados de benchmarks estándar (WER/CER sobre corpus como OpenSTT o Golos) en la información disponible.

## Requisitos de hardware

- VRAM/RAM: el paquete ocupa ~0,5 GB en disco; en ejecución, el encoder FP16 (476 MB) más los estados del decoder y joint caben holgadamente en memoria unificada de Apple Silicon.
- GPU recomendadas: Apple M1 o superior (M4 es la referencia medida); no está pensado para GPUs NVIDIA ni CUDA.
- Cabe en hardware de consumo: sí, en cualquier Mac con Apple Silicon y en dispositivos iOS compatibles con Core ML `mlprogram`.
- Opciones de despliegue: Core ML en macOS/iOS (Xcode, `coremltools`); no aplica vLLM, llama.cpp, Ollama ni TGI porque el formato es `.mlpackage`.
- Latencia y throughput: encoder de 30 s en 58,3 ms con Neural Engine (RTF 0,0019) y 150,7 ms en CPU (RTF 0,0050) sobre M4; el modo `CPU_AND_GPU` es más lento (276–296 ms) que CPU solo en las pruebas del autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/ventana | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| `smkrv/gigaam-v4-e2e-rnnt-coreml` (este) | 238 M | 30 s fijos | ruso | MIT | Core ML |
| `smkrv/gigaam-multilingual-v2-e2e-rnnt-int8-coreml` | no disponible | no disponible | 21 idiomas + `mixed` | no disponible en la información | Core ML INT8 (~804 MiB) |
| `ai-sage/GigaAM-v4` (base) | 238 M | no disponible | ruso | MIT | PyTorch (revisión `rnnt`) |
| Whisper large-v3 (referencia ASR multilingüe) | ~1,55 B | 30 s | multilingüe | MIT | múltiples (incluye Core ML de terceros) |

La comparativa con Whisper es solo orientativa: no hay datos de WER comparativos en la información proporcionada. Frente al base `ai-sage/GigaAM-v4`, esta exportación añade el empaquetado Core ML y la verificación en Apple Silicon; frente a la variante multilingüe del mismo autor, pierde cobertura de idiomas pero mantiene precisión FP32 en el cabezal.

## Limitaciones y advertencias

- Solo reconoce ruso; para otros idiomas hay que migrar a la variante multilingüe del mismo autor.
- Ventana fija de 30 s: audios más largos requieren segmentación y concatenación externa, con posible pérdida de contexto entre segmentos.
- El modo `CPU_AND_NE` no fue token-exacto en 1 de 5 clips (CER 0,0168); si se necesita reproducibilidad exacta frente a PyTorch, usar `CPU_ONLY` o `CPU_AND_GPU`.
- El front-end mel debe implementarse exactamente como se especifica (16 kHz, 64 bins HTK, `log(clamp(...))` en float32); desviaciones degradan la salida.
- Licencia MIT heredada del modelo base: permite uso comercial, pero conviene conservar el aviso de copyright de SaluteDevices/GigaChat Team y del exportador.
- No se publican métricas de sesgo, alucinación ni WER sobre corpus estándar; en producción conviene validar con grabaciones propias.
- El repositorio es una versión anterior del pipeline de Letopis (migrado a la variante multilingüe el 2026-12-15); puede no recibir mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/smkrv/gigaam-v4-e2e-rnnt-coreml
- Modelo base: https://huggingface.co/ai-sage/GigaAM-v4
- Variante multilingüe: https://huggingface.co/smkrv/gigaam-multilingual-v2-e2e-rnnt-int8-coreml
- Documentación de Letopis sobre GigaAM: https://letopisapp.com/gigaam/
- Perfil del autor: https://huggingface.co/smkrv
