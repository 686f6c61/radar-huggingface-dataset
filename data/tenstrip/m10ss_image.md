# TenStrip/M10SS_image

## Resumen

M10SS_image es un modelo de difusion de imagenes publicado por el usuario TenStrip en Hugging Face, distribuido como archivo unico para ComfyUI (formato diffusion-single-file). Se trata de un merge experimental de pesos derivado de OpenMOSS-Team/MOSS-Image-SFT, combinado con LoRAs y con los modelos lodestones/Kromoss y TenStrip/MOSSkr2. El autor lo describe como un "pretune dummy merge test": un punto de partida o donante base para futuros merges, mas que un modelo final de produccion.

El objetivo del merge es desplazar el estilo por defecto del modelo base hacia un aspecto mas realista y occidental, reduciendo la tendencia del base hacia estilos anime y representaciones de mujeres asiaticas por defecto. Segun el autor, el merge aplica escalado de capas tardias (late block layer scaling) procedente de LoRAs y de Kromoss, seguido de un reshape hacia el modelo base sobre un MOSS-SFT injertado con Krea2. El resultado no cambia sustancialmente la estructura del modelo base, pero si su estetica por defecto, permitiendo obtener looks realistas sin necesidad de prompts largos cargados de terminos de realismo.

El modelo no incorpora turbo "horneado": el autor recomienda aplicar LoRAs turbo (DMD2 o diverse turbo) por encima, ya que distintos setups de muestreo alteran el comportamiento de forma notable. El repositorio ocupa 31,5 GB, tiene licencia Apache 2.0 y cuenta con un uso muy limitado en el momento de la ficha (18 descargas, 0 likes).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion (diffusion-single-file); arquitectura interna no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica a modelos de difusion) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo texto-a-imagen; el idioma del prompt no esta documentado) |
| Licencia | Apache 2.0 |
| Formato de pesos | diffusion-single-file (archivo unico compatible con ComfyUI) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base OpenMOSS-Team/MOSS-Image-SFT ni sobre el numero de parametros, capas o mecanismo de atencion. Lo que si documenta el autor es el proceso de construccion: un merge que parte de un MOSS-SFT "injertado" con Krea2, al que se aplican LoRAs con escalado de capas tardias (late block layer scaling) y una fusion con Kromoss en modo raw scaling para modificar la anatomia. Posteriormente se realiza un reshape hacia el modelo base.

El autor indica que este merge es un "pretune dummy merge test" o posible donante base para fusionar con el resultado de un futuro finetuning sobre un dataset realista propio de unas 11.000 imagenes (11k). No se documentan datos de entrenamiento, numero de tokens, composicion del dataset ni uso de RLHF/DPO, ya que no se trata de un entrenamiento desde cero sino de una fusion de pesos existentes. Tampoco se mencionan innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de imagenes texto-a-imagen en ComfyUI mediante archivo unico de difusion.
- Estilo realista por defecto, con menor tendencia al anime que el modelo base salvo que se solicite explicitamente.
- Generacion de composiciones de hasta 2048x2048 aproximadamente, segun el autor, siempre que no se mezclen accidentalmente elementos de composicion pequenos.
- Compatibilidad con LoRAs turbo externos (DMD2, diverse turbo) para reducir pasos de muestreo.
- Capacidad de producir looks 2.5D/3D a partir de tags tipo booru aleatorios, segun el autor.
- No se documentan capacidades de vision, audio, tool calling, agentes ni multilingues (no aplican a un modelo de difusion de imagenes).

## Casos de uso

