# nn-wang/Neo-Omni-v1-1226-2B

## Resumen

NEO-Omni-2B es un modelo omni-modal nativo desarrollado por BeierLab (autor del repositorio en Hugging Face: nn-wang) que procesa audio, imagen, vídeo y texto en un único backbone sin encoders externos, y genera respuestas en texto. Pertenece a la familia NEO-Omni y se publica como checkpoint de 2B del trabajo "From Pixels to Sounds – Towards Native Omni-Modal Understanding" (arXiv 2612.46057). Con 2.914.883.456 parámetros totales en pesos BF16, el repositorio ocupa 5,8 GB.

La innovación principal es su planteamiento encoder-free: capas ligeras de embedding proyectan parches visuales, segmentos de audio y palabras a una única secuencia de tokens que procesa un solo backbone, y un RoPE nativo asigna la misma posición temporal a un fotograma de vídeo y al sonido de ese instante, preservando además la posición espacial de los parches. Esto permite relacionar un sonido con cuándo ocurre y con lo que se ve en pantalla, algo crítico en tareas de comprensión audio-vídeo.

Es relevante ahora porque demuestra que un modelo de solo 2B puede superar a Gemma 4 12B Unified en 8 de los 10 benchmarks de audio y audio-vídeo del paper, con una media de 56,99 frente a 50,12 (una mejora media de 6,86 puntos), lo que lo sitúa como opción competitiva para despliegues multimodales con requisitos de VRAM contenidos. El pipeline declarado en el Hub es audio-text-to-text y las etiquetas incluyen multimodal, audio, vídeo e image-text-to-text.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone unico omni-modal encoder-free con embeddings ligeros de parches visuales, audio y texto, y RoPE nativo con alineacion temporal audio-video |
| Parametros totales | 2.914.883.456 (2B) |
| Parametros activos | no disponible (no es MoE segun la informacion proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (la model card indica pesos BF16 en Safetensors; no menciona variantes GGUF o cuantizadas) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | Safetensors (BF16), configuracion del modelo, tokenizer y chat template |
| Tamano del repositorio | 5,8 GB |
| Fecha de creacion | 2026-12-27 |
| Ultima actualizacion | 2026-12-30 |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura omni-modal nativa sin encoders de visión ni audio preentrenados independientes. Unas capas de embedding ligeras mapean parches visuales, segmentos de audio y palabras a una única secuencia de tokens que se procesa con un solo backbone. La posición temporal se gestiona con RoPE nativo: a un fotograma de vídeo y al audio simultáneo se les asigna la misma posición temporal, y se conservan las posiciones espaciales de los parches dentro del fotograma. Esto permite vincular un sonido tanto al momento en que ocurre como a lo visible en pantalla.

En cuanto a la generación de vídeo, el ejemplo de la model card indica que por defecto se procesa 1 fotograma por segundo con un máximo de 256 fotogramas, y requiere FFmpeg 6 o superior con `ffmpeg` y `ffprobe` en el PATH. El runtime de inferencia es el paquete de proyecto `neo_omni` (clase `NeoOmni`), con soporte para Python 3.12 y GPU CUDA con BF16. El número de tokens de entrenamiento, la composición del dataset y el uso de RLHF o DPO no estan disponibles en la información proporcionada.

## Capacidades

- Comprensión y generación de texto en un contexto multimodal (chat omni-modal, etiqueta `neo_chat` y `neo-omni`).
- Comprensión de audio: la model card reporta resultados en MMAU, MMAU-Pro, MMAR y MMSU.
- Comprensión audio-vídeo conjunta: benchmarks Daily-Omni, Video-Holmes, WorldSense, JointAVBench, OmniVideoBench y MER-UniBench.
- Procesamiento de imagen y texto (etiqueta image-text-to-text).
- Generación de respuestas en texto a partir de audio, vídeo o combinaciones de ellos.
- Alineación temporal entre fotogramas de vídeo y sonido mediante RoPE nativo.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Idiomas adicionales: no disponibles.
- Modo thinking u otras capacidades especiales: no disponibles.

## Casos de uso

- Analisis de reuniones y llamadas: el modelo puede recibir el audio de una reunión y responder preguntas sobre contenido, participantes o temas, aprovechando sus capacidades de audio understanding medidas en MMAU y MMAR.
- Descripcion y accionado sobre videos: con entrada de video a 1 fps y hasta 256 fotogramas, sirve para generar descripciones detalladas y responder preguntas sobre escenas y sonidos simultaneos, utiles en catalogacion de archivo audiovisual.
- Moderacion de contenido audiovisual: la alineacion temporal audio-video permite detectar eventos sincronizados (por ejemplo, discurso y onomatopeyas o musica) en clips para revision automatica.
- Asistentes de accesibilidad: generar descripciones combinadas de sonido y escena para personas con discapacidad visual o auditiva a partir de videos, tarea evaluada en WorldSense y OmniVideoBench.
- Analisis de contenido educativo o divulgativo en video: extraer contenido de clases grabadas o documentales donde el audio y la imagen aportan informacion complementaria (por ejemplo, demos con narracion).
- Prototipado de aplicaciones multimodal en entornos con VRAM limitada: al ser un modelo de 2B con BF16, cabe en GPUs de consumo y permite iterar sobre pipelines audio-video-texto sin infraestructura de centro de datos.
- Investigacion sobre arquitecturas encoder-free: el modelo y el codigo del proyecto permiten reproducir y extender el enfoque de RoPE nativo con alineacion temporal, como caso de estudio para comparar con arquitecturas con encoders separados.

## Benchmarks y rendimiento

Resultados reportados en la model card para el conjunto de 10 benchmarks de audio y audio-video (media ponderada igual; MER-UniBench cuenta como un benchmark con la media de sus nueve subconjuntos):

| Modelo | Audio (4) | Audio-video (6) | Global (10) |
|---|---:|---:|---:|
| NEO-Omni-9B | 62,14 | 58,08 | 59,70 |
| NEO-Omni-2B | 58,17 | 56,20 | 56,99 |
| Gemma 4 12B Unified | 55,79 | 46,35 | 50,12 |
| Qwen3-Omni-30B-A3B | 68,53 | 57,00 | 61,61 |
| MiniCPM-o 4.5 | 58,32 | 61,09 | 59,98 |
| Qwen2.5-Omni-7B | 59,63 | 49,66 | 53,65 |

Desglose de audio:

| Benchmark | NEO-Omni-2B | NEO-Omni-9B |
|---|---:|---:|
| MMAU | 73,40 | 75,50 |
| MMAU-Pro | 52,08 | 56,27 |
| MMAR | 52,80 | 56,80 |
| MMSU | 54,38 | 59,98 |

Desglose de audio-video:

| Benchmark | NEO-Omni-2B | NEO-Omni-9B |
|---|---:|---:|
| Daily-Omni | 70,68 | 73,18 |
| Video-Holmes | 56,23 | 56,61 |
| WorldSense | 45,62 | 45,68 |
| JointAVBench | 56,89 | 62,25 |
| OmniVideoBench | 36,20 | 37,60 |
| MER-UniBench | 71,57 | 73,15 |

La model card advierte de que MER-UniBench y las preguntas abiertas o de seguimiento de instrucciones de MMAU-Pro requieren juicio separado, por lo que las puntuaciones automaticas estrictas pueden diferir de los resultados revisados indicados. No se han publicado resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- Pesos en BF16 de 2.914.883.456 parametros: el repositorio ocupa 5,8 GB, por lo que se necesita aproximadamente esa cifra de VRAM solo para los pesos, mas el espacio de activaciones y buffers para audio y video.
- El runtime oficial requiere Python 3.12 y una GPU CUDA compatible con BF16; no se menciona soporte para CPU en la model card.
- Cabe en GPUs de consumo compatibles con BF16 si la memoria disponible cubre los ~6 GB de pesos mas las activaciones (por ejemplo, tarjetas de 12-16 GB o superiores); la model card no da cifras concretas de VRAM.
- GPU recomendadas especificas (A100, H100, RTX 4090, etc.): no disponibles en la informacion proporcionada.
- Opciones de despliegue: el proyecto suministra el paquete `neo_omni` con `NeoOmni.from_pretrained(...)`; no se documentan en la model card vLLM, llama.cpp, Ollama ni TGI.
- Para video se requiere FFmpeg 6 o superior con `ffmpeg` y `ffprobe` en el PATH.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Global (10 benchmarks audio/AV) | Licencia | Disponibilidad |
|---|---:|---:|---|---|
| NEO-Omni-2B | 2B (2,91B totales) | 56,99 | no disponible | Hugging Face: nn-wang/Neo-Omni-v1-1226-2B |
| NEO-Omni-9B | no disponible en la informacion proporcionada (etiqueta "9B") | 59,70 | no disponible | Hugging Face: nn-wang/Neo-Omni-v1-1226-9B |
| Gemma 4 12B Unified | 12B (segun nombre) | 50,12 | no disponible | no disponible en la informacion proporcionada |
| Qwen3-Omni-30B-A3B | 30B totales / 3B activos (segun nombre) | 61,61 | no disponible | no disponible en la informacion proporcionada |
| MiniCPM-o 4.5 | no disponible | 59,98 | no disponible | no disponible en la informacion proporcionada |
| Qwen2.5-Omni-7B | 7B | 53,65 | no disponible | no disponible en la informacion proporcionada |

Frente a Qwen3-Omni-30B-A3B y MiniCPM-o 4.5, orientados a mayor escala, NEO-Omni-2B queda por debajo en la media global pero compite en la categoria de modelos ligeros: supera a Gemma 4 12B Unified en 8 de 10 benchmarks y a Qwen2.5-Omni-7B en la media global. La licencia de todos los modelos comparados aparece como no disponible en la informacion proporcionada, por lo que no se puede verificar restricciones de uso comercial.

## Limitaciones y advertencias

- Licencia no especificada en el Hub ni en la model card; no se puede asumir uso comercial libre sin consultar al autor.
- No se documentan los idiomas soportados; no hay evidencias en la informacion proporcionada de calidad multilingue.
- La longitud de contexto no esta disponible, lo que impide dimensionar conversaciones o videos largos.
- Las puntuaciones de MER-UniBench y las preguntas abiertas o de seguimiento de instrucciones de MMAU-Pro requieren evaluacion separada; los scores automaticos estrictos pueden diferir de los revisados.
- Resultados relativamente bajos en OmniVideoBench (36,20) y WorldSense (45,62), lo que indica margen de mejora en razonamiento audio-video complejo.
- El procesamiento de video usa por defecto 1 fps con un maximo de 256 fotogramas, lo que limita la cobertura temporal de videos largos y la deteccion de eventos subsegundo.
- No se documentan sesgos conocidos, riesgos de alucinacion, soporte de tool calling ni capacidades agenticas; no hay informacion para evaluarlos en produccion.
- Solo se documenta el runtime propio (`neo_omni`) con CUDA y BF16; la ausencia de checkout de GGUFs o soporte en motorizaciones habituales obliga a validar el despliegue antes de integrarlo en infraestructura existente.
- Repositorio con 40 descargas y 2 likes en el momento de la consulta: es una publicacion reciente (27-30 de diciembre de 2026) sin amplia validacion comunitaria.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/nn-wang/Neo-Omni-v1-1226-2B
- Hugging Face del checkpoint 9B: https://huggingface.co/nn-wang/Neo-Omni-v1-1226-9B
- Paper arXiv: https://arxiv.org/abs/2612.46057
- Repositorio GitHub: https://github.com/BeierLab/NEO-Omni
- Pagina del proyecto: https://beierlab.github.io/NEO-Omni/
- Demo en vivo (9B): https://beierlab.github.io/NEO-Omni/#demo
- Guia de inferencia: https://github.com/BeierLab/NEO-Omni/blob/main/INFERENCE.md
- Guia de evaluacion: https://github.com/BeierLab/NEO-Omni/blob/main/benchmarks/README.md
