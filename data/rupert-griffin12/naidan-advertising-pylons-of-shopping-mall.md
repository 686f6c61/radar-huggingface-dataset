# Rupert-Griffin12/Naidan-Advertising-Pylons-of-Shopping-Mall

## Resumen

Naidan-Advertising-Pylons-of-Shopping-Mall es un conjunto de LoRA de difusión para generación de imagen texto-a-imagen, publicado por el usuario Rupert-Griffin12 dentro de la serie de arte "Naidan". El pack contiene dos ficheros independientes de LoRA (uno para el checkpoint Krea 2 y otro para MOSS Image) orientados a un motivo visual muy concreto: torres de publicidad exentas situadas a la entrada de centros comerciales, con cajas de luz apiladas, tótems metálicos inclinados o torres LED verticales.

El problema que resuelve es de nicho: reproducir de forma consistente un tipo de mobiliario urbano publicitario con una estética específica (rotulación ficticia, escala humana con peatones y bicicletas en la base, ambientación de día, atardecer o noche) que los checkpoints generalistas no mantienen estable sin guía. Es relevante para diseñadores de escenarios, storyboards, previsualización de arte conceptual y pipelines de generación de imagen con ComfyUI.

Técnicamente se trata de adaptadores LoRA en formato single-file (`safetensors`) que se cargan sobre modelos base de difusión; el repositorio pesa 0,4 GB en total y los pesos individuales son de 234,7 MB (Krea 2) y 148,7 MB (MOSS Image). La información disponible se limita a la model card y a los metadatos del repositorio: no hay arquitectura del modelo base detallada, ni tamaño de dataset, ni benchmarks.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA de difusión (adaptador sobre modelo base de texto-a-imagen); arquitectura del modelo base no disponible |
| Parámetros totales | No disponible (adaptador LoRA; el tamaño del repositorio es de 0,4 GB) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de difusión texto-a-imagen, no de lenguaje) |
| Tipos de cuantización | No disponible (pesos safetensors de precisión no especificada) |
| Idiomas soportados | chino (zh), inglés (en) |
| Licencia | MITNC-1.0 (la card figura como "other" con `license_name: mitnc-1.0`) |
| Formato de pesos | safetensors (single-file, para ComfyUI y ecosistema de difusión) |

## Arquitectura y entrenamiento

El repositorio distribuye adaptadores LoRA pensados para aplicarse sobre dos checkpoints de difusión concretos: Krea 2 (variante `mallpylonconcept_krea2--v3465278.safetensors`, 234,7 MB) y MOSS Image (variante `mallpylonconcept_moss--v3481911.safetensors`, 148,7 MB). Ambos comparten el mismo disparador de prompt, `mallpylonconcept`, y se cargan con intensidad 1 en los ejemplos publicados.

No se dispone de información sobre el número de imágenes de entrenamiento, la resolución de entrenamiento, el rango del LoRA, la tasa de aprendizaje ni el método de captura de dataset. Tampoco se documenta si hubo un paso de refinamiento o curación estética más allá de lo indicado en las notas de la release. La etiqueta `diffusion-single-file` y la `library_name` indican que el autor empaqueta los adaptadores para uso directo en ComfyUI sin mezcla de checkpoints.

Los ajustes registrados en los ejemplos son: para Krea 2, 8 pasos, CFG 1, sampler Euler con schedule simple sobre el checkpoint `darkbeast5C_K2T_bf16`; para MOSS Image, 35 pasos, CFG 3, sampler er_sde con schedule simple sobre `pornmasterMoss_mix_v2_bf16`. En el caso de Krea 2, las muestras publicadas llevan además otros LoRA superpuestos.

## Capacidades

