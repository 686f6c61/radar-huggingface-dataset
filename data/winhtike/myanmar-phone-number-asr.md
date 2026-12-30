# winhtike/myanmar-phone-number-asr

## Resumen
`winhtike/myanmar-phone-number-asr` es un modelo de reconocimiento automático del habla (ASR) especializado en números de teléfono móvil birmanos hablados (`09xxxxxxxxx`). Lo desarrolla el autor de Hugging Face `winhtike` (proyecto GitHub `kowinhtike/myanmar-phone-number-asr`) y es un ajuste fino del modelo base `freococo/myanmar_asr`, un Conformer-CTC de 23,75 millones de parámetros.

El problema que resuelve es muy concreto: convertir una secuencia hablada de dígitos en birmano en una cadena exacta de 9 a 11 dígitos, con validación de formato `^09\d{7,9}$`, pensando en flujos de formularios y transferencias de dinero (el caso de uso original es la automatización de pagos con KPay). Frente al modelo base en modo zero-shot, que obtiene un 73,82 % de coincidencia exacta, esta versión v3 alcanza un 97,91 % de coincidencia exacta y reduce la tasa de error por dígito de un 3,88 % a un 0,38 %.

Es relevante porque demuestra que un ajuste fino selectivo de solo el 28,4 % de los parámetros (bloques Conformer 8–11, `enc_norm` y `ctc_fc`) sobre datos sintéticos (3.823 clips) es suficiente para una tarea ASR cerrada, ejecutable en un portátil con Apple Silicon M4 y 16 GB de RAM en 30–100 ms por clip.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer-CTC (encoder Conformer de 12 capas, `d_model` 256, 4 cabezas con RoPE, decoder de atención de 2 capas, cabeza CTC) |
| Parametros totales | 23.753.868 (parámetros del modelo base); checkpoint `best.pt` de ~91 MB |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (modelo de audio; ventana de inferencia por clip) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Birmano (`my`) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch state dict (`best.pt`) con metadatos de entrenamiento |
| Parametros ajustados | 6.751.750 / 23.753.868 (28,4 %): bloques Conformer 8–11, `enc_norm` y `ctc_fc`; frontend, bloques 0–7 y decoder congelados |
| Entrada | Audio mono a 16 kHz (wav, mp3, m4a, webm, flac vía ffmpeg); log-mel de 80 dimensiones (`n_fft` 400, ventana 400, hop 160), CMVN desde `cmvn.json` |
| Salida | Cadena de dígitos `09xxxxxxxxx` (9–11 dígitos) con confianza y desglose por sílabas |
| Vocabulario | 2.566 sílabas BPE; decodificación restringida a 21 token ids |
| Datasets | `winhtike/myanmar-phone-number-tts` (3.823 clips sintéticos) |
| Métrica declarada | SER (syllable error rate) |
| Librería y pipeline | `pytorch` / `automatic-speech-recognition` |
| Tamaño del repositorio | 0,1 GB |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura de `freococo/myanmar_asr`: un encoder Conformer de 12 capas con `d_model` 256, 4 cabezas de atención con RoPE, un decoder de atención de 2 capas y una cabeza CTC. El ajuste fino congela el frontend, los bloques 0–7 y el decoder, y solo actualiza los bloques 8–11, `enc_norm` y `ctc_fc`, es decir, 6.751.750 de 23.753.868 parámetros (28,4 %). La decodificación CTC está restringida por máscara a 21 token ids: blank, sílabas de dígitos, variantes de 7 y 0, `ဆယ်`/`ရာ`/`ထောင်`, `လုံး`/`ခါ`, `ဝ` y `နစ်`.

El entrenamiento usa 3.823 clips sintéticos generados con edge-tts (1.386), nara-mini (1.433) y howard-0.6b (1.004), con gTTS excluido. La partición de validación es estratificada por motor y voz (382 clips, 10 %). Se optimizó con AdamW, learning rate 1e-4, weight decay 0,01, warmup de 50 pasos con decaimiento coseno, grad clipping 1,0, batch de 16 con agrupación por longitud, SpecAugment ligero y pérdida CTC calculada en CPU; máximo 25 épocas con selección por coincidencia exacta de teléfono. El entrenamiento completo llevó aproximadamente 10 minutos en un M4. El checkpoint publicado es la v3 (`best.pt`, época 14); la versión anterior v2 alcanzó un 100,00 % en una partición más fácil, y la v3 añade la voz natural de Howard y 600 clips de repetición, quedando en un 97,91 %.

