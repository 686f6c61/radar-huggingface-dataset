# vaskes103/SeedVR2-cortiq

## Resumen
SeedVR2-cortiq es un repositorio de conversiones en formato CMF v2 de los modelos SeedVR2 (3B y 7B) de ByteDance Seed, orientados a restauracion de video y superresolucion en un solo paso. El autor, vaskes103, empaqueta los transformers NaDiT junto con el VAE 3D causal (ema_vae_fp16) en sendos contenedores `.cmf` monoliticos, ejecutables con `cortiq upscale` sin Python, sin PyTorch y sin ficheros separados de VAE y DiT.

La relevancia de esta publicacion reside en el formato: se trata de una conversion puramente estructural, sin cuantizacion, que preserva los bytes de dtype originales (F16 para los pesos del DiT y del VAE, BF16 para los dos embeddings de condicionamiento). Los contenedores resultantes son bit-exactos respecto a los checkpoints fp16 de Comfy-Org de los que se empaquetaron, lo que permite desplegar SeedVR2 en entornos ligeros con una unica dependencia.

El modelo resuelve el problema de la restauracion de imagen y video degradado mediante difusion destilada de un solo paso: el latent degradado se introduce con `t = 1000` y la red predice el latent restaurado directamente, con el prompt de restauracion incrustado en el checkpoint como embeddings BF16, de modo que no se ejecuta ningun codificador de texto en inferencia.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | NaDiT (window-attention Diffusion Transformer) multimodal con flujos separados de video y texto, VAE 3D causal |
| Parametros totales | Dos variantes: 7B (36 bloques mmdit_sr, vid_dim 3072) y 3B (32 bloques mmdit_sr, vid_dim 2560); total exacto no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de atencion 4x3x3; ventana 720p en alternancia plain/shifted) |
| Tipos de cuantizacion | No aplicada: codec `raw` (F16 y BF16 segun tensor). El empaquetador admite opcionalmente `q8` y `q4tp`, no usados aqui |
| Idiomas soportados | no disponibles (modelo de imagen/video, sin prompt textual en inferencia) |
| Licencia | Apache-2.0 |
| Formato de pesos | CMF v2 (`.cmf`), empaquetado desde safetensors fp16 de Comfy-Org |

## Arquitectura y entrenamiento
SeedVR2 es un modelo de restauracion de video basado en difusion de un solo paso. El DiT emplea bloques `mmdit_sr` que procesan por separado las corrientes de video y texto y aplican atencion de longitud variable sobre `[ventana de video ; texto]`, con patch `(1, 2, 2)`, 33 canales de entrada de video (latent con ruido mas mascara) y 16 canales de latent de salida. La variante 7B usa 36 bloques, `vid_dim` 3072, 24 cabezas de 128 dimensiones, MLP tanh-GELU con oculta de 12288, RoPE 3D (`rope3d`) sobre q/k y RMS norms por cabeza, sin modulacion en la salida. La variante 3B usa 32 bloques, `vid_dim` 2560, 20 cabezas de 128, MLP SwiGLU con oculta de 6912, bloques 0-9 con pesos separados `.vid`/`.txt` y bloques 10-31 compartiendo un unico `.all` (`mm_layers = 10`), ademas de `mmrope3d` con la longitud de texto como offset temporal y normalizacion/modulacion en la salida (`vid_out_ada`).

El VAE es un VAE 3D causal (`video_vae_v3`) con downsample espacial 8x, downsample temporal 4x, 16 canales latentes y factor de escala 0.9152; incluye codificador y decodificador. Con un solo fotograma, las convoluciones 3D causales colapsan a 2D. El modelo fue destilado y post-entrenado de forma adversarial para inferencia en un solo paso. No se proporcionan en la informacion disponible datos sobre numero de tokens, composicion del dataset ni procesos de RLHF o DPO.

## Capacidades
- Superresolucion de imagen y restauracion de video en un solo paso de difusion.
- Upscaling de imagen fija (pipeline `image-to-image`), con degradaciones resueltas por el VAE 3D causal.
- Restauracion de secuencias de video con modelado temporal explicito (downsample temporal 4x).
- Inferencia sin codificador de texto: el condicionamiento positivo y negativo esta incrustado como dos embeddings BF16.
- Atencion por ventanas alternando ventanas planas y desplazadas (720p window attention), adecuada para entradas de alta resolucion.
- Ejecucion en un unico contenedor `.cmf` mediante `cortiq upscale`, sin Python ni PyTorch.
- No se dispone de informacion sobre tool calling, uso de agentes, modo thinking, vision semantica, audio ni capacidades multilingues.

