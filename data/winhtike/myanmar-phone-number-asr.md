# winhtike/myanmar-phone-number-asr

## Resumen

`myanmar-phone-number-asr` es un modelo de reconocimiento automático del habla (ASR) especializado en convertir números de teléfono móvil birmanos hablados (`09xxxxxxxxx`) en cadenas de dígitos exactas. Lo desarrolla el autor independiente winhtike y es un ajuste fino de `freococo/myanmar_asr`, un modelo Conformer-CTC de 23,7 millones de parámetros. El checkpoint actual es la versión v4 (`best_v4.pt`), que parte de la v3 entrenada solo con datos TTS y añade grabaciones de voz real y datos de entrenamiento con valores posicionales (`ဆယ်`, `ရာ`, `ထောင်`).

El modelo resuelve un problema muy acotado dentro de los flujos empresariales en Myanmar: la captura de números de teléfono dictados por voz en pedidos telefónicos, entregas, reservas, registros de clientes y formularios con entrada vocal. A diferencia de un ASR general de birmano, aplica decodificación restringida a 21 identificadores de token (dígitos, variantes 7/0, marcadores posicionales y de confirmación) para forzar una salida de cadena de dígitos válida.

Es relevante ahora porque ofrece una alternativa ligera, ejecutable en local (Apple Silicon MPS, CPU o en el navegador mediante ONNX Runtime Web) y sin envío de audio a la nube: el modelo ONNX int8 de audio bruto ocupa 28,5 MB y procesa cada clip en torno a 9-10 ms en CPU, con licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer-CTC (encoder de 12 capas, d_model 256, 4 cabezas con RoPE, decoder de atención de 2 capas, CTC) |
| Parametros totales | 23.753.868 |
| Parametros activos | No aplica (no es MoE); se ajustan 6.751.750 parámetros (28,4 %): bloques Conformer 8-11, `enc_norm` y `ctc_fc` |
| Longitud de contexto | no disponible (eje temporal dinámico en las exportaciones ONNX) |
| Tipos de cuantizacion | int8 y fp32 (variantes ONNX de audio bruto y de características) |
| Idiomas soportados | Birmano (my) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch state dict (`best_v4.pt`, ~91 MB) y ONNX (opset 17) |

## Arquitectura y entrenamiento

El modelo deriva de `freococo/myanmar_asr`, un Conformer con encoder de 12 capas, dimensión de modelo 256 y 4 cabezas con RoPE, más un decoder de atención de 2 capas y cabeza CTC. El ajuste fino congela el frontend, los bloques 0-7 y el decoder, y solo entrena los bloques 8-11, `enc_norm` y `ctc_fc`. La entrada es audio mono a 16 kHz convertido a log-mel de 80 dimensiones (n_fft 400, ventana 400, hop 160) con CMVN tomado de `cmvn.json`. El vocabulario tiene 2.566 sílabas BPE, pero la decodificación se enmascara a 21 identificadores de token: blank, sílabas de dígitos, variantes de 7/0, marcadores posicionales `ဆယ်`/`ရာ`/`ထောင်`, `လုံး`/`ခါ`, `ဝ` y `နစ်`.

El entrenamiento de la v3 usó 3.823 clips sintéticos de birmano generados con edge-tts (1.386), nara-mini (1.433) y howard-0.6b (1.004); se excluyó un piloto de 577 clips de gTTS. La v4 añade 450 clips sintéticos de valores posicionales (edge-tts Nilar/Thiha) y 136 clips de voz real grabados por el propio autor, sobremuestreados ×4, con 24 clips adicionales para desarrollo y 40 reservados para prueba (el audio de voz real no se publica). No se indica en la información disponible el uso de RLHF o DPO.

## Capacidades

- Conversión de número de teléfono birmano hablado (`09xxxxxxxxx`) a cadena de 9-11 dígitos, con confianza y desglose por sílabas.
- Decodificación restringida con máscara de 21 identificadores de token para reducir errores en la salida numérica.
- Validación integrada de formato (`^09\d{7,9}$`) con motivos de rechazo: `no_digits`, `non_digit`, `missing_09_prefix`, `too_short`, `too_long`, `bad_format`, `audio_too_short`.
- Reconocimiento de valores posicionales birmanos (`ဆယ်`, `ရာ`, `ထောင်`) y términos de confirmación (`လုံး`, `ခါ`).
- Inferencia local en Apple Silicon MPS, CPU o en navegador vía ONNX Runtime Web (WASM).
- Soporte de audio de entrada en wav, mp3, m4a, webm y flac mediante ffmpeg.
- No es un sistema de transcripción general de birmano ni de identificación de hablante.

## Casos de uso

