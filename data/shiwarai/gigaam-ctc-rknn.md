# ShiWarai/gigaam-ctc-rknn

## Resumen

gigaam-ctc-rknn es un paquete de modelos de reconocimiento automático del habla (ASR) de GigaAM convertidos a formato RKNN para su ejecución en la NPU del SoC Rockchip RK3588 (clase Orange Pi 5). Lo publica el usuario ShiWarai y deriva de los checkpoints oficiales de ai-sage: GigaAM-Multilingual (variantes small de 220M y large de 600M) y GigaAM-v4 (234M con doble cabeza CTC). El problema que resuelve es llevar ASR multilingüe de calidad a hardware embebido sin GPU, con latencias de 157-253 ms por ventana de audio.

La particularidad técnica es que el encoder trabaja sobre una ventana estática de 500 frames mel, equivalentes a 5,02 segundos de audio a 16 kHz, y solo se publican grafos cuantizados (w8a8 con capas sensibles en fp16), ya que según el autor igualan palabra por palabra a sus referencias fp16 en audio real. El repo ocupa 1,3 GB e incluye tres grafos RKNN, cabezas CTC en CPU para v4, vocabularios, scripts de frontend log-mel y utilidades de decodificación.

Es relevante ahora porque demuestra que modelos ASR de cientos de millones de parámetros pueden desplegarse en NPUs de bajo consumo (303-620 MB de RAM pico) con precisión práctica equivalente a fp16, algo útil para dispositivos edge con requisitos de privacidad o sin conectividad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo GigaAM (Conformer/Transformer, según modelo base) con cabeza CTC; grafos convertidos a RKNN para NPU RK3588 |
| Parametros totales | 220M (small), 600M (large, 24 capas), 234M (v4) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica como contexto de texto; ventana de audio fija de 500 frames mel = 5,02 s a 16 kHz |
| Tipos de cuantizacion | w8a8 + capas sensibles en fp16 (small hybrid: 117 capas fp16; large: int8 directo w8a8/normal/channel; v4 hybrid: w8a8 + 374 capas fp16) |
| Idiomas soportados | Ruso, inglés, kazajo, kirguís y uzbeko (ru, en, kk, ky, uz) |
| Licencia | MIT |
| Formato de pesos | RKNN (`.rknn`) para NPU; cabezas CTC v4 en `.npz` (float32); vocabularios en `.txt` |

## Arquitectura y entrenamiento

Los modelos base son los GigaAM de ai-sage (desarrollados por SaluteDevices), un family de ASR con encoder y cabeza CTC. En este repo se distribuyen tres grafos RKNN: small hybrid (checkpoint `ctc` de 220M), large int8 (checkpoint `large_ctc` de 600M y 24 capas) y v4 hybrid (checkpoint `ctc` de 234M con doble cabeza CTC, e2e y raw). La conversión se hizo con RKNN-Toolkit2 2.3.2 para los dos modelos v3 y con RKNN-Toolkit2 2.5.0 para v4, que requiere `librknnrt` 2.5.0 mientras que el par v3 sigue funcionando con 2.3.2.

La entrada es un frontend log-mel idéntico al del modelo original: audio mono a 16 kHz, `MelSpectrogram(n_mels=64, win=320, hop=160, n_fft=320, center=False)` y `log(clamp(x, 1e-9, 1e9))`, con tensor `features` de forma `1 × 64 × 500`. La salida es `log_probs` de forma `1 × 125 × 71` (stride 4), decodificada con argmax, colapso de repeticiones, eliminación del blank 70 y mapeo del token 0 a espacio. El grafo v4 es solo encoder: las cabezas CTC se ejecutan en CPU desde `gigaam-ctc-v4-head.npz` (matrices `W_e2e (768,146)` y `W_raw (768,61)`). La cuantización usa precisión mixta automática con capas sensibles en fp16; el autor señala que el build hybrid del modelo large está bloqueado por un segfault determinista del compilador de RKNN-Toolkit2 2.3.2, por lo que se publica en int8 directo. No se detallan en la información disponible los datos de entrenamiento originales ni si hubo RLHF/DPO.

## Capacidades

- Reconocimiento automático del habla en ruso, inglés, kazajo, kirguís y uzbeko.
- Decodificación CTC greedy con vocabulario de 71 tokens (caracteres) para v3 y vocabularios e2e/raw de 146/61 tokens para v4.
- Procesamiento de audio de hasta 5,02 s por ventana; audio más largo se recorta a los primeros 500 frames y el más corto se rellena repitiendo el último frame.
- Ejecución en NPU RK3588 con latencias de 157-253 ms por ventana.
- Doble cabeza CTC en v4 (e2e y raw) ejecutada en CPU.
- No se documentan tool calling, agentes, visión ni modo de razonamiento.

## Casos de uso

- Dictado y transcripción en dispositivos embebidos: el modelo procesa ventanas de 5,02 s en 157-253 ms sobre la NPU de un RK3588, lo que permite transcripción casi en tiempo real en placas como Orange Pi 5 sin GPU.
- Asistentes de voz locales con privacidad: al ejecutarse íntegramente en el SoC, el audio no sale del dispositivo, adecuado para aplicaciones domésticas o industriales con datos sensibles.
- Subtitulado y transcripción de reuniones en ruso e inglés: la ventana de 5 s encaja con segmentación por chunks y el vocabulario de 71 caracteres cubre texto latino y cirílico.
- Sistemas de atención al cliente en kioscos o terminales: ASR multilingüe (ru, en, kk, ky, uz) para mercados de Asia Central con hardware de bajo coste.
- Pipelines de voz en borde para domótica y robótica: 303 MB de RAM pico en la variante small hybrid deja margen para otros procesos en placas con 4-8 GB.
- Evaluación e integración de ASR en productos Rockchip: los scripts incluidos (frontend, runner NPU, decodificador CTC) sirven como base para prototipos y pruebas de precisión frente a referencias fp16.
- Transcripción offline en entornos sin conectividad: al no depender de servicios en la nube, es apto para campo, transporte o plantas industriales.

