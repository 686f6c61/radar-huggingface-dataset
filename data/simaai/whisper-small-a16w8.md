# simaai/whisper-small-a16w8

## Resumen

Whisper Small A16W8 es una versión precompilada y cuantizada de OpenAI Whisper Small, publicada por SiMa.ai para ejecutarse sobre su plataforma de aceleración Modalix. El modelo conserva la arquitectura original encoder-decoder Transformer de 244 millones de parámetros y reproduce las tareas de transcripción multilingüe y traducción de voz a inglés, pero sustituye los pesos estándar de Transformers por artefactos compilados que consume el runtime Neat/LLiMa.

La relevancia de esta ficha no está en la arquitectura (idéntica al Whisper Small original) sino en el empaquetado: cuantización A16W8 con activaciones de 16 bits y pesos de 8 bits, artefactos ELF específicos para el acelerador Modalix y una API C++/Python y servidor HTTP integrados en el SDK de SiMa.ai. Es, por tanto, una pieza de despliegue en el borde (edge) para aplicaciones de voz embebidas, no un checkpoint para usar con `transformers.AutoModel`.

El modelo cubre 99 idiomas, procesa ventanas de audio de hasta 30 segundos y mantiene la licencia Apache 2.0 del original. Su utilidad práctica depende de disponer de hardware Modalix; fuera de esa plataforma los artefactos no son cargables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper encoder-decoder Transformer |
| Parametros totales | 244 millones |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | ventana de audio de 30 segundos; 448 posiciones de decoder |
| Tipos de cuantizacion | A16W8 (activaciones 16 bits, pesos 8 bits) |
| Idiomas soportados | 99 idiomas (en, es, de, fr, zh, ru, ja, pt, etc.) |
| Licencia | Apache 2.0 |
| Formato de pesos | artefactos compilados ELF para Modalix (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

La arquitectura es la de Whisper Small: un encoder Transformer que procesa espectrogramas log-Mel de 80 canales y un decoder autorregresivo que genera tokens de texto con posiciones máximas de 448. El modelo original fue entrenado por OpenAI sobre 680 000 horas de audio débilmente supervisado, con una mezcla de tareas de transcripción y traducción a inglés, y utiliza tokens especiales de idioma y de tarea para condicionar la salida.

Esta versión no reentrena ni modifica el comportamiento del modelo base: aplica cuantización post-entrenamiento a 16 bits en activaciones y 8 bits en pesos, y compila los grafos para el acelerador Modalix. El repositorio incluye scripts de compilación (`compile.sh`, `gen_models--openai--whisper.py`) por trazabilidad y reproducibilidad, pero los artefactos listos para usar son los de `elf_files/` y la configuración, tokenizer y embeddings de `devkit/`. No se documenta en la información disponible ningún proceso de RLHF, DPO ni ajuste fino adicional.

## Capacidades

- Transcripción automática de voz multilingüe en 99 idiomas.
- Traducción de voz a texto en inglés desde cualquiera de los idiomas soportados.
- Procesamiento de ventanas de audio de hasta 30 segundos por inferencia.
- Integración en aplicaciones C++ mediante la API `ASRModel` del runtime Neat.
- Exposición como servicio HTTP mediante `GenAIServer` (endpoint `/v1/models` y cliente de peticiones de transcripción).
- Ejecución en el acelerador SiMa.ai Modalix con pesos cuantizados A16W8.
- No proporciona marcas de tiempo a nivel de palabra o segmento.
- No incluye diarización de hablantes.

## Casos de uso

- Transcripción en dispositivos embebidos: el modelo se ejecuta íntegramente en Modalix y permite dictado o subtitulado local sin enviar audio a la nube, adecuado para entornos con requisitos de privacidad o conectividad limitada.
- Asistentes de voz en el borde: la API `ASRModel` en C++ ofrece la ruta de menor latencia para integrar reconocimiento de voz en aplicaciones nativas del dispositivo, con selección de idioma por petición.
- Servicio HTTP de transcripción interna: mediante `GenAIServer` se puede desplegar un endpoint compatible con clientes remotos para que otras aplicaciones del mismo entorno envíen archivos WAV y reciban texto.
- Subtitulado de reuniones y notas de voz: segmentando grabaciones en ventanas de 30 segundos, el modelo transcribe audio multilingüe y facilita la generación de actas o resúmenes posteriores.
- Traducción de contenido audiovisual: la tarea de traducción a inglés permite convertir entrevistas o grabaciones en otros idiomas a texto inglés para su análisis o publicación.
- Automatización de flujos de documentación clínica o legal: transcripción local de dictados en un dispositivo dedicado, sin dependencia de servicios externos, con la salvedad de revisar la precisión en dominios especializados.
- Procesamiento por lotes en el dispositivo: integración en pipelines que reciben audio de sensores o cámaras y necesitan transcripción cerca de la fuente, segmentando previamente la entrada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card indica explícitamente que no se reportan métricas de precisión ni de rendimiento para este artefacto compilado A16W8, y que los resultados de la model card de `openai/whisper-small` corresponden al checkpoint sin cuantizar y no deben interpretarse como medidas de esta compilación.

## Requisitos de hardware

- Hardware obligatorio: dispositivo SiMa.ai Modalix con el runtime Neat/LLiMa instalado (versión compatible 0.6.1; para 0.5.0 existe la etiqueta `v0.5.0` del repositorio).
- VRAM estimada: no disponible; el modelo no se ejecuta en GPU convencional, sino en el acelerador Modalix.
- GPU recomendadas: no aplica; no es cargable con `transformers.AutoModel` ni con runtimes estándar de GPU.
- Compatibilidad con GPU de consumo: no; los artefactos ELF son específicos de Modalix.
- Opciones de despliegue: API C++ `ASRModel` en proceso, `GenAIServer` para servicio HTTP, y el tutorial `tutorial_021_serve_genai_models` del SDK Neat.
- Latencia y throughput: no disponibles en la información proporcionada.
- Almacenamiento: el repositorio ocupa 3,9 GB; se recomienda instalarlo en `/media/nvme/llima/models/whisper-small-a16w8`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Formato | Licencia | Despliegue |
|---|---|---|---|---|---|
| simaai/whisper-small-a16w8 | 244 M | 30 s | ELF compilado A16W8 | Apache 2.0 | Solo SiMa.ai Modalix |
| openai/whisper-small | 244 M | 30 s | safetensors (Transformers) | Apache 2.0 | GPU/CPU con Transformers |
| openai/whisper-base | 74 M | 30 s | safetensors | Apache 2.0 | GPU/CPU con Transformers |
| openai/whisper-medium | 769 M | 30 s | safetensors | Apache 2.0 | GPU/CPU con Transformers |

La comparación relevante es con el checkpoint original: misma arquitectura, parámetros y cobertura de idiomas, pero distinto formato y distinta plataforma de ejecución. Frente a `whisper-base` y `whisper-medium` se sitúa en el punto intermedio de la familia en tamaño. No se dispone de datos de precisión comparativos para esta compilación cuantizada.

## Limitaciones y advertencias

- Los artefactos solo se ejecutan en SiMa.ai Modalix y no pueden cargarse con `transformers.AutoModel`; no hay ruta de inferencia en GPU o CPU convencional.
- El runtime procesa ventanas de audio de hasta 30 segundos; las grabaciones más largas deben segmentarse antes de la inferencia.
- La compilación no genera marcas de tiempo a nivel de palabra o segmento ni diarización de hablantes.
- La cuantización A16W8 puede introducir diferencias menores respecto al modelo de precisión completa.
- Whisper puede alucinar texto durante silencios o audio con ruido, y la model card advierte de un rendimiento desigual según el idioma; conviene validar en el dominio concreto.
- No se han publicado métricas de precisión ni de rendimiento para este artefacto; no deben extrapolarse los resultados del modelo original.
- La licencia Apache 2.0 permite uso comercial, pero el despliegue efectivo requiere hardware y software propietarios de SiMa.ai, lo que condiciona la portabilidad.
- La compatibilidad está ligada a la versión del runtime Neat/LLiMa: para 0.5.0 hay que descargar la revisión `v0.5.0`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/simaai/whisper-small-a16w8
- Revisión v0.5.0: https://huggingface.co/simaai/whisper-small-a16w8/tree/v0.5.0
- Modelo base: https://huggingface.co/openai/whisper-small
- Paper de Whisper (arXiv:2212.04356): https://arxiv.org/abs/2212.04356
- Guía de inicio del runtime Neat: https://developer.sima.ai/software/getting-started/
- Documentación de GenAI Model: https://developer.sima.ai/software/develop-apps/development-workflow/genai-model
- Tutorial Serve GenAI Models: https://developer.sima.ai/software/tutorials/serve-genai-models