## Capacidades
- Transcripción de números de teléfono móviles birmanos hablados a cadena de dígitos exacta (`09xxxxxxxxx`, 9–11 dígitos).
- Validación de formato con la expresión regular `^09\d{7,9}$` y motivos de rechazo explícitos: `no_digits`, `non_digit`, `missing_09_prefix`, `too_short`, `too_long`, `bad_format` y `audio_too_short`.
- Devolución de confianza y desglose por sílabas (`raw_syllables`) junto con los dígitos.
- Reconocimiento de las tres formas de decir 7 (`ခု နှစ်`, `ခွင်`, `ခွန်`, `ခု နစ်`) y las dos formas de decir 0 (`သု ည`, `ဝ`).
- Interpretación de sufijos coloquiales de posición que añaden ceros (`ကိုးငါးဆယ်` → 950, `နှစ်ရာ` → 200, `ကိုးထောင်` → 9000).
- Interpretación de repeticiones con partícula de conteo `လုံး`/`ခါ` (por ejemplo, `ငါးနှစ်လုံး` → 55, `သုညသုံးလုံး` → 000).
- Decodificación CTC restringida (constrained decoding) para forzar el espacio de salida a 21 token ids.
- Inferencia local y offline en Apple Silicon (MPS) o CPU.
- No soporta: transcripción general de habla birmana, identificación de hablante, tool calling, razonamiento multi-paso, visión ni audio general.

## Casos de uso
- Automatización de transferencias de dinero móvil: integrar el modelo en el flujo de KPay o de un operador de pagos para capturar el número de destinatario dictado por voz; la validación de formato `^09\d{7,9}$` evita enviar transferencias a números mal transcritos.
- Relleno de formularios por voz en aplicaciones de asistencia o de campo: sustituir el teclado numérico por dictado de un número de contacto, usando la confianza devuelta para pedir confirmación cuando baje de un umbral.
- Atención al cliente con autenticación por número: en un sistema de IVR o de agente de voz, pedir al usuario su número de móvil y capturarlo en el primer intento, con el desglose de sílabas como respaldo para depurar errores.
- Registro de usuarios en aplicaciones móviles locales en Myanmar: introducción del número de teléfono a mano en un formulario de registro, con procesamiento offline para evitar enviar audio a servidores externos.
- Call centers y verificación de identidad: transcribir el número que dicta el cliente para contrastarlo con el de la ficha antes de atender una solicitud sensible.
- Despliegue en portátil sin conexión: los 30–100 ms por clip en M4 con MPS permiten procesos de captura en tiempo real en equipos de campo con 16 GB de RAM, sin GPU dedicada.
- Testing y validación de sintetizadores de voz birmanos: usar el modelo sobre audio generado por TTS para comprobar que los números dictados se transcriben correctamente, tal como se hace en la evaluación de edge-tts, nara-mini y howard-0.6b.

## Benchmarks y rendimiento
Evaluación sobre 382 clips de validación (edge 139, nara 143, howard 100), con las mismas características y la misma decodificación CTC restringida para ambas filas.

| Métrica | Base (zero-shot) | v3 (este modelo) |
|---|---|---|
| Coincidencia exacta de teléfono | 73,82 % | 97,91 % |
| Tasa de error por dígito (Levenshtein / dígito) | 3,88 % | 0,38 % |
| Tasa de error por sílaba (SER) | 3,10 % | 0,25 % |
| Coincidencia exacta con decodificación no restringida | 21,20 % | 97,64 % |

| Motor de TTS | Base | v3 |
|---|---|---|
| edge-tts (n=139) | 84,2 % | 100,0 % |
| nara-mini-v1 (n=143) | 71,3 % | 100,0 % |
| howard-0.6b (n=100) | 63,0 % | 92,0 % |

