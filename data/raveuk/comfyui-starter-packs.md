# rAVEUK/ComfyUI-Starter-Packs

## Resumen

ComfyUI-Starter-Packs no es un modelo de IA propiamente dicho, sino un repositorio agregador ("vault") publicado por el usuario rAVEUK en Hugging Face que recopila un conjunto curado de pesos, checkpoints, LoRAs, VAEs, codificadores de texto y modelos auxiliares pensados para su uso dentro de ComfyUI. El paquete reúne material de varias familias generativas de imagen y vídeo: Flux.1 (dev, schnell, krea, kontext, canny, depth, fill), SDXL (base 1.0, variantes Hyper3d, inpainting y ControlNets de xinsir), Wan 2.2 (T2V 14B en versiones high noise y low noise) y utilidades de postproceso como GFPGAN, CodeFormer, SAM, YOLOv8 y upscalers tipo RealESRGAN o 4x-UltraSharp.

El problema que resuelve es logístico: un usuario que instala ComfyUI se enfrenta a decenas de descargas dispersas (UNet, CLIP, VAE, LoRAs, ControlNets, detectores de cara, samplers auxiliares) con nombres y ubicaciones de directorio concretos. Este repositorio empaqueta todo eso con una estructura de carpetas ya organizada, de modo que el usuario pueda poblar su instalación de ComfyUI sin tener que buscar cada componente por separado. El repositorio incluye versiones en safetensors, fp8, GGUF (Q3, Q4, Q5, Q6) y Nunchaku (int4/fp4), lo que permite elegir el equilibrio entre calidad y consumo de VRAM.

Es relevante ahora porque el ecosistema ComfyUI ha crecido hasta convertirse en el estándar de facto para flujos de difusión modulares, y la fricción de aprovisionamiento es uno de los principales obstáculos para nuevos usuarios. El tamaño del repositorio (582,1 GB) y su volumen de descargas (395 en el momento de la consulta) reflejan el interés, aunque también la naturaleza pesada del paquete. No se trata de un modelo entrenado por el autor, sino de una distribución de pesos de terceros, por lo que las licencias individuales de cada componente deben respetarse por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Agregado heterogeneo: difusion (Flux.1, SDXL, Wan 2.2), detectores YOLOv8, SAM, restauradores GFPGAN/CodeFormer, upscalers ESRGAN |
| Parametros totales | 4.762.310.656 (dato del safetensors principal; el repo completo contiene muchos mas pesos distribuidos en subcarpetas) |
| Parametros activos | no disponible (no es un modelo MoE unico) |
| Longitud de contexto | no disponible (no aplica a modelos de difusion) |
| Tipos de cuantizacion | fp16, fp8 (e4m3fn scaled), GGUF Q3_K_S/M, Q4_0, Q4_K_M, Q5_K_S/M, Q6_K, Nunchaku int4/fp4 (SVDQuant r32) |
| Idiomas soportados | en (prompts en ingles; los codificadores T5/CLIP y umT5 son multilingues en origen, pero la model card solo declara en) |
| Licencia | other (cada componente conserva su licencia original: Flux.1 dev no comercial, schnell Apache 2.0, SDXL CreativeML OpenRAIL-M, Wan 2.2 con su propia licencia, etc.) |
| Formato de pesos | safetensors, GGUF, .pth, .pt |

## Arquitectura y entrenamiento

El repositorio no entrena ningun modelo: agrega pesos ya entrenados por terceros. La pieza central es Flux.1 en sus variantes dev, schnell, krea, kontext, canny, depth y fill, un transformer de difusion con atencion conjunta texto-imagen y codificadores CLIP-L y T5-XXL. Se incluyen tanto los UNet completos en safetensors como versiones fp8 y GGUF cuantizadas, ademas de variantes Nunchaku (SVDQuant int4/fp4) para inferencia de baja VRAM. Para SDXL se incluyen checkpoints base 1.0, variantes Hyper3d y sdxl-6-real-dream, junto con ControlNets de xinsir para canny, depth y openpose. Para video se incluye Wan 2.2 T2V A14B en dos etapas (high noise y low noise) con LoRAs Lightning de 4 pasos que reducen el numero de pasos de muestreo.

