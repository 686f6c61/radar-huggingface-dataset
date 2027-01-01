# Shio-Koube/moss-image-danbooru-512

## Resumen

MOSS-Image 5B Danbooru2026 512px (paso 19.417) es un ajuste fino de un modelo de generacion texto-a-imagen orientado a ilustracion anime, desarrollado por Shio-Koube sobre el modelo base `OpenMOSS-Team/MOSS-Image-Base`. El repositorio se publica con la libreria diffusers y pesos safetensors, y se corresponde con un entrenamiento continuo sobre el corpus `nyanko-devs/danbooru2026` combinado con captions en lenguaje natural del dataset `Shio-Koube/animetimm-Danbooru-VLM`.

El modelo esta disenado para generar imagenes de estilo anime a resoluciones variables entorno a 512 px, con soporte de bandas de aspect ratio (por ejemplo 512x512, 448x576, 640x384), y se entrena con una mezcla de prompts basados en tags y en lenguaje natural puro o hibrido. Es relevante para la comunidad porque documenta de forma detallada la configuracion de entrenamiento (optimizador muon_adamw, fp8, EMA, Zero-2) y publica checkpoints resumibles, lo que facilita reproducir o continuar el ajuste.

A diferencia de las fichas de modelos de lenguaje, esta publicacion no proporciona informacion sobre idiomas, numero de parametros exacto, contexto o benchmarks: el autor solo expone tag `moss-image`, nombre "5B" en el titulo de la model card y un volcado del estado del entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion text-to-image (segun tag `moss-image` y pipeline `text-to-image`; detalles internos no disponibles) |
| Parametros totales | No disponible (la model card indica "5B" en el titulo, sin confirmacion tecnica en los metadatos) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No aplica (modelo de generacion de imagen; `max_txt_len` de entrenamiento = 256 tokens) |
| Tipos de cuantizacion | No disponible (el entrenamiento usa fp8 y fp16 para el VAE, no es una guia de cuantizacion de inferencia) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria diffusers) |
| Tamano del repositorio | 61,0 GB |
| Estado sincronizado | Step 19.417 (subida automatica cada 2h; EMA + backup resumible) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base mas alla del tag `moss-image` y el pipeline `text-to-image`. Lo que si se detalla es la configuracion de entrenamiento: resolución base 512 px con `bucket_step=64`, resoluciones entre `min_dim=320` y `max_dim=768`, `max_ar=2.0`, `vae_batch_size=14`, `max_txt_len=256`, y probabilidades de prompt mixto (`nl_hybrid_prob=0.5`, `nl_pure_prob=0.35`, `nl_long_prob=0.7`, `tag_dropout=0.1`, `cfg_drop_prob=0.1`). El modo de ruido es `moss_stage3` con parametros `moss_mu=-1.09`, `moss_s=0.95`, `moss_cutoff=0.95`, `moss_uniform=0.01`.

Se ha entrenado sobre el dataset `nyanko-devs/danbooru2026` con captions en lenguaje natural provenientes de `Shio-Koube/animetimm-Danbooru-VLM`. El estado reporta 9.645.264 imagenes vistas y una distribucion de buckets: 512x512 (197.848), 448x576 (703.682), 576x448 (186.704), 384x640 (199.542), 640x384 (56.994), 384x704 (80.780) y 704x384 (56.210). El optimizador es `muon_adamw` con `lr=5e-5`, `muon_momentum=0.95`, `muon_ns_steps=5`, `weight_decay=0.01`, `warmup_steps=500`, `lr_schedule=constant`, `max_grad_norm=1.0`, Zero-stage 2, EMA con `ema_decay=0.9999` y `ema_warmup=true`, y entrenamiento en fp8 con `fp8_te`, `packed_te`, `swiz_fp8` y `async_overlap`. No se indica en la informacion disponible si hay etapas de RLHF o DPO, ni se proporciona informacion sobre innovaciones adicionales como atencion lineal o decodificacion especulativa.

## Capacidades

- Generacion de imagenes texto-a-imagen en estilo anime, con soporte de tags y prompts en lenguaje natural.
- Generacion en multiples resoluciones dentro de la ventana de buckets (320 a 768 px por lado, `max_ar=2.0`).
- Soporte de prompts en ingles tipo Danbooru (tags) y prompts en lenguaje natural, incluidos prompts hibridos y largos segun las probabilidades de entrenamiento.
- No se documentan capacidades de edicion, inpainting, controlnet ni vision.
- No se documentan capacidades de tool calling, function calling ni razonamiento multi-paso, porque no aplican a este tipo de modelo.
- No hay informacion sobre capacidad multilingue mas alla de los prompts usados en entrenamiento.