- Generación de imagen texto-a-imagen (pipeline `text-to-image`) centrada en torres publicitarias de centros comerciales.
- Subestilos cubiertos según la release note: cajas de luz apiladas de estética de pueblo degradado, cajas de luz modernas, torres LED verticales y tótems metálicos inclinados.
- Control de ambientación temporal: día, atardecer y noche.
- Composición con rotulación ficticia (por ejemplo, nombres inventados tipo "XXX PLAZA") y cartel publicitario vertical en el centro con paneles encima y debajo.
- Inclusión de referencias de escala: peatones y bicicletas en la base de la torre.
- Prompts bilingües en chino e inglés, con disparador explícito `mallpylonconcept`.
- Compatibilidad con ComfyUI y con el flujo estándar de difusión single-file (no requiere scripts personalizados según los tags).
- Combinable con otros LoRA, como se refleja en las muestras de Krea 2.
- No se documentan capacidades de visión, audio, tool calling ni razonamiento multi-paso: es un modelo puramente generativo de imagen.

## Casos de uso

- Arte conceptual de escenarios urbanos: generar variantes de tótems publicitarios para un guion o un videojuego con la estética de centro comercial de pueblo, manteniendo la estructura de cajas apiladas y la escala humana en la base.
- Storyboards publicitarios: producir paneles de previsualización con ambientación de día, atardecer y noche para presentar a cliente sin necesidad de modelado 3D.
- Fondos para maquetas de packaging y campañas: el modelo genera carteles verticales con rótulos inventados, útiles como capa de fondo para composiciones de producto.
- Relleno de escenarios secundarios en producción editorial: ilustraciones de fondo para reportajes sobre comercio local o espacio público con rotulación inventada que evita conflictos de marca.
- Generación de assets para entornos virtuales: texturas y referencias visuales de mobiliario urbano publicitario para artistas de environment art en motores como Unreal o Unity.
- Exploración de estilo para estudios de diseño gráfico: iterar variaciones de iluminación, tipografía y disposición sin salir del prototipado en ComfyUI.
- Datasets sintéticos para modelos de detección de rótulos o marcas: generar ejemplos controlados de placas publicitarias con nombres ficticios, útiles para evaluar robustez de OCR u ojo de reconocimiento de texto.
- Moodboards de identidad urbana: comparar propuestas de tótems modernos frente a estéticos degradados en una misma sesión de prompting.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Las métricas tipo FID, CLIP score o comparativas humanas no aparecen en la model card ni en los metadatos del repositorio.

## Requisitos de hardware

- Los adaptadores LoRA son ligeros (148,7 MB y 234,7 MB), pero el requisito real de VRAM lo marca el checkpoint base sobre el que se cargan; no se documenta el tamaño ni la precisión de los checkpoints base (`darkbeast5C_K2T_bf16` y `pornmasterMoss_mix_v2_bf16`).
- Con checkpoints base de la familia SDXL en bf16, el requisito típico ronda los 8-12 GB de VRAM, pero es una estimación no confirmada por el autor.
- GPU recomendadas: no disponibles. No hay datos del autor sobre GPU probadas.
- Compatibilidad con GPU de consumo: probablemente viable sobre tarjetas de gama alta en función del checkpoint base elegido; no confirmado en la información disponible.
- Despliegue: ComfyUI (etiqueta explícita) y el flujo general de `diffusion-single-file`; no se documenta soporte para vLLM, TGI, llama.cpp ni Ollama, que además no aplican a modelos de difusión de imagen.
- Latencia y throughput: no disponibles. Los ejemplos registrados usan 8 pasos con CFG 1 (Krea 2) y 35 pasos con CFG 3 (MOSS Image), lo que apunta a tiempos muy distintos entre checkpoints, pero no hay cifras de segundos por imagen.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño de pesos | Contexto/idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Naidan-Advertising-Pylons-of-Shopping-Mall | LoRA de difusión (2 versiones) | 148,7 MB y 234,7 MB | Prompt en zh y en | MITNC-1.0 | Foco muy específico en tótems publicitarios de centro comercial |
| Naidan-Billboards | LoRA de difusión del mismo autor | No disponible | zh, en (por analogía de la serie) | MITNC-1.0 (presumible por la serie) | Vallas publicitarias en lugar de torres exentas |
| Naidan-Male-Product-Box | LoRA de difusión del mismo autor | No disponible | zh, en (presumible) | MITNC-1.0 (presumible) | Embalajes de producto con figuras de hombre |
| Naidan-Vintage-CRT-Television | LoRA de difusión del mismo autor | No disponible | zh, en (presumible) | MITNC-1.0 (presumible) | Televisores de tubo de época |

