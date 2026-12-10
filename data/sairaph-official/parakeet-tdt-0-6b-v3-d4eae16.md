# sairaph-official/parakeet-tdt-0.6b-v3-d4eae16

## Resumen

Parakeet-TDT-0.6B-v3 es un modelo de reconocimiento automático del habla (ASR) desarrollado originalmente por NVIDIA, basado en una arquitectura FastConformer de 600 millones de parámetros con decoder Token-and-Duration Transducer (TDT). Este repositorio concreto, publicado por sairaph-official, es una copia byte a byte del paquete publicado por litert-community en el commit `d4eae16`, reempaquetado como archivos `.litertlm` y `.tflite` para su ejecución totalmente en dispositivo mediante MediaPipe `AudioTranscriber` y LiteRT-LM.

El modelo resuelve el problema de la transcripción de voz multilingüe sin conexión: integra en un único archivo el encoder INT8, el decoder TDT híbrido (stateful y stateless), un tokenizador SentencePiece multilingüe de 8.192 tokens y los metadatos de preprocesado (`Speech2TextMetadata`, remuestreador a 16 kHz y front-end log-mel Slaney de 128 bins). No requiere Python ni red en tiempo de ejecución, lo que lo hace adecuado para Android, iOS, macOS, Linux, Web y C++.

