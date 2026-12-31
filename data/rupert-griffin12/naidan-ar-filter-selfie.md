# Rupert-Griffin12/Naidan-AR-Filter-Selfie

## Resumen

Naidan-AR-Filter-Selfie (AR 滤镜自拍) es un LoRA para generación de imágenes por difusión, publicado por Rupert-Griffin12 dentro de su colección artística «Naidan». Su propósito concreto es producir selfies con estética de filtro de realidad aumentada: superpone controles de cámara, pegatinas, marcos de interfaz y efectos visuales sobre el retrato, manteniendo los rasgos del personaje en primer plano.

El repositorio distribuye dos variantes del mismo LoRA, una para el checkpoint Krea 2 (234,7 MB) y otra para MOSS Image (148,7 MB), ambas en ficheros `safetensors` de un solo archivo compatibles con ComfyUI. El peso total del repositorio es de 0,4 GB y el modelo se publica bajo la licencia MITNC-1.0, una variante de MIT que excluye explícitamente a Anthropic y a las partes relacionadas que define su sección 2.

Su relevancia es acotada pero clara: cubre un nicho muy específico (interfaz de cámara móvil y filtros AR en retratos) que los checkpoints base no resuelven de forma fiable sin ingeniería de prompts, e incluye parámetros de muestreo verificados para cada checkpoint, algo poco habitual en LoRAs de autor individual. No es un modelo fundacional: no hay datos de arquitectura, entrenamiento ni benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelos de difusión; checkpoints base Krea 2 y MOSS Image |
| Parametros totales | No disponible (pesos del adaptador: 234,7 MB en la variante Krea 2 y 148,7 MB en la variante MOSS Image) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (no aplica a un modelo text-to-image) |
| Tipos de cuantizacion | No disponible; los pesos se distribuyen directamente en `safetensors` (se infiere bf16 por el tamaño de los ficheros) |
| Idiomas soportados | Chino (zh) e ingles (en) en los prompts |
| Licencia | MITNC-1.0 (variante de MIT; la seccion 2 excluye a Anthropic y a las partes relacionadas que define) |
| Formato de pesos | `safetensors`, archivo unico (`diffusion-single-file`); variantes `arfilterselfie_krea2--v3459483.safetensors` y `arfilterselfie_moss--v3463270.safetensors` |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA, no de una red completa. La model card no documenta el rango, las capas objetivo, el dataset de entrenamiento, el número de pasos ni si se aplicaron técnicas como regularización o captions estructurados. Tampoco se indica qué arquitectura subyacente emplean los checkpoints base Krea 2 y MOSS Image, más allá de su condición de modelos de difusión text-to-image.

La única información técnica operativa que aporta el autor es de inferencia, no de entrenamiento: recomienda escribir primero los detalles del personaje y después los elementos de interfaz, porque «la UI consume peso del prompt». Para Krea 2 registra 8 pasos, CFG 1, sampler Euler con schedule `simple`; para MOSS Image, 50 pasos, CFG 3, sampler Euler con schedule `sgm_uniform`. En ambos casos la fuerza del LoRA es 1, y las muestras marcadas con «+» llevan otros LoRAs adicionales cargados.

## Capacidades

- Generación de imágenes text-to-image orientada a selfies con estética de filtro AR.
- Superposición de controles de cámara, marcos de interfaz, pegatinas y efectos sobre el retrato.
- Priorización de rasgos del personaje frente a los elementos de UI mediante el orden del prompt.
- Compatible con ComfyUI y con el ecosistema de ficheros únicos de difusión (`diffusion-single-file`).
- Prompt de activación documentado: `AR filter selfie, camera capture interface`.
- Composabilidad con otros LoRAs (las muestras de referencia del autor usan LoRAs adicionales).
- Soporte de prompts en chino e inglés.
- No dispone de tool calling, agentes, modo de razonamiento ni capacidades de audio o vídeo.

## Casos de uso

