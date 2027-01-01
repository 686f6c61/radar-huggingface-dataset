# valentinenzeakor/fly-Video

## Resumen

LongCat-Video es un modelo fundacional de generacion de video con 13.600 millones de parametros desarrollado por Meituan (a traves del proyecto LongCat), publicado bajo el identificador de Hugging Face `valentinenzeakor/fly-Video`, que replica la model card del modelo original `meituan-longcat/LongCat-Video`. Resuelve las tres tareas principales de generacion de video —texto a video, imagen a video y continuacion de video— dentro de una unica arquitectura, sin necesidad de modelos separados por tarea.

Su relevancia radica en la generacion de videos largos de varios minutos sin deriva de color ni degradacion de calidad, gracias a un preentrenamiento nativo en la tarea de continuacion de video. Emplea una estrategia de generacion de grueso a fino en los ejes temporal y espacial, junto con Block Sparse Attention para mantener la eficiencia a alta resolucion, y produce video a 720p y 30 fps en cuestion de minutos. El entrenamiento se refuerza con RLHF multi-recompensa mediante GRPO. El modelo se distribuye con libreria `diffusers`, pesos en `safetensors`, licencia MIT e idiomas ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion para generacion de video con Block Sparse Attention y generacion de grueso a fino temporal y espacial |
| Parametros totales | 13,6 mil millones |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (ventana temporal de video no especificada en la informacion disponible) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin cuantizaciones oficiales listadas) |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

LongCat-Video es un modelo de difusion de 13,6 mil millones de parametros que unifica las tareas de texto a video, imagen a video y continuacion de video en un solo marco de generacion. La generacion se realiza con una estrategia de grueso a fino en ambos ejes, temporal y espacial, lo que permite alcanzar 720p y 30 fps en minutos. La atencion usa Block Sparse Attention para reducir el coste computacional a resoluciones altas. El modelo esta preentrenado de forma nativa en la tarea de continuacion de video, lo que le permite extender secuencias durante minutos sin deriva de color ni perdida de calidad.

Tras el preentrenamiento, el modelo se ajusta con RLHF multi-recompensa mediante Group Relative Policy Optimization (GRPO). El informe tecnico (arXiv:2510.22200) describe los detalles de entrenamiento y evaluacion. No se han publicado en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni la arquitectura interna detallada (tipo de backbone, VAE, text encoder).

## Capacidades

- Generacion de texto a video (text-to-video) a 720p y 30 fps.
- Generacion de imagen a video (image-to-video), animando una imagen fija.
- Continuacion de video (video-continuation), extendiendo un video existente.
- Generacion de video largo de varios minutos sin deriva de color ni degradacion de calidad.
- Generacion interactiva de video (script `run_demo_interactive_video.py`).
- Inferencia con paralelismo de contexto en multiples GPU (`context_parallel_size`).
- Inferencia acelerada con `torch.compile` (`--enable_compile`) y FlashAttention-2 (configurable a FlashAttention-3 o xformers).
- Soporte multilingue en ingles y chino para las instrucciones de texto.
- Demo interactiva mediante Streamlit (`run_streamlit.py`).
- No dispone de tool calling, function calling ni capacidades de agente: es un modelo generativo de video, no un modelo de lenguaje conversacional.

## Casos de uso

- Publicidad y marketing: generar clips de producto a partir de una descripcion textual o de una imagen de catalogo, aprovechando la salida a 720p y 30 fps sin necesidad de rodaje.
- Prototipado de storyboards: convertir guiones e imagenes clave en secuencias animadas para validar una idea antes de producir.
- Extension de metraje existente: usar la tarea de continuacion de video para alargar clips cortos hasta varios minutos sin deriva de color, util en montaje y postproduccion.
- Creacion de contenido para redes sociales: generar videos cortos en ingles o chino a partir de texto con la demo de Streamlit para pruebas rapidas.
- Video interactivo y experiencias en tiempo real: emplear el script de generacion interactiva para demos donde el usuario condiciona la continuacion del video.
- Investigacion en modelos del mundo: el modelo se presenta como primer paso hacia world models; sirve como base para experimentos de prediccion y simulacion visual.
- Generacion de material de formacion y simulacion: producir escenas sinteticas controladas por texto para entrenar o ilustrar procedimientos.

