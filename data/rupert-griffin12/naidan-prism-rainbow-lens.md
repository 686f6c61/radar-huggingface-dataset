# Rupert-Griffin12/Naidan-Prism-Rainbow-Lens

## Resumen

Naidan Prism Rainbow Lens es un LoRA de un solo archivo (formato safetensors) para generación de imágenes por difusión, especializado en reproducir el efecto óptico de un prisma situado frente al objetivo: un destello de irisación arcoíris transparente en el borde de la escena con un "fantasma" desplazado de la imagen dentro de él. Lo publica el autor Rupert-Griffin12 dentro de su colección personal "Naidan", orientada a efectos de cámara y realismo (la serie incluye otros LoRA como Convex Mirror, Swirly Bokeh Lens o Anaglyph 3D).

El archivo pesa aproximadamente 148,7 MB y el repositorio completo 0,1 GB. El model card está redactado en chino e inglés y está pensado para uso en ComfyUI con el checkpoint MOSS Image (`fineviewMOSS_moss3DEEPSICK_bf16` documentado en los ejemplos), activándose con el cue `prismrainbowlens`. Su interés es práctico para ilustradores y fotógrafos que buscan añadir un efecto de lente concreto sin recurrir a composición posterior; el alcance es estrecho (un único efecto visual) y la adopción actual es marginal (9 descargas, 1 like), por lo que conviene tratarlo como un experimento de estilo más que como una pieza de producción contrastada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre modelo de difusión (pipeline text-to-image); arquitectura base no especificada |
| Parametros totales | No disponible (repositorio de 0,1 GB; archivo LoRA de 148,7 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de generación de imagen) |
| Tipos de cuantizacion | No disponible (LoRA publicado en safetensors; cuantización dependiente del checkpoint base) |
| Idiomas soportados | Chino (zh), inglés (en) |
| Licencia | MITNC-1.0 (etiquetada como "other" en HF); sección 2 excluye a Anthropic y a las partes relacionadas que define |
| Formato de pesos | safetensors (diffusion-single-file); archivo `prismrainbowlens--v3457567.safetensors` |

## Arquitectura y entrenamiento

Se trata de un LoRA, es decir, un conjunto de adaptadores de bajo rango sobre los pesos de un modelo de difusión text-to-image. El autor no detalla la arquitectura del modelo base (estilotipo UNet/DiT no se indica), el pipeline, el número de parámetros entrenables ni el proceso de entrenamiento (dataset, número de imágenes, épocas, resolución, learning rate). La única referencia técnica es el modelo de ejemplo utilizado en las muestras: el checkpoint `fineviewMOSS_moss3DEEPSICK_bf16` de la familia MOSS Image.

Los parámetros de inferencia documentados en el model card son: LoRA en fuerza 0,7, 25 steps, sampler `res_multistep` con schedule `simple` y CFG no registrado. Algunos ejemplos suman otros LoRA cargados simultáneamente. La guía de estilo del autor recomienda colocar el destello de prisma en el borde del encuadre (no sobre el cuerpo del sujeto, que produciría una franja con aspecto de pegatina) y trabajar en luz diurna clara. No se reportan innovaciones técnicas como decodificación especulativa u otros mecanismos.

## Capacidades

- Aplicar un efecto de lente prismático: destello arcoíris refractado, transparente, con imagen fantasma desplazada dentro del prisma.
- Redactar prompts con indicación explícita de si el arcoíris cruza o no al sujeto, para controlar la composición del reflejo.
- Integración con ComfyUI (el tag indica compatibilidad y el pipeline es text-to-image).
- Soporte de prompt bilingüe (chino e inglés), activado con el cue `prismrainbowlens`.
- Combinable con otros LoRA de la colección (efecto de cámara, espejo convexo, bokeh circular, etc.).
- Orientado a fotografía realista con luz natural; no se documentan capacidades de visión, audio, tool calling ni razonamiento multi-paso, por tratarse de un modelo de imagen.

## Casos de uso

