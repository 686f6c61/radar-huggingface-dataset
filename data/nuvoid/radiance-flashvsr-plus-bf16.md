# nuvoid/radiance-flashvsr-plus-bf16

## Resumen

`nuvoid/radiance-flashvsr-plus-bf16` es un contenedor `.rad` (formato RAD2) del modelo FlashVSR+ en su variante turbo, un sistema de superresolucion de video en streaming en un solo paso. El modelo original procede de `ruchangyao/FlashVSR_plus` (checkpoints `turbo/dit.safetensors`, `turbo/lq_proj_in.safetensors` y `TCDecoder.ckpt`) junto con el tensor de prompt fijo `posi_prompt.pth` del repositorio `OpenImagingLab/FlashVSR_Plus`. Esta publicacion no entrena ni modifica el modelo: empaqueta los pesos en un unico archivo RAD2 listo para servir en el motor Radiance 2.10.0 o posterior.

El interes practico de esta ficha es que ofrece una via de despliegue reproducible (receta `flashvsr-plus-bf16.recipe`, hash sha256 verificado, conversion trazable a commits concretos) para un modelo de restauracion de video que, de otro modo, requeriria ensamblar manualmente varios checkpoints y un tensor de prompt. El contenedor ocupa 3,27 GiB (3.511.418.880 bytes) con 853 pesos en BF16 sin cuantizacion adicional, y expone las capacidades `image_upscale` y `video_upscale` a traves de la API HTTP de Radiance.

