# OpenMOSS-Team/MOSS-VL-Instruct-0708-NF4

## Resumen

MOSS-VL-Instruct-0708-NF4 es la version cuantizada en 4 bits (W4A16 NF4) del modelo vision-language MOSS-VL-Instruct-0708, desarrollado por OpenMOSS-Team. Se trata de un modelo multimodal disenado para comprension de imagenes, comprension de video largo e interaccion en streaming en tiempo real, con soporte nativo para ingles y chino. La familia MOSS-VL se presenta como un conjunto de modelos abiertos bajo licencia Apache 2.0, con un informe tecnico publicado en arXiv.

El checkpoint emplea cuantizacion weight-only NF4 de bitsandbytes con doble cuantizacion sobre 240 capas lineales de las capas 4 a 43 del modelo de lenguaje, manteniendo en BF16 las cuatro primeras y cuatro ultimas capas, los modulos de proyeccion cross-attention, el vision encoder, el merger, los embeddings, las normas y el `lm_head`. El resultado es un repositorio de 11,9 GB que puede ejecutarse en una unica GPU de 24 GB de VRAM, lo que reduce de forma significativa la barrera de entrada para modelos multimodales de video.

Su relevancia actual radica en que ofrece una via practica de despliegue de un VLM de video en hardware consumer de gama alta (RTX 3090/4090 o equivalentes), con un perfil de cuantizacion validado por el propio autor y un rendimiento medido en benchmarks de comprension de documentos y video (DocVQA, VideoMME, MLVU, TimeLens, VSIBench).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language model con vision encoder, merger y modelo de lenguaje transformer con capas cross-attention (custom_code `moss_vl`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NF4 weight-only (bitsandbytes) con doble cuantizacion, W4A16, computo en BF16 |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (cuantizados NF4), con `config.json`, `generation_config.json` y `modeling_moss_vl.py` |

## Arquitectura y entrenamiento

MOSS-VL es un modelo vision-language que combina un codificador visual con un modelo de lenguaje mediante modulos de merger y proyecciones de cross-attention. El checkpoint cuantizado mantiene en BF16 el vision encoder, el merger, las proyecciones cross-attention, las cuatro primeras y cuatro ultimas capas del lenguaje, embeddings, normas y `lm_head`; las 240 capas lineales intermedias (capas 4-43) se almacenan en NF4 con doble cuantizacion y se ejecutan en BF16. La atencion usa FlashAttention 2 y la cache KV se mantiene en BF16 (esta variante no habilita HQQ KV8).

El modelo esta orientado a comprension de imagenes y de video, incluyendo video largo y streaming en tiempo real. La inferencia offline se realiza mediante los metodos `offline_image_generate` y `offline_video_generate` del codigo local del checkpoint, con parametros explicitos de resolucion (`shortest_edge`, `longest_edge`), `patch_size=16`, `merge_size=2`, `vision_chunked_length=64` y, para video, `video_fps=1.0` con un rango de 1 a 32 frames. No se dispone en la informacion proporcionada de datos sobre numero de tokens de entrenamiento, composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Comprension de imagenes: descripcion, respuesta a preguntas visuales y analisis de documentos (DocVQA).
- Comprension de video: analisis de video largo con extraccion de frames a 1 FPS y hasta 32 frames por inferencia.
- Interaccion en streaming en tiempo real, segun la descripcion de la familia MOSS-VL.
- Generacion de texto multimodal condicionada a imagen o video (`video-text-to-text`).
- Soporte multilingue limitado a ingles y chino.
- Procesamiento con resolucion configurable y chunking visual (`vision_chunked_length`) para manejar entradas de alta resolucion.
- No se documenta en la informacion disponible soporte de tool calling, function calling, modo thinking ni capacidades de audio.

## Casos de uso

- Analisis de documentos escaneados: el modelo obtiene 89,53 en DocVQA en su perfil NF4, por lo que es adecuado para extraccion de informacion de recibos, facturas y formularios en flujos de digitalizacion, ejecutandose en una unica GPU de 24 GB.
- Revision de video de vigilancia o grabaciones largas: con extraccion a 1 FPS y hasta 32 frames por consulta, permite resumir eventos y responder preguntas sobre secuencias de video sin infraestructura de gran escala.
- Accesibilidad y descripcion automatica de contenido audiovisual: generacion de descripciones de imagenes y videos para catalogos, plataformas educativas o archivos multimedia en ingles y chino.
- Moderacion de contenido visual: clasificacion y descripcion de imagenes y clips en pipelines de revision, aprovechando el bajo requisito de VRAM (12,5 GB en imagen, 16,7 GB en video) para despliegue en servidores de gama media.
- Asistentes de soporte tecnico con entrada visual: el modelo puede responder preguntas sobre capturas de pantalla o grabaciones de pantalla de usuarios, integrado en un backend con Transformers y FlashAttention 2.
- Analisis de video en tiempo real para aplicaciones interactivas: la familia MOSS-VL declara soporte de streaming en tiempo real, lo que permite escenarios de asistencia en directo sobre camaras o retransmisiones.
- Procesamiento por lotes de archivos multimedia en entornos con GPU consumer: el perfil NF4 validado en una RTX 4090 o similar facilita el despliegue en estaciones de trabajo locales para prototipado e investigacion.

## Benchmarks y rendimiento

Resultados publicados para el checkpoint NF4 (perfil offline):

| Benchmark | Resultado NF4 |
|---|---|
| DocVQA | 89,53 |
| VideoMME | 67,30 |
| MLVU_dev | 75,86 |
| TimeLens (subset 1) | 51,00 |
| TimeLens (subset 2) | 48,17 |
| TimeLens (subset 3) | 59,33 |
| VSIBench | 61,76 |

La model card indica que la evaluacion final compara el modelo BF16 original con los cuatro perfiles de cuantizacion publicados sobre sus suites correspondientes, pero no se incluyen en la informacion proporcionada los valores numericos del modelo BF16 ni de los otros perfiles.

## Requisitos de hardware

- VRAM validada: 12.494 MiB de pico en el test de imagen y 16.708 MiB en el test de video a 1 FPS con maximo de 32 frames.
- GPU recomendada: una unica GPU NVIDIA con 24 GB de VRAM es suficiente para el perfil validado (por ejemplo, RTX 3090, RTX 4090 o A10/L4 con 24 GB).
- Cabe en GPU consumer de gama alta con 24 GB; no se valida para GPUs con menos VRAM en la informacion disponible.
- Despliegue: via Transformers con `trust_remote_code=True`, `device_map="auto"`, `torch_dtype=torch.bfloat16`, `attn_implementation="flash_attention_2"` y bitsandbytes 0.49.2. Esta variante no es una release de SGLang.
- Entorno validado: Python 3.12.8, PyTorch 2.8.0 con CUDA 12.8, Transformers 4.57.1, Accelerate 1.12.0, FlashAttention 2.8.1, bitsandbytes 0.49.2; FFmpeg en `PATH` para decodificacion de video.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de modelos comparables (parametros, contexto, rendimiento o licencia de alternativas). No disponible.

## Limitaciones y advertencias

- Idiomas limitados a ingles y chino; no se declara soporte para castellano ni otros idiomas.
- Riesgo de alucinacion inherente a los modelos generativos multimodales; no se documentan tasas de error ni mecanismos de mitigacion en la informacion disponible.
- La cuantizacion NF4 introduce perdida de precision frente al modelo BF16 original; la model card no cuantifica la degradacion por benchmark en el texto proporcionado.
- El checkpoint requiere `trust_remote_code=True` y codigo local (`modeling_moss_vl.py`), lo que implica ejecutar codigo del autor y revisar su procedencia antes de usarlo en produccion.
- No se debe aplicar una segunda configuracion de cuantizacion en tiempo de ejecucion: el checkpoint ya lleva su configuracion bitsandbytes.
- Esta variante no habilita HQQ KV8 y no es una release de SGLang; la cache KV es BF16.
- La licencia Apache 2.0 permite uso comercial, pero deben respetarse las obligaciones de atribucion y aviso correspondientes.
- El recuento de parametros del repositorio no esta verificado y no debe usarse para inferir tamano de pesos ni VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/OpenMOSS-Team/MOSS-VL-Instruct-0708-NF4
- Modelo base BF16: https://huggingface.co/OpenMOSS-Team/MOSS-VL-Instruct-0708
- Model card en chino: https://huggingface.co/OpenMOSS-Team/MOSS-VL-Instruct-0708-NF4/blob/main/README_zh.md
- Informe tecnico: https://arxiv.org/pdf/2608.15045
- Repositorio de codigo: https://github.com/OpenMOSS/MOSS-VL
- Web de MOSS AI: https://www.moss-ai.com/models/moss-vl
- Documentacion de la API: https://platform.moss.cn/en/docs/scenarios/image-video-understanding