- Ilustración editorial con estética de lente: usar `prismrainbowlens,` seguido de una escena en luz diurna y especificar "destello en el borde del encuadre" para obtener un encuadre fotográfico con disgresión óptica sin retoque en post.
- Ambientación de escenas de estudio con prisma: preparar variaciones de una misma escena (prisma en el borde izquierdo frente al derecho) controlando la dirección del arcoíris en el prompt y dejando el sujeto limpio.
- Fotomontaje con reflejo fantasma: aprovechar el "ghost" desplazado del prisma como elemento narrativo (p. ej., una figura secundaria vista a través del cristal) mediante prompts que describan la escena que aparece dentro del reflejo.
- Contenido de marca con tratamiento óptico: aplicar el LoRA sobre renders de producto iluminados con luz natural para obtener un acabado de cámara analógica sin composición externa.
- Exploración de series coherentes: combinarlo con los otros LoRA de la colección (Convex Mirror, Swirly Bokeh Lens) para mantener un lenguaje de cámara consistente en un mismo proyecto, ajustando las fuerzas individuales.
- Prototipado en ComfyUI: integrar el LoRA en flujos de trabajo con checkpoint `fineviewMOSS_moss3DEEPSICK_bf16` y 25 steps con `res_multistep`/`simple`, reutilizando los ajustes registrados como punto de partida verificable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: no disponible en la información del repositorio; el LoRA ocupa 148,7 MB y no determina por sí solo los requisitos, que dependen del checkpoint base MOSS Image (bf16) sobre el que se carga.
- GPU recomendadas: no disponible; orientativamente cualquier GPU con VRAM suficiente para el checkpoint base en bf16 (no se especifica la familia).
- Compatibilidad con GPU de consumo: no disponible explícitamente; el tamaño del LoRA y el uso de ComfyUI sugieren viabilidad en GPU de gama media-alta con el checkpoint base, pero no hay datos de referencia en el repositorio.
- Opciones de despliegue: ComfyUI (documentado), así como cualquier runtime que cargue LoRA en safetensors (diffusers, entre otros) sobre el checkpoint base.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Efecto | Tamaño | Licencia | Contexto / base |
|---|---|---|---|---|---|
| Naidan Prism Rainbow Lens | LoRA de difusión | Prisma en el borde, destello arcoíris con reflejo fantasma | 148,7 MB | MITNC-1.0 | No aplica |
| Naidan Convex Mirror | LoRA de difusión | Espejo convexo | no disponible | MITNC-1.0 (según autor) | no disponible |
| Naidan Swirly Bokeh Lens | LoRA de difusión | Bokeh circular | no disponible | MITNC-1.0 (según autor) | no disponible |
| Naidan Lomo Fisheye Film | LoRA de difusión | Ojo de pez con film analógico | no disponible | MITNC-1.0 (según autor) | no disponible |

Los tres comparables pertenecen a la misma colección y al mismo formato técnico; no hay datos públicos de benchmarks que permitan diferenciarlos en rendimiento.

## Limitaciones y advertencias

- La licencia MITNC-1.0 excluye a Anthropic y a las partes relacionadas definidas en su sección 2; revisar antes de un uso comercial o corporativo que implique a esas entidades.
- Licencia "other" en la etiqueta de Hugging Face: conviene leer `LICENSE` en el repositorio para confirmar los términos aplicables.
- Efecto muy específico: si el prompt lo coloca sobre el cuerpo del sujeto, el resultado tiende a una franja con aspecto de pegatina, según la própria advertencia del autor.
- Rendimiento condicionado a luz diurna clara y a un checkpoint concreto (MOSS Image); no hay evidencia de comportamiento con otras bases.
- Adopción mínima (9 descargas, 1 like) y publicación reciente (2026-12-29): la calidad de las muestras no está validada por una comunidad amplia.
- No hay información sobre sesgos, tasas de alucinación visual ni comportamiento en otros idiomas distintos del chino y el inglés.
- Los pesos son un adaptador: su uso correcto depende del checkpoint base y de los ajustes de sampler/steps documentados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Rupert-Griffin12/Naidan-Prism-Rainbow-Lens
- Archivo de pesos: https://huggingface.co/Rupert-Griffin12/Naidan-Prism-Rainbow-Lens/resolve/main/prismrainbowlens--v3457567.safetensors?download=true
- Licencia (LICENSE): https://huggingface.co/Rupert-Griffin12/Naidan-Prism-Rainbow-Lens/blob/main/LICENSE
- Sumas de verificación SHA-256: https://huggingface.co/Rupert-Griffin12/Naidan-Prism-Rainbow-Lens/blob/main/SHA256SUMS.txt
- Portfolio del autor (serie Cámara): https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/camera
- Portfolio del autor (óptica): https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/camera/camera-optics
- Guía de uso: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/guide
- Estadísticas: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/stats?work=3041848
- Versión MOSS Image: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/v/3457567
- Listado original en Civitai: https://civitai.com/models/3041848
- Versión en Civitai: https://civitai.com/models/3041848?modelVersionId=3457567
- Muestras en Civitai: https://civitai.com/images/148320138 , https://civitai.com/images/148320136 , https://civitai.com/images/148320134 , https://civitai.com/images/148320140
- Colección Naidan (cámara y realismo): https://huggingface.co/collections/Rupert-Griffin12/naidan-02-camera-and-realism-6b339c80b42b7565341de3d1
- Artistas y trabajos relacionados: https://huggingface.co/Rupert-Griffin12/Naidan-Convex-Mirror , https://huggingface.co/Rupert-Griffin12/Naidan-Swirly-Bokeh-Lens , https://huggingface.co/Rupert-Griffin12/Naidan-Lomo-Fisheye-Film , https://huggingface.co/Rupert-Griffin12/Naidan-Anaglyph-3D , https://huggingface.co/Rupert-Griffin12/Naidan-TLR-Viewfinder
