# smkrv/gigaam-multilingual-v2-e2e-rnnt-coreml

## Resumen

`smkrv/gigaam-multilingual-v2-e2e-rnnt-coreml` es la exportación a Core ML (`mlprogram`) del cabezal RNN-T end-to-end y las capas de condicionamiento por idioma del modelo de reconocimiento automático del habla `ai-sage/GigaAM-Multilingual-v2`, desarrollado originalmente por SaluteDevices (equipo GigaChat). El paquete contiene un encoder Zapformer de 25 capas con 772 millones de parámetros exportados, un decodificador LSTM de un paso y una red conjunta, todo listo para ejecutarse en Apple Silicon (macOS e iOS) sin dependencias de PyTorch ni de `transformers`.

El modelo cubre 21 idiomas (ruso, inglés, kazajo, kirguís, uzbeko, bielorruso, francés, español, bashkir, georgiano, armenio, rumano, turcomano, azerbaiyano, tayiko, alemán, italiano, neerlandés, polaco, portugués y tártaro) más un modo `auto` de detección de idioma, con puntuación y mayúsculas nativas. Su relevancia radica en que permite transcripción multilingüe de alta calidad completamente en dispositivo, con una ventana de 30 segundos y un factor de tiempo real de aproximadamente 0,006–0,013 según la unidad de cómputo, lo que lo hace adecuado para aplicaciones de privacidad estricta como notas de reuniones o dictado sin conexión.

La exportación mantiene el encoder en FP16 y el cabezal transducer en FP32 para evitar inversiones de token en precisión reducida, y se acompaña de una variante int8 precompilada (`.mlmodelc`, 804 MiB) publicada en otro repositorio del mismo autor y usada en producción en la aplicación Letopis.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zapformer transducer (encoder de 25 capas + prediction network LSTM + joint network), exportado como grafo Core ML `mlprogram` |
| Parametros totales | 772 millones (exportados) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana de audio de 30 s (2999 tramas mel; 750 tramas de encoder a 0,04 s por trama) |
| Tipos de cuantizacion | FP16 (encoder), FP32 (decoder y joint); variante int8 block-quantized disponible en repositorio separado |
| Idiomas soportados | 21 idiomas: ru, en, kk, ky, uz, be, fr, es, ba, ka, hy, ro, tk, az, tg, de, it, nl, pl, pt, tt, más modo `auto` |
| Licencia | MIT (heredada de ai-sage/GigaAM-Multilingual-v2) |
| Formato de pesos | Core ML `.mlpackage` (mlprogram); variante `.mlmodelc` precompilada en int8 |

## Arquitectura y entrenamiento

El modelo es un transducer RNN-T end-to-end con encoder Zapformer de 25 capas. La entrada es un espectrograma log-mel de 64 bandas HTK (0–8000 Hz) calculado a 16 kHz con `n_fft = 320`, `win_length = 320`, `hop_length = 160` y ventana Hann sin centrado. El encoder produce representaciones de dimensión 1024 con un factor de subsampling de 4 (750 tramas para 30 s de audio, es decir, 0,04 s por trama) y aplica condicionamiento de idioma mediante `LanguageFiLM` y `LanguageLateFusion` sobre un vector de 32 posiciones one-hot o mezcla normalizada (slot 0 = `auto`, slots 1–21 = idiomas). El prediction network es un LSTM de un paso con estado `h`/`c` explícito de dimensión 320, y la joint network devuelve logits sobre un vocabulario de 4027 símbolos SentencePiece con `blank_id = 4026` y `max_symbols_per_step = 3`.

La exportación mantiene el encoder en `FLOAT16` (1,55 GB) y el decoder (8,4 MB) y la joint (6,9 MB) en `FLOAT32` para evitar inversiones de token en precisión reducida en el cabezal transducer. El autor no documenta en esta ficha el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; esos datos corresponden a la model card del modelo base `ai-sage/GigaAM-Multilingual-v2` y no se reproducen aquí.

## Capacidades