| Patrón | Base | v3 |
|---|---|---|
| Repetición `လုံး`/`ခါ` (n=56) | 66,1 % | 96,4 % |
| `ဝ` para 0 (n=27) | 63,0 % | 96,3 % |
| 7 formal `ခု နစ်` (n=8) | 75,0 % | 100,0 % |

Los 8 errores restantes corresponden todos a la voz de Howard: sílaba tragada en los extremos de la locución (6) o autorrepetición del TTS (2). Los números en bruto están en `logs/eval_base_vs_v3.json` del repositorio de GitHub. No hay resultados publicados frente a modelos externos de la misma categoría.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explícita; el autor reporta inferencia en Apple Silicon M4 con 16 GB de memoria unificada usando MPS. El estado del modelo pesa ~91 MB, de modo que el consumo debería ser muy inferior al de los 16 GB del equipo.
- GPU recomendadas: no disponibles; el autor solo documenta Apple Silicon (MPS). La interfaz `PhonePredictor(..., device="auto")` admite `mps`, `cuda` y `cpu`.
- GPU de consumo: el modelo cabe con holgura en una GPU de consumo por tamaño (~91 MB de checkpoint), aunque no se han publicado mediciones de VRAM en CUDA.
- Despliegue: el proyecto carga el checkpoint con `PhonePredictor` (código `base_model/` y `asr_utils.py` del repositorio de GitHub). No se documenta integración con vLLM, llama.cpp, Ollama ni TGI; el repositorio incluye un script `web_app.py --port 8765`.
- Latencia: ~30–100 ms por clip en M4 con MPS. No hay datos de throughput.
- Requisitos de entorno: PyTorch 2.16, `ffmpeg` para formatos wav/mp3/m4a/webm/flac, y el modelo base `freococo/myanmar_asr` descargado previamente (`python setup_base.py`).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `winhtike/myanmar-phone-number-asr` (v3) | 23,75 M (28,4 % ajustado) | No disponible | 97,91 % coincidencia exacta en validación sintética | Apache-2.0 | Hugging Face + GitHub |
| `freococo/myanmar_asr` (base) | 23,75 M | No disponible | 73,82 % coincidencia exacta en teléfonos; 3,88 % error por dígito | No disponible | Hugging Face |
| Otros ASR birmanos orientados a teléfono | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias
- Entrenado exclusivamente con datos sintéticos (3.823 clips de tres motores TTS): puede degradarse con voz humana real, ruido de fondo y acentos no representados en los sintetizadores.
- Todos los errores restantes de la evaluación v3 son de la voz howard-0.6b: sílabas tragadas en los extremos de la locución (6 casos) y autorrepetición del TTS (2 casos).
- No es un transcriptor general de birmano: para habla birmana abierta hay que usar el modelo base `freococo/myanmar_asr`.
- Riesgo de confusión en clips muy cortos o con números incompletos: la valida previa devuelve `audio_too_short` en lugar de intentar adivinar, pero en producción conviene un umbral de confianza.
- Palabras de transporte (por ejemplo, "ဖုန်" al introducir un número) pueden interferir en la decodificación; el modelo está restringido a 21 token ids y no estrella filtrar contexto fuera del módulo de números.
- No está entrenado para identificación de hablantes ni para vigilancia o perfilado; se desaconseja explícitamente ese uso.
- Licencia Apache-2.0: permite uso comercial y derivados, pero exige mantener el aviso de copyright y la atribución; conviene conservar también la licencia del modelo base `freococo/myanmar_asr`.
- El modelo no almacena ni envía audio; la responsabilidad sobre el consentimiento y la normativa de protección de datos recae en el despliegue.
- 0 descargas y 0 likes en Hugging Face en la fecha de publicación: sin evidencia comunitaria de uso en producción.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/winhtike/myanmar-phone-number-asr
- Repositorio GitHub (código, demo web, scripts de entrenamiento): https://github.com/kowinhtike/myanmar-phone-number-asr
- Dataset de entrenamiento: https://huggingface.co/datasets/winhtike/myanmar-phone-number-tts
- Modelo base: https://huggingface.co/freococo/myanmar_asr
- Imagen de la demo: https://raw.githubusercontent.com/kowinhtike/myanmar-phone-number-asr/main/docs/demo.png
