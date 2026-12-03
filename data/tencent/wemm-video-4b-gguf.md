# tencent/WeMM-Video-4B-GGUF

## Resumen

WeMM-Video-4B-GGUF es la distribucion cuantizada en formato GGUF del modelo multimodal WeMM-Video-4B, desarrollado por Tencent dentro de la familia WeMM (WeChat Vision). Se trata de un modelo bilingue chino-ingles disenado para comprension y razonamiento audiovisual conjunto: acepta texto, imagenes, audio y video como entrada, y genera respuestas en texto. Esta variante concreta emplea la receta de cuantizacion Q4_K_M y esta empaquetada en tres ficheros GGUF separados (modelo de lenguaje, codificador visual y codificador de audio) para su uso con el runtime nativo de WeMM.

El modelo resuelve el problema de unificar comprension de video, audio e imagen en un unico sistema abierto, algo relevante para tareas de analisis de reuniones, subtitulado, descripcion de escenas y razonamiento multi-modal. La familia WeMM-Video incluye tambien una variante mayor (35B-A3B, con arquitectura MoE), pero esta ficha se centra en el checkpoint de 4B en su version GGUF.

El checkpoint base declara 1.072.483.848 parametros en safetensors, si bien el nombre comercial del modelo es "4B"; esta discrepancia debe tenerse en cuenta al estimar requisitos de hardware. La licencia es Apache 2.0 y el modelo esta pensado para ejecutarse mediante el runtime nativo de Tencent, no mediante llama.cpp generico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia qwen3_5 segun tags), con codificador visual y codificador de audio independientes y proyector |
| Parametros totales | 1.072.483.848 (safetensors del modelo base); el nombre comercial indica "4B" |
| Parametros activos | no disponible (la variante MoE es la 35B-A3B, no este checkpoint) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (tensores seleccionados de atencion y entrada/salida en BF16) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tres ficheros: `language.gguf` 4.90 GiB, `mmproj.gguf` 0.63 GiB, `audio.gguf` 2.00 GiB) |

## Arquitectura y entrenamiento

WeMM-Video-4B es un modelo multimodal que combina un modelo de lenguaje base (etiquetado como `qwen3_5` en los tags del repositorio) con un codificador visual y un codificador de audio, cada uno con su correspondiente proyector hacia el espacio del modelo de lenguaje. La distribucion GGUF separa explicitamente estos tres componentes en ficheros independientes, lo que permite cargar solo los modulos necesarios segun la modalidad de entrada. La receta Q4_K_M mantiene en BF16 tensores criticos de atencion y de entrada/salida para preservar calidad.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron etapas de RLHF o DPO. El informe tecnico referenciado (arXiv:2611.26409) es la fuente indicada por el autor para obtener estos datos. El modelo soporta modos "Thinking" e "Instruct", con parametros de muestreo recomendados distintos segun la modalidad (video silencioso, video audiovisual, imagen, texto o audio).

## Capacidades

- Generacion de texto y razonamiento, incluyendo un modo "Thinking" con parametros de decodificacion especificos.
- Comprension de imagenes: descripcion de escenas, respuesta a preguntas visuales.
- Comprension de audio: transcripcion de voz y resumen del habla en grabaciones.
- Comprension de video: descripcion de lo que ocurre en pantalla a partir de fotogramas (`--max-frames` configurable).
- Comprension audiovisual conjunta: analisis simultaneo de fotogramas y banda sonora original (`--video-audio`).
- Capacidades multilingues limitadas a ingles y chino.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado explicitamente; el modo "Thinking" sugiere razonamiento interno, pero no se detalla su uso agentico.

## Casos de uso

