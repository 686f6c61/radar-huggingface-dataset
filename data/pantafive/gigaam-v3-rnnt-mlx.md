# pantafive/gigaam-v3-rnnt-mlx

## Resumen

GigaAM v3 RNN-T para MLX es una conversión de pesos del modelo de reconocimiento automático del habla (ASR) GigaAM v3 de Sber (ai-sage), adaptada por el desarrollador independiente pantafive para ejecutarse sobre Apple Silicon mediante el framework MLX. El modelo original emplea una arquitectura Conformer con decodificador RNN-T (transducer) y está especializado en transcripción de ruso, produciendo texto en minúsculas y sin puntuación. Esta variante concreta es un fine-tune de conversión de formato, no un reentrenamiento: los tensores conservan el dtype del checkpoint original y se verifican bit a bit.

El interés de esta publicación es práctico: permite ejecutar un ASR de calidad en producción sobre hardware Apple (Mac con chip M-series) sin depender de CUDA ni de servicios en la nube. Incluye además el detector de actividad de voz (VAD) de GigaAM, empaquetado en el subdirectorio `vad/`, lo que facilita la segmentación previa de audio en pipelines de transcripción larga. Con 221,9 millones de parámetros y un repositorio de 0,5 GB, es un modelo ligero que cabe holgadamente en memoria unificada de equipos de consumo.

La relevancia actual radica en la escasez de modelos ASR rusos de código abierto con licencia permisiva (MIT) y en la posibilidad de desplegarlos localmente con MLX, una alternativa emergente a PyTorch en el ecosistema Apple. No obstante, el modelo está pensado para cargarse exclusivamente a través de la librería gigaam-swift, que fija la revisión y verifica el SHA-256 de cada archivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer con decodificador RNN-T (transducer); conversión a MLX |
| Parametros totales | 221.884.706 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, presumiblemente fp32/fp16 según checkpoint original) |
| Idiomas soportados | ruso (ru) |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base GigaAM v3, desarrollado por Sber (ai-sage), utiliza una arquitectura Conformer, que combina capas de autoatención con convoluciones para capturar dependencias locales y globales en la señal de audio. Sobre el encoder se sitúa un decodificador RNN-T (Recurrent Neural Network Transducer), que permite transcripción en streaming y alineamiento monotónico entre frames de audio y tokens de texto. El modelo produce salida en minúsculas y sin puntuación, característica típica de los sistemas ASR entrenados con CTC/RNN-T sobre corpus sin normalización.

Los detalles sobre el número de tokens de entrenamiento, la composición del dataset y si se aplicaron técnicas de RLHF o ajuste fino supervisado no están disponibles en la información proporcionada. La conversión a MLX realizada por pantafive no modifica los pesos: cada tensor mantiene el dtype del checkpoint `v3_rnnt.ckpt` original y se compara bit a bit con él. El conversor utilizado es `gigaam-convert` de la librería gigaam-swift, en el commit 667746a. Se incluye también el VAD (`vad.ckpt`) del proyecto GigaAM original.

## Capacidades

- Reconocimiento automático del habla en ruso, con salida en minúsculas y sin puntuación.
- Decodificación RNN-T, adecuada para transcripción en streaming o por segmentos.
- Detección de actividad de voz (VAD) integrada mediante el checkpoint `vad.ckpt` incluido en el repositorio.
- Ejecución nativa en Apple Silicon a través de MLX, sin necesidad de GPU NVIDIA.
- Verificación de integridad de pesos (tamaño y SHA-256) al cargar mediante gigaam-swift.
- No se documentan capacidades de traducción, diarización, puntuación automática ni multilingüismo más allá del ruso.

## Casos de uso

