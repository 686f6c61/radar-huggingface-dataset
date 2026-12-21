# smkrv/gigaam-v3-e2e-rnnt-coreml

## Resumen

GigaAM-v3 e2e RNNT Core ML (fp16) es una exportación a Core ML del modelo `v3_e2e_rnnt` de la familia GigaAM-v3, desarrollada originalmente por ai-sage y convertida por el usuario smkrv. Se trata de un reconocedor de voz (ASR) en ruso basado en una arquitectura Conformer transducer (RNNT) de aproximadamente 240 millones de parámetros, capaz de emitir texto normalizado, con puntuación y mayúsculas, de extremo a extremo.

El paquete está diseñado para ejecutarse íntegramente en dispositivos Apple Silicon (CPU, GPU o Neural Engine) sin dependencias de Python en tiempo de inferencia, lo que lo hace adecuado para aplicaciones nativas de macOS e iOS. El modelo se divide en tres subpaquetes (`mlpackage`): encoder, decoder step y joint step, que se ejecutan en un bucle greedy en el lado del host, mientras que el front-end mel queda fuera de Core ML.

Su relevancia radica en que permite desplegar un ASR de calidad en local, sin conexión y con baja latencia en hardware de consumo Apple. La versión actual del proyecto Letopis ha migrado a un modelo multilingüe posterior, pero este bundle sigue siendo el referente documentado para la variante rusa de GigaAM-v3 en Core ML.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer transducer (RNNT), encoder + prediction net LSTM + joint network |
| Parametros totales | ~240 M (según model card del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana fija de 30 s por chunk (2999 frames mel, 750 frames codificados tras 4x subsampling) |
| Tipos de cuantizacion | fp16 (Core ML `mlprogram`) |
| Idiomas soportados | Ruso (`ru`) |
| Licencia | MIT |
| Formato de pesos | Core ML `mlpackage` (tres paquetes: encoder, decoder step, joint step) |
| Tamano del repo | 0,4 GB |
| Front-end mel | 16 kHz mono, n_fft=320, win_length=320, hop_length=160, 64 bins mel HTK, sin normalización |
| Vocabulario | 1024 piezas SentencePiece + blank (id 1024) |
| Dimensión encoder | 768 |
| Dimensión decoder | 320 (LSTM de una capa) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transducer (RNNT) con encoder Conformer. El encoder procesa ventanas de 30 s de audio representadas como 64 bandas mel (2999 frames) y produce 750 frames codificados de dimensión 768 tras un subsampling 4x. El prediction network es un LSTM de una capa con estado oculto de 320 dimensiones que consume el token anterior. La joint network combina el frame del encoder y la salida del decoder para producir logits sobre 1025 clases (1024 tokens + blank).

La decodificación se realiza con un bucle greedy en el host: por cada frame del encoder se ejecutan hasta 10 pasos de decoder+joint hasta emitir blank. El estado inicial usa `token = 1024` (blank) con `h` y `c` a cero, lo que reproduce el arranque limpio de la referencia. La salida del joint se exporta como logits crudos, sin `log_softmax`, ya que es invariante al argmax.

No se dispone en la información proporcionada de detalles sobre el dataset de entrenamiento, número de tokens, ni si se aplicó RLHF o DPO. El modelo base `ai-sage/GigaAM-v3` está referenciado con el paper arXiv:2506.01192, pero su contenido no se ha incluido en la ficha.

## Capacidades

- Reconocimiento automático de voz en ruso con salida end-to-end.
- Emisión de texto con puntuación, mayúsculas y normalización integradas (no requiere post-procesado).
- Ejecución completamente on-device en Apple Silicon (CPU, GPU y Neural Engine) sin Python en inferencia.
- Procesamiento de audio en ventanas de hasta 30 s; audio más largo se trocea con VAD o cortes por energía y se resetea el estado entre ventanas.
- Timestamps a nivel de token: el índice de frame de emisión `t` se convierte a segundos como `t * 4 * 160 / 16000` (10 ms por frame tras 4x subsampling) más el offset de ventana.
- Detokenización canónica mediante `tokenizer.model` (SentencePiece con byte fallback) o unión de piezas de `tokens.json`.
- No soporta tool calling, agentes, visión ni audio más allá de ASR.

## Casos de uso

- Transcripción de llamadas en ruso en aplicaciones de macOS/iOS: el modelo procesa ventanas de 30 s con estado reseteado entre chunks, adecuado para grabar y transcribir conversaciones telefónicas en local sin enviar audio a la nube.
- Subtitulado y actas de reuniones en ruso: al emitir texto con puntuación y mayúsculas, se reduce el post-procesado necesario para generar actas legibles directamente desde el audio.
- Asistentes de voz nativos en Apple Silicon: la inferencia on-device con Core ML permite integrar dictado o comandos de voz en apps sin conexión y con baja latencia.
- Indexación y búsqueda de archivos de audio en ruso: la transcripción local con timestamps por token facilita alinear fragmentos de audio con texto para búsqueda y recuperación.
- Accesibilidad: subtítulos en tiempo casi real para contenido en ruso en dispositivos Apple, aprovechando la ejecución en Neural Engine para no consumir batería en exceso.
- Pipelines de análisis de audio en servidores macOS: el bundle Core ML se puede ejecutar en Mac mini o Mac Studio como servicio de transcripción por lotes sin dependencias de Python.
- Prototipado de ASR en ruso con `example_infer.py`: el script de referencia permite validar la conversión y comparar salidas frente a la implementación PyTorch original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una verificación de fidelidad de conversión frente a la referencia PyTorch (`gigaam` en fp32 CPU) sobre grabaciones reales de llamadas en ruso, pero no se incluyen métricas numéricas (WER, CER) en la información proporcionada.

## Requisitos de hardware

- VRAM/RAM estimada: el repo ocupa 0,4 GB; el encoder es de 422 MB en fp16, el decoder de 2,2 MB y el joint de 1,3 MB. La memoria en inferencia depende del runtime Core ML, pero cabe holgadamente en cualquier Mac con Apple Silicon.
- GPU recomendadas: cualquier chip Apple Silicon (M1 o superior) con ejecución en CPU, GPU o Neural Engine. No aplica a GPUs NVIDIA/AMD.
- Cabe en hardware de consumo: sí, en cualquier Mac con Apple Silicon y en dispositivos iOS compatibles con Core ML `mlprogram`.
- Opciones de despliegue: Core ML (`coremltools`) en macOS/iOS; el script `example_infer.py` usa `coremltools`, `torch`, `torchaudio`, `numpy` y el binario `ffmpeg` para carga de audio. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada. La ventana fija de 30 s y el bucle greedy con hasta 10 pasos por frame determinan el coste; el uso de `ComputeUnit.CPU_AND_GPU` se indica como token-exacto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| smkrv/gigaam-v3-e2e-rnnt-coreml | ~240 M | 30 s por ventana | ru | MIT | Core ML mlpackage (fp16) | Hugging Face |
| ai-sage/GigaAM-v3 (base) | ~240 M (variante e2e RNNT) | no disponible en esta ficha | ru | MIT | PyTorch (checkpoint original) | Hugging Face |
| smkrv/gigaam-multilingual-v2-e2e-rnnt-int8-coreml | no disponible | no disponible | 21 idiomas + mixed | no disponible en esta ficha | Core ML int8 (804 MiB) | Hugging Face |

El modelo base `ai-sage/GigaAM-v3` es la referencia PyTorch de la que se exporta este bundle; la variante multilingüe de smkrv es la evolución recomendada por el autor para nuevas releases de Letopis. No se dispone de comparativas con modelos ASR de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta ruso (`ru`); no está entrenado para otros idiomas.
- Ventana fija de 30 s: el audio más largo debe trocearse y resetear el estado `h`/`c`/`last` entre ventanas, lo que puede introducir errores en los límites si el corte no coincide con pausas.
- El front-end mel debe coincidir exactamente con la configuración especificada (16 kHz, n_fft=320, hop=160, 64 bins HTK, sin normalización); cualquier desviación degrada la transcripción.
- El decoder y el joint se ejecutan en un bucle greedy en el host, con hasta 10 símbolos por frame; no hay decodificación beam search documentada en este bundle.
- `ComputeUnit.CPU_AND_GPU` se indica como token-exacto; no se garantiza la misma fidelidad con otras configuraciones de compute unit.
- El proyecto Letopis ha migrado a un modelo multilingüe posterior; este bundle se mantiene como referencia para la variante rusa de GigaAM-v3.
- No se dispone de datos sobre sesgos, tasas de alucinación ni evaluación WER/CER en la información proporcionada.
- La licencia MIT permite uso comercial, pero se recomienda revisar los términos del modelo base `ai-sage/GigaAM-v3` y del paper asociado.

## Enlaces

- Hugging Face: https://huggingface.co/smkrv/gigaam-v3-e2e-rnnt-coreml
- Modelo base: https://huggingface.co/ai-sage/GigaAM-v3
- Variante multilingüe recomendada: https://huggingface.co/smkrv/gigaam-multilingual-v2-e2e-rnnt-int8-coreml
- Documentación de Letopis: https://letopisapp.com/gigaam/
- Paper asociado (arXiv:2506.01192): https://arxiv.org/abs/2506.01192
