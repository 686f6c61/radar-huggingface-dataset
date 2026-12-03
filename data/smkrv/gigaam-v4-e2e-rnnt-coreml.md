# smkrv/gigaam-v4-e2e-rnnt-coreml

## Resumen

GigaAM-v4 e2e RNNT Core ML es una exportación en formato Core ML (`mlprogram`) del cabezal RNNT end-to-end del modelo ai-sage/GigaAM-v4, un transductor Zapformer de 238 millones de parámetros especializado en reconocimiento de voz en ruso con puntuación y capitalización automáticas. Lo publica Sergey Makarov (smkrv) y está pensado para inferencia en dispositivo dentro de la aplicación Letopis, tanto en macOS como en iOS.

El paquete incluye el encoder Zapformer (ventana fija de 30 segundos, precisión FLOAT16), la red de predicción (DecoderStep, un paso LSTM con estado de entrada y salida, FLOAT32) y la red conjunta (JointStep, logits en crudo, FLOAT32). El vocabulario es de 1024 piezas SentencePiece con marcador de frontera de palabra. El repositorio ocupa 0,5 GB y hereda la licencia MIT del modelo base.

Su relevancia es práctica: permite ejecutar un sistema ASR de calidad en hardware Apple sin dependencias de servidor. En pruebas sobre Apple M4 con cinco clips reales de llamadas en ruso, la configuración `CPU_ONLY` obtiene coincidencia exacta de tokens en 5/5 clips con un CER máximo de 0,0000 frente a PyTorch y una mediana de 150,7 ms por encoder de 30 s (RTF 0,0050).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zapformer (transductor RNNT con encoder, red de prediccion LSTM y red conjunta) |
| Parametros totales | 238 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | ventana fija de 30 s de audio (750 tramas tras subsampling 4x) |
| Tipos de cuantizacion | encoder FLOAT16; DecoderStep y JointStep FLOAT32; sin cuantizacion entera publicada |
| Idiomas soportados | ruso (ru) |
| Licencia | MIT |
| Formato de pesos | Core ML `mlpackage` (`mlprogram`); tokens en JSON; metadatos en JSON |

## Arquitectura y entrenamiento

El modelo es un transductor RNNT sobre encoder Zapformer. El encoder recibe características mel de 64 bins HTK (0 a 8000 Hz) con `n_fft = 320`, `win_length = 320`, `hop_length = 160`, `center = False` y normalizacion desactivada, aplicando `log(clamp(x, 1e-9, 1e9))` en float32 limpio. La entrada tiene forma `[1, 64, 2999]` y produce `encoded` de forma `[1, 768, 750]`, con un desplazamiento de trama tras el subsampling 4x de 0,04 s. La red de prediccion es un LSTM de 320 unidades que opera paso a paso con estado `h`/`c` explicito, y la red conjunta combina `enc_t` (768) y `dec_t` (320) para producir 1025 logits con `blank_id = 1024`.

La decision de precision es deliberada: el encoder va en FLOAT16, pero el cabezal RNNT (3,7 MB) se mantiene en FLOAT32 porque el redondeo FLOAT16 alteraba tokens limite en un clip real de prueba (CER 0,0336); los pesos FLOAT32 anaden solo 3,6 MB y reproducen el PyTorch fp32 de forma literal. No se detallan en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Reconocimiento de voz en ruso con salida que incluye puntuacion y capitalizacion.
- Procesamiento de audio mono a 16 kHz en ventanas fijas de 30 segundos.
- Decodificacion RNNT paso a paso con estado LSTM persistente entre pasos.
- Inferencia totalmente en dispositivo en Apple Silicon (macOS e iOS) mediante Core ML.
- Ejecucion en distintas unidades de computo: CPU, GPU y Neural Engine.
- Integracion en aplicaciones nativas a traves de contratos de entrada y salida bien definidos.
- No soporta tool calling, agentes, vision, audio generativo ni capacidades multilingues mas alla del ruso.

## Casos de uso