- Transcripción local de reuniones y notas de voz en ruso: el modelo puede ejecutarse en un Mac con chip M-series mediante MLX, procesando audio de forma privada sin enviar datos a servicios en la nube. El VAD incluido permite segmentar intervenciones y evitar silencios.
- Subtitulado automático de vídeo en ruso: integrado en un pipeline que extrae audio con ffmpeg, aplica el VAD para dividir en segmentos y genera subtítulos en minúsculas que luego pueden normalizarse con un modelo de puntuación externo.
- Archivado y búsqueda de grabaciones: transcripción por lotes de llamadas o entrevistas en ruso para indexar contenido y habilitar búsqueda textual sobre audio histórico.
- Asistentes de voz locales: el decodificador RNN-T permite transcripción incremental en aplicaciones de dictado o comandos por voz sobre macOS, con baja latencia al residir el modelo en memoria unificada.
- Investigación en ASR: al ser una conversión fiel del checkpoint original con licencia MIT, sirve como referencia para comparar implementaciones MLX frente a PyTorch en tareas de reconocimiento de ruso.
- Prototipado en entornos sin GPU: equipos de desarrollo con portátiles Apple pueden validar pipelines de transcripción antes de desplegarlos en infraestructura con CUDA, usando los mismos pesos y arquitectura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: con 221,9 millones de parámetros, los pesos ocupan aproximadamente 0,44 GB en fp16 (2 bytes por parámetro) y 0,89 GB en fp32. El repositorio completo pesa 0,5 GB, lo que sugiere pesos en fp16 o similar.
- GPU recomendadas: no aplica GPU dedicada; el modelo está diseñado para Apple Silicon mediante MLX (chips M1, M2, M3, M4 y variantes Pro/Max/Ultra).
- Cabe en cualquier Mac con memoria unificada de 8 GB o superior, incluyendo modelos base de consumo.
- Opciones de despliegue: exclusivamente mediante la librería gigaam-swift (https://github.com/pantafive/gigaam-swift), que gestiona la descarga, verificación y ejecución con MLX. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| GigaAM v3 RNN-T MLX (este) | 221,9 M | no disponible | ru | MIT | safetensors (MLX) |
| GigaAM v3 original (ai-sage) | no disponible | no disponible | ru | MIT | checkpoint PyTorch |
| Whisper large-v3 (OpenAI) | 1550 M | 30 s de audio | multilingüe | MIT | safetensors, GGUF, etc. |
| Whisper small (OpenAI) | 244 M | 30 s de audio | multilingüe | MIT | safetensors, GGUF, etc. |

Frente a Whisper small, de tamaño comparable, GigaAM v3 está especializado en ruso y probablemente ofrece mejor precisión en ese idioma, aunque carece de multilingüismo y de puntuación. Whisper large-v3 es mucho mayor y más versátil, pero requiere más memoria y no está optimizado para MLX de forma nativa. La ventaja diferencial de esta variante es la integración con MLX y la verificación de integridad de pesos, ausente en las distribuciones estándar de Whisper.

## Limitaciones y advertencias

- Solo reconoce ruso; no soporta otros idiomas ni code-switching documentado.
- La salida es en minúsculas y sin puntuación, lo que requiere postprocesado para muchos casos de producción.
- No se han publicado métricas de WER ni benchmarks en la información disponible; el rendimiento real no puede verificarse a priori.
- Riesgo de alucinación en segmentos con ruido, música o habla solapada, común en modelos ASR transducer.
- Sesgos lingüísticos y demográficos heredados del corpus de entrenamiento original de GigaAM, no documentados en esta ficha.
- La licencia MIT permite uso comercial, pero se recomienda revisar la licencia del modelo base ai-sage/GigaAM-v3 y del checkpoint original en el repositorio de Salute Developers.
- El modelo está pensado para cargarse únicamente mediante gigaam-swift; su uso con otras herramientas MLX no está soportado ni verificado.
- Sin soporte documentado para cuantización, lo que limita optimizaciones de memoria adicionales más allá del dtype original.

## Enlaces

- Hugging Face: https://huggingface.co/pantafive/gigaam-v3-rnnt-mlx
- Modelo base: https://huggingface.co/ai-sage/GigaAM-v3
- Repositorio GigaAM original: https://github.com/salute-developers/GigaAM
- Código de referencia (commit 323ca69): https://github.com/salute-developers/GigaAM/tree/323ca6982c2238f9a7dd728e769dce09e1bcb908
- Librería gigaam-swift: https://github.com/pantafive/gigaam-swift
- Conversor (commit 667746a): https://github.com/pantafive/gigaam-swift/tree/667746ae7020385d3a0591089fe2ea8bc5a8962f
