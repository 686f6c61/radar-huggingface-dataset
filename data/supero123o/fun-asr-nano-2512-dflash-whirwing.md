# superO123O/Fun-ASR-Nano-2512-DFlash-Whirwing

## Resumen

Fun-ASR-Nano-2512-DFlash-Whirwing es un paquete de reconocimiento automático del habla (ASR) cuantizado a 4 bits que combina el modelo Fun-ASR-Nano-2512 con su borrador DFlash para decodificación especulativa, empaquetado en un único fichero `.vipack` de 638 MB. Lo publica el usuario superO123O y está pensado exclusivamente para Whirwing, una aplicación de dictado offline para Android con motor de inferencia propio.

El modelo resuelve la transcripción de voz en local sin conexión, con soporte para chino, inglés, japonés y cantonés, y puede ejecutarse tanto en CPU x86_64 y Arm como en las NPU Hexagon de Qualcomm. Su relevancia radica en que reduce un checkpoint original en BF16 de 1,93 GB a menos de 640 MB manteniendo el encoder de audio en 8 bits y el decodificador Qwen3-0.6B en 4 bits, lo que permite dictado en tiempo real en dispositivos móviles.

La arquitectura subyacente es un encoder de audio de 70 capas con adaptador seguido de un decodificador Qwen3-0.6B de 28 capas, más un borrador DFlash de 5 capas que acelera la generación mediante decodificación especulativa. El paquete incluye encoder, adaptador, decodificador, borrador y tokenizador en un solo fichero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de audio (70 capas) + adaptador + decodificador Qwen3-0.6B (28 capas) + borrador DFlash (5 capas) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit asimétrico (~4,5 bits/peso) en decodificador, embeddings y borrador; 8-bit con una escala por canal de salida en encoder y adaptador |
| Idiomas soportados | zh, en, ja, yue |
| Licencia | apache-2.0 |
| Formato de pesos | `.vipack` (solo compatible con el motor Whirwing; no carga en Transformers, llama.cpp ni otros runtimes) |

## Arquitectura y entrenamiento

El modelo es un sistema ASR encoder-decoder: un encoder de audio de 70 capas procesa la señal y un adaptador la proyecta hacia un decodificador basado en Qwen3-0.6B de 28 capas. Sobre ese decodificador se añade un borrador DFlash de 5 capas que habilita decodificación especulativa, de modo que el modelo principal verifica en paralelo las propuestas del borrador y reduce el número de pasos de generación.

La cuantización es asimétrica: cada canal de salida dispone de una escala en float de 32 bits y cada grupo de 32 pesos tiene un multiplicador y un desplazamiento de 8 bits relativos a esa escala, lo que da unos 4,5 bits por peso. Los pesos se almacenan en bloques de 64. El encoder y el adaptador usan 8 bits (246 MB), el decodificador 4 bits (252 MB), la tabla de embeddings y salida compartida 4 bits (89 MB) y el borrador 4 bits (47 MB), más 4 MB de tokenizador. No se dispone de información sobre el dataset de entrenamiento, el número de tokens ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Transcripción de voz a texto en chino, inglés, japonés y cantonés.
- Pista de idioma explícita (`-l en`, `-l ja`) para forzar el idioma de reconocimiento.
- Formato inverso de texto (ITN): puntuación y normalización de números, desactivable con `--no-itn`.
- Guiado por lista de términos o nombres propios (hotwords) para favorecer vocabulario específico.
- Contexto textual opcional que describe el tema habitual del habla para mejorar el reconocimiento.
- Decodificación especulativa con el borrador DFlash, desactivable mediante `--no-draft`.
- Procesamiento por lotes de ficheros WAV mediante `--list`.
- Ejecución en CPU x86_64, CPU Arm y NPU Qualcomm Hexagon, con selección automática de backend o forzado con `-b cpu` / `-b npu`.
- API C (`libvoiceinp.so`) para integración en programas propios.
- No soporta tool calling, agentes, visión ni otras modalidades distintas del audio.

## Casos de uso

