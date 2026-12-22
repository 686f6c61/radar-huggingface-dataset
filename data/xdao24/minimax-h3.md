# xdao24/MiniMax-H3

## Resumen

MiniMax-H3 es un sistema generativo omni-modal de MiniMax que unifica la comprension de contextos compuestos por texto, imagen, video y audio, y genera video con audio estereo nativo a resoluciones de hasta 2K y duraciones de 4 a 15 segundos. El repositorio `xdao24/MiniMax-H3` es una redistribucion del modelo original de MiniMaxAI, con un tamano de 353,9 GB en formato safetensors y la libreria `minimax-h3`.

El sistema completo se compone de tres modulos: H3-Context-IR (que interpreta y refina las instrucciones multimodales de entrada en una representacion intermedia), H3-Base (que genera audio y video a 768p) y H3-Regenerate-2K (que reescala el resultado a 2K reutilizando el contexto original). Existen dos variantes de entrada: H3-Base-FL2VA, para generacion a partir de primer y/o ultimo fotograma, y H3-Base-Ref2VA, para generacion con referencias multimodales mixtas (hasta 9 imagenes, 3 clips de video y 3 clips de audio).

Su relevancia actual radica en que integra generacion sincronizada de video y audio estereo en un unico modelo, con soporte de dialogo en 11 idiomas estables y capacidades de generalizacion de tarea ya presentes en la fase de preentrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (sistema omni-modal generativo; modulos H3-Context-IR, H3-Base y H3-Regenerate-2K) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Sueco, ingles, frances, aleman, espanol y neerlandes (etiquetas del repo); dialogo estable en 11 idiomas: arabe, chino, ingles, frances, aleman, italiano, japones, coreano, portugues, ruso y espanol |
| Licencia | minimax-h3-community-license-agreement |
| Formato de pesos | safetensors (tamano del repo: 353,9 GB) |

Especificaciones de salida del sistema:

| Categoria | Especificacion |
|---|---|
| Duracion de salida | 4-15 segundos |
| Relacion de aspecto | 21:9, 16:9, 4:3, 1:1, 3:4, 9:16 y otras |
| Resolucion | Lado corto a 768 px por defecto; 2K con H3-Regenerate-2K |
| Frecuencia de fotogramas | 24 FPS |
| Audio de salida | Estereo a 32 kHz |

## Arquitectura y entrenamiento

No se dispone de detalles sobre la arquitectura interna (tipo de transformer, mecanismo de atencion, numero de capas o parametros) en la informacion proporcionada. La documentacion describe un diseno de sistema orientado a la generalizacion de tarea, con comprension y generacion multimodal amplias ya en la fase de preentrenamiento, lo que permite seguir instrucciones multimodales complejas.

El pipeline se organiza en tres etapas: H3-Context-IR convierte las instrucciones multimodales de entrada en una representacion intermedia (Context Intermediate Representation) que el modelo puede interpretar; H3-Base genera audio y video sincronizados a 768p a partir de esa representacion; y H3-Regenerate-2K reinyecta el resultado de 768p junto con el contexto original para regenerar a 2K. No se han publicado datos sobre numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO.

## Capacidades

