# smkrv/gigaam-multilingual-v2-e2e-rnnt-int8-coreml

## Resumen

`smkrv/gigaam-multilingual-v2-e2e-rnnt-int8-coreml` es una exportación precompilada a Core ML (formato `.mlmodelc`) del modelo de reconocimiento automático del habla `ai-sage/GigaAM-Multilingual-v2`, un transductor RNN-T basado en arquitectura Zapformer de 25 capas y 772 millones de parámetros exportados. El modelo cubre 21 idiomas más un modo `auto` de detección de idioma, con puntuación y capitalización nativas, y está pensado para inferencia en dispositivo (on-device) en macOS e iOS sobre Apple Silicon.

La conversión, realizada por Sergey Makarov (smkrv), aplica cuantización de bloques a 8 bits (`linear_symmetric`, `per_block`, `block_size = 32`) únicamente al encoder, reduciendo su peso de 1,55 GB a 789 MiB, mientras que la red de predicción (DecoderStep) y la red conjunta (JointStep) se mantienen en FLOAT32 (14,7 MiB combinados) para preservar la fidelidad de los logits del cabezal transductor. El paquete completo ocupa 0,8 GB e incluye tokenizador SentencePiece, buffers mel y scripts de inferencia.

Es relevante porque permite ejecutar un ASR multilingüe de calidad casi idéntica a PyTorch fp32 (CER medio de 0,0009 frente a 0,0007) directamente en aplicaciones nativas de Apple sin dependencias de Python ni de frameworks de servidor, con una carga en caliente de ~150 ms y un consumo de memoria residente de +86,3 MiB en modo `CPU_ONLY`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zapformer (transductor RNN-T, 25 capas de encoder) |
| Parametros totales | 772 M (exportados) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana de audio de 30 s (2999 frames mel, 750 frames de encoder a 0,04 s/frame) |
| Tipos de cuantizacion | INT8 block-quantized (`linear_symmetric`, `per_block`, `block_size = 32`) en el encoder; FLOAT32 en DecoderStep y JointStep |
| Idiomas soportados | 21 idiomas: ru, en, kk, ky, uz, be, fr, es, ba, ka, hy, ro, tk, az, tg, de, it, nl, pl, pt, tt, más modo `auto` |
| Licencia | MIT (heredada de ai-sage/GigaAM-Multilingual-v2) |
| Formato de pesos | Core ML `.mlmodelc` precompilado (MLProgram, iOS 18 / macOS 15) |

## Arquitectura y entrenamiento

El modelo subyacente es un transductor RNN-T con encoder Zapformer de 25 capas y 772 millones de parámetros exportados. El flujo de inferencia consta de tres componentes: un encoder que recibe un espectrograma log-mel de 64 bins (ventana Hann de 320 muestras, hop de 160, 16 kHz mono) junto con un vector de condicionamiento de idioma de 32 dimensiones (`LanguageFiLM` y `LanguageLateFusion`), una red de predicción LSTM con estado explícito `h`/`c` de dimensión 320, y una red conjunta que devuelve logits sobre 4027 símbolos (`blank_id = 4026`, `max_symbols_per_step = 3`).

El condicionamiento de idioma se implementa mediante un vector one-hot o mezcla normalizada sobre 32 slots (slot 0 = `auto`, slots 1-21 = cada idioma), lo que permite forzar un idioma concreto o dejar la detección automática. La cuantización se aplica solo al encoder (de 1,55 GB a 789 MiB) con bloques de 32 pesos simétricos por bloque; según la model card, mantiene el mismo número de clips con transcripción token-exacta (7/8) que la versión FLOAT16 y reduce la latencia en `CPU_AND_GPU` de 453,8 ms (INT8 per-channel) a 357,0 ms. No se proporcionan datos sobre el corpus de entrenamiento, número de tokens ni si hubo RLHF o DPO en la información disponible.

## Capacidades

- Reconocimiento automático del habla multilingüe en 21 idiomas (ruso, inglés, kazajo, kirguís, uzbeko, bielorruso, francés, español, bashkir, georgiano, armenio, rumano, turcomano, azerbaiyano, tayiko, alemán, italiano, neerlandés, polaco, portugués y tártaro) con modo `auto` de detección de idioma.
- Puntuación y capitalización nativas, sin post-procesado externo.
- Condicionamiento explícito de idioma mediante vector de 32 slots, incluyendo mezclas normalizadas (por ejemplo `ru-en` para audio bilingüe).
- Inferencia en dispositivo sobre Apple Silicon (macOS 15 e iOS 18) mediante Core ML MLProgram.
- Ejecución en `CPU_AND_GPU` (macOS) o `CPU_ONLY` (iOS, con delta de memoria residente de +86,3 MiB).
- No dispone de capacidades de generación de texto, visión, tool calling ni razonamiento multi-paso: es un modelo exclusivamente de ASR.

## Casos de uso