No se han encontrado alternativas externas documentadas en la información disponible para comparar con datos de parámetros o benchmark.

## Limitaciones y advertencias

- Nicho muy estrecho: el LoRA está entrenado para un motivo muy concreto; fuera de tótems publicitarios su utilidad decae y el disparador `mallpylonconcept` puede sesgar el resultado si se usa junto a prompts amplios.
- La licencia MITNC-1.0 es una variante "no comercial" del autor que, según la card, excluye a Anthropic y a otras partes definidas en la sección 2; hay que leer el texto completo antes de usar el material en producción o en productos comerciales.
- Los derechos de terceros y las condiciones de las licencias de los modelos base (Krea 2, MOSS Image) se aplican además de MITNC-1.0, por lo que el cumplimiento depende de los checkpoints que se usen.
- El repositorio denomina licencia `other` en el campo YAML y `mitnc-1.0` en `license_name`; algunos validadores automáticos de licencias pueden marcarlo como no estándar.
- Riesgo de alucinación de texto en las placas publicitarias: el modelo genera rótulos inventados, pero también puede producir texto ilegible o mezclas de alfabetos zh/en no deseadas.
- Solo documenta prompts en zh y en; no se informa de calidad en castellano ni en otros alfabetos.
- El rango y la receta de entrenamiento no están publicados, lo que limita la reproducibilidad de los resultados.
- No se han publicado benchmarks, por lo que no hay base numérica para comparar calidad con otras LoRA de mobiliario urbano.
- Uso desde ComfyUI: la card asume que el usuario dispone de los checkpoints base exactos usados en los ejemplos; con checkpoints distintos el comportamiento puede variar.
- La model card incluye como ejemplo de checkpoint base `pornmasterMoss_mix_v2_bf16`, un checkpoint cuyo nombre indica contenido para adultos: revisar las condiciones de uso del propio checkpoint antes de desplegarlo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Rupert-Griffin12/Naidan-Advertising-Pylons-of-Shopping-Mall
- Licencia MITNC-1.0: https://huggingface.co/Rupert-Griffin12/Naidan-Advertising-Pylons-of-Shopping-Mall/blob/main/LICENSE
- Sumas SHA-256: https://huggingface.co/Rupert-Griffin12/Naidan-Advertising-Pylons-of-Shopping-Mall/blob/main/SHA256SUMS.txt
- Pesos Krea 2: https://huggingface.co/Rupert-Griffin12/Naidan-Advertising-Pylons-of-Shopping-Mall/resolve/main/mallpylonconcept_krea2--v3465278.safetensors?download=true
- Pesos MOSS Image: https://huggingface.co/Rupert-Griffin12/Naidan-Advertising-Pylons-of-Shopping-Mall/resolve/main/mallpylonconcept_moss--v3481911.safetensors?download=true
- Portafolio del autor: https://rupert-griffin12-naidan-portfolio.static.hf.space/
- Guía de uso del autor: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/guide
- Estadísticas de descarga: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/stats?work=3047708
- Serie "Print & Design": https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/print
- Subserie de publicidad y packaging: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/print/print-ads
- Página del modelo en Civitai: https://civitai.com/models/3047708
- Versión Krea 2 en Civitai: https://civitai.com/models/3047708?modelVersionId=3465278
- Versión MOSS Image en Civitai: https://civitai.com/models/3047708?modelVersionId=3481911
- Muestras en Civitai: https://civitai.com/images/149704617 , https://civitai.com/images/149704623 , https://civitai.com/images/149704625 , https://civitai.com/images/148711599 , https://civitai.com/images/148711597
- Colección "Naidan 10 - Print and Design": https://huggingface.co/collections/Rupert-Griffin12/naidan-10-print-and-design-6b339d9d1387e30122a88419
- Obra relacionada (Billboards): https://huggingface.co/Rupert-Griffin12/Naidan-Billboards
- Obra relacionada (Male Product Box): https://huggingface.co/Rupert-Griffin12/Naidan-Male-Product-Box
- Obra relacionada (Vintage CRT Television): https://huggingface.co/Rupert-Griffin12/Naidan-Vintage-CRT-Television
