# nn-wang/Neo-Omni-v1-1226-9B

## Resumen

Neo-Omni-v1-1226-9B es un modelo multimodal nativo de tipo omni-modal desarrollado por nn-wang (BeierLab) que procesa y comprende audio, imagen, video y texto en una unica secuencia de tokens. A diferencia de los enfoques modulares que encadenan encoders de audio y vision preentrenados por separado, este modelo interleava parches visuales, segmentos de audio y palabras en una linea temporal compartida que procesa un unico backbone transformer.

Con 10.267 millones de parametros en el repositorio (etiquetado comercialmente como 9B) y un tamano de repositorio de 20,5 GB en BF16, el checkpoint obtiene una media de 59,68 sobre 11 benchmarks de audio y audio-video, por delante de Gemma 4 12B Unified (51,34) y NEO-Omni-2B (56,26), aunque por detras de Qwen3-Omni-30B-A3B (63,26) y MiniCPM-o 4.5 (62,24). Su principal innovacion es el uso de RoPE nativo con posiciones temporales compartidas entre el fotograma de video y el sonido que suena en ese instante.

Es relevante porque demuestra que un backbone unico sin encoders especificos de modalidad puede igualar o superar a arquitecturas con encoders dedicados en tareas de comprension audio-visual, y porque su tamano de 10.000 millones de parametros lo situa en un punto de equilibrio entre capacidad y requisitos de hardware.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer unico con proyeccion nativa de parches visuales, audio y texto a una secuencia comun; RoPE nativo con posiciones temporales compartidas |
| Parametros totales | 10.267.704.192 (10,27 mil millones) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (el procesamiento de video usa 1 fotograma por segundo con un maximo de 256 fotogramas) |
| Tipos de cuantizacion | no disponible en la model card (solo se distribuyen pesos en BF16; cuantizaciones de terceros como GGUF o AWQ no documentadas) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (BF16), con configuracion, tokenizer y plantilla de chat en formato Hugging Face |

## Arquitectura y entrenamiento

La arquitectura intercala segmentos de audio y parches visuales sobre una linea temporal comun que se concatena con tokens de texto en una unica secuencia de entrada. Capas de embedding ligeras proyectan cada modalidad al espacio de tokens del backbone, sin encoders de audio ni de vision preentrenados independientes. El componente clave es el RoPE nativo: asigna la misma posicion temporal a un fotograma de video y al sonido que ocurre simultaneamente, y a la vez conserva las posiciones espaciales de los parches dentro de cada fotograma. Esto permite al modelo relacionar un sonido tanto con el momento en que ocurre como con lo que se ve en pantalla, lo que resulta especialmente util en tareas de comprension audio-video conjunta.

En cuanto al entrenamiento, la model card no especifica el numero de tokens, la composicion del dataset, ni si se aplicaron etapas de RLHF, DPO o instruction tuning especifico. Tampoco indica la longitud de contexto nativa ni la cantidad de capas y cabezas de atencion del backbone. El pipeline declarado en el Hub es audio-text-to-text, si bien el modelo admite tambien image-text-to-text y video-text-to-text. Solo existe un checkpoint de 9B recogido en este repositorio; el proyecto publica ademas una variante de 2B en el mismo autor.

## Capacidades

- Generacion de texto condicionada por audio, imagen o video con subtitulos.
- Comprension de audio general y discriminativa en tareas ligeras (MMAU, MMAR, MMSU), con maxima de 75,50 en MMAU.
- Comprension de video y audio-video conjunto: descripcion de escenas con sonido, preguntas sobre el ambiente o los eventos en la grabacion.
- Reconocimiento de sonidos ambientales y posible reconocimiento del habla en la modalidad audio-text.
- Razonamiento multi-paso implicito en benchmarks de audio-video como WorldSense y Daily-Omni.
- Multilingue: no disponible la lista de idiomas; la evaluacion se centra en benchmarks en ingles.
- Soporte de tool calling y function calling: no documentado en la model card.
- Soporte de agentes y thinking mode: no documentado; no se mencionan etiquetas think ni modos extendidos de razonamiento.
- Capacidad de ventana temporal compartida entre video y audio via RoPE nativo.

## Casos de uso