- Generacion de imagenes realistas en ComfyUI: el modelo se carga como archivo unico en un flujo de trabajo ComfyUI y produce imagenes con estetica realista por defecto, sin necesidad de prompts largos con terminos de realismo.
- Iteracion rapida con LoRAs turbo: combinado con DMD2 (eulerA/beta57 a 5-12 pasos, o heun/simple a 4-7 pasos) o diverse turbo (heun/simple a 8-10 pasos con CFG 1+), permite generar imagenes en pocos pasos, adecuado para exploracion de prompts.
- Generacion a alta resolucion: el autor indica que funciona bien hasta 2048x, lo que lo hace util para fondos, ilustraciones o material de marketing que requieran detalle.
- Base para finetuning futuro: el propio autor lo plantea como "pretune dummy merge test" o donante base para fusionar con el resultado de un finetuning sobre su dataset realista de 11k imagenes.
- Exploracion de estilos 2.5D/3D: segun el autor, permite obtener looks 2.5D/3D a partir de tags booru aleatorios, util para experimentacion estilistica.
- Prototipado de pipelines de difusion: al ser un archivo unico compatible con ComfyUI, sirve para probar configuraciones de muestreo (dmd2, diverse turbo, distintos samplers) antes de fijar un modelo definitivo.
- Uso como donante de merge: el autor lo describe como posible base donor para fusionar con otros modelos o resultados de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 31,5 GB, lo que da una orientacion del tamano en disco, pero no se especifica la VRAM necesaria ni la precision de los pesos.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; el autor no indica que quepa en GPUs consumer concretas.
- Opciones de despliegue: ComfyUI (formato diffusion-single-file). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a modelos de difusion).
- Latencia y throughput estimados: no disponibles. El autor indica que "es rapido con turbo" y recomienda configuraciones de 4-12 pasos segun el LoRA turbo empleado, pero sin cifras de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TenStrip/M10SS_image | no disponible | no aplica | sin benchmarks | Apache 2.0 | Hugging Face (18 descargas) |
| OpenMOSS-Team/MOSS-Image-SFT (base) | no disponible | no aplica | sin datos en la informacion | no disponible | Hugging Face |
| lodestones/Kromoss | no disponible | no aplica | sin datos en la informacion | no disponible | Hugging Face |
| TenStrip/MOSSkr2 | no disponible | no aplica | sin datos en la informacion | no disponible | Hugging Face |

Los tres modelos de la comparativa son los modelos base y fuentes de merge citados por el autor. No se dispone de datos de parametros, contexto ni benchmarks de ninguno de ellos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo experimental: el autor lo describe como "pretune dummy merge test" o donante base, no como un modelo final de produccion.
- Sesgos conocidos: el merge desplaza el estilo por defecto hacia mujeres occidentales y reduce la tendencia al anime del base; el autor lo menciona explicitamente como un cambio de sesgo estetico ("de-animefying", "de-orientalized").
- Riesgo de alucinacion: no aplica en el sentido de texto, pero si existe riesgo de artefactos anatomicos, especialmente con LoRAs turbo a muy pocos pasos (el autor menciona que "very low steps can give an authentic lowres look if you get lucky with correct anatomy").
- Limitaciones de resolucion: funciona hasta 2048x segun el autor, con riesgo de mezclar elementos de composicion pequenos.
- Dependencia de LoRAs turbo externos: el turbo no esta horneado; distintos LoRAs turbo alteran el comportamiento de forma notable, lo que anade variabilidad y requiere ajuste de sampler y pasos.
- Restricciones de licencia: Apache 2.0, permite uso comercial con las obligaciones de la licencia; sin embargo, no se documentan restricciones adicionales del modelo base MOSS-Image-SFT.
- Caveat importante: el modelo tiene muy poca traccion (18 descargas, 0 likes) y no hay documentacion tecnica detallada (parametros, arquitectura, cuantizaciones), lo que dificulta su evaluacion rigurosa en produccion.
- Idiomas: no documentados; el comportamiento con prompts en castellano no esta verificado.

## Enlaces

- Hugging Face: https://huggingface.co/TenStrip/M10SS_image
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT
- Kromoss: https://huggingface.co/lodestones/Kromoss
- MOSSkr2: https://huggingface.co/TenStrip/MOSSkr2