No hay informacion publicada sobre el numero de parametros, la longitud de contexto (no aplica en sentido estricto a un modelo de restauracion) ni los idiomas soportados, ya que la tarea es de procesamiento de imagen y video, no de generacion de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `flashvsr` (difusion en un paso con decoder temporal `TCDecoder`, segun los checkpoints de origen) |
| Parametros totales | no disponible (el contenedor declara 853 pesos, sin recuento de parametros) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de restauracion de video; ventana de 16 fotogramas por bloque en streaming) |
| Tipos de cuantizacion | BF16 sin cuantizacion adicional (la receta convierte todo a bf16; error maximo de cuantizacion 1,959e-03) |
| Idiomas soportados | no disponible (modelo de vision, no de texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | RAD2 (`.rad`), contenedor propio del motor Radiance; los pesos originales de origen estan en safetensors y `.ckpt` |

## Arquitectura y entrenamiento

El modelo subyacente es FlashVSR+ en variante turbo, descrito por el autor como superresolucion de video en streaming en un solo paso. El contenedor incluye los pesos del DiT (`turbo/dit.safetensors`), la proyeccion de entrada de baja calidad (`turbo/lq_proj_in.safetensors`) y el decoder temporal (`TCDecoder.ckpt`), mas un tensor de prompt fijo (`posi_prompt.pth`) tomado del repositorio oficial. La conversion a RAD2 se realizo con `rad-convert` de Radiance 2.10.0 aplicando la receta `flashvsr-plus-bf16.recipe`, cuya unica regla es convertir todos los tensores a bf16. El contenedor declara el parametro `flashvsr.tile_side=1024`.

El funcionamiento en inferencia es por ventanas: un clip enviado a `POST /v1/videos` se procesa en bloques consecutivos de 16 fotogramas, con la cache de atencion y el estado del decoder trasladandose de una ventana a la siguiente para que las uniones no necesiten fundidos cruzados. Los fotogramas se rellenan hasta multiplos de 128 repitiendo sus bordes y se recortan despues, con un limite de 1024 pixeles por lado (`flashvsr.tile_side`). Una imagen enviada a `POST /v1/images/edits` se trata como un clip de un solo fotograma, procesado por mosaicos. No se dispone de datos sobre el dataset de entrenamiento, el numero de tokens o si hubo tecnicas de alineacion como RLHF o DPO; la model card no los menciona.

## Capacidades

- Superresolucion de video en streaming: procesa clips en ventanas de 16 fotogramas con continuidad de estado entre ventanas.
- Superresolucion de imagen: trata cada imagen como un clip de un fotograma, por mosaicos.
- Capacidades declaradas por el motor: `image_upscale` y `video_upscale`.
- Escalado configurable en la peticion (el ejemplo de la model card usa `scale=2`).
- Procesamiento por mosaicos con tamano maximo de 1024 pixeles por lado y relleno a multiplos de 128.
- No soporta generacion de texto, tool calling, agentes ni capacidades multilingues: es un modelo de restauracion visual.

## Casos de uso

- Restauracion de archivo audiovisual: digitalizacion de material antiguo o de baja resolucion donde se necesita aumentar la resolucion fotograma a fotograma sin artefactos de parpadeo, gracias a la continuidad de cache de atencion entre ventanas de 16 fotogramas.
- Mejora de video para plataformas de streaming: subida de resolucion de contenido 480p o 720p a 1080p o 4K en pipelines de transcodificacion, usando `POST /v1/videos` con escalado configurable.
- Limpieza de grabaciones de vigilancia: recuperacion de detalle en metraje de camaras de baja calidad, donde el procesamiento por mosaicos de hasta 1024 pixeles permite manejar fotogramas grandes sin agotar memoria.
- Preparacion de datasets de vision por computador: aumento de resolucion de conjuntos de imagenes etiquetadas antes de entrenar detectores o segmentadores, usando `POST /v1/images/edits` con `scale=2`.
- Restauracion de fotografia y material grafico: mejora de imagenes sueltas tratadas como clips de un fotograma, adecuada para catalogos, prensa o archivo documental.
- Postproduccion de video generado: refinado de salidas de modelos de generacion de video que presentan baja resolucion o suavidad excesiva, aprovechando el modo de un solo paso que evita iteraciones de difusion.
- Prototipado de pipelines de mejora visual: despliegue en un unico contenedor RAD2 con `tp: 1` y prioridad configurable en `fleet.yaml`, util para equipos que quieren evaluar restauracion de video sin ensamblar manualmente los checkpoints de origen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta el error maximo de cuantizacion de la conversion a bf16 (1,959e-03, segun el informe top-20) y el hash sha256 del contenedor.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El contenedor pesa 3,27 GiB en BF16, por lo que la carga de pesos requiere al menos ese espacio mas el estado de activaciones; el procesamiento por mosaicos de hasta 1024 pixeles por lado limita el pico de memoria.
- GPU recomendadas: no disponible. El autor no especifica GPU objetivo ni minimos.
- Cabe en GPU de consumo: no confirmado; el tamano de pesos (3,27 GiB) es compatible con tarjetas de 8-12 GB, pero no hay pruebas publicadas.
- Opciones de despliegue: exclusivamente el motor Radiance 2.10.0 o posterior, con el archivo `.rad` montado y una entrada en `fleet.yaml` (`model`, `priority: 50`, `tp: 1`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput estimados: no disponible. La model card advierte que el contenedor no se probo en carga sobre una flota en el momento de la publicacion.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos alternativos de superresolucion de video en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nuvoid/radiance-flashvsr-plus-bf16 | no disponible | no aplica (ventana de 16 fotogramas) | no disponible | Apache-2.0 | contenedor RAD2 para Radiance 2.10.0+ |
| ruchangyao/FlashVSR_plus | no disponible | no disponible | no disponible | Apache-2.0 | checkpoints safetensors y ckpt |
| OpenImagingLab/FlashVSR_Plus | no disponible | no disponible | no disponible | Apache-2.0 | repositorio de codigo y prompt tensor |

## Limitaciones y advertencias

- El contenedor no se ha probado en carga sobre una flota en el momento de la publicacion; el propio autor recomienda verificar antes de usarlo en produccion.
- Dependencia estricta del motor Radiance 2.10.0 o posterior y del formato RAD2; no es portable a otros runners sin reconversion.
- La cuantizacion es BF16 sin compresion adicional, por lo que el contenedor ocupa 3,27 GiB y no se beneficia de tecnicas de cuantizacion de 4 u 8 bits.
- El procesamiento por ventanas de 16 fotogramas y por mosaicos de hasta 1024 pixeles por lado impone limites practicos en resolucion de salida y en longitud de clip.
- No hay informacion sobre sesgos, comportamiento en dominios visuales concretos (rostros, texto en imagen, escenas nocturnas) ni sobre artefactos de alucinacion visual.
- La licencia Apache-2.0 permite uso comercial, pero la atribucion a los checkpoints originales y al tensor de prompt debe mantenerse.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin senales de validacion por parte de la comunidad.

## Enlaces

- Contenedor en Hugging Face: https://huggingface.co/nuvoid/radiance-flashvsr-plus-bf16
- Checkpoints originales: https://huggingface.co/ruchangyao/FlashVSR_plus
- Repositorio de codigo original: https://github.com/OpenImagingLab/FlashVSR_Plus
- Motor Radiance: `stilldeadcode/radiance:2.10.0` (referenciado en la model card, sin URL directa en la informacion disponible)