## Benchmarks y rendimiento

La model card indica que, segun evaluaciones internas y publicas, LongCat-Video alcanza un rendimiento comparable a los principales modelos abiertos de generacion de video y a soluciones comerciales recientes. Sin embargo, no se incluyen cifras concretas de benchmarks en la informacion disponible.

No se han publicado resultados numericos de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 13,6 mil millones de parametros en precision completa (fp16/bf16) los pesos ocupan del orden de 27 GB, por lo que se requiere al menos una GPU con 32-48 GB de VRAM para inferencia en una sola tarjeta; no se han publicado cifras oficiales.
- GPU recomendadas: no especificadas en la informacion disponible; por tamano, se espera que requiera GPUs de datacenter como A100 (40/80 GB) o H100. No cabe en GPUs de consumo como RTX 4090 (24 GB) en precision completa.
- Soporte multi-GPU: si, mediante paralelismo de contexto (`--context_parallel_size`), por ejemplo con `torchrun --nproc_per_node=2`.
- Opciones de despliegue: scripts oficiales con `torchrun` (single-GPU y multi-GPU), FlashAttention-2/3 o xformers, `torch.compile`, y demo con Streamlit. No se mencionan vLLM, llama.cpp, Ollama ni TGI (son herramientas de LLM, no aplicables directamente a difusion de video).
- Latencia y throughput: la model card afirma que genera video a 720p y 30 fps en cuestion de minutos, pero no se publican cifras exactas de latencia ni throughput.
- Entorno: Python 3.10, torch 2.6.0+cu124, torchvision 0.21.0, flash-attn 2.7.4.post1.

## Comparativa con modelos similares

No se dispone de datos comparativos concretos en la informacion proporcionada. La model card afirma que el rendimiento es comparable a los principales modelos abiertos de generacion de video y a soluciones comerciales recientes, pero no identifica los modelos ni aporta cifras.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LongCat-Video (valentinenzeakor/fly-Video) | 13,6 B | no disponible | no disponible (comparable segun el autor) | MIT | Hugging Face, diffusers |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se han documentado sesgos especificos en la informacion disponible; como modelo entrenado con datos web, es probable que herede sesgos de los datos de entrenamiento.
- Riesgo de alucinacion: como modelo generativo de video, puede producir contenido visual incoherente o no fiel a la instruccion, especialmente en prompts ambiguos o escenas complejas.
- Limitaciones de idioma: solo se declaran ingles y chino; no hay garantia de calidad con instrucciones en castellano u otros idiomas.
- Restricciones de licencia: licencia MIT, permite uso comercial y modificacion; aun asi, conviene revisar la licencia del repositorio original `meituan-longcat/LongCat-Video` por si difiere.
- Caveat de publicacion: el repositorio `valentinenzeakor/fly-Video` no es el oficial de Meituan; tiene 0 descargas y 0 likes, por lo que conviene verificar que los pesos coincidan con el modelo original antes de usarlo en produccion.
- Tamano del repositorio: 83,3 GB, lo que implica requisitos importantes de almacenamiento y ancho de banda.
- Requisitos de hardware elevados: inferencia en precision completa requiere GPUs de datacenter o multiples GPU; no hay cuantizaciones oficiales publicadas.
- No soporta tool calling ni capacidades de agente; es exclusivamente un modelo de generacion de video.

## Enlaces

- Hugging Face del repositorio: https://huggingface.co/valentinenzeakor/fly-Video
- Modelo original en Hugging Face: https://huggingface.co/meituan-longcat/LongCat-Video
- Paper (arXiv:2510.22200): https://huggingface.co/papers/2510.22200
- Pagina del proyecto: https://meituan-longcat.github.io/LongCat-Video/
- Repositorio GitHub: https://github.com/meituan-longcat/LongCat-Video
- Licencia: https://huggingface.co/meituan-longcat/LongCat-Video/blob/main/LICENSE