Su relevancia actual radica en que ofrece 25 idiomas europeos con detección automática de idioma, puntuación y capitalización en un paquete de 615 MB, con una velocidad de 9,5 a 15,6 veces tiempo real (RTF 0,06–0,11) en la CPU de un Galaxy S24 Ultra y un consumo de memoria de 765–779 MB, manteniendo una calidad (WER medio 5,07 %–5,15 %) prácticamente idéntica al checkpoint FP32 original (5,24 %).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer (encoder) + Token-and-Duration Transducer, TDT (decoder) |
| Parametros totales | 600 M (0,6 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | ventanas deslizantes de 5 s con solapamiento configurable (`overlap_ratio` 0,4–0,5) para audio de longitud arbitraria |
| Tipos de cuantizacion | INT8 dynamic range quantization (principal) y FP32 (referencia) |
| Idiomas soportados | 25: bg, hr, cs, da, nl, en, et, fi, fr, de, el, hu, it, lv, lt, mt, pl, pt, ro, sk, sl, es, sv, ru, uk |
| Licencia | CC-BY-4.0 |
| Formato de pesos | `.litertlm` (bundle), `.tflite` (stateful/stateless, INT8/FP32), `.tflite` AOT-compilado para NPU por SoC |

## Arquitectura y entrenamiento

El modelo emplea un encoder FastConformer de 600 M de parámetros acoplado a un decoder Token-and-Duration Transducer. El decoder TDT predice simultáneamente el token y su duración, lo que reduce el número de pasos de decodificación frente a un transducer clásico. La variante stateful expone tres firmas: `encode`, `decode` multi-token stateless y `decode_1` stateful con estados LSTM explícitos de forma `[2, 1, 640]` (2 capas). Durante la decodificación, `OmniEngine` ejecuta `decode` stateless para los primeros 4 tokens (contexto de inicio `<sos>`) y luego transiciona sin copia el estado LSTM a `decode_1` token a token, evitando recomputar el prefijo completo en cada paso.

El paquete incluye un tokenizador SentencePiece multilingüe unificado de 8.192 tokens y los metadatos de preprocesado (`Speech2TextMetadata`) con remuestreador a 16 kHz y front-end log-mel Slaney de 128 bins. La cuantización INT8 dynamic range reduce el modelo de 2,42 GB a 615 MB (4× menos en disco) y el pico de RAM de 2.458–2.478 MB a 765–779 MB (3,2× menos), acelerando la inferencia en CPU ARM64 entre 3,0 y 3,4× mediante instrucciones SIMD `SDOT`/`I8MM`. No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO en el modelo base de NVIDIA.

## Capacidades

- Transcripción de voz a texto totalmente en dispositivo, sin Python ni red en tiempo de ejecución.
- Detección automática de idioma entre 25 lenguas europeas.
- Puntuación y capitalización automáticas en la salida.
- Procesamiento de audio de longitud arbitraria mediante ventanas deslizantes de 5 s con solapamiento configurable y alineación de costuras por programación dinámica con marcas de tiempo por palabra (`TimestampTextMerger`).
- Decodificación stateful con transición sin copia de estados LSTM para minimizar recomputación.
- Ejecución en Android, iOS, macOS, Linux, Python, Web y C++ a través de MediaPipe `AudioTranscriber` y LiteRT-LM (`OmniEngine` / `omni_runner`).
- Aceleración por NPU mediante variantes AOT-compiladas para Google Tensor G5/G6 y Qualcomm Snapdragon SM8450.
- No soporta tool calling, function calling, agentes ni visión: es un modelo exclusivamente ASR.

## Casos de uso

- Transcripción de reuniones y notas de voz en aplicaciones móviles: el paquete de 615 MB cabe en el almacenamiento de un teléfono y transcribe en tiempo real sin enviar audio a la nube, preservando la privacidad.
- Subtitulado en directo de contenido audiovisual: las ventanas de 5 s con solapamiento y las marcas de tiempo por palabra permiten generar subtítulos sincronizados en 25 idiomas con detección automática de lengua.
- Asistentes de voz sin conexión: la baja latencia (RTF 0,06–0,11) y el consumo contenido de memoria permiten integrar el reconocimiento en asistentes embebidos que funcionan en modo avión.
- Dictado multilingüe en editores de texto: la puntuación y capitalización automáticas más la detección de idioma hacen viable un dictado que cambia de lengua sin configuración manual.
- Transcripción de llamadas de atención al cliente en el propio dispositivo: al no requerir red, se puede procesar audio sensible cumpliendo requisitos de residencia de datos.
- Accesibilidad para personas con discapacidad auditiva: transcripción en tiempo real en aplicaciones de mensajería o videollamada ejecutándose localmente en el terminal.
- Procesamiento por lotes de archivos de audio en servidores Linux o macOS: el formato `.tflite` permite integrarlo en pipelines de Python o C++ sin dependencias de Python en producción.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| WER medio (benchmark streaming inglés, 5 datasets, 280 utterances, 35,6 min) | 5,07 %–5,15 % |
| WER medio del checkpoint FP32 sin cuantizar | 5,24 % |
| Diferencia frente a FP32 | 0,09–0,17 pp |
| RTF (Galaxy S24 Ultra, CPU) | 0,06–0,11 |
| RTFx medio | 12,1× |
| Pico de memoria INT8 | 765–779 MB |
| Pico de memoria FP32 | 2.458–2.478 MB |
| Aceleración INT8 vs FP32 en CPU ARM64 | 3,0–3,4× |

No se han publicado en la información disponible resultados de benchmarks multilingües por idioma ni comparativas con otros modelos ASR.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 765–779 MB de pico en CPU móvil con INT8; 2.458–2.478 MB con FP32.
- GPU recomendadas: no se especifican modelos concretos; el backend recomendado es CPU (`Delegate.CPU` / `--backend=cpu`), con soporte opcional de GPU.
- Cabe en cualquier dispositivo móvil moderno (Android/iOS) y en GPUs de consumo con al menos 1 GB de memoria libre para la variante INT8.
- Opciones de despliegue: MediaPipe `AudioTranscriber`, LiteRT-LM (`OmniEngine` / `omni_runner`), LiteRT SDK directo (`.tflite`), y variantes AOT para NPU de Google Tensor G5/G6 y Qualcomm Snapdragon SM8450.
- Latencia y throughput: RTF 0,06–0,11 (12,1× tiempo real de media) en la CPU de un Galaxy S24 Ultra.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/ventana | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Parakeet-TDT-0.6B-v3 (este) | 600 M | ventanas de 5 s con solapamiento | 25 | CC-BY-4.0 | `.litertlm`, `.tflite` |
| Whisper large-v3 (referencia) | 1.550 M | 30 s por chunk | ~99 | MIT | safetensors, GGUF, etc. |
| Whisper small | 244 M | 30 s por chunk | ~99 | MIT | safetensors, GGUF, etc. |

No se dispone en la información proporcionada de resultados de benchmarks comparativos directos entre Parakeet-TDT-0.6B-v3 y estos modelos; los datos de Whisper se incluyen solo como referencia de categoría y no deben interpretarse como una comparación medida.

## Limitaciones y advertencias

- Cobertura limitada a 25 lenguas europeas; no soporta lenguas asiáticas, africanas ni otras familias.
- Es exclusivamente ASR: no genera texto libre, no razona, no ejecuta código ni soporta tool calling.
- Riesgo de alucinación en segmentos de silencio o ruido extremo, inherente a los modelos transducer.
- La calidad puede degradarse con audio de baja relación señal-ruido, acentos no representados en el entrenamiento o audio fuera de 16 kHz sin remuestreo adecuado.
- La licencia CC-BY-4.0 permite uso comercial pero exige atribución a los autores originales (NVIDIA y litert-community) y a sairaph-official por el reempaquetado.
- El repositorio ocupa 66,2 GB e incluye múltiples variantes (INT8, FP32, NPU por SoC); es necesario seleccionar el archivo adecuado al backend para no descargar datos innecesarios.
- Las variantes NPU AOT están compiladas para SoC concretos y no son portables entre familias.
- No se han publicado en la información disponible métricas de sesgo, robustez por idioma ni evaluaciones de seguridad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/sairaph-official/parakeet-tdt-0.6b-v3-d4eae16
- Modelo base original: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Paquete LiteRT original: https://huggingface.co/litert-community/parakeet-tdt-0.6b-v3/tree/d4eae169c98e8e74706426bf2f81c5402fdf2ae6
- MediaPipe Audio Transcriber: https://ai.google.dev/edge/mediapipe/solutions/audio/audio_transcriber
- LiteRT-LM (GitHub): https://github.com/google-ai-edge/LiteRT-LM
- LiteRT (GitHub): https://github.com/google-ai-edge/LiteRT
- LiteRT SDK ASR samples: https://github.com/google-ai-edge/LiteRT/tree/main/litert/samples/asr
- Paper FastConformer (arXiv:2305.05084): https://arxiv.org/abs/2305.05084
- Paper TDT (arXiv:2304.06795): https://arxiv.org/abs/2304.06795
- Paper Parakeet (arXiv:2505.13404): https://arxiv.org/abs/2505.13404
- Paper adicional citado (arXiv:2509.14128): https://arxiv.org/abs/2509.14128
