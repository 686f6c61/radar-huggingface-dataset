# Sony/OmniUE-7B

## Resumen

OmniUE-7B es un embedder universal condicionado por instrucciones desarrollado por Sony. Su funcion principal no es generar texto, sino proyectar texto, imagenes, video y audio en un unico espacio de embeddings de 3.584 dimensiones, de modo que sea posible realizar recuperacion (retrieval) entre modalidades y busquedas semantica cruzadas. Ademas, admite interaccion visual mediante cajas delimitadoras o puntos y interaccion de audio mediante intervalos temporales, lo que permite embeber un objeto o un sonido concreto dentro de una escena.

Tecnicamente es un adaptador LoRA sobre Qwen2.5-Omni-7B, acompanado de un modulo de interaccion basado en SAM-Audio y SAM3. El checkpoint se publica bajo licencia CC BY-NC 4.0 para los pesos propios de OmniUE, mientras que los componentes de terceros conservan sus licencias originales (SAM License de Meta y las de Qwen). El modelo base aporta 7.000 millones de parametros y una ventana de contexto de 32.768 tokens.

El modelo es relevante porque unifica tareas de recuperacion que hasta ahora solian requerir sistemas separados: video-texto, audio-texto, imagen-texto y busqueda region-nivel con instrucciones. Segun la model card, obtiene 51,8 en MMEB-v2-video, 53,4 en MAEB, 55,2 en SCaR y 28,4 Recall@1 en OmniCHOIR, superando a lineas base del mismo tamano. Su publicacion esta orientada a investigacion, no a produccion de alto riesgo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2.5-Omni-7B (transformer multimodal any-to-any) con adaptador LoRA y modulo de interaccion SAM-Audio + SAM3 |
| Parametros totales | 7.000 millones (modelo base); tamano del adaptador no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el modelo base Qwen2.5-Omni-7B declara 32.768 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (segun la model card) |
| Licencia | mixta: pesos OmniUE y wrapper bajo CC BY-NC 4.0; SAM-Audio y SAM3 bajo SAM License de Meta; ficheros derivados de Qwen conservan su licencia upstream |
| Formato de pesos | safetensors (repositorio de 11,4 GB); adaptador LoRA empaquetado con checkpoints SAM-Audio y SAM3 |
| Dimension del embedding | 3.584, salida float32 con normalizacion L2 |
| Modalidades de entrada | texto, imagen, video, audio |
| Pipeline | feature-extraction |

## Arquitectura y entrenamiento

OmniUE se construye sobre Qwen2.5-Omni-7B, un modelo transformer multimodal any-to-any que procesa texto, imagen, video y audio. Sobre el se aplica un adaptador LoRA que transforma las representaciones internas del modelo base en un espacio de embedding unico de 3.584 dimensiones. La parte de interaccion incorpora un modulo basado en SAM-Audio (segmentacion de audio) y SAM3 (segmentacion visual), que permite condicionar el embedding a una region concreta de la imagen (caja o punto) o a un intervalo temporal del audio.

El entrenamiento se plantea como instruction-conditioned: cada llamada a `encode_text`, `encode_image`, `encode_video` o `encode_audio` acepta una instruccion en lenguaje natural que guia la representacion generada. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La innovacion principal es la capacidad de interaccion: embeber un objeto seleccionado o un sonido delimitado temporalmente dentro de un espacio comun, algo que los embedders multimodales convencionales no ofrecen.

## Capacidades

- Generacion de embeddings multimodales: texto, imagen, video y audio en un espacio comun de 3.584 dimensiones con normalizacion L2.
- Recuperacion any-to-any: texto a imagen, texto a video, texto a audio, video a texto, audio a texto, imagen a texto y combinaciones cruzadas.
- Interaccion visual: embedding de un objeto concreto mediante caja delimitadora `[x1, y1, x2, y2]` o puntos con etiquetas de primer plano y fondo.
- Interaccion de audio: embedding de un fragmento de audio delimitado por un intervalo temporal `(inicio, fin)`.
- Condicionamiento por instruccion: cada llamada acepta una instruccion textual que modifica la representacion resultante.
- Busqueda por similitud: funcion `cosine_topk` para recuperar los elementos mas cercanos de un conjunto de embeddings.
- Extraccion de caracteristicas para pipelines de recuperacion y clasificacion.
- Soporte de video con decodificacion de audio mediante `ffmpeg`.
- No se documentan capacidades de generacion de texto libre, tool calling ni razonamiento de multiples pasos; el modelo se distribuye como extractor de caracteristicas.

## Casos de uso

