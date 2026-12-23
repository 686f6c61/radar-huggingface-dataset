# smkrv/gigaam-multilingual-v2-e2e-rnnt-int8-coreml

## Resumen

`smkrv/gigaam-multilingual-v2-e2e-rnnt-int8-coreml` es una exportación precompilada a Core ML, cuantizada a INT8 por bloques, del modelo de reconocimiento automático del habla (ASR) `ai-sage/GigaAM-Multilingual-v2`, desarrollado originalmente por SaluteDevices / GigaChat Team y convertido por Sergey Makarov (smkrv). El paquete contiene tres componentes `.mlmodelc` listos para cargar en macOS 15 e iOS 18: el encoder Zapformer de 25 capas, la red de predicción (DecoderStep, un LSTM de una sola etapa) y la red conjunta (JointStep) del cabezal RNN-T.

El modelo resuelve transcripción de voz multilingüe en 21 idiomas más un modo `auto`, con puntuación y capitalización nativas, y está pensado para inferencia en dispositivo (on-device) en Apple Silicon sin dependencias de PyTorch. Su relevancia radica en que comprime el encoder de 1,55 GB en FLOAT16 a 789 MiB en INT8 (block_size = 32, cuantización lineal simétrica por bloque) manteniendo una paridad prácticamente idéntica frente a la referencia en PyTorch fp32 (CER medio de 0,0009 frente a 0,0007), con una latencia de 357 ms para ventanas de 30 s en Apple M4 (RTF 0,0119).