- Reconocimiento automático del habla multilingüe en 21 idiomas con modo `auto` de detección de idioma y mezcla normalizada de varios idiomas en un mismo audio (por ejemplo, `ru-en`).
- Puntuación y capitalización nativas, sin post-procesado externo.
- Transcripción de audio de hasta 30 segundos por ventana con 750 tramas de encoder a 0,04 s por trama.
- Inferencia completamente en dispositivo en Apple Silicon (macOS e iOS) mediante Core ML, sin PyTorch ni `transformers`.
- Ejecución en CPU, GPU o Neural Engine (`CPU_AND_GPU`, `CPU_ONLY`, `CPU_AND_NE`), con paridad verificada frente a PyTorch FP32.
- Tokenizador SentencePiece de 4026 piezas con frontera de palabra `▁` y `<unk>` en el índice 0.
- Script de inferencia autónomo (`example_infer.py`) que solo requiere `coremltools`, `numpy` y `ffmpeg`.
- No dispone de tool calling, capacidades de agente, visión, audio de salida ni modo de razonamiento extendido: es exclusivamente un modelo ASR.

## Casos de uso

- **Transcripción de reuniones en macOS**: el encoder procesa ventanas de 30 s en 341,7 ms con `CPU_AND_GPU` (RTF 0,0114) y 398,2 ms con `CPU_ONLY` (RTF 0,0133), lo que permite transcribir una reunión de una hora en menos de un minuto en un Apple M4 sin salir del dispositivo.
- **Dictado y notas de voz en iOS**: la variante `CPU_ONLY` consume solo 45,3 MiB de delta de `phys_footprint` y evita la revocación en segundo plano de la GPU y la deriva de acumulación FP16 del Neural Engine, lo que la hace adecuada para apps de dictado en primer plano.
- **Aplicaciones con requisitos de privacidad**: al ejecutarse íntegramente en Core ML sin cargar PyTorch, el audio no necesita salir del dispositivo, lo que encaja en escenarios sanitarios, legales o corporativos con datos sensibles.
- **Transcripción multilingüe de contenido mixto**: el vector de idioma de 32 posiciones permite fijar un idioma concreto (`ru`, `en`, `es`, etc.) o una mezcla normalizada (`ru-en`) para audios bilingües, útil en entrevistas o formación con ponentes en distintos idiomas.
- **Subtitulado y post-procesado de vídeo**: la salida ya incluye puntuación y mayúsculas, de modo que puede alimentar directamente un pipeline de subtítulos sin pasar por un modelo de restauración de puntuación.
- **Integración en la app Letopis**: el autor documenta el uso en producción de la variante int8 precompilada (804 MiB) en macOS e iOS, lo que sirve como referencia de despliegue real en App Store.
- **Evaluación y prototipado rápido**: `example_infer.py` permite transcribir un WAV o M4A desde línea de comandos con `--language auto`, `ru` o `ru-en` sin montar un entorno de `transformers`, útil para comparar clips contra una referencia PyTorch.

## Benchmarks y rendimiento

Verificación en Apple M4 sobre 8 clips de prueba en ruso e inglés, con paridad medida frente a PyTorch FP32 decodificado sobre la misma ventana de 30 s con relleno de ceros:

| Unidad de cómputo | Clips exactos en tokens | CER medio vs PyTorch | CER máximo vs PyTorch | Encoder 30 s (mediana) | Delta `phys_footprint` |
|---|---|---|---|---|---|
| `CPU_AND_GPU` | 7 / 8 | 0,0007 | 0,0052 | 341,7 ms (RTF 0,0114) | +311,0 MiB |
| `CPU_ONLY` | 7 / 8 | 0,0008 | 0,0065 | 398,2 ms (RTF 0,0133) | +45,3 MiB |
| `CPU_AND_NE` | 1 / 8 | 0,0508 | 0,1032 | 178,4 ms (RTF 0,0059) | +76,1 MiB |

El autor recomienda `CPU_AND_GPU` en macOS y `CPU_ONLY` en iOS. No se han publicado resultados de benchmarks estándar (WER sobre Common Voice, FLEURS u otros) en la información disponible.