- Prototipado de maquetas de aplicaciones de cámara: generar pantallas de captura con controles, obturador y marcos para presentar una idea de producto antes de construir la interfaz real.
- Ilustración de campañas para redes sociales: producir selfies con estética de filtro y pegatinas para publicaciones de marcas de consumo o filtros patrocinados.
- Creación de assets para apps de edición fotográfica: generar imágenes de referencia que muestren el resultado esperado de un filtro antes de implementarlo con shaders o procesado de imagen.
- Contenido para comunidades de AR y filtros: los creadores de filtros pueden previsualizar conceptos y estilos antes de portarlos a Spark AR, Lens Studio o efectos nativos.
- Diseño de stickers y packs de reacción: la variante para MOSS Image, con 50 pasos y CFG 3, permite iterar sobre composiciones con pegatinas superpuestas.
- Exploración artística de la serie Naidan: el LoRA encaja en la línea temática «Mobile & Interfaces» del autor, junto a los LoRAs hermanos de galería, feed y pantallas de aplicación.
- Generación de ejemplos de prompt engineering: sirve como caso de estudio de cómo el peso del prompt se reparte entre sujeto y elementos de interfaz en un LoRA especializado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma directa; al ser un LoRA, el requisito real lo marca el checkpoint base. Los adaptadores ocupan 234,7 MB (Krea 2) y 148,7 MB (MOSS Image) en disco y se suman a la VRAM del modelo base.
- GPU recomendadas: no disponible. Al depender de Krea 2 o MOSS Image, la VRAM necesaria es la del checkpoint base más el adaptador.
- Cabe en GPU de consumo: no disponible; depende por completo del checkpoint base elegido y de su cuantización.
- Opciones de despliegue: ComfyUI (etiqueta explícita del repositorio); cualquier runtime que cargue LoRAs en `safetensors` sobre el checkpoint correspondiente.
- Latencia y throughput: no disponibles. Como referencia de coste, el autor documenta configuraciones de 8 pasos (Krea 2) y 50 pasos (MOSS Image), lo que implica una diferencia de coste de inferencia muy grande entre ambas variantes.
- Ajustes de referencia: LoRA a fuerza 1 en ambos casos; CFG 1 para Krea 2 y CFG 3 para MOSS Image.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Naidan-AR-Filter-Selfie | LoRA sobre Krea 2 / MOSS Image | No disponible (adaptador de 148,7–234,7 MB) | No aplica | MITNC-1.0 | Específico para filtros AR e interfaces de cámara; chino e inglés |
| Naidan-Afterplay-UI-Phone-App-Screens | LoRA del mismo autor | No disponible | No aplica | No disponible en la información | Pantallas de aplicación móvil; misma serie «Interfaces» |
| Naidan-Gallery | LoRA del mismo autor | No disponible | No aplica | No disponible en la información | Galería fotográfica móvil |
| Naidan-Social-Photo | LoRA del mismo autor | No disponible | No aplica | No disponible en la información | Fotos de redes sociales |
| Naidan-Discovery-Feed | LoRA del mismo autor | No disponible | No aplica | No disponible en la información | Página de descubrimiento |
| Naidan-Chat-Photo | LoRA del mismo autor | No disponible | No aplica | No disponible en la información | Fotos de chat privado |
| Naidan-Confession-Wall | LoRA del mismo autor | No disponible | No aplica | No disponible en la información | Muro de mensajes |

No se han identificado en la información disponible LoRAs de terceros directamente comparables en la tarea concreta de filtros AR sobre selfies.

## Limitaciones y advertencias

