# nuvoid/radiance-kandinsky-6-vsr-2.0-bf16

## Resumen

`nuvoid/radiance-kandinsky-6-vsr-2.0-bf16` es una conversión al contenedor RAD2 del motor Radiance del modelo `kandinskylab/Kandinsky-6.0-VSR-2.0-distilled2steps-Diffusers`, un sistema de superresolución y restauración de vídeo e imagen desarrollado por Kandinsky Lab y publicado bajo licencia MIT. El modelo original está destilado para funcionar en dos pasos de difusión, lo que reduce drásticamente el coste de inferencia frente a pipelines de difusión clásicos de decenas de pasos.

Esta ficha corresponde a un artefacto de empaquetado, no a un modelo nuevo: el repositorio contiene un único fichero `.rad` de 5,54 GiB (5.949.657.088 bytes) con 681 pesos en BF16, arquitectura `kandinsky6sr`, convertido con la receta `kandinsky-6-vsr-bf16.recipe` de Radiance 2.10.0. El interés práctico es que permite servir el modelo en el motor Radiance mediante endpoints HTTP (`/v1/images/edits` y `/v1/videos`) sin depender directamente de Diffusers.

El modelo resuelve tareas de escalado y restauración de imagen y vídeo (capabilities `image_upscale` y `video_upscale`), con restricciones de tamaño impuestas por el motor: lados en píxeles múltiplos de 128, `restoration.tile_side` de 512 y `restoration.clip_frames` de 9. No hay información sobre parámetros totales, contexto ni idiomas porque no son aplicables a un modelo de restauración visual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `kandinsky6sr` (modelo de difusión destilado a 2 pasos, con transformer, tablas de modulación precalculadas y K-VAE; decodificación NABLA por tiles) |
| Parametros totales | no disponible (el contenedor declara 681 tensores de pesos) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen y vídeo) |
| Tipos de cuantizacion | BF16 (sin cuantización adicional; ganancias q/k norm y sesgos PiFlow en f32) |
| Idiomas soportados | no aplica / no disponible |
| Licencia | MIT |
| Formato de pesos | RAD2 (`.rad`), contenedor del motor Radiance |

Datos adicionales del artefacto:

| Parametro | Valor |
|---|---|
| Tamano del fichero | 5,54 GiB (5.949.657.088 bytes) |
| SHA-256 | `8352da870197d729035ccd40170134c90c933f64738ff49a25d16b8392b47a10` |
| Repo en Hugging Face | 5,9 GB |
| Motor requerido | Radiance 2.10.0 o superior |
| Error máximo de cuantización | 2,360e-03 (informe top-20, redondeo BF16) |
| Commit de origen | `8e0e442f31ddb946d5249da15f4d4ab1eff3bbb4` |

## Arquitectura y entrenamiento

El modelo subyacente es un pipeline de difusión para superresolución de vídeo e imagen, destilado a dos pasos (`distilled2steps`). La conversión a RAD2 castea a BF16 el transformer, sus tablas de modulación precalculadas y el K-VAE, y mantiene en FP32 las ganancias de normalización q/k y los sesgos PiFlow, que el plugin declara explícitamente. `rad-convert` pliega todo lo que depende únicamente de los timesteps fijos: las filas de modulación de bloque y de salida de cada paso, y el rollout PiFlow de cada paso integrado en la capa linear de salida, de forma que cada paso se reduce a `x += W_s z + b_s`.

No se dispone de información sobre el número de tokens, la composición del dataset de entrenamiento, ni sobre si hubo etapas de RLHF o DPO; el modelo original procede de Kandinsky Lab y no se detalla el proceso de entrenamiento en la información disponible. La innovación técnica destacable en esta conversión es el precalculado de modulaciones y del rollout PiFlow, que elimina cómputo dependiente del timestep en tiempo de inferencia. El upscaler latente opcional del pipeline original no se ha convertido.

## Capacidades

- Superresolución de imagen (`image_upscale`): escalado de imágenes mediante `POST /v1/images/edits` con parámetros `scale`, `outscale` o `size`.
- Superresolución de vídeo (`video_upscale`): escalado de clips en MP4 o MOV mediante `POST /v1/videos`, con `input_reference` y `scale` o `size`, gestionado como trabajo de vídeo.
- Restauración de imagen y vídeo: el modelo original se describe como superresolución/restauración.
- Procesado por tiles: decodificación NABLA por tiles con `restoration.tile_side` (512) y ventanas de `restoration.clip_frames` (9) fotogramas.
- Inferencia en dos pasos de difusión gracias a la destilación.
- No soporta generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni capacidades multilingües: es un modelo puramente visual.

