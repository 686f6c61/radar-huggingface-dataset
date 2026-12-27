# nn-wang/Neo-Omni-v1-1226-2B

## Resumen

Neo-Omni-v1-1226-2B es un modelo multimodal omnicomprensivo de 2,9 mil millones de parametros desarrollado por el autor nn-wang (con el respaldo del repositorio BeierLab/NEO-Omni). Su objetivo es unificar la comprension de audio, imagen, video y texto en una unica secuencia de tokens procesada por un unico backbone, sin recurrir a encoders de audio o vision preentrenados independientes. Genera respuestas en texto ante entradas de audio, imagen o video con sonido.

Su relevancia radica en la eficiencia: con menos de 3.000 millones de parametros obtiene una media agregada de 56,26 sobre 11 benchmarks de audio y audio-video, superando a Gemma 4 12B Unified (51,34) y quedando por debajo de Qwen3-Omni-30B-A3B (63,26) y MiniCPM-o 4.5 (62,24), modelos de mayor tamano o con arquitectura MoE. La arquitectura emplea RoPE nativo para alinear temporalmente los fotogramas de video con el audio, lo que habilita el razonamiento conjunto sobre eventos sonoros y visuales.

El modelo se publica en formato Safetensors en BF16, con licencia no disponible en los metadatos del Hub y 0 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con backbone unico; embedding ligero de parches visuales, segmentos de audio y texto en una secuencia de tokens; RoPE nativo con posicion temporal compartida entre video y audio |
| Parametros totales | 2.914.883.456 (aproximadamente 2,9B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Safetensors (BF16) |

## Arquitectura y entrenamiento

Neo-Omni-2B procesa una secuencia unica de tokens construida por capas de embedding ligeras que proyectan parches visuales, segmentos de audio y palabras a un mismo espacio. Un unico backbone transforma esa secuencia sin encoders separados de audio ni vision, lo que reduce el numero de parametros frente a enfoques convencionales de "encoder + LLM". El mecanismo de posiciones RoPE nativo asigna a cada fotograma de video la misma posicion temporal que al sonido presente en ese instante, preservando ademas las posiciones espaciales de los parches dentro del fotograma. Esto permite al modelo vincular un sonido con el momento en que ocurre y con lo que se ve en pantalla.

Los datos de entrenamiento (numero de tokens, composicion del corpus, uso de RLHF, DPO o tecnicas de alineacion) no estan disponibles en la informacion proporcionada. El procesamiento de video aplica por defecto 1 fotograma por segundo con un maximo de 256 fotogramas, lo que condiciona la longitud efectiva de la entrada y su coste computacional.

## Capacidades

- Comprension de audio: discurso, sonidos ambientales y eventos sonoros, con generacion de respuestas en texto.
- Comprension de imagen: respuestas tipo image-text-to-text.
- Comprension de video con pista de sonido: razonamiento conjunto sobre escena y audio (video-text-to-text y audio-text-to-text segun los tags del Hub).
- Comprension y generacion de texto dentro de la misma secuencia multimodal.
- Capacidad de cruzar informacion temporal entre audio y video mediante RoPE nativo.
- No se documenta de forma explicita el soporte de tool calling o function calling.
- No se documenta de forma explicita el soporte de agentes o razonamiento multi-paso.
- No se documenta un modo de razonamiento explicito ni etiquetas think en la model card.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Analisis de grabaciones de reuniones o llamadas: transcripcion y razonamiento sobre contenido de audio mediante el pipeline audio-text-to-text del Hub, con respuestas en texto sobre lo dicho y lo que ocurre.
- Accesibilidad audiovisual: descripcion de escenas y sonidos de un video (por ejemplo, "Describe la escena y sus sonidos") aprovechando el muestreo de 1 fps y hasta 256 fotogramas.
- Moderacion de contenido multimedia: deteccion de eventos sonoros y visuales combinados en clips cortos, donde el modelo puede vincular un sonido con el fotograma en que se produce.
- Indexacion y busqueda semantica de archivos multimedia: etiquetado de audio y video con descripciones textuales que alimenten un indice recuperable.
- Investigacion en modelos omni-modales: base de ~2,9B parametros para experimentos de alineacion temporal audio-video sin depender de encoders preentrenados externos.
- Despliegue en entornos con presupuesto de VRAM limitado: al estar en BF16 con menos de 3.000 millones de parametros, es viable en GPU de consumo de gama alta frente a alternativas de 12B o MoE de 30B.
- Analisis de contenido musical o ambiental: MER-UniBench (71,57 en esta variante) sugiere uso en tareas de reconocimiento de emocion musical y eventos sonoros en video.

## Benchmarks y rendimiento

Resultados publicados por el proyecto (mayor es mejor):

| Modelo | Audio (5) | Audio-video (6) | Global (11) |
| :--- | ---: | ---: | ---: |
| NEO-Omni-9B | 61,61 | 58,08 | 59,68 |
| **NEO-Omni-2B** | **56,33** | **56,20** | **56,26** |
| Gemma 4 12B Unified | 57,33 | 46,35 | 51,34 |
| Qwen3-Omni-30B-A3B | 70,78 | 57,00 | 63,26 |
| MiniCPM-o 4.5 | 63,61 | 61,09 | 62,24 |

Comprension de audio:

| Benchmark | NEO-Omni-2B | NEO-Omni-9B |
| :--- | ---: | ---: |
| MMAU | 73,40 | 75,50 |
| MMAU-Pro | 52,08 | 56,27 |
| MMAR | 52,80 | 56,80 |
| MMSU | 54,38 | 59,98 |
| Big Bench Audio (speech-to-text) | 49,00 | 59,50 |

Comprension de audio-video:

| Benchmark | NEO-Omni-2B | NEO-Omni-9B |
| :--- | ---: | ---: |
| Daily-Omni | 70,68 | 73,18 |
| Video-Holmes | 56,23 | 56,61 |
| WorldSense | 45,62 | 45,68 |
| JointAVBench | 56,89 | 62,25 |
| OmniVideoBench | 36,20 | 37,60 |
| MER-UniBench | 71,57 | 73,15 |

Nota del autor: Big Bench Audio, MER-UniBench y las preguntas abiertas y de seguimiento de instrucciones de MMAU-Pro requieren evaluacion con juez; las puntuaciones automaticas estrictas pueden diferir de los resultados revisados.

## Requisitos de hardware

- Pesos en BF16 con ~2,9B parametros: el repositorio ocupa 5,8 GB, por lo que la inferencia en BF16 requiere al menos esa cantidad de VRAM mas la memoria de activaciones y el tokenizador multimodal.
- GPU recomendadas: el runtime exige una GPU CUDA con soporte de BF16; no se especifican modelos concretos. Por tamano, encaja en A100 40/80 GB, H100 y RTX 4090/5090 (24/32 GB) o GPUs consumer de 16 GB o mas en BF16.
- No se documentan variantes cuantizadas (GGUF, AWQ, GPTQ) publicadas en este repositorio; la cuantizacion permitiria reducir la huella pero no esta soportada en la informacion disponible.
- Opciones de despliegue: el autor publica un runtime propio `neo_omni` con `NeoOmni.from_pretrained(...)` y `model.generate(...)` para multimodal; requiere Python 3.12 y, para video, FFmpeg 6 o superior con `ffmpeg` y `ffprobe` en el PATH. No se documenta integracion con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El coste depende del numero de fotogramas (por defecto 1 fps, maximo 256) y de la duracion del audio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Global (11) | Audio | Audio-video | Licencia |
|---|---|---|---|---|---|---|
| NEO-Omni-2B | ~2,9B | No disponible | 56,26 | 56,33 | 56,20 | No disponible |
| NEO-Omni-9B | 9B (segun nombre) | No disponible | 59,68 | 61,61 | 58,08 | No disponible |
| Gemma 4 12B Unified | 12B | No disponible | 51,34 | 57,33 | 46,35 | No disponible en esta ficha |
| Qwen3-Omni-30B-A3B | 30B (MoE, 3B activos) | No disponible | 63,26 | 70,78 | 57,00 | No disponible en esta ficha |
| MiniCPM-o 4.5 | No disponible | No disponible | 62,24 | 63,61 | 61,09 | No disponible en esta ficha |

NEO-Omni-2B supera a Gemma 4 12B Unified con menos de una cuarta parte de parametros nominales, y queda por debajo de MiniCPM-o 4.5 y Qwen3-Omni-30B-A3B, ambos de mayor tamano. Frente a NEO-Omni-9B pierde entre 3 y 5 puntos en casi todos los benchmarks, lo que marca el margen de escalado del proyecto.

## Limitaciones y advertencias

- La licencia aparece como "no disponible" en los metadatos del Hub: no se puede asumir uso comercial sin consultar al autor antes de produccion.
- No se publican datos sobre sesgos, idiomas soportados ni composicion del dataset de entrenamiento.
- Riesgo de alucinacion no evaluado de forma especifica; como todo modelo multimodal de generacion libre, puede producir descripciones plausibles pero incorrectas de audio o video.
- Las puntuaciones de Big Bench Audio, MER-UniBench y parte de MMAU-Pro dependen de un juez; la evaluacion automatica estricta puede ser inferior a la reportada.
- El modelo solo genera texto: no sintetiza voz ni imagen.
- El muestreo de video a 1 fotograma por segundo y 256 fotogramas como maximo limita la resolucion temporal en videos largos o con eventos rapidos.
- La longitud de ventana de contexto no esta declarada, lo que complica planificar entradas largas de audio o video.
- El despliegue depende de un runtime propio (`neo_omni`) y de Python 3.12 con CUDA BF16; no hay soporte documentado para servidores de inferencia estandar, lo que anade riesgo de integracion.
- Modelo recien publicado (27 de diciembre de 2026) con 0 descargas y 0 likes: sin validacion comunitaria ni soporte establecido.
- La evaluacion de tareas propietarias (function calling, agentes) no esta documentada; no asumir esas capacidades en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/nn-wang/Neo-Omni-v1-1226-2B
- Variante mayor en el Hub: https://huggingface.co/nn-wang/Neo-Omni-v1-1226-9B
- Repositorio de codigo: https://github.com/BeierLab/NEO-Omni
- Guia de inferencia: https://github.com/BeierLab/NEO-Omni/blob/main/INFERENCE.md
- Guia de evaluacion: https://github.com/BeierLab/NEO-Omni/blob/main/benchmarks/README.md
- Resultados del proyecto: https://github.com/BeierLab/NEO-Omni/blob/c0d3062e134b280cda4f9bf24c75bcbecdf54e9b/README.md#results
- Pagina del proyecto: https://beierlab.github.io/Neo-Omni/ (anunciada como proxima)
- Cita del proyecto: Wang, Ningning; Han, Zhiyuan; Tong, Wenwen; Guo, Hewei; Diao, Haiwen; Wang, Jiahao; Lu, Lewei; Liu, Ziwei; Zhu, Beier; Yang, Xun. "From Pixels to Sounds -- Towards Native Omni-Modal Understanding".
