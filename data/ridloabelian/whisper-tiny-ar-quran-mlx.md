# ridloabelian/whisper-tiny-ar-quran-mlx

## Resumen

`whisper-tiny-ar-quran-mlx` es un port para Apple Silicon (formato MLX, `fp16` safetensors) del modelo `tarteel-ai/whisper-tiny-ar-quran` de Tarteel AI, un Whisper Tiny de 39 millones de parametros afinado para reconocimiento automatico de voz (ASR) de recitacion del Coran en arabe. El modelo original ha sido convertido por Ridlo Abelian (Amal Produktif / Yayasan Amal Produktif Indonesia) para ejecutarse de forma nativa sobre el framework MLX de Apple, con verificacion de paridad de parametros (166/166) y pasada completa de encoder/decoder en Metal sobre un Apple M4.

El problema que resuelve es la transcripcion offline de recitacion coranica en Mac con chips de la serie M (M1/M2/M3/M4), sin necesidad de GPU dedicada ni conexion a internet. Su relevancia practica reside en el tamano reducido (70,9 MB en safetensors `fp16`), la licencia Apache-2.0 heredada del modelo base y la integracion directa con `mlx-whisper`, lo que lo hace adecuado para aplicaciones de borde (edge AI) centradas en audio religioso en arabe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer) en formato MLX |
| Parametros totales | 39 M |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (ventana de audio estandar de Whisper Tiny; no especificada en la informacion) |
| Tipos de cuantizacion | `fp16` (safetensors); no se documentan otras cuantizaciones |
| Idiomas soportados | arabe (`ar`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors MLX (`fp16`, 70,9 MB) |

## Arquitectura y entrenamiento

El modelo es un Whisper Tiny estandar (encoder-decoder transformer con atencion, 39 M de parametros) afinado por Tarteel AI sobre `tarteel-ai/whisper-tiny-ar-quran` para transcripcion de recitacion coranica en arabe. La informacion disponible no detalla el volumen de tokens de audio, la composicion del dataset de afinado ni si se aplicaron tecnicas de RLHF o DPO; estos datos no estan disponibles en la model card proporcionada.

La innovacion tecnica del repositorio es la conversion a MLX: pesos `fp16` en safetensors compatibles con el runtime MLX de Apple, verificados mediante `mlx_whisper.load_models.load_model()` y una pasada completa de encoder y decoder en Metal. La verificacion reporta formas de salida `embed_audio` `(1, 1500, 384)` y `logits` `(1, 4, 51865)` en `float16`, con paridad de 166/166 parametros respecto al modelo original.

## Capacidades

- Reconocimiento automatico de voz (ASR) en arabe, especializado en recitacion del Coran.
- Transcripcion offline sobre Apple Silicon mediante `mlx-whisper`.
- Inferencia en `fp16` con encoder y decoder ejecutados en Metal.
- Integracion sencilla via API de Python (`mlx_whisper.transcribe`) con seleccion explicita de idioma (`language="ar"`).
- No se documentan capacidades de tool calling, agentes, vision, audio generativo ni modo de razonamiento extendido.
- Capacidad multilingue limitada al arabe segun la model card.

## Casos de uso

- Transcripcion de recitacion coranica en aplicaciones de escritorio para Mac: el modelo procesa archivos WAV de recitacion y devuelve el texto en arabe mediante `mlx_whisper.transcribe`, aprovechando la ejecucion nativa en Metal para evitar dependencias de GPU externa.
- Aplicaciones educativas de memorizacion del Coran (hifz): permite comparar la recitacion del usuario con el texto esperado en tiempo casi real en un Mac, al ser un modelo de 39 M de parametros y 70,9 MB.
- Herramientas de accesibilidad para contenido religioso: transcripcion de sermones o recitaciones grabadas en arabe para generar subtitulos o texto buscable sin conexion.
- Procesamiento por lotes de archivos de audio en un servidor Mac Mini: el bajo consumo de memoria del modelo `fp16` permite encolar transcripciones de colecciones completas de recitaciones.
- Prototipado rapido de pipelines ASR en arabe: al ser un Whisper Tiny, sirve como linea base ligera antes de escalar a modelos mayores, con la ventaja de ejecutarse en portatiles Apple.
- Integracion en apps de borde (edge AI) sin conectividad: el modelo puede empaquetarse dentro de una aplicacion macOS que transcribe recitaciones localmente, sin enviar audio a servicios en la nube.
- Investigacion sobre ASR especializado en dominio religioso: permite reproducir y comparar el comportamiento del modelo base de Tarteel AI en hardware Apple frente a otras plataformas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 71 MB para los pesos `fp16` (70,9 MB en safetensors), mas la memoria de activaciones del encoder/decoder; no se proporciona una cifra oficial de memoria total.
- GPU recomendadas: chips Apple Silicon de la serie M (M1/M2/M3/M4) con soporte Metal; la conversion fue verificada en un Apple M4.
- Cabe en GPU de consumo: si, en cualquier Mac con Apple Silicon; no esta pensado para GPU NVIDIA (formato MLX).
- Opciones de despliegue: `mlx-whisper` (libreria oficial para MLX); no se documentan opciones como vLLM, llama.cpp, Ollama o TGI para este repositorio.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ridloabelian/whisper-tiny-ar-quran-mlx` | 39 M | no disponible | sin benchmarks publicados | Apache-2.0 | Hugging Face, formato MLX para Apple Silicon |
| `tarteel-ai/whisper-tiny-ar-quran` (modelo base) | 39 M | no disponible | sin benchmarks en la informacion | Apache-2.0 | Hugging Face, formato original (no MLX) |
| Whisper Tiny estandar (OpenAI) | 39 M | no disponible | no disponible en esta ficha | MIT (segun el modelo original de OpenAI; no verificado en la informacion) | Hugging Face y multiples runtimes |

La comparativa se limita al modelo base y al Whisper Tiny generico; no se dispone de datos de rendimiento para establecer diferencias cuantitativas.

## Limitaciones y advertencias

- El modelo esta especializado en recitacion coranica en arabe; su rendimiento fuera de ese dominio (arabe coloquial, otros idiomas, audio con ruido) no esta documentado y previsiblemente sera inferior.
- Al ser un Whisper Tiny (39 M de parametros), la precision en transcripcion es menor que la de modelos Whisper mayores; no hay benchmarks que cuantifiquen el error.
- Riesgo de alucinacion en pasajes de audio ambiguo o silencioso, comun en modelos Whisper pequenos; no se documentan mitigaciones.
- La licencia Apache-2.0 permite uso comercial, pero se debe conservar la atribucion al modelo base de Tarteel AI y al autor de la conversion.
- El formato MLX limita el despliegue a hardware Apple Silicon; no es directamente ejecutable en GPU NVIDIA ni en CPU convencional sin conversion.
- Solo se documenta cuantizacion `fp16`; no hay versiones cuantizadas (por ejemplo, 4 u 8 bits) para reducir aun mas el consumo.
- La model card no detalla la longitud de contexto de audio ni el dataset de entrenamiento, lo que dificulta evaluar su robustez en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/ridloabelian/whisper-tiny-ar-quran-mlx
- Modelo base: https://huggingface.co/tarteel-ai/whisper-tiny-ar-quran
- Perfil del autor: https://huggingface.co/ridloabelian