## Casos de uso

- Generacion de ilustraciones anime para proyectos independientes: el modelo puede producir imagenes 512x512 o en aspect ratio cercanos (448x576, 640x384) a partir de prompts de tags o lenguaje natural, adecuado para prototipado rapido de portadas, sprites o arte conceptual.
- Prototipado de prompts en pipelines de produccion creativa: al soportar prompts con `nl_hybrid`, permite probar mezclas de tags y texto natural antes de invertir en modelos mayores o en procesos de retoque.
- Enriquecimiento de datasets sinteticos: util para generar fondos o ilustraciones de estilo anime a partir de descripciones, aprovechando la distribucion de aspect ratios del entrenamiento (por ejemplo 448x576 y 640x384).
- Investigacion en ajuste fino de modelos de difusion: el repositorio expone un estado completo y resumible (`bucket_counts`, `args`, EMA), lo que facilita continuar o reproducir el entrenamiento en entornos con infraestructura de 61 GB de almacenamiento y GPU con soporte fp8.
- Experimentacion con captions en lenguaje natural para danbooru: dado que se entreno con `animetimm-Danbooru-VLM`, es adecuado para estudiar como la mezcla de prompts NL y de tags influye en la calidad de generacion.
- Evaluacion comparativa de tecnicas de optimizacion (muon, EMA, fp8): el detalle de configuracion permite servir de referencia para diseno de recetas de entrenamiento similares, siempre que se disponga de la misma base de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en el repositorio. El tamano del repo (61,0 GB) corresponde al conjunto de pesos, checkpoints y estado resumible, no a una unica carga en memoria.
- GPU recomendadas: no disponible. El entrenamiento usa fp8 y Triton/compile VAE, lo que sugiere GPUs con soporte fp8 (por ejemplo H100 o L40S), pero no se especifica la GPU de entrenamiento.
- Cabe en consumer GPU: no disponible. Un modelo titulado "5B" con fp16 requeriria en torno a 10-12 GB solo de pesos, mas activaciones y VAE; no se confirma el dato.
- Opciones de despliegue: pipeline `text-to-image` de diffusers, tal como indican los tags y la libreria declarada. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en el contexto proporcionado.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Shio-Koube/moss-image-danbooru-512 | No disponible | No disponible | No disponible | Apache 2.0 | HF Hub, 0 descargas |
| OpenMOSS-Team/MOSS-Image-Base | No disponible | No disponible | No disponible | No disponible | Referenciado como base |
| Modelos adicionales de generacion anime | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Los metadatos no indican el numero real de parametros ni la arquitectura exacta del modelo base; el "5B" solo aparece en el titulo de la model card, por lo que conviene verificarlo antes de estimar requisitos.
- No hay informacion de sesgos, y el entrenamiento sobre un corpus danbooru (tags anotados por usuarios) puede heredar sesgos presentes en dichas anotaciones.
- Riesgo de alucinacion y artefactos esperable en modelos de difusion, aunque no se aportan datos especificos de eval.
- La model card indica que las subidas automaticas se hacen cada 2 horas y que existen checkpoints resumibles en un bucket HF; esto implica que los pesos pueden cambiar sin versionado semantico explicito entre subidas.
- Licencia Apache 2.0 declarada en la modelo card y en los metadatos, lo que permite uso comercial sin restricciones adicionales declaradas; aun asi, conviene revisar posibles restricciones de uso derivadas del dataset `danbooru2026` y del modelo base.
- No hay informacion sobre idiomas ni sobre soporte para prompts fuera del ingles (los tags de Danbooru y las captions suelen estar en ingles).
- El estado de entrenamiento detalla 100.000 pasos planificados; el paso sincronizado (19.417) es parcial, lo que puede afectar la calidad comparado con un ajuste final.

## Enlaces

- Hugging Face: https://huggingface.co/Shio-Koube/moss-image-danbooru-512
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base
- Dataset: https://huggingface.co/datasets/nyanko-devs/danbooru2026
- Dataset NL captions: https://huggingface.co/datasets/Shio-Koube/animetimm-Danbooru-VLM
- Bucket de checkpoints: `hf://buckets/Shio-Koube/moss-image-danbooru-512`
- Otros enlaces relevantes: no disponibles