## Benchmarks y rendimiento

Rendimiento en Orange Pi 5 (RK3588, driver NPU 0.9.x, `RKNN_NPU_CORE_ALL`, mediana de 5 ejecuciones):

| Modelo | Latencia | RAM pico (RSS) | Decodificación CTC |
|---|---|---|---|
| large int8 | 157 ms | 620 MB | Coincide con large fp16 |
| small hybrid | 204 ms | 303 MB | Coincide con small fp16 |
| v4 hybrid | 253 ms | no disponible | Encoder en NPU + cabeza en CPU |

Referencias fp16 no incluidas en el repo: small 238 ms / 487 MB; large 354 ms / 1182 MB.

Comparación frente a referencia ONNX Runtime fp32 (media de 5 casos de calibración):

| Variante | Argmax | Coseno | Mediana abs |
|---|---|---|---|
| small fp16 (ref) | 94,1% | 0,9993 | 0,16 |
| small hybrid | 91,8% | 0,9989 | 0,43 |
| large fp16 (ref) | 97,7% | 0,9998 | no disponible |
| large int8 | 82,5% | 0,9962 | no disponible |

El autor indica que el texto CTC greedy es idéntico al hermano fp16 en todos los clips reales probados (ruso e inglés), con una única diferencia en un nombre propio (`dunlap` → `denlap`) en un tercer clip de FLEURS en_us con large int8.

## Requisitos de hardware

- Hardware objetivo: NPU del Rockchip RK3588 (Orange Pi 5 y similares); no se documenta ejecución en GPU.
- RAM pico: 303 MB (small hybrid), 620 MB (large int8); v4 no disponible.
- Almacenamiento: ficheros de 266 MB (small), 606 MB (large) y 393 MB (v4); repo total de 1,3 GB.
- Runtime: `librknnrt` 2.3.2 para los modelos v3 y `librknnrt` 2.5.0 para v4; no se incluye `librknnrt.so` en el repo.
- Despliegue: scripts ctypes (`test_npu.py`) y RKNNLite (`v4/test_npu.py`) incluidos; frontend log-mel en CPU con torch.
- Latencia: 157 ms (large int8), 204 ms (small hybrid), 253 ms (v4 hybrid) por ventana de 5,02 s.
- No cabe en GPU consumer en el sentido habitual: está pensado para NPU; no se aportan datos de despliegue en CUDA, vLLM, llama.cpp u Ollama.

## Comparativa con modelos similares

| Modelo | Parametros | Ventana/contexto | Latencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gigaam-ctc-rknn small hybrid | 220M | 5,02 s audio | 204 ms (NPU) | MIT | Hugging Face (este repo) |
| gigaam-ctc-rknn large int8 | 600M | 5,02 s audio | 157 ms (NPU) | MIT | Hugging Face (este repo) |
| gigaam-ctc-rknn v4 hybrid | 234M | 5,02 s audio | 253 ms (NPU) | MIT | Hugging Face (este repo) |
| GigaAM-Multilingual / GigaAM-v4 originales | 220M-600M | no disponible | no disponible | no disponible en esta ficha | Hugging Face (ai-sage) |

No se dispone de datos de benchmarks comparativos con otros modelos ASR (por ejemplo Whisper) en la información proporcionada.

## Limitaciones y advertencias

- Ventana fija de 5,02 s: el audio más largo se recorta y el más corto se rellena repitiendo el último frame, lo que exige segmentar el audio en chunks.
- Solo se publican grafos cuantizados; las referencias fp16 no están en el repo.
- La variante large int8 muestra una caída notable de argmax (82,5% frente a 97,7% en fp16), aunque el texto decodificado coincide en los clips reales probados.
- El build hybrid del modelo large está bloqueado por un segfault del compilador de RKNN-Toolkit2 2.3.2.
- Dependencia estricta de versiones de `librknnrt` (2.3.2 para v3, 2.5.0 para v4); sustituir el runtime del sistema puede romper otros procesos.
- El grafo v4 es solo encoder: requiere ejecutar las cabezas CTC en CPU con el `.npz` incluido.
- Riesgo de errores en nombres propios y palabras poco frecuentes, observado en inglés (`dunlap` → `denlap`).
- No se documentan sesgos ni evaluación de alucinación; al ser ASR, el riesgo principal es la transcripción errónea.
- Licencia MIT, permisiva para uso comercial, pero hereda las condiciones de los modelos base de ai-sage, no detalladas aquí.
- Repo con 0 descargas y 0 likes en el momento de la consulta: ecosistema y soporte comunitario limitados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ShiWarai/gigaam-ctc-rknn
- Proyecto GigaAM: https://github.com/salute-developers/GigaAM
- RKNN-Toolkit2: https://github.com/airockchip/rknn-toolkit2
- Modelo base GigaAM-Multilingual: https://huggingface.co/ai-sage/GigaAM-Multilingual
- Modelo base GigaAM-v4: https://huggingface.co/ai-sage/GigaAM-v4
