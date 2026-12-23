# smkrv/gigaam-multilingual-v2-e2e-rnnt-coreml

## Resumen

`smkrv/gigaam-multilingual-v2-e2e-rnnt-coreml` es la exportación a Core ML (`mlprogram`) del cabezal RNN-T end-to-end y las capas de condicionamiento de idioma del modelo de reconocimiento de voz `ai-sage/GigaAM-Multilingual-v2`, desarrollado originalmente por SaluteDevices / GigaChat Team y convertido por Sergey Makarov (smkrv). El modelo realiza transcripción de voz a texto sobre ventanas de 30 segundos con 772 millones de parámetros exportados, una arquitectura Zapformer de 25 capas y un cabezal transducer RNN-T con 4.026 piezas SentencePiece.

Su relevancia radica en que permite ejecutar un ASR multilingüe de alta calidad de forma completamente local en Apple Silicon (macOS e iOS), sin dependencias de PyTorch ni de servicios en la nube. Cubre 21 idiomas más un modo `auto`, con puntuación y capitalización nativas, y ofrece contratos de E/S explícitos (encoder, decoder step y joint step) que facilitan la integración en aplicaciones nativas. La conversión mantiene una paridad prácticamente exacta con la implementación PyTorch en fp32 (CER medio de 0,0007 sobre 8 clips de prueba).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zapformer (transformer) de 25 capas con cabezal transducer RNN-T (prediction network LSTM + joint network) |
| Parametros totales | 772 M (parámetros exportados) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana de audio de 30 s (espectrograma log-mel de 64 bandas, 2999 frames; 750 frames de encoder a 0,04 s por frame) |
| Tipos de cuantizacion | FP16 (encoder, `FLOAT16`), FP32 (decoder y joint, `FLOAT32`); existe variante int8 block-quantized en `smkrv/gigaam-multilingual-v2-e2e-rnnt-int8-coreml` |
| Idiomas soportados | 21: ru, en, kk, ky, uz, be, fr, es, ba, ka, hy, ro, tk, az, tg, de, it, nl, pl, pt, tt, más modo `auto` |
| Licencia | MIT |
| Formato de pesos | Core ML `.mlpackage` (`mlprogram`), más `tokens.json`, `e2e_tokenizer.model`, `mel_buffers.npz`, `config.json`, `model_info.json`, `convert_info.json` y `example_infer.py` |

## Arquitectura y entrenamiento

La arquitectura subyacente es un Zapformer de 25 capas que actúa como encoder sobre espectrogramas log-mel de 64 bandas (16 kHz mono, `n_fft = 320`, `hop_length = 160`, ventana Hann, 64 bins mel HTK entre 0 y 8000 Hz). Sobre el encoder se aplican dos mecanismos de condicionamiento de idioma: `LanguageFiLM` y `LanguageLateFusion`, que reciben un vector de 32 dimensiones (one-hot o mezcla normalizada) con 22 slots activos (`0 = auto`, `1 = ru`, `2 = en`, ..., `21 = tt`). El cabezal es un transducer RNN-T compuesto por una prediction network LSTM (estado oculto de 320 dimensiones) y una joint network que devuelve logits de 4027 clases (`blank_id = 4026`, `max_symbols_per_step = 3`).

La exportación divide el modelo en tres subgrafos Core ML: `GigaAMMultilingualEncoder` (1,55 GB, FP16), `GigaAMMultilingualDecoderStep` (8,4 MB, FP32) y `GigaAMMultilingualJointStep` (6,9 MB, FP32). El decoder y el joint se mantienen en FP32 (15,3 MB combinados) para evitar inversiones de token en fp16 en el cabezal transducer. El vocabulario es SentencePiece con 4026 piezas (`▁` como frontera de palabra, `<unk>` en el índice 0). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO en la información proporcionada.

## Capacidades

- Reconocimiento automático de voz (ASR) multilingüe en 21 idiomas: ruso, inglés, kazajo, kirguís, uzbeko, bielorruso, francés, español, bashkir, georgiano, armenio, rumano, turcomano, azerbaiyano, tayiko, alemán, italiano, neerlandés, polaco, portugués y tártaro.
- Modo de detección automática de idioma (`auto`) y mezcla normalizada de varios idiomas en el vector de condicionamiento (por ejemplo `ru-en`).
- Puntuación y capitalización nativas en la salida del modelo.
- Procesamiento de ventanas de audio de 30 segundos con 750 frames de encoder a 0,04 s por frame.
- Inferencia local en Apple Silicon mediante Core ML, con selección de unidad de cómputo (`CPU_AND_GPU`, `CPU_ONLY`, `CPU_AND_NE`).
- Script de inferencia autónomo (`example_infer.py`) basado en `coremltools`, `numpy` y `ffmpeg`, sin necesidad de `transformers`.
- No se documentan capacidades de tool calling, agentes, visión, audio bidireccional ni modo de razonamiento extendido.

## Casos de uso