El resto del contenido son utilidades de postproceso y preproceso: GFPGAN v1.4 y CodeFormer para restauracion facial, SAM ViT-B para segmentacion, detectores YOLOv8m (caras) e YOLOv8s (manos) para ADetailer, y upscalers 4x-UltraSharp y RealESRGAN_x2plus. Tambien se incluyen codificadores de texto (clip_l, t5xxl fp16/fp8/GGUF, umt5_xxl fp16/fp8/GGUF) y VAEs (ae.safetensors para Flux, sdxl_vae, wan_2.1_vae). No hay informacion sobre datasets, tokens de entrenamiento ni procesos de RLHF/DPO porque el autor no entrena ningun componente.

## Capacidades

- Generacion de imagen texto-a-imagen con Flux.1 dev, schnell, krea y SDXL base.
- Edicion de imagen por instrucciones con Flux.1 Kontext.
- Inpainting y outpainting con Flux.1 Fill y checkpoints SDXL de inpainting.
- Control estructural mediante ControlNet: canny, depth y openpose en SDXL; canny y depth en Flux.1.
- Estilizado y control de identidad con LoRAs (navi_flux, Flux_Krea_Schnell) y PuLID para Flux.
- Generacion de video texto-a-video con Wan 2.2 T2V 14B (high noise + low noise) y LoRAs Lightning de 4 pasos.
- Restauracion y mejora facial con GFPGAN y CodeFormer.
- Segmentacion con SAM ViT-B y deteccion de caras/manos con YOLOv8 para ADetailer.
- Upscaling con 4x-UltraSharp y RealESRGAN_x2plus.
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto: es un paquete de modelos generativos visuales.

## Casos de uso

- Instalacion rapida de ComfyUI: copiar la estructura de carpetas directamente en el directorio `models/` de ComfyUI para tener un entorno funcional sin descargas dispersas.
- Generacion de imagenes de producto: usar Flux.1 dev o krea con prompts detallados y LoRAs de estilo para producir variaciones consistentes de un mismo articulo.
- Edicion guiada por texto: Flux.1 Kontext permite modificar una imagen existente (cambiar fondo, ropa, iluminacion) manteniendo la composicion original.
- Inpainting de objetos: Flux.1 Fill o los checkpoints SDXL de inpainting permiten eliminar o sustituir elementos concretos de una fotografia.
- Control estructural en ilustracion: ControlNets canny/depth/openpose de SDXL o Flux permiten trasladar un boceto o una pose a una imagen final.
- Generacion de video corto: Wan 2.2 T2V 14B con LoRAs Lightning de 4 pasos permite crear clips de pocos segundos en GPUs de gama alta.
- Restauracion de retratos: GFPGAN y CodeFormer combinados con ADetailer (YOLOv8m de caras) reparan rostros en imagenes antiguas o de baja resolucion.
- Upscaling de material grafico: 4x-UltraSharp y RealESRGAN_x2plus para reescalar ilustraciones o fotos antes de impresion o publicacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas FID, CLIP score, MMLU ni comparativas cuantitativas; se limita a listar el contenido del repositorio.

## Requisitos de hardware