- Generacion de video a partir de texto (text-to-video), imagen (image-to-video), imagen y texto (image-text-to-video), video (video-to-video) y audio (audio-to-audio-video).
- Generacion conjunta de video y audio estereo sincronizado (synchronized-audio-video), con audio a 32 kHz.
- Generacion de video con dialogo hablado en 11 idiomas estables.
- Modo de primer y ultimo fotograma (H3-Base-FL2VA): sin imagen (texto a video), una imagen (primer o ultimo fotograma) o dos imagenes (primer y ultimo fotograma).
- Modo de referencia omni-modal (H3-Base-Ref2VA): hasta 9 imagenes, 3 clips de video de 2-15 s, 3 clips de audio de 2-15 s y un maximo de 12 archivos combinados.
- Comprension de contextos multimodales mixtos (texto, imagen, video y audio).
- Generacion a relaciones de aspecto multiples (21:9, 16:9, 4:3, 1:1, 3:4, 9:16 y otras) y duraciones de 4 a 15 segundos.
- Regeneracion a 2K mediante H3-Regenerate-2K.
- Soporte de tool calling, function calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Publicidad y contenido de marca: generar anuncios de 4-15 segundos con audio estereo sincronizado a partir de una imagen de producto y un guion de texto, usando el modo FL2VA con primer y ultimo fotograma para controlar la composicion inicial y final.
- Doblaje y localizacion de video: emplear el modo Ref2VA con un clip de video y un clip de audio de referencia para regenerar el video con dialogo en otro de los 11 idiomas soportados, manteniendo la sincronizacion labial y el audio estereo.
- Prototipado rapido de escenas cinematograficas: convertir storyboards (hasta 9 imagenes de referencia) en clips de video con audio ambiental y dialogo, acelerando la previsualizacion antes de produccion.
- Creacion de contenido para redes sociales en formato vertical: generar clips 9:16 de hasta 15 segundos a 24 FPS con audio nativo, listos para plataformas de video corto.
- Generacion de video a partir de audio: usar el modo audio-to-audio-video para crear visuales sincronizados con una pista musical o locucion existente, util en videoclips y podcasts en video.
- Restauracion y mejora de resolucion: aplicar H3-Regenerate-2K sobre resultados de 768p para obtener salidas 2K reutilizando el contexto original, en flujos de postproduccion.
- Edicion de video por referencia: emplear video-to-video con clips de referencia para transformar material existente manteniendo coherencia de estilo y audio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamano del repositorio (353,9 GB en safetensors) indica que la carga completa de pesos en precision nativa requiere varios cientos de GB de memoria, muy por encima de GPU de consumo.
- GPU recomendadas: no disponible en la informacion proporcionada; por el volumen de pesos, el despliegue local en precision completa exige hardware de clase servidor (multi-GPU de alta memoria).
- Cabe en GPU de consumo: no disponible; el tamano de 353,9 GB descarta el uso en GPU de consumo sin cuantizacion, y no se documentan tipos de cuantizacion.
- Opciones de despliegue: la libreria declarada es `minimax-h3` y el repo incluye la etiqueta `diffusers`; no se detallan soportes de vLLM, llama.cpp, Ollama o TGI. Existe API online (platform.minimax.io / platform.minimaxi.com) y aplicaciones web y de escritorio (Hailuo AI, hub.minimax.io).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniMax-H3 | No disponible | No disponible | No disponible | minimax-h3-community-license-agreement | Hugging Face (xdao24/MiniMax-H3), API y apps |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no documentado; en generacion de video y audio implica posible inconsistencia entre el contenido generado y la instruccion multimodal.
- Limitaciones de contexto y idioma: la salida se limita a 4-15 segundos y 24 FPS; el dialogo tiene soporte estable en 11 idiomas, con otros idiomas en grado variable. Las etiquetas del repo listan solo 6 idiomas (sv, en, fr, de, es, nl), lo que difiere de los 11 idiomas de dialogo documentados.
- Restricciones de licencia: la licencia es `minimax-h3-community-license-agreement` (licencia "other"); deben revisarse sus terminos antes de cualquier uso comercial.
- Caveats para produccion: H3-Context-IR es critico para la calidad de la salida y se recomienda incorporarlo al pipeline o seguir la guia de prompting; sin el, la calidad puede degradarse. El tamano de 353,9 GB dificulta el despliegue local. La resolucion 2K requiere una segunda pasada con H3-Regenerate-2K.
- El repositorio `xdao24/MiniMax-H3` es una redistribucion de terceros (autor xdao24) del modelo original de MiniMaxAI; conviene verificar la integridad y la version frente al repositorio oficial.

## Enlaces

- Repositorio en Hugging Face (redistribucion): https://huggingface.co/xdao24/MiniMax-H3
- Repositorio oficial en Hugging Face: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Licencia: https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/LICENSE
- GitHub: https://github.com/MiniMax-AI/MiniMax-H3
- Skills para prompting: https://github.com/MiniMax-AI/MiniMax-H3/tree/main/skills
- Lista comunitaria H3: https://minimaxai-ecosystem.static.hf.space/index.html#/video
- API global: https://platform.minimax.io/docs/api-reference/video-generation-v2-create
- API China: https://platform.minimaxi.com/docs/api-reference/video-generation-v2-create
- WebApp global: https://hailuoai.video/tools/minimax-h3
- WebApp China: https://hailuoai.com/
- Desktop global: https://hub.minimax.io/
- Desktop China: https://hub.minimaxi.com/
- Web oficial: https://www.minimax.io
- ModelScope: https://modelscope.cn/organization/minimax
- Discord: https://discord.com/invite/dbMxutw7tP