## Casos de uso

- Restauración de archivo fotográfico: escalado de imágenes históricas o de baja resolución a resoluciones mayores con `scale` o `size`, aprovechando la naturaleza de restauración del modelo y la decodificación por tiles para imágenes grandes.
- Mejora de material de vídeo de baja calidad: escalado de clips MP4 o MOV subidos como `input_reference` a `/v1/videos`, procesados como trabajos de vídeo con ventanas de 9 fotogramas.
- Preparación de material para plataformas de vídeo: aumento de resolución de clips antes de publicación, con control del factor de escala mediante `scale`.
- Pipelines de restauración por lotes en producción: integración del endpoint `/v1/images/edits` en un servicio interno para procesar lotes de imágenes con un único contenedor `.rad` servido por Radiance.
- Ampliación de miniaturas y assets web: generación de versiones de mayor resolución a partir de originales pequeños, respetando la restricción de lados múltiplos de 128 píxeles.
- Restauración de fotogramas extraídos de vídeo: tratamiento de frames individuales como imágenes para reconstruir secuencias de mayor calidad, dado que el modelo sirve tanto imágenes como vídeo.
- Despliegue en flota con Radiance: configuración declarativa en `fleet.yaml` con `tp: 1` y prioridad 50, útil para entornos donde ya se opera Radiance 2.10.0 o superior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato numérico de calidad es el error máximo de cuantización de la conversión: 2,360e-03 (informe top-20, atribuido al redondeo BF16).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El fichero de pesos ocupa 5,54 GiB en BF16, por lo que se necesita al menos esa cantidad de memoria para los pesos, más el espacio de activaciones y buffers de tiles.
- GPU recomendadas: no disponible. El modelo se sirve con `tp: 1`, es decir, una sola GPU por instancia.
- Cabe en GPU de consumo: no confirmado; con 5,54 GiB de pesos en BF16 es plausible en GPUs de 12 GB o más, pero no hay datos publicados que lo verifiquen.
- Opciones de despliegue: motor Radiance 2.10.0 o superior, con endpoints `/v1/images/edits` y `/v1/videos`; configuración mediante `fleet.yaml` (`model`, `priority`, `tp`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este formato.
- Latencia y throughput: no disponibles. El autor advierte que el modelo no se ha probado en carga sobre una flota en el momento de la publicación.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni comparativas con otros modelos de superresolución de vídeo, y el artefacto es una conversión de formato de un modelo concreto, por lo que no se pueden establecer comparaciones cuantitativas fiables.

## Limitaciones y advertencias

- El autor indica explícitamente que el modelo no se ha probado en carga sobre una flota en el momento de la publicación; hay que verificarlo antes de usarlo en producción.
- Restricciones geométricas estrictas: los lados en píxeles deben ser múltiplos de 128 (los lados latentes, múltiplos de 8) por los tiles de NABLA.
- Límites de procesado: `restoration.tile_side` de 512 acota el lado de un tile y de un fotograma; `restoration.clip_frames` de 9 acota los fotogramas por ventana.
- El upscaler latente opcional del pipeline original no está incluido en la conversión.
- Requiere Radiance 2.10.0 o superior; no es un checkpoint utilizable directamente con Diffusers ni con herramientas estándar de inferencia de transformers.
- Licencia MIT: permite uso comercial con atribución, pero el autor recomienda verificar el comportamiento antes de producción.
- No hay información sobre sesgos, riesgo de alucinación visual (artefactos de restauración) ni idiomas, ya que el modelo no procesa texto.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria publicada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nuvoid/radiance-kandinsky-6-vsr-2.0-bf16
- Modelo original: https://huggingface.co/kandinskylab/Kandinsky-6.0-VSR-2.0-distilled2steps-Diffusers
- Motor Radiance (referencia en la model card): `stilldeadcode/radiance:2.10.0`, commit `sha256:b2faff5c248335e575bbbec60327ccfa6848bce42ab2f016a3abe58795acfa44`
- Receta de conversión incluida en el repo: `kandinsky-6-vsr-bf16.recipe`
- Fichero de verificación: `kandinsky-6-vsr-2.0-bf16.rad.sha256`