- Busqueda de video por descripcion textual: indexar una videoteca generando embeddings de cada clip con `encode_video` y consultar con `encode_text`; el modelo maneja video y texto en el mismo espacio, lo que permite recuperar escenas a partir de una frase.
- Recuperacion de audio por contenido semantico: indexar grabaciones con `encode_audio` y buscar sonidos o eventos acusticos mediante texto, util para archivos de medios y monitorizacion de contenidos.
- Busqueda region-nivel en imagenes: embeber un objeto seleccionado con una caja o un punto y recuperar la descripcion correspondiente, adecuado para anotacion asistida y catalogacion de imagenes medicas o de satelite.
- Recuperacion de fragmentos de audio concretos: usar el intervalo temporal para aislar un sonido dentro de una grabacion larga y recuperarlo por similitud, util en produccion musical y analisis de podcasts.
- Sistemas de recomendacion multimodales: generar embeddings de catalogo (imagenes de producto, videos de demostracion, audio de anuncios) y calcular similitud con la consulta del usuario en un unico espacio.
- Deduplicacion y agrupacion de contenido multimedia: comparar embeddings de video o audio para detectar copias, clips repetidos o contenido casi identico en plataformas de distribucion.
- Anotacion automatica de datasets: recuperar pares video-texto o audio-texto para preetiquetar corpus de entrenamiento en proyectos de vision y audio.
- Moderacion de contenido asistida: recuperar elementos similares a un ejemplo marcado como problematico mediante similitud en el espacio de embeddings.

## Benchmarks y rendimiento

Los resultados publicados en la model card se presentan como puntuaciones globales por benchmark, sin desglose por metrica individual.

| Benchmark | Tarea | OmniUE-7B | Referencia |
|---|---|---|---|
| MMEB-v2-video | Video interactivo con texto | 51,8 (overall) | +4,3 sobre la mejor linea base de 7B |
| MAEB | Audio interactivo con texto | 53,4 (overall) | Mejor overall; supera a LCO-Emb-7B en 7 de 8 metatareas |
| SCaR | Recuperacion de caption a nivel de region (imagen + instruccion + caja) | 55,2 (overall) | +27,4 puntos sobre la mejor linea base de 7B |
| OmniCHOIR | Recuperacion de audio omni-interactiva | 28,4 Recall@1 con tres prompts | Mejor que el uso de un solo prompt |

En MAEB, los modelos Qwen2-Audio y CLAP mantienen mejores resultados en clustering, y LCO-Emb sigue siendo superior en recuperacion cross-modal. En OmniCHOIR, el uso combinado de mascara, intervalo temporal y prompt textual (28,4) supera a cada prompt por separado.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 11,4 GB e incluye el adaptador, SAM-Audio y SAM3; a ello se suma la descarga del modelo base Qwen2.5-Omni-7B. En precision completa se requiere aproximadamente 16-18 GB de VRAM para el modelo base, mas el overhead de los modulos de interaccion; las cifras exactas no estan publicadas.
- GPU recomendadas: A100 40/80 GB, H100 o L40S para inferencia por lotes; RTX 4090 (24 GB) para inferencia de una sola muestra en precision de 16 bits.
- GPU de consumo: cabe en RTX 4090 y, con cuantizacion, en GPUs de 16 GB; no se documentan recetas de cuantizacion oficiales.
- Despliegue: el paquete se instala con `pip install -e .` y se usa mediante la clase `OmniUE` de la libreria `omniue`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Dependencias: Python 3.10 o superior, entorno con CUDA y `ffmpeg` en el PATH para decodificar audio de video.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Resultado destacado |
|---|---|---|---|---|---|
| OmniUE-7B | 7B (base) | no disponible | texto, imagen, video, audio | CC BY-NC 4.0 (pesos propios) + licencias de terceros | MAEB 53,4; SCaR 55,2 |
| LCO-Emb-7B | 7B | no disponible | audio y texto | no disponible | Mejor que OmniUE en recuperacion cross-modal de MAEB |
| Qwen2-Audio | no disponible | no disponible | audio y texto | no disponible | Mejor que OmniUE en clustering de MAEB |
| CLAP (familia) | no disponible | no disponible | audio y texto | no disponible | Mejor que OmniUE en clustering de MAEB |

Las lineas base citadas en la model card son las empleadas por los autores en sus evaluaciones; no se dispone de sus especificaciones completas en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo orientado a investigacion: la model card indica que no ha sido evaluado para decisiones de alto riesgo ni entornos de seguridad critica.
- Licencia no comercial: los pesos propios de OmniUE estan bajo CC BY-NC 4.0, por lo que el uso comercial requiere negociacion con Sony.
- Licencias de terceros: SAM-Audio y SAM3 conservan la SAM License de Meta, y los ficheros derivados de Qwen mantienen sus terminos upstream; es necesario revisar cada componente antes de redistribuir.
- Idioma: solo se declara soporte de ingles, lo que limita su uso en castellano sin evaluacion adicional.
- Rendimiento variable: los autores advierten que los resultados dependen del dominio, la calidad de la modalidad, el idioma y la formulacion del prompt.
- Riesgo de sesgo y alucinacion: no se documentan analisis de sesgo; al ser un modelo de embeddings, el riesgo se manifiesta como recuperaciones irrelevantes o falsos positivos en la busqueda por similitud.
- Sin datos de cuantizacion ni de despliegue en servidores de inferencia de alto rendimiento.
- Dependencia de `ffmpeg` para el procesamiento de audio embebido en video.
- El modelo no genera texto: no debe emplearse como sustituto de un LLM conversacional.

## Enlaces

- Hugging Face: https://huggingface.co/Sony/OmniUE-7B
- Paper: https://arxiv.org/abs/2608.27044
- Pagina del proyecto: https://wywywang.github.io/omniue-demo/
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Omni-7B
- Licencia CC BY-NC 4.0: https://creativecommons.org/licenses/by-nc/4.0/