## Casos de uso
- Restauracion de archivo de video: aplicar el modelo 7B sobre material degradado (VHS, DVD, compresion agresiva) para generar una version limpia con un solo paso de difusion, reduciendo el coste frente a pipelines de muestreo iterativo.
- Superresolucion de fotografia en produccion: usar `cortiq upscale` con el contenedor 3B para ampliar imagenes en un entorno sin Python ni PyTorch, ideal para servidores con requisitos minimos de dependencias.
- Mejora de material de vigilancia: reconstruir fotogramas de camaras de baja calidad aprovechando el modelado temporal del VAE y la ventana de atencion espacial.
- Preprocesado para datasets de entrenamiento: aumentar la calidad de imagenes y clips antes de usarlos en tareas posteriores de vision, con contenedores bit-exactos que garantizan reproducibilidad.
- Restauracion de clips historicos o domésticos en local: el contenedor 3B de 6,79 GiB permite ejecutar el modelo en equipos con GPU de consumo, sin dependencias de PyTorch.
- Integracion en un pipeline multimedia ligero: embeber `cortiq upscale` en un servicio de procesado de medios donde no se quiere mantener un stack completo de difusion en Python.
- Restauracion selectiva por lotes: alternar entre el contenedor 3B (mas rapido, menor huella) y el 7B (mayor capacidad) segun la calidad de la fuente y el presupuesto de computo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita. Los tamanos en disco son 15,82 GiB para el contenedor 7B + VAE y 6,79 GiB para el 3B + VAE, sin cuantizacion (pesos F16 y embeddings BF16); la VRAM necesaria sera igual o superior a esa huella mas los tensores de activacion, que no se han publicado.
- GPU recomendadas: no disponibles en la informacion. Por el tamano de los contenedores, el 3B (6,79 GiB) es compatible con GPUs de consumo con al menos 8 GiB de VRAM si la activacion no eleva el pico; el 7B (15,82 GiB) requeriria GPU de 16-24 GiB o superior, sin datos confirmados por el autor.
- Cabe en GPU de consumo: probablemente el 3B en GPUs de 8-12 GiB; el 7B en GPUs de 24 GiB; sin confirmacion del autor.
- Opciones de despliegue: `cortiq upscale` (cliente nativo del formato CMF v2), sin Python, PyTorch ni ficheros separados de VAE y DiT.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|
| SeedVR2-cortiq 7B | 7B (DiT) + VAE | Difusion one-step, CMF v2, sin cuantizar | Apache-2.0 | Repositorio HF (41 descargas) |
| SeedVR2-cortiq 3B | 3B (DiT) + VAE | Difusion one-step, CMF v2, sin cuantizar | Apache-2.0 | Repositorio HF (41 descargas) |
| SeedVR2-7B (ByteDance Seed) | 7B (DiT) + VAE | Difusion one-step, safetensors originales | Apache-2.0 | HF oficial |
| SeedVR2-3B (ByteDance Seed) | 3B (DiT) + VAE | Difusion one-step, safetensors originales; variante `seedvr2_3b_fp16` | Apache-2.0 | HF oficial |
| Comfy-Org/SeedVR2 | 3B y 7B | Checkpoints fp16 single-file en safetensors | Apache-2.0 | HF de Comfy-Org |

Datos de rendimiento comparado: no disponibles. La diferencia entre esta publicacion y los originales es el formato de empaquetado (CMF v2 frente a safetensors) y que el 7B `sharp` y las variantes cuantizadas del upstream no estan incluidas.

## Limitaciones y advertencias
- Modelo de restauracion de imagen/video, no de generacion de texto: no acepta prompts textuales en inferencia (el condicionamiento esta incrustado en el checkpoint).
- Sin cuantizacion aplicada: los contenedores son grandes (6,79 y 15,82 GiB), lo que limita su despliegue en equipos con poca VRAM.
- El 7B `sharp` y las variantes cuantizadas del upstream no estan en este repositorio; solo el 3B `seedvr2_3b_fp16` ("new", mas nitido que el antiguo 3B segun Comfy-Org).
- Riesgo de alucinacion de detalle en la restauracion: al ser un modelo generativo de difusion, puede reconstruir texturas y rasgos no presentes en la fuente original; conviene validar resultados en usos forenses o documentales.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el repositorio no ofrece garantia de exactitud de la conversion mas alla de la coincidencia de sha256 declarada por el autor.
- Distribucion escasa (41 descargas, 0 likes) y repo creado el 2026-12-26: poca validacion de la comunidad; conviene probar en produccion antes de adoptarlo.
- Requiere el cliente `cortiq` de la rama `seedvr2-pack` del proyecto `infosave2007/cmf` para ejecutar los contenedores, lo que anade dependencia de una herramienta especifica.
- No se han publicado requisitos de VRAM ni valores de latencia; las estimaciones de hardware son orientativas y no confirmadas.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/vaskes103/SeedVR2-cortiq
- Modelo base 3B: https://huggingface.co/ByteDance-Seed/SeedVR2-3B
- Modelo base 7B: https://huggingface.co/ByteDance-Seed/SeedVR2-7B
- Paper: https://arxiv.org/abs/2506.05301
- Repackaging en safetensors: https://huggingface.co/Comfy-Org/SeedVR2
- Herramientas de conversion de Comfy-Org: https://github.com/Comfy-Org/comfy-model-tools
- Proyecto CMF: https://github.com/infosave2007/cmf
- Issue upstream: https://github.com/infosave2007/cmf/issues/317
- Pull request upstream: https://github.com/infosave2007/cmf/pull/318