## Requisitos de hardware

- **VRAM / memoria**: el encoder FP16 ocupa 1,55 GB en disco; el delta de memoria residente medido en inferencia es de +311,0 MiB con `CPU_AND_GPU`, +45,3 MiB con `CPU_ONLY` y +76,1 MiB con `CPU_AND_NE`. La variante int8 precompilada ocupa 804 MiB en disco.
- **GPU recomendadas**: exclusivamente Apple Silicon (verificado en Apple M4); no hay soporte documentado para CUDA, ROCm ni otras plataformas.
- **Consumer GPU**: no aplica en el sentido habitual; el modelo está pensado para el chip integrado de Mac y dispositivos iOS, no para GPUs NVIDIA o AMD.
- **Opciones de despliegue**: Core ML (`coremltools`) en macOS e iOS; `example_infer.py` como script de referencia; la variante `.mlmodelc` int8 para despliegue precompilado. No hay soporte de vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- **Latencia y throughput**: 341,7 ms por ventana de 30 s con `CPU_AND_GPU` (RTF 0,0114, aproximadamente 88x tiempo real), 398,2 ms con `CPU_ONLY` (RTF 0,0133, aproximadamente 75x tiempo real) y 178,4 ms con `CPU_AND_NE` (RTF 0,0059, aproximadamente 168x tiempo real, aunque con mayor deriva numérica).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / ventana | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `smkrv/gigaam-multilingual-v2-e2e-rnnt-coreml` | 772 M (exportados) | 30 s | 21 + `auto` | MIT | Core ML (macOS/iOS) |
| `ai-sage/GigaAM-Multilingual-v2` | 772 M (modelo base) | 30 s | 21 + `auto` | MIT | PyTorch / Hugging Face |
| `smkrv/gigaam-multilingual-v2-e2e-rnnt-int8-coreml` | 772 M (int8) | 30 s | 21 + `auto` | MIT | Core ML `.mlmodelc` (804 MiB) |
| Whisper large-v3 | 1.550 M | 30 s | ~99 | MIT | PyTorch, CTranslate2, Core ML no oficial |

La comparativa se limita a las variantes del mismo modelo base y a Whisper large-v3 como referencia de la misma categoría (ASR multilingüe con ventana de 30 s); no hay datos de benchmarks en la información disponible para comparar WER entre ellos.

## Limitaciones y advertencias

- La ventana de audio está fijada en 30 s (2999 tramas mel); audios más largos requieren segmentación y ensamblado externos.
- El uso de `CPU_AND_NE` degrada la paridad: solo 1 de 8 clips coincide exactamente en tokens y el CER medio sube a 0,0508, por lo que no se recomienda para producción.
- El decoder y la joint network se mantienen en FP32 a propósito para evitar inversiones de token; convertirlos a FP16 puede introducir errores en la decodificación.
- El modelo es exclusivamente ASR: no admite tool calling, agentes, visión ni generación de texto libre.
- No se documentan sesgos por idioma ni tasas de alucinación en la información disponible; el CER medido es frente a PyTorch, no frente a transcripciones humanas.
- La licencia MIT se hereda del modelo base; conviene verificar las condiciones del modelo original `ai-sage/GigaAM-Multilingual-v2` antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026; el soporte y mantenimiento no están garantizados.
- La precisión del modelo depende de que el front-end mel reproduzca exactamente los parámetros documentados (`n_fft = 320`, `hop_length = 160`, 64 bandas HTK, log natural tras clamp a `[1e-9, 1e9]`); desviaciones en el preprocesado degradan la transcripción.

## Enlaces

- Hugging Face: https://huggingface.co/smkrv/gigaam-multilingual-v2-e2e-rnnt-coreml
- Modelo base: https://huggingface.co/ai-sage/GigaAM-Multilingual-v2
- Variante int8 precompilada: https://huggingface.co/smkrv/gigaam-multilingual-v2-e2e-rnnt-int8-coreml
- Aplicación Letopis: https://letopisapp.com/
- Perfil del autor: https://huggingface.co/smkrv