- Dictado offline en Android: la aplicación Whirwing instala el `.vipack` y transcribe voz en tiempo real sin conexión, aprovechando el tamaño de 638 MB para caber en almacenamiento móvil.
- Notas de reuniones con terminología técnica: el guiado por hotwords (`-w terms.txt`) y el contexto temático (`-c`) permiten que nombres de productos o servicios se reconozcan correctamente.
- Transcripción de audio en japonés o cantonés: la pista de idioma (`-l ja`, etc.) cubre casos multilingües que los modelos solo-inglés no resuelven.
- Procesamiento por lotes en servidor Linux: `voiceinp run --list files.tsv` transcribe muchos WAV en una sola invocación para pipelines de archivado o subtitulado.
- Integración en aplicaciones C/C++: la API `libvoiceinp.so` permite incrustar transcripción en herramientas de escritorio sin dependencias de Python.
- Medición de latencia en dispositivos: la opción `--repeat 10` facilita benchmarks de rendimiento antes de desplegar en producción.
- Despliegue en dispositivos Snapdragon con NPU Hexagon: el backend Hexagon acelera la inferencia en móviles compatibles frente a la ejecución en CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/almacenamiento: el fichero `.vipack` ocupa 638.021.784 bytes (~638 MB); el checkpoint original BF16 ocupa 1,93 GB.
- GPU: no se mencionan GPU de escritorio; el motor está orientado a CPU x86_64, CPU Arm y NPU Qualcomm Hexagon.
- Consumer GPU: no disponible; el despliegue objetivo es móvil y CPU.
- Opciones de despliegue: motor Whirwing (`voiceinp`, `libvoiceinp.so`), con backend Hexagon opcional para NPU. No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor incluye `--repeat 10` para medirlos.
- Requisitos de compilación: CMake 3.18 o superior y compilador C++17; para Android, Android NDK con `tools/build-android.sh`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Fun-ASR-Nano-2512-DFlash-Whirwing | no disponible (decodificador Qwen3-0.6B) | no disponible | apache-2.0 | Hugging Face, solo motor Whirwing |
| FunAudioLLM/Fun-ASR-Nano-2512-hf (original BF16) | no disponible | no disponible | no disponible en la info | Hugging Face, compatible con runtimes estándar |
| wilsonzheng0327/Fun-ASR-Nano-dflash (borrador) | no disponible | no disponible | no disponible en la info | Hugging Face |

## Limitaciones y advertencias

- El fichero `.vipack` solo funciona con el motor Whirwing; Transformers, llama.cpp y otros runtimes no pueden cargarlo.
- Solo admite entrada en WAV PCM de 16 bits; el motor mezcla a mono y remuestrea a 16 kHz. Otros formatos requieren conversión previa con ffmpeg.
- Idiomas limitados a chino, inglés, japonés y cantonés.
- La cuantización a 4 bits y 8 bits puede degradar la precisión respecto al checkpoint BF16 original.
- No se han publicado benchmarks que respalden la calidad de transcripción tras la cuantización.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria conocida.
- Riesgo de alucinación y de errores en nombres propios no incluidos en las hotwords.
- No se dispone de información sobre sesgos del modelo original.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones de los modelos base enlazados.

## Enlaces

- Hugging Face: https://huggingface.co/superO123O/Fun-ASR-Nano-2512-DFlash-Whirwing
- Modelo base: https://huggingface.co/FunAudioLLM/Fun-ASR-Nano-2512-hf
- Borrador DFlash: https://huggingface.co/wilsonzheng0327/Fun-ASR-Nano-dflash
- Repositorio Whirwing: https://github.com/O123O/whirwing
- Ajustes de Fun-ASR-Nano en Whirwing: https://github.com/O123O/whirwing/blob/main/apps/android/README.md#fun-asr-nano-settings
- Backend Hexagon NPU: https://github.com/O123O/whirwing#hexagon-npu-backend-optional
- API C del motor: https://github.com/O123O/whirwing/blob/main/engine/include/voiceinp.h
- Paper citado (arXiv:2509.12508): https://arxiv.org/abs/2509.12508