- Transcripcion de llamadas en ruso en aplicaciones de escritorio macOS: el encoder de 30 s con RTF 0,0050 en CPU permite procesar audio en tiempo real sin servidor, con puntuacion y mayusculas ya incluidas.
- Dictado por voz en iOS: el paquete Core ML se integra directamente en la app y el cabezal FLOAT32 garantiza fidelidad token a token frente al modelo PyTorch original.
- Subtitulado offline de reuniones y entrevistas: la ventana fija de 30 s simplifica el troceado del audio y el pipeline puede ejecutarse en `CPU_ONLY` para maxima reproducibilidad.
- Archivado y busqueda de contenido hablado: transcribir grandes volumenes de grabaciones en un Mac sin coste de API, usando `CPU_AND_NE` cuando se prioriza velocidad (58,3 ms por ventana, RTF 0,0019).
- Notas de voz con formato: la salida con capitalizacion y puntuacion reduce el postprocesado necesario para generar actas o resumenes legibles.
- Aplicaciones de accesibilidad: transcripcion local en tiempo real para personas con dificultades auditivas, sin enviar audio a la nube.
- Prototipado de ASR en Apple Silicon: los contratos de E/S documentados y los metadatos en JSON permiten montar un decodificador RNNT propio en Swift o Python sin reexportar el modelo.

## Benchmarks y rendimiento

Verificacion sobre Apple M4 con cinco clips reales de llamadas en ruso:

| Unidad de computo | Clips exactos en tokens | CER maximo vs PyTorch | Mediana encoder 30 s |
|---|---|---|---|
| `CPU_ONLY` | 5 / 5 | 0,0000 | 150,7 ms (RTF 0,0050) |
| `CPU_AND_GPU` | 5 / 5 | 0,0000 | 276,6 - 296,1 ms (RTF 0,0092 - 0,0099) |
| `CPU_AND_NE` | 4 / 5 | 0,0168 | 58,3 ms (RTF 0,0019) |

No se han publicado resultados de benchmarks estandar (WER sobre corpus publicos, MMLU, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada: el paquete completo ocupa 0,5 GB; el encoder FLOAT16 son 476 MB y el cabezal RNNT 7,3 MB en FLOAT32.
- GPU recomendadas: hardware Apple Silicon (probado en M4); el modelo esta disenado para CPU, GPU y Neural Engine de Apple, no para CUDA.
- Cabe en cualquier Mac o dispositivo iOS con Apple Silicon; no se especifican requisitos minimos de memoria del dispositivo.
- Opciones de despliegue: Core ML de forma nativa; no hay versiones GGUF, vLLM, llama.cpp ni TGI.
- Latencia y throughput: 150,7 ms por ventana de 30 s en `CPU_ONLY`, 276,6 a 296,1 ms en `CPU_AND_GPU` y 58,3 ms en `CPU_AND_NE` (con una perdida de exactitud de 1 clip de 5 y CER 0,0168).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| GigaAM-v4 e2e RNNT Core ML | 238 M | ventana fija 30 s | ruso | MIT | Core ML |
| ai-sage/GigaAM-v4 (original) | 238 M | ventana fija 30 s | ruso | MIT | PyTorch (safetensors) |
| Whisper large-v3 | no disponible en la informacion | 30 s | multilingue | MIT | safetensors, GGUF, Core ML (terceros) |

La comparacion con Whisper large-v3 no puede cuantificarse con datos de esta ficha; no se dispone de WER comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Solo reconoce ruso; no hay soporte multilingue.
- Ventana fija de 30 s: audios mas largos requieren troceado manual y pueden perder contexto entre segmentos.
- El uso de `CPU_AND_NE` no es token-exacto en todos los clips (4/5, CER 0,0168); para maxima fidelidad hay que usar `CPU_ONLY` o `CPU_AND_GPU`.
- El front-end mel debe replicarse exactamente (parametros de STFT, bins HTK, sin normalizacion, log en float32 limpio); cualquier desviacion degrada la transcripcion.
- Riesgo de alucinacion y errores en audio con ruido, acentos no rusos o solapamiento de hablantes; no se documentan sesgos especificos.
- Licencia MIT heredada del modelo base, que permite uso comercial, pero conviene revisar las condiciones del modelo original ai-sage/GigaAM-v4.
- Dependencia del ecosistema Apple: no es desplegable en Linux, Windows ni CUDA sin reconversion.
- El repositorio tiene 128 descargas y 0 likes; el soporte de la comunidad es minimo.

## Enlaces

- Hugging Face: https://huggingface.co/smkrv/gigaam-v4-e2e-rnnt-coreml
- Modelo base: https://huggingface.co/ai-sage/GigaAM-v4
- Aplicacion Letopis: https://letopisapp.com/
- Perfil del autor: https://huggingface.co/smkrv