- Transcripción en aplicaciones nativas de macOS e iOS: carga directa de los `.mlmodelc` mediante `MLModel(contentsOf:configuration:)` en ~150 ms en caliente, sin duplicar los 800+ MiB en un directorio `compiled/` del dispositivo.
- Dictado y notas de voz offline: el modelo procesa ventanas de 30 s con RTF de 0,0119 en `CPU_AND_GPU` (357 ms por ventana de 30 s), lo que permite transcripción en tiempo real sin conexión a red.
- Reuniones y grabaciones bilingües: el vector de idioma admite mezclas normalizadas (`ru-en`), útil para transcripciones de reuniones donde se alternan idiomas.
- Subtitulado y transcripción de contenido multimedia: combinado con `ffmpeg` (como en `example_infer.py`), permite transcribir ficheros `.m4a` o `.wav` con puntuación y mayúsculas ya aplicadas.
- Procesamiento en segundo plano en iOS: el modo `CPU_ONLY` con +86,3 MiB de delta de memoria residente y 77x tiempo real sobre Apple AMX lo hace apto para tareas de fondo.
- Transcripción multilingüe en centros de atención al cliente o soporte: cobertura de 21 idiomas con un único modelo de 0,8 GB, sin necesidad de desplegar un modelo por idioma.
- Integración en pipelines de accesibilidad: dictado en aplicaciones de asistencia para usuarios con discapacidad motora, con inferencia local que evita enviar audio a servidores externos.

## Benchmarks y rendimiento

La model card incluye una verificación de paridad frente a PyTorch fp32 sobre 8 clips de prueba en ruso e inglés en Apple M4:

| Unidad de cómputo | Modo de idioma | Clips token-exactos | CER medio vs PyTorch | CER máximo vs PyTorch | Encoder 30 s (mediana) | Carga en caliente | Delta `phys_footprint` |
|---|---|---|---|---|---|---|---|
| `CPU_AND_GPU` | explícito (`ru`/`en`) | 7 / 8 | 0,0009 | 0,0070 | 357,0 ms (RTF 0,0119) | 149,2 ms | +283,9 MiB |
| `CPU_AND_GPU` | `auto` | 7 / 8 | 0,0067 | 0,0537 | 357,6 ms (RTF 0,0119) | 149,2 ms | +283,9 MiB |
| `CPU_ONLY` | explícito (`ru`/`en`) | 6 / 8 | 0,0012 | 0,0065 | 390,6 ms (RTF 0,0130) | 150,0 ms | +86,3 MiB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, WER sobre LibriSpeech o Common Voice) en la información disponible.

## Requisitos de hardware

- VRAM/memoria: el bundle ocupa 0,8 GB en disco; en ejecución, el delta de memoria residente es de +283,9 MiB en `CPU_AND_GPU` y +86,3 MiB en `CPU_ONLY`.
- GPU recomendadas: Apple Silicon (verificado en Apple M4); el modelo está compilado para MLProgram de Core ML, por lo que requiere macOS 15 o iOS 18.
- Cabe en hardware de consumo Apple (Mac con chip M-series, iPhone/iPad compatibles con iOS 18); no es ejecutable en GPU NVIDIA ni AMD al estar en formato Core ML.
- Opciones de despliegue: Core ML (`coremltools` `CompiledMLModel` en Python para pruebas, `MLModel` en Swift para producción). No hay soporte de vLLM, llama.cpp, Ollama ni TGI al no ser un modelo de lenguaje.
- Latencia y throughput: 357,0 ms por ventana de 30 s en `CPU_AND_GPU` (RTF 0,0119, ~84x tiempo real) y 390,6 ms en `CPU_ONLY` (RTF 0,0130, ~77x tiempo real); carga en caliente de ~150 ms.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| `smkrv/gigaam-multilingual-v2-e2e-rnnt-int8-coreml` | 772 M | 30 s de audio | 21 + `auto` | MIT | Core ML `.mlmodelc` precompilado |
| `smkrv/gigaam-multilingual-v2-e2e-rnnt-coreml` | 772 M | 30 s de audio | 21 + `auto` | MIT | Core ML `.mlpackage` FLOAT16 (1,56 GB) |
| `ai-sage/GigaAM-Multilingual-v2` | 772 M | 30 s de audio | 21 + `auto` | MIT | Pesos originales (PyTorch) |

No se dispone de datos de benchmarks comparativos frente a otros modelos ASR como Whisper o Conformer en la información proporcionada.

## Limitaciones y advertencias

- El modelo está compilado exclusivamente para Core ML (MLProgram, iOS 18 / macOS 15); no puede ejecutarse en Linux, Windows ni GPU NVIDIA/AMD sin reconversión.
- La ventana de audio está fijada en 30 s (2999 frames mel); audios más largos requieren segmentación externa y ensamblado de transcripciones.
- La cuantización INT8 del encoder introduce una degradación mínima pero medible: CER medio de 0,0009 frente a 0,0007 en FLOAT16, y el modo `auto` eleva el CER máximo a 0,0537 frente a 0,0070 en modo explícito.
- En `CPU_ONLY` (iOS) solo 6 de 8 clips son token-exactos frente a PyTorch, con CER medio de 0,0012.
- El modo `auto` de detección de idioma es menos preciso que forzar el idioma explícito; para audio bilingüe conviene usar mezclas normalizadas.
- No se han publicado datos sobre sesgos, composición del corpus de entrenamiento ni evaluación en dominios específicos (médico, legal, ruido de fondo).
- La licencia MIT permite uso comercial, pero se hereda del modelo base `ai-sage/GigaAM-Multilingual-v2`; conviene verificar los términos del modelo original.
- El repositorio tiene solo 3 descargas y 0 likes en el momento de la consulta, lo que indica un uso muy limitado y poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/smkrv/gigaam-multilingual-v2-e2e-rnnt-int8-coreml
- Modelo base: https://huggingface.co/ai-sage/GigaAM-Multilingual-v2
- Versión FLOAT16 `.mlpackage`: https://huggingface.co/smkrv/gigaam-multilingual-v2-e2e-rnnt-coreml
- Aplicación que lo usa: https://letopisapp.com/
- Perfil del autor: https://huggingface.co/smkrv