- Analisis de reuniones y videoconferencias: el modelo puede procesar el video junto con su pista de audio para describir la escena y resumir el habla, util para generar actas automaticas a partir de grabaciones.
- Subtitulado y transcripcion asistida: usando la modalidad de audio, permite transcribir el habla de una grabacion y combinarla con la descripcion visual para enriquecer subtitulos.
- Descripcion de contenido audiovisual para accesibilidad: generacion de descripciones de escenas y audio para personas con discapacidad visual, aprovechando la entrada `--video-audio`.
- Moderacion y analisis de contenido en video: revision automatizada de clips para detectar y describir eventos visuales y sonoros relevantes.
- Asistentes de analisis de documentos visuales: uso de la modalidad de imagen para responder preguntas sobre capturas, diagramas o fotografias.
- Investigacion en comprension audiovisual: el modelo sirve como base abierta (Apache 2.0) para experimentos academicos en tareas video-texto y audio-texto, con la posibilidad de ejecutar en CPU mediante el runtime nativo.
- Procesamiento por lotes de archivos multimedia: al estar en GGUF y con runtime propio, puede integrarse en pipelines que procesen imagenes, audio o video de forma desatendida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a los resultados de evaluacion de la variante WeMM-Video-35B-A3B y al informe tecnico (arXiv:2611.26409) para la comparativa de benchmarks; no se incluyen cifras para el checkpoint de 4B.

## Requisitos de hardware

- VRAM estimada para inferencia: el bundle GGUF ocupa aproximadamente 7.53 GiB en total (4.90 + 0.63 + 2.00 GiB); en Q4_K_M la inferencia completa requiere del orden de 8-10 GiB de memoria si se cargan las tres componentes en GPU.
- GPU recomendadas: no especificadas por el autor; por tamano, una RTX 4090 (24 GB) o una A100/H100 permiten cargar el bundle completo con holgura. GPU consumer de 8-12 GB podrian alojar el modelo de lenguaje y una sola modalidad.
- Cabe en GPU consumer: si, en tarjetas con al menos 8-12 GB de VRAM, segun la modalidad cargada.
- Opciones de despliegue: runtime nativo de WeMM (`native/run_hf.py`, con soporte de offload a CUDA y build CPU en `native/install-cpu`). No se menciona soporte para vLLM, llama.cpp generico, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Formato |
|---|---|---|---|---|---|
| WeMM-Video-4B-GGUF | 1.072.483.848 (nominal 4B) | no disponible | Texto, imagen, audio, video | Apache 2.0 | GGUF |
| WeMM-Video-35B-A3B | no disponible (MoE, 3B activos) | no disponible | Texto, imagen, audio, video | Apache 2.0 (segun coleccion) | no disponible |
| Alternativas de mismo tamano | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos de otros modelos comparables de la misma categoria para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Idiomas: solo se declaran ingles y chino; el rendimiento en castellano no esta garantizado ni documentado.
- Discrepancia de tamano: el checkpoint base declara 1.072.483.848 parametros en safetensors frente al nombre comercial "4B"; conviene verificar el conteo real antes de planificar despliegues.
- Dependencia del runtime: el bundle esta pensado para el runtime nativo de WeMM; no se garantiza su funcionamiento en llama.cpp, Ollama u otros motores GGUF genericos.
- Coherencia de revision: la model card exige mantener los tres ficheros GGUF en la misma revision del Hub; mezclar revisiones puede romper la carga.
- Riesgo de alucinacion: no documentado explicitamente, pero es un riesgo inherente a modelos generativos multimodales; las transcripciones y descripciones deben validarse en produccion.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia: Apache 2.0 permite uso comercial, pero los componentes de terceros quedan sujetos a sus terminos originales (ver LICENSE del repositorio GitHub).
- Sin benchmarks publicados para esta variante: la evaluacion cuantitativa del 4B no esta disponible, lo que dificulta comparar su calidad frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/tencent/WeMM-Video-4B-GGUF
- Modelo base: https://huggingface.co/tencent/WeMM-Video-4B
- Informe tecnico (arXiv): https://arxiv.org/abs/2611.26409
- Hugging Face Paper: https://huggingface.co/papers/2611.26409
- GitHub: https://github.com/Tencent/WeMM-Video
- Guia del runtime nativo: https://github.com/Tencent/WeMM-Video/blob/main/native/README.md
- Coleccion Hugging Face: https://huggingface.co/collections/tencent/wemm-video
- ModelScope: https://modelscope.cn/collections/WeChat-Vision/WeMM-Video
- Evaluacion de la variante 35B-A3B: https://huggingface.co/tencent/WeMM-Video-35BA3B#evaluation