- Pedidos telefónicos: el modelo convierte el número dictado por el cliente en dígitos limpios, validando automáticamente el prefijo `09` y la longitud, lo que reduce errores de transcripción manual en comercios birmanos.
- Entregas y logística: en la confirmación de datos de destinatario por voz, la salida validada de 9-11 dígitos alimenta directamente el sistema de envíos sin necesidad de postprocesado.
- Reservas y citas: en recepción o atención telefónica, el número capturado por voz se registra de forma estructurada con un campo de confianza para marcar revisiones manuales cuando la probabilidad es baja.
- Registro de clientes y formularios con entrada vocal: adecuado para apps locales que necesitan un campo de teléfono hablado, con ejecución en el dispositivo y sin enviar audio a servidores.
- Notas de centralita y atención al cliente: la decodificación restringida produce cifras más consistentes que un ASR general en un dominio acotado, útil en flujos de alta rotación de llamadas.
- Inferencia en el navegador o en equipos sin GPU: las variantes ONNX de 28,5 MB (int8 de audio bruto) permiten una demostración o integración WASM con latencias de ~9-10 ms por clip en CPU.

## Benchmarks y rendimiento

| Metrica | Resultado | Condiciones |
|---|---|---|
| Exactitud en validación TTS | 97,91 % (374/382) | Las cuatro variantes ONNX, mismo split |
| Coincidencia con fp32 | 382/382 clips (dígitos y sílabas idénticos) | Variantes int8 frente a fp32 |
| Exactitud en voz real | 98,5 % | 200 clips de voz real |
| Latencia | ~9-10 ms por clip | CPU, ONNX |
| Latencia | ~30-100 ms por clip | Apple Silicon M4, 16 GB, PyTorch 2.16 MPS |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, WER/SER en corpus públicos) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en CPU; el checkpoint PyTorch ocupa ~91 MB y las variantes ONNX entre 27,8 y 78,2 MB según cuantización.
- GPU recomendadas: no se especifican; el autor reporta Apple Silicon M4 (MPS). El modelo es lo bastante pequeño para ejecutarse en GPU consumer (RTX 4090, RTX 3060 y similares) sin requisitos relevantes de memoria.
- Cabe en consumer GPU: sí, con huella de memoria mínima por el tamaño del modelo.
- Opciones de despliegue: PyTorch con el paquete del repositorio GitHub (`PhonePredictor`), ONNX Runtime (CPU, móvil o navegador con ONNX Runtime Web), soporte de `device="auto"` para mps/cuda/cpu.
- Latencia y throughput: ~9-10 ms por clip en CPU con ONNX y ~30-100 ms por clip en MPS con PyTorch.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `winhtike/myanmar-phone-number-asr` (v4) | 23,75 M | no disponible | 97,91 % exactitud en validación TTS; 98,5 % en voz real | Apache-2.0 | Hugging Face y GitHub |
| `freococo/myanmar_asr` (base) | 23,75 M | no disponible | no disponible | no disponible | Hugging Face |
| ASR general de birmano | no disponible | no disponible | no disponible | no disponible | no disponible |

El modelo base `freococo/myanmar_asr` es comparable en tamaño y arquitectura, pero está orientado a transcripción general y no aplica decodificación restringida a dígitos. No se han identificado otros modelos especializados en números de teléfono birmanos en la información disponible.

## Limitaciones y advertencias

- Dominio muy acotado: solo reconoce números de teléfono móvil birmanos (`09xxxxxxxxx`); no sirve para transcripción general del habla en birmano, identificación de hablante ni perfilado.
- No es un servicio de pago, billetera ni transacciones: el modelo solo convierte voz en dígitos y no está afiliado a ningún proveedor de pagos.
- Riesgo de alucinación en secuencias fuera de vocabulario: la decodificación restringida mitiga el problema, pero cualquier audio que no contenga un número puede producir salidas inválidas (el validador devuelve `valid: false` con motivo).
- Datos de entrenamiento mayoritariamente sintéticos (v3) y voz real muy limitada (136 clips del autor, 40 en prueba); la generalización a acentos, ruido de fondo y códecs de telefonía reales no está documentada en detalle.
- Licencia Apache-2.0: permite uso comercial, pero es responsabilidad del despliegue cumplir con las normas de consentimiento y protección de datos aplicables al audio de los usuarios.
- El modelo no almacena ni envía audio, pero la inferencia en navegador requiere cargar pesos ONNX de 28,5-78,2 MB y no sustituye a un sistema de verificación telefónica.
- Audio por debajo de la duración mínima requerida devuelve `audio_too_short`.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/winhtike/myanmar-phone-number-asr
- Repositorio GitHub: https://github.com/kowinhtike/myanmar-phone-number-asr
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/winhtike/myanmar-phone-number-asr-demo
- Dataset TTS: https://huggingface.co/datasets/winhtike/myanmar-phone-number-tts
- Modelo base: https://huggingface.co/freococo/myanmar_asr
- Variantes ONNX: https://huggingface.co/winhtike/myanmar-phone-number-asr/tree/main/onnx