- Analisis de reuniones y transcripciones con contexto audiovisual: el modelo puede recibir la pista de video y el audio de la llamada para resumir, identificar speakers y localizar quien dijo que en que momento, gracias a las posiciones temporales compartidas de RoPE.
- Monitorizacion de medios y television: deteccion de eventos en video (sirenas, gritos, musica) y descripcion de lo que ocurre en pantalla cuando aparece ese sonido, util para archivo audiovisual y etiquetado automatico.
- Accesibilidad y subtitulado enriquecido: generacion de descripciones para personas sordas a partir de audio y video, anotando sonidos ambientales y su localizacion temporal.
- Video analitica profesional: generacion de metadatos semiautomaticos sobre clips con banda sonora, con opciones de ajuste del ratio de fotogramas para balancear precision temporal y coste computacional.
- Asistentes de analisis de audio forense: clasificacion de ruidos y eventos en grabaciones prolongadas, apoyandose en su rendimiento en MMAR (56,80) y MER-UniBench (73,15).
- Evaluacion de contenido corto: analisis de clips con dialogo, musica y accion simultaneos para moderacion y recomendacion, explotando los 256 fotogramas maximos de la ventana de video.
- Investigacion academica en modelos omni-modales: comparacion de una arquitectura sin encoders dedicados frente a enfoques encoders + LLM, con resultados reproducibles en 11 benchmarks publicados.

## Benchmarks y rendimiento

La model card publica un promedio general y 11 benchmarks de audio y audio-video. Los resultados comparan con NEO-Omni-2B, Gemma 4 12B Unified, Qwen3-Omni-30B-A3B y MiniCPM-o 4.5. Los datos proceden de la documentacion del proyecto y secciones oficiales del repositorio; los evaluadores pueden obtener puntuaciones distintas si usan evaluacion automatica estricta.

| Modelo | Audio (5) | Audio-video (6) | Promedio general (11) |
|---|---|---|---|
| Neo-Omni-9B (este checkpoint) | 61,61 | 58,08 | 59,68 |
| Neo-Omni-2B | 56,33 | 56,20 | 56,26 |
| Gemma 4 12B Unified | 57,33 | 46,35 | 51,34 |
| Qwen3-Omni-30B-A3B | 70,78 | 57,00 | 63,26 |
| MiniCPM-o 4.5 | 63,61 | 61,09 | 62,24 |

Audio understanding:

| Benchmark | Neo-Omni-2B | Neo-Omni-9B |
|---|---|---|
| MMAU | 73,40 | 75,50 |
| MMAU-Pro | 52,08 | 56,27 |
| MMAR | 52,80 | 56,80 |
| MMSU | 54,38 | 59,98 |
| Big Bench Audio (speech-to-text) | 49,00 | 59,50 |

Audio-video understanding:

| Benchmark | Neo-Omni-2B | Neo-Omni-9B |
|---|---|---|
| Daily-Omni | 70,68 | 73,18 |
| Video-Holmes | 56,23 | 56,61 |
| WorldSense | 45,62 | 45,68 |
| JointAVBench | 56,89 | 62,25 |
| OmniVideoBench | 36,20 | 37,60 |
| MER-UniBench | 71,57 | 73,15 |

Nota: Big Bench Audio, MER-UniBench y las preguntas abiertas y de seguimiento de instrucciones de MMAU-Pro requieren un juez externo; las puntuaciones automaticas estrictas pueden diferir de los valores revisados publicados.

## Requisitos de hardware