El repo ocupa 0,8 GB e incluye el tokenizador SentencePiece de 4.026 piezas, los buffers mel (ventana Hann de 320 muestras y banco de 64 filtros HTK) y un script de inferencia autónomo en Python.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zapformer (transducer RNN-T): encoder de 25 capas + prediction network LSTM + joint network |
| Parametros totales | 772M (parametros exportados del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana de audio de 30 s (2999 frames mel; 750 frames de encoder a 0,04 s/frame) |
| Tipos de cuantizacion | INT8 lineal simetrica por bloque (block_size = 32) en el encoder; FLOAT32 en DecoderStep y JointStep |
| Idiomas soportados | 21 idiomas: ru, en, kk, ky, uz, be, fr, es, ba, ka, hy, ro, tk, az, tg, de, it, nl, pl, pt, tt, mas modo `auto` |
| Licencia | MIT |
| Formato de pesos | Core ML `.mlmodelc` precompilado (MLProgram, iOS 18 / macOS 15); tokenizador SentencePiece; buffers mel en `.npz` |

## Arquitectura y entrenamiento

La arquitectura es un transducer RNN-T end-to-end con encoder Zapformer de 25 capas, que produce representaciones de dimensión 1024 para frames de 0,04 s (submuestreo 4x respecto a los frames mel de 10 ms). El encoder incorpora mecanismos de condicionamiento lingüístico `LanguageFiLM` y `LanguageLateFusion` que aceptan un vector one-hot o una mezcla normalizada de 32 slots (slot 0 = `auto`, slots 1-21 = idiomas), lo que permite fijar el idioma de decodificación o dejar que el modelo lo detecte. La red de predicción es un LSTM de una etapa con estado explícito `h`/`c` de dimensión 320, y la red conjunta proyecta la concatenación encoder+decoder a 4027 logits (blank_id = 4026, `max_symbols_per_step = 3`).

La cuantización aplicada es lineal simétrica por bloque con `block_size = 32` sobre los pesos del encoder, manteniendo DecoderStep y JointStep en FLOAT32 (14,7 MiB combinados) para preservar la fidelidad de los logits en emisiones límite. El modelo base fue entrenado por SaluteDevices / GigaChat Team; la model card de esta exportación no detalla el volumen de datos de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO. El front-end mel se especifica con precisión: PCM mono a 16 kHz, `n_fft = 320`, `win_length = 320`, `hop_length = 160`, `center = False`, espectro de potencia `|X|^2`, 64 bins mel HTK entre 0 y 8000 Hz y logaritmo natural tras clamping a `[1e-9, 1e9]`.

## Capacidades

- Reconocimiento automático del habla (ASR) end-to-end en 21 idiomas con modo de detección automática de idioma (`auto`).
- Puntuación y capitalización nativas en la salida, sin postprocesado externo.
- Condicionamiento explícito por idioma o mezcla de idiomas (p. ej. `ru-en` para audio bilingüe).
- Tokenizador SentencePiece de 4.026 piezas con marca de frontera de palabra (`▁`) y `<unk>` en el índice 0.
- Inferencia en dispositivo en macOS e iOS mediante Core ML MLProgram, sin dependencias de PyTorch en tiempo de ejecución.
- Carga en caliente de aproximadamente 150 ms mediante `MLModel(contentsOf:configuration:)`.
- Ejecución en `CPU_AND_GPU` (macOS) o `CPU_ONLY` (iOS, seguro para ejecución en segundo plano).
- No dispone de tool calling, capacidades de agente, visión ni audio generativo; es exclusivamente un modelo ASR.

## Casos de uso

- Transcripción de reuniones en macOS: el encoder procesa ventanas de 30 s con un RTF de 0,0119 en Apple M4, lo que permite transcribir una hora de audio en aproximadamente 43 s de cómputo y con 283,9 MiB de huella de memoria adicional en modo `CPU_AND_GPU`.
- Dictado en iOS en segundo plano: el modo `CPU_ONLY` añade solo 86,3 MiB de memoria residente y funciona a 77x tiempo real sobre Apple AMX, adecuado para apps de notas de voz que deben seguir activas con la pantalla apagada.
- Subtitulado multilingüe en directo: el modo `auto` y la mezcla de slots permiten transcribir audio con cambios de idioma (por ejemplo, `ru-en`) sin reconfigurar el pipeline.
- Atención al cliente con grabaciones: la puntuación y capitalización nativas reducen el postprocesado necesario para generar transcripciones legibles en informes y tickets.
- Pipeline de accesibilidad en apps macOS/iOS: transcripción local sin enviar audio a la nube, con licencia MIT que permite distribución comercial.
- Procesado por lotes en servidores Apple Silicon: el paquete `.mlmodelc` se puede cargar desde Python con `coremltools` (`CompiledMLModel`) y `numpy`, integrable en scripts de transcripción masiva con `ffmpeg` como decodificador de entrada.
- Evaluación comparativa de ASR en dispositivos: el script `example_infer.py` y los buffers mel exactos permiten reproducir la paridad frente a PyTorch fp32 para validar despliegues propios.

## Benchmarks y rendimiento

Datos de verificación publicados en la model card (Apple M4, 8 clips de prueba en ruso e inglés, comparados frente a PyTorch fp32 sobre la misma ventana de 30 s con relleno de ceros):

| Unidad de computo | Modo de idioma | Clips token-exactos | CER medio vs PyTorch | CER max vs PyTorch | Encoder 30 s (mediana) | Carga en caliente | Delta `phys_footprint` |
|---|---|---|---|---|---|---|---|
| `CPU_AND_GPU` | explicito (ru/en) | 7 / 8 | 0,0009 | 0,0070 | 357,0 ms (RTF 0,0119) | 149,2 ms | +283,9 MiB |
| `CPU_AND_GPU` | `auto` | 7 / 8 | 0,0067 | 0,0537 | 357,6 ms (RTF 0,0119) | 149,2 ms | +283,9 MiB |
| `CPU_ONLY` | explicito (ru/en) | 6 / 8 | 0,0012 | 0,0065 | 390,6 ms (RTF 0,0130) | 150,0 ms | +86,3 MiB |

La cuantización INT8 block-32 reduce el peso del encoder de 1,55 GB a 789 MiB manteniendo el mismo número de clips token-exactos (7/8) que la versión FLOAT16 (CER medio 0,0009 frente a 0,0007) y con menor latencia en `CPU_AND_GPU` que la cuantización INT8 per-channel (357,0 ms frente a 453,8 ms). No se han publicado resultados de benchmarks estándar (WER sobre Common Voice, FLEURS u otros) en la información disponible.

## Requisitos de hardware

- VRAM o memoria unificada: el paquete completo ocupa 0,8 GB en disco; en ejecución, el delta de memoria residente medido es de +283,9 MiB en `CPU_AND_GPU` y +86,3 MiB en `CPU_ONLY`.
- GPU recomendadas: Apple Silicon (mediciones en Apple M4); no hay datos publicados para GPU NVIDIA ni AMD.
- Compatibilidad consumer: cabe en cualquier Mac con Apple Silicon y en dispositivos iOS 18 compatibles con MLProgram; no aplica a GPU de consumo x86.
- Opciones de despliegue: Core ML nativo en macOS 15 / iOS 18 (`MLModel(contentsOf:configuration:)`); en Python mediante `coremltools` (`CompiledMLModel`) + `numpy` + `ffmpeg`; no es compatible con vLLM, llama.cpp, Ollama ni TGI, que son runtimes para modelos de lenguaje.
- Latencia y throughput: encoder de 30 s en 357,0 ms (RTF 0,0119) en `CPU_AND_GPU` y 390,6 ms (RTF 0,0130) en `CPU_ONLY`; carga en caliente de 149,2 ms; 77x tiempo real en `CPU_ONLY` sobre Apple AMX.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| smkrv/gigaam-multilingual-v2-e2e-rnnt-int8-coreml | 772M | 30 s | Core ML `.mlmodelc` INT8 | MIT | Exportación INT8 block-32; 789 MiB de encoder; 21 idiomas + auto |
| smkrv/gigaam-multilingual-v2-e2e-rnnt-coreml | 772M | 30 s | Core ML `.mlpackage` FLOAT16 | MIT | Misma arquitectura sin cuantizar; 1,56 GB; CER medio 0,0007 vs 0,0009 |
| ai-sage/GigaAM-Multilingual-v2 | 772M | 30 s | PyTorch (modelo base) | MIT | Referencia fp32; requiere PyTorch en tiempo de ejecución |

No se dispone de datos comparativos frente a otros modelos ASR multilingües (por ejemplo Whisper) en la información proporcionada.

## Limitaciones y advertencias

- La ventana de entrada está fijada en 30 s (2999 frames mel); audios más largos deben segmentarse en el pipeline de la aplicación.
- El modo `auto` empeora la paridad frente a PyTorch (CER medio 0,0067 y CER máximo 0,0537 frente a 0,0009 y 0,0070 con idioma explícito); para producción conviene fijar el idioma cuando se conozca.
- En `CPU_ONLY` solo 6 de 8 clips son token-exactos frente a PyTorch, frente a 7 de 8 en `CPU_AND_GPU`.
- El modelo está entrenado para 21 idiomas concretos; el rendimiento fuera de ese conjunto no está documentado.
- No se han publicado datos sobre sesgos, tasas de alucinación ni comportamiento con audio ruidoso o con acentos no representados en el entrenamiento.
- La cuantización INT8 introduce una degradación pequeña pero medible (CER medio 0,0009 frente a 0,0007 en FLOAT16); en dominios sensibles a la exactitud conviene evaluar la versión FLOAT16.
- Requiere iOS 18 o macOS 15 como mínimo para cargar los bundles MLProgram; no funciona en versiones anteriores del sistema.
- La licencia MIT se hereda del modelo base; no hay restricciones de uso comercial conocidas, pero conviene verificar los términos del modelo base `ai-sage/GigaAM-Multilingual-v2`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/smkrv/gigaam-multilingual-v2-e2e-rnnt-int8-coreml
- Modelo base: https://huggingface.co/ai-sage/GigaAM-Multilingual-v2
- Exportación FLOAT16: https://huggingface.co/smkrv/gigaam-multilingual-v2-e2e-rnnt-coreml
- Perfil del autor: https://huggingface.co/smkrv
- Aplicación Letopis: https://letopisapp.com/gigaam/