- Transcripción de reuniones en macOS: el encoder procesa ventanas de 30 s con un tiempo mediano de 341,7 ms en `CPU_AND_GPU` (RTF 0,0114), lo que permite transcribir grabaciones largas en tiempo real o más rápido que tiempo real en un Apple M4.
- Subtitulado y transcripción en iOS: la ruta `CPU_ONLY` ejecuta una ventana de 30 s en ~398 ms (75x tiempo real) con solo +45,3 MiB de huella de memoria, adecuada para apps móviles con restricciones de memoria y sin revocación de GPU en segundo plano.
- Atención al cliente multilingüe en el dispositivo: el condicionamiento por idioma permite fijar el idioma esperado (por ejemplo `ru` o `es`) o dejar `auto` para llamadas con cambio de idioma, evitando enviar audio a la nube.
- Dictado y notas de voz en aplicaciones de productividad: la puntuación y capitalización nativas reducen el postprocesado necesario antes de insertar el texto en un editor.
- Transcripción de contenido audiovisual para búsqueda y accesibilidad: la salida en 21 idiomas con vocabulario SentencePiece de 4026 piezas puede indexarse directamente en pipelines de búsqueda textual.
- Procesamiento de audio en entornos sin conectividad o con requisitos de privacidad: al ejecutarse íntegramente en Core ML, el audio no sale del dispositivo, lo que encaja en escenarios sanitarios, legales o corporativos con restricciones de confidencialidad.
- Integración en pipelines de datos en Mac: el script `example_infer.py` acepta ficheros WAV y M4A y puede invocarse desde scripts de automatización para transcribir lotes de grabaciones.

## Benchmarks y rendimiento

Datos de verificación publicados por el autor (Apple M4, 8 clips de prueba en ruso e inglés, paridad frente a PyTorch fp32 sobre la misma ventana de 30 s con relleno de ceros):

| Unidad de cómputo | Clips exactos en tokens | CER medio vs PyTorch | CER máximo vs PyTorch | Encoder 30 s (mediana) | Delta `phys_footprint` |
|---|---|---|---|---|---|
| `CPU_AND_GPU` | 7 / 8 | 0,0007 | 0,0052 | 341,7 ms (RTF 0,0114) | +311,0 MiB |
| `CPU_ONLY` | 7 / 8 | 0,0008 | 0,0065 | 398,2 ms (RTF 0,0133) | +45,3 MiB |
| `CPU_AND_NE` | 1 / 8 | 0,0508 | 0,1032 | 178,4 ms (RTF 0,0059) | +76,1 MiB |

No se han publicado resultados de benchmarks estándar (WER/CER sobre datasets públicos como Common Voice o FLEURS) en la información disponible.

## Requisitos de hardware

- VRAM/memoria: el encoder FP16 ocupa 1,55 GB en disco; el delta de memoria residente medido es de +311,0 MiB con `CPU_AND_GPU`, +45,3 MiB con `CPU_ONLY` y +76,1 MiB con `CPU_AND_NE`. El repositorio completo ocupa 1,6 GB.
- GPU recomendadas: Apple Silicon (verificado en Apple M4). No se documenta soporte para GPU NVIDIA, AMD ni CPU x86.
- Cabe en hardware de consumo: sí, en Mac con Apple Silicon y en dispositivos iOS; la variante int8 block-quantized ocupa 804 MiB en disco.
- Opciones de despliegue: Core ML (`mlprogram`) mediante `coremltools`; el autor recomienda `CPU_AND_GPU` en macOS y `CPU_ONLY` en iOS. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de texto generativo.
- Latencia y throughput: encoder de 30 s en 341,7 ms (`CPU_AND_GPU`, RTF 0,0114), 398,2 ms (`CPU_ONLY`, RTF 0,0133) y 178,4 ms (`CPU_AND_NE`, RTF 0,0059) en Apple M4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato / plataforma |
|---|---|---|---|---|---|
| `smkrv/gigaam-multilingual-v2-e2e-rnnt-coreml` | 772 M | Ventana de audio de 30 s | 21 + `auto` | MIT | Core ML (Apple Silicon) |
| `ai-sage/GigaAM-Multilingual-v2` (modelo base) | no disponible | no disponible | 21 + `auto` | MIT | Pesos originales (PyTorch) |
| `smkrv/gigaam-multilingual-v2-e2e-rnnt-int8-coreml` | 772 M | Ventana de audio de 30 s | 21 + `auto` | MIT | Core ML int8 block-quantized (804 MiB) |

No se dispone de datos de rendimiento comparativo frente a otros modelos ASR (por ejemplo Whisper) en la información proporcionada.

## Limitaciones y advertencias

- La ventana de procesamiento es de 30 segundos; audios más largos requieren segmentación y ensamblado externos.
- El modo `CPU_AND_NE` presenta una deriva de acumulación en fp16 en la Neural Engine: solo 1 de 8 clips fue exacto en tokens y el CER medio subió a 0,0508. El autor recomienda no usarlo.
- El decoder y el joint se mantienen en FP32 para evitar inversiones de token en fp16; reducir su precisión puede degradar la exactitud.
- No hay datos publicados de sesgos, tasas de alucinación ni evaluación sobre datasets públicos en la información disponible.
- El modelo está orientado exclusivamente a Apple Silicon; no hay rutas de despliegue documentadas para otras plataformas.
- La licencia MIT se hereda del modelo base `ai-sage/GigaAM-Multilingual-v2`; conviene verificar las condiciones del modelo original antes de uso comercial.
- El repositorio tiene 94 descargas y 0 likes en el momento de la consulta, lo que indica un nivel de adopción bajo y poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/smkrv/gigaam-multilingual-v2-e2e-rnnt-coreml
- Modelo base: https://huggingface.co/ai-sage/GigaAM-Multilingual-v2
- Variante int8: https://huggingface.co/smkrv/gigaam-multilingual-v2-e2e-rnnt-int8-coreml
- Aplicación Letopis: https://letopisapp.com/gigaam/
- Perfil del autor: https://huggingface.co/smkrv