- En BF16 los pesos ocupan aproximadamente 20,5 GB, por lo que la inferencia requiere al menos 24 GB de VRAM para el modelo en si, y del orden de 32-48 GB para la ventana de contexto mas larga y las proyecciones de audio y video.
- GPUs recomendadas: A100 40/80 GB, H100 80 GB, L40S 48 GB o similares con soporte de BF16. Poder trabajar en A100 40 GB si se limita la longitud de contexto y el numero de fotogramas.
- Consumer GPU: con BF16 no cabe en GPUs de 24 GB como RTX 4090 o RTX 3090 sin tiled inference u offloading; con cuantizacion a 8 bits o 4 bits (no oficial) entraria tentativamente en esas tarjetas, pero el proyecto no publica cuantizaciones.
- Despliegue: el proyecto proporciona su propio runtime `neo_omni` (Python 3.12, GPU CUDA con BF16, FFmpeg 6+ en PATH para el tratamiento de video). No se documentan vLLM, llama.cpp, Ollama ni TGI compatibles de manera oficial para este checkpoint.
- Latencia y throughput: no disponibles en la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Audio (5) | Audio-video (6) | Promedio general | Licencia |
|---|---|---|---|---|---|---|
| Neo-Omni-9B | 10,27 mil millones | no disponible | 61,61 | 58,08 | 59,68 | no disponible |
| Neo-Omni-2B | ~2 mil millones | no disponible | 56,33 | 56,20 | 56,26 | no disponible |
| Gemma 4 12B Unified | 12 mil millones | no disponible | 57,33 | 46,35 | 51,34 | no disponible en esta ficha |
| Qwen3-Omni-30B-A3B | 30 mil millones (MoE) | no disponible | 70,78 | 57,00 | 63,26 | no disponible en esta ficha |
| MiniCPM-o 4.5 | no disponible | no disponible | 63,61 | 61,09 | 62,24 | no disponible en esta ficha |

A igualdad de dimensiones (Gemma 4 12B Unified) Neo-Omni-9B gana 8,34 puntos en el promedio, con una diferencia especialmente marcada en audio-video (58,08 frente a 46,35). Frente a los dos modelos mas grandes del conjunto (MiniCPM-o 4.5 y Qwen3-Omni-30B-A3B) la desventaja es de 2,56 y 3,58 puntos respectivamente; en audio puro, la diferencia con Qwen3-Omni alcanza 9,17 puntos. La eleccion practica depende del presupuesto de VRAM: Qwen3-Omni-30B-A3B, siendo MoE, puede ser mas compacto en activacion pero significativamente mayor en memoria de pesos.

## Limitaciones y advertencias

- Licencia no especificada en la ficha del Hub; el autor no declara terminos de uso comercial, por lo es imprescindible contactar con el repositorio antes de un uso productivo.
- Idiomas no declarados; la evaluacion publicada es fundamentalmente en ingles, por lo que el rendimiento en espanol u otros idiomas no esta contrastado.
- Riesgo de alucinacion no cuantificado; los resultados de audio-video son moderados (WorldSense 45,68, OmniVideoBench 37,60) y sugieren margen de mejora en tareas abiertas de razonamiento audiovisual.
- En algunas tareas abiertas (MMAU-Pro abierto, MER-UniBench, Big Bench Audio) la puntuacion depende de un juez externo; las cifras revisadas por el proyecto pueden no reproducirse con evaluacion automatica estricta.
- La ejecucion depende de un runtime propio: sin integracion documentada en vLLM, llama.cpp, Ollama o TGI, lo que complica despliegues de alto rendimiento en produccion.
- La model card describe el video por defecto a 1 fotograma por segundo con un maximo de 256 fotogramas; eventos visuales de duracion inferior a un segundo pueden quedar sin muestrear.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: el modelo es un lanzamiento reciente sin comunidad documentada ni informes de uso independiente.
- Los pesos BF16 ocupan aproximadamente 20,5 GB, lo que excluye de facto su distribucion en entornos con poca VRAM a no ser que se disponga de una cuantizacion de terceros validada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nn-wang/Neo-Omni-v1-1226-9B
- Variante 2B: https://huggingface.co/nn-wang/Neo-Omni-v1-1226-2B
- Repositorio de codigo: https://github.com/BeierLab/NEO-Omni
- Pagina del proyecto (proximamente): https://beierlab.github.io/Neo-Omni/
- Guia de inferencia: https://github.com/BeierLab/NEO-Omni/blob/main/INFERENCE.md
- Resultados publicados en el README: https://github.com/BeierLab/NEO-Omni/blob/c0d3062e134b280cda4f9bf24c75bcbecdf54e9b/README.md#results
- Guia de evaluacion: https://github.com/BeierLab/NEO-Omni/blob/main/benchmarks/README.md
- Paper/cita sugerida: Wang, Ningning et al., "From Pixels to Sounds -- Towards Native Omni-Modal Understanding", URL en el repositorio anterior.