- VRAM estimada: variable segun el componente. Flux.1 dev en fp16 requiere aproximadamente 24 GB; en fp8 unos 12-16 GB; en GGUF Q4 alrededor de 8-10 GB; en Nunchaku int4/fp4 puede bajar a 6-8 GB. SDXL base funciona en 8-10 GB en fp16. Wan 2.2 T2V 14B exige 24 GB o mas en fp16 y en torno a 12-16 GB en fp8 o GGUF Q4.
- GPU recomendadas: A100 80 GB o H100 para Wan 2.2 14B en fp16 sin cuantizar; RTX 4090 24 GB para Flux.1 dev fp16 y Wan 2.2 en fp8; RTX 3090 24 GB equivalente; RTX 4080 16 GB o 4070 Ti 16 GB para Flux.1 fp8 y SDXL; RTX 3060 12 GB para Flux.1 GGUF Q4 y SDXL.
- Cabe en GPU de consumo: si, con cuantizaciones GGUF o Nunchaku. Flux.1 GGUF Q3/Q4 y SDXL caben en 8-12 GB. Wan 2.2 14B requiere al menos 12 GB en cuantizacion agresiva, con riesgo de calidad.
- Opciones de despliegue: ComfyUI (nativo, es el destino del paquete), ademas de Diffusers, InvokeAI, Forge, Automatic1111 para los componentes compatibles, y llama.cpp solo para los codificadores de texto GGUF (no para los UNet de difusion, que usan sus propios runners GGUF en ComfyUI).
- Latencia y throughput: no disponible en la informacion proporcionada. Depende del componente, la GPU y los pasos de muestreo; las LoRAs Lightning de Wan 2.2 reducen a 4 pasos el muestreo del video.

## Comparativa con modelos similares

| Repositorio | Contenido | Tamano | Licencia | Enfoque |
|---|---|---|---|---|
| rAVEUK/ComfyUI-Starter-Packs | Flux.1, SDXL, Wan 2.2, utilidades | 582,1 GB | other (mixta) | Paquete todo-en-uno para ComfyUI |
| Flux.1 dev oficial (black-forest-labs) | Modelo unico | ~23 GB fp16 | no comercial | Modelo base de difusion |
| SDXL base 1.0 oficial (stabilityai) | Modelo unico | ~6,9 GB | CreativeML OpenRAIL-M | Modelo base de difusion |
| Wan 2.2 T2V oficial (Wan-AI) | Modelo unico 14B | ~28 GB fp16 | licencia Wan | Modelo base de video |

La comparativa directa no es limpia porque ComfyUI-Starter-Packs agrega modelos de categorias distintas; frente a los repositorios oficiales, la ventaja es la curacion y la estructura de carpetas, y la desventaja es el tamano del repo y la mezcla de licencias.

## Limitaciones y advertencias

- No es un modelo entrenado por el autor: los pesos pertenecen a terceros y cada uno conserva su licencia original. Flux.1 dev es de uso no comercial; Flux.1 schnell es Apache 2.0; SDXL usa CreativeML OpenRAIL-M; Wan 2.2 tiene su propia licencia. Verificar cada componente antes de uso comercial.
- El tamano del repositorio (582,1 GB) hace inviable la descarga completa en muchos entornos; conviene descargar solo las subcarpetas necesarias.
- La model card solo declara ingles como idioma; aunque los codificadores T5/umT5 son multilingues, no hay garantia de calidad en prompts en castellano.
- Riesgo de alucinacion visual: los modelos de difusion pueden generar texturas, textos o anatomias incorrectas, especialmente en Flux.1 con prompts ambiguos.
- Sesgos conocidos: los modelos de difusion heredan sesgos de sus datasets de entrenamiento (representacion demografica, estereotipos de genero y profesion); no se documentan mitigaciones en la model card.
- El autor advierte en la propia model card que sospecha de trafico automatizado ("download bot farm") y pide interaccion; esto no afecta tecnicamente al contenido pero si a la fiabilidad de las metricas de popularidad.
- No hay garantia de actualizacion ni de integridad de los pesos: el repositorio se creo y actualizo el mismo dia (2026-11-30) y no hay historial de versiones.
- Algunos componentes (Nunchaku, GGUF de UNet) requieren nodos o runners especificos de ComfyUI; no funcionan en todos los frontends.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/rAVEUK/ComfyUI-Starter-Packs
- Video tutorial del autor: https://youtu.be/mht9Bg6lCL8
- Workflows Flux en Patreon (gratis): https://www.patreon.com/posts/flux-level-1-and-131945103
- Flux.1 oficial: https://huggingface.co/black-forest-labs/FLUX.1-dev
- SDXL oficial: https://huggingface.co/stabilityai/stable-diffusion-xl-base-1.0
- Wan 2.2 oficial: https://huggingface.co/Wan-AI
- ComfyUI: https://github.com/comfyanonymous/ComfyUI