- No hay documentación de entrenamiento: se desconoce el dataset, el número de imágenes, el rango del LoRA y las capas entrenadas, lo que dificulta evaluar su robustez fuera del dominio de las muestras.
- Las muestras publicadas por el autor emplean checkpoints concretos (`darkbeast5C_K2T_bf16` y `pornmasterMoss_v1`) y otros LoRAs adicionales; los resultados pueden degradarse con checkpoints distintos.
- Los nombres de los checkpoints de referencia sugieren contenido para adultos; conviene revisar la idoneidad del checkpoint base antes de usarlo en producción.
- El LoRA compite por peso de prompt con la descripción del personaje: si se satura el prompt con elementos de interfaz, los rasgos del sujeto se degradan.
- Licencia MITNC-1.0: es una licencia personalizada con una cláusula de exclusión hacia Anthropic y partes relacionadas; requiere revisión legal antes de uso comercial, y no equivale a MIT estándar.
- Los derechos de terceros y las licencias aguas arriba de los checkpoints base (Krea 2, MOSS Image) prevalecen y no quedan cubiertos por la licencia del LoRA.
- El autor advierte que MITNC-1.0 solo cubre el material original de su repositorio.
- Idoneidad para menores: un modelo orientado a selfies con filtros sobre checkpoints potencialmente NSFW exige controles de contenido en cualquier despliegue público.
- Riesgo de alucinación visual: como todo modelo de difusión, puede generar artefactos en manos, texto dentro de la interfaz y geometría de controles de cámara incoherente.
- Adopción muy baja (21 descargas, 1 like en el momento de la consulta), sin validación independiente de la comunidad.
- Solo hay prompts documentados en chino e inglés; el comportamiento con prompts en castellano no está verificado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Rupert-Griffin12/Naidan-AR-Filter-Selfie
- Licencia MITNC-1.0: https://huggingface.co/Rupert-Griffin12/Naidan-AR-Filter-Selfie/blob/main/LICENSE
- Checksums SHA-256: https://huggingface.co/Rupert-Griffin12/Naidan-AR-Filter-Selfie/blob/main/SHA256SUMS.txt
- Peso variante Krea 2: https://huggingface.co/Rupert-Griffin12/Naidan-AR-Filter-Selfie/resolve/main/arfilterselfie_krea2--v3459483.safetensors?download=true
- Peso variante MOSS Image: https://huggingface.co/Rupert-Griffin12/Naidan-AR-Filter-Selfie/resolve/main/arfilterselfie_moss--v3463270.safetensors?download=true
- Portfolio del autor: https://rupert-griffin12-naidan-portfolio.static.hf.space/
- Guía de uso: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/guide
- Estadísticas de descargas: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/stats?work=3043380
- Serie «Interfaces»: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/interfaces
- Subserie «Photos, feeds & chats»: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/interfaces/interfaces-social
- Versión Krea 2 (v3459483): https://rupert-griffin12-naidan-portfolio.static.hf.space/#/v/3459483
- Versión MOSS Image (v3463270): https://rupert-griffin12-naidan-portfolio.static.hf.space/#/v/3463270
- Publicación original en Civitai: https://civitai.com/models/3043380
- Versión en Civitai (Krea 2): https://civitai.com/models/3043380?modelVersionId=3459483
- Versión en Civitai (MOSS Image): https://civitai.com/models/3043380?modelVersionId=3463270
- Imagen de ejemplo 01 (MOSS Image): https://civitai.com/images/148618981
- Imagen de ejemplo 02 (Krea 2): https://civitai.com/images/148417903
- Imagen de ejemplo 03 (MOSS Image): https://civitai.com/images/148618980
- Imagen de ejemplo 04 (Krea 2): https://civitai.com/images/148417892
- Imagen de ejemplo 05 (MOSS Image): https://civitai.com/images/148618984
- Colección HF del autor: https://huggingface.co/collections/Rupert-Griffin12/naidan-11-interfaces-6b339df4e85534b53d81794c
- LoRA relacionado (pantallas de aplicación): https://huggingface.co/Rupert-Griffin12/Naidan-Afterplay-UI-Phone-App-Screens
- LoRA relacionado (galería): https://huggingface.co/Rupert-Griffin12/Naidan-Gallery
- LoRA relacionado (feed de descubrimiento): https://huggingface.co/Rupert-Griffin12/Naidan-Discovery-Feed
- LoRA relacionado (foto social): https://huggingface.co/Rupert-Griffin12/Naidan-Social-Photo
- LoRA relacionado (muro de confesiones): https://huggingface.co/Rupert-Griffin12/Naidan-Confession-Wall
- LoRA relacionado (foto de chat): https://huggingface.co/Rupert-Griffin12/Naidan-Chat-Photo
- Resultado de búsqueda web no relacionado con el modelo (CrushOn AI): https://crushon.ai/
