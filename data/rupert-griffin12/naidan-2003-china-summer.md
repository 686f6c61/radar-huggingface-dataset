# Rupert-Griffin12/Naidan-2003-China-Summer

## Resumen

Naidan-2003-China-Summer (titulo original: 中国夏日旧照 · 2003 China Summer) es un conjunto de LoRA de estilo fotografico para generacion de imagen texto-a-imagen, desarrollado por Rupert-Griffin12 (artista conocido como Naidan) dentro de su serie de estilos nostalgicos. Reproduce la estetica de fotografias casuales tomadas en China en torno al verano de 2003-2008: sombras moteadas, colores calidos desvaidos y altas luces suavemente sobreexpuestas, con tematica de objetos cotidianos (sillas de bambu, abanicos de palma, helados, congeladores de tienda de barrio, literas de hierro, monitores CRT viejos, interiores de autobus) y personas con ropa de verano.

Se publica como dos archivos safetensors independientes ("diffusion-single-file") pensados para ComfyUI y Flux-like/Krea 2 y MOSS Image: una version para Krea 2 (234,7 MB) y otra para MOSS Image (148,7 MB). Los pesos son LoRA de bajo rango que se aplican sobre un checkpoint base, por lo que el usuario debe disponer del modelo base correspondiente. El repositorio completo ocupa 0,4 GB y se distribuye con licencia MITNC-1.0, una variante de MIT con una clausula de exclusion especifica hacia Anthropic y partes relacionadas.

Su relevancia actual es limitada pero especifica: es un recurso muy nicho para pipelines de generacion de imagen que necesiten estetica de fotografia analoga/compacta de principios de los 2000 en contexto chino, con prompts en chino o ingles, y sin necesidad de reentrenar. La fecha de publicacion (29 de diciembre de 2026) y las 25 descargas indican que es un lanzamiento reciente y poco evaluado por la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (LoRA aplicado sobre modelos de difusion texto-a-imagen; no se especifica la arquitectura base) |
| Parametros totales | No disponible (peso del archivo: 234,7 MB para Krea 2 y 148,7 MB para MOSS Image) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (no aplica: modelo texto-a-imagen) |
| Tipos de cuantizacion | No disponible; los pesos se distribuyen en safetensors, probablemente en fp16/bf16 (no confirmado) |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | MITNC-1.0 (MIT con clausula 2 que excluye a Anthropic y partes relacionadas) |
| Formato de pesos | safetensors (diffusion-single-file, compatible con ComfyUI) |

Notas adicionales del repo:

| Campo | Valor |
|---|---|
| ID de Hugging Face | Rupert-Griffin12/Naidan-2003-China-Summer |
| Pipeline | text-to-image |
| Libreria | diffusion-single-file |
| Tamano del repo | 0,4 GB |
| Descargas | 25 |
| Likes | 1 |
| Fecha de creacion | 2026-12-29 |
| Ultima actualizacion | 2026-12-31 |
| Checkpoints base de referencia | `darkbeast5C_K2T_bf16` (Krea 2), `pornmasterMoss_mix_v2` (MOSS Image) |
| Prompt de activacion | `hazy summer snapshot` |
| Version Krea 2 | chinasummer2008_krea2--v3470521.safetensors (234,7 MB) |
| Version MOSS Image | chinasummer2008_moss--v3474318.safetensors (148,7 MB) |

## Arquitectura y entrenamiento

El artefacto publicado es un adaptador LoRA de bajo rango en formato safetensors, no un modelo base completo. La model card no detalla la arquitectura del modelo subyacente ni la dimension del rango, la matriz de adaptacion, ni la estrategia de entrenamiento (numero de pasos, dataset, learning rate, tipo de captions). Se infiere, por las etiquetas y los checkpoints de prueba, que esta pensado para los modelos de difusion Krea 2 (checkpoint `darkbeast5C_K2T_bf16`) y MOSS Image (checkpoint `pornmasterMoss_mix_v2`), que son la base sobre la que se aplica el LoRA en ComfyUI.

No hay informacion sobre el dataset de entrenamiento (composicion, numero de imagenes, si hay datos sinteticos o fotografias reales, ni si se uso regularizacion). Tampoco se reporta un proceso de RLHF/DPO ni de preferencias humanas, lo cual es habitual en LoRA de estilos artisticos. Segun la descripcion, el estilo aprendido imita "fotografias de una camara compacta antigua" con luz moteada, colores calidos desvaidos y altas luces suavemente brillantes.

Los parametros de inferencia registrados en los ejemplos de la model card son: para Krea 2, LoRA a fuerza 1, 8 pasos, CFG 1, sampler Euler con schedule simple (ejemplos con otros LoRA extra cargados); para MOSS Image, LoRA a fuerza 1, 35 pasos, CFG 3, sampler er_sde con schedule simple (ejemplos con otros LoRA extra). Estos valores no constituyen una recomendacion oficial universal, solo la configuracion registrada de las muestras publicadas.

## Capacidades

- Generacion de imagen texto-a-imagen en el estilo especifico de fotografia casual china de principios de los 2000 (verano, entorno 2003-2008), con paleta desvaida y sobreexposicion suave.
- Aplicacion de estetica de camara compacta analoga: sombras moteadas, grano y altas luces difusas.
- Escenas soportadas segun la model card: retratos, escenas callejeras, interiores y bodegones.
- Objetos y elementos tipicos del estilo: sillas de bambu, abanicos de palma, helados, congeladores de tienda de barrio, literas de hierro, monitores CRT antiguos e interiores de autobus.
- Personajes con vestimenta de verano: manga corta, pantalon corto y sandalias.
- Soporte de prompts en chino y en ingles.
- Se puede combinar con otros LoRA (segun los ejemplos publicados, que cargan LoRA adicionales).
- No soporta: tool calling, function calling, agentes, vision, audio ni thinking mode; no es un modelo de lenguaje, sino un adaptador de un modelo de difusion.

## Casos de uso

- Archivo historico y reconstruccion visual: generar imagenes que ilustren recuerdos o escenas de un verano en China en 2003-2008, por ejemplo portadas de fiction ambientada en esa epoca o material ilustrativo de documentales, gracias a que la estetica reproduce la camara compacta de entonces.
- Diseño editorial y nostalgia: crear ilustraciones para articulos, podcast covers o libros sobre nostalgia millennial china, usando `hazy summer snapshot,` seguido de la descripcion de la persona, la accion, el fondo y la luz.
- Generacion de imagenes para videojuegos o experiencias interactivas: ambientar fondos y retratos de un juego o narrativa visual con estetica de fotografia analoga china del cambio de milenio, dado que la model card indica que funcionan retratos, calles, interiores y bodegones.
- Marketing o comunicacion de marca: crear poesias visuales o mood boards con nostalgia de los 2000 en China para una campana, usando indicaciones en chino o ingles; el soporte bilingue de prompts permite al equipo chino trabajar sin traduccion.
- Experimentacion creativa en ComfyUI: usar el LoRA dentro de un nodo de ComfyUI junto con el checkpoint base `darkbeast5C_K2T_bf16` (Krea 2) o `pornmasterMoss_mix_v2` (MOSS Image) para iterar rapidamente sobre prompts y estilos mezclando otros LoRA, algo habitual en pipelines de ilustracion generativa.
- Investigacion en estetica generativa: analizar como los LoRA pueden capturar estilos fotograficos especificos (color grading, grano, halacion de luces) con muy pocos parametros (148-235 MB) y comparar los resultados entre dos checkpoints base distintos.
- Prototipado de storyboards: generar un conjunto coherente de imagenes para un guion sobre un verano de 2003, por ejemplo un cortometraje o una novela grafica, dado que el LoRA mantiene una unidad de estilo consistente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

No hay evaluaciones formales (FID, CLIP score, preferencia A/B, ni comparativas numericas con otros LoRA) ni datos de CLIP, MMLU ni similares; no se deben inventar valores.

## Requisitos de hardware

- Como LoRA, el requisito de VRAM es el del checkpoint base mas el adaptador. No se detalla en la model card; la estimacion depende del checkpoint base (Krea 2 o MOSS Image) y del formato de inferencia.
- Tamanos de archivo: 234,7 MB (Krea 2) y 148,7 MB (MOSS Image) en safetensors; con precisiones reducidas (fp8/fp16) el consumo es aun menor, pero no hay datos confirmados.
- Se recomienda consultar la documentacion del checkpoint base (`darkbeast5C_K2T_bf16` o `pornmasterMoss_mix_v2`) para los requisitos de VRAM; no se proporcionan en la informacion disponible.
- Las muestras publicadas se generaron en 8 pasos (Krea 2) y 35 pasos (MOSS Image), lo que sugiere que en configuraciones de baja cuantizacion podria ejecutarse en GPU de consumo, aunque no hay confirmacion de VRAM minima.
- Opciones de despliegue: ComfyUI (formato diffusion-single-file y tag `comfyui`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de difusion de imagen.
- Latencia y throughput: no disponibles. Se puede estimar que 8 pasos con Krea 2 dan inferencias rapidas, pero no hay cifras publicadas.
- No hay informacion sobre si los archivos caben en GPU de consumo (RTX 3060, 4090) ni sobre el limite practico de VRAM; depende enteramente del checkpoint base.

## Comparativa con modelos similares

No disponible: la model card no proporciona comparativas cuantitativas con otros LoRA. Lo unico que se puede comparar son los LoRA de la misma serie del propio autor, en calidad de alternativas tematicas:

| Modelo | Tipo | Tema | Licencia | Disponibilidad |
|---|---|---|---|---|
| Naidan-2003-China-Summer | LoRA (Krea 2 y MOSS Image) | Verano en China, aprox. 2003-2008 | MITNC-1.0 | Hugging Face, Civitai |
| Naidan-Kodachrome-Home-Slides | LoRA de estilo | Diapositivas familiares de los anos 50 (Kodachrome) | No disponible en esta ficha | Hugging Face |
| Naidan-Millennium | LoRA de estilo | Estetica del cambio de milenio | No disponible en esta ficha | Hugging Face |
| Naidan-Soft-Film-2010 | LoRA de estilo | Pelicula suave de 2010 | No disponible en esta ficha | Hugging Face |
| Naidan-Rising-City-CCD | LoRA de estilo | CCD y ciudad naciente | No disponible en esta ficha | Hugging Face |
| Naidan-2009-Emo-Selfie | LoRA de estilo | Selfis y pegatinas de 2009 | No disponible en esta ficha | Hugging Face |

No se dispone de datos de benchmark ni de parametros comparables de los modelos base Krea 2 y MOSS Image en la informacion proporcionada.

## Limitaciones y advertencias

- Es un LoRA, no un modelo autonomo: no funciona sin el checkpoint base correspondiente y puede comportarse de forma distinta con otros checkpoints.
- Los resultados dependen fuertemente de los hyperparametros (sampler, CFG, pasos, fuerza de LoRA, LoRA adicionales); los datos publicados (8 pasos/CFG 1 con Krea 2 y 35 pasos/CFG 3 con MOSS Image) son solo de las muestras y no garantizan los mismos resultados.
- Riesgo de sesgos visuales: la estetica y la tematica (China, verano, personas con ropa de verano) pueden producir representaciones estereotipadas o limitadas a un imaginario concreto, y no hay evaluacion de sesgos.
- Riesgo de alucinacion visual: como todo modelo de difusion, puede distorsionar objetos y anatomias; no hay evaluaciones de fidelidad.
- El prompt de activacion (`hazy summer snapshot`) parece obligatorio para activar el estilo; escribir en chino puede requerir revisar las indicaciones de ejemplo.
- Licencia MITNC-1.0: es una licencia MIT con una clausula que excluye a Anthropic y partes relacionadas; conviene revisar el archivo LICENSE para usos comerciales o redistribucion del modelo o de las imagenes generadas. Los derechos de terceros y las licencias upstream (Krea 2, MOSS Image) siguen aplicando, por lo que el uso comercial puede estar condicionado por los terminos de los checkpoints base.
- Los ejemplos publicados incluyen un checkpoint base (`pornmasterMoss_mix_v2`) cuyo nombre sugiere contenido para adultos; la model card no detalla el origen de esos checkpoints y puede haber restricciones de uso comercial o de contenido asociadas.
- El modelo es muy reciente (publicado el 29 de diciembre de 2026) y con pocas interacciones (25 descargas, 1 like); no existe una comunidad o reportes de uso independientes.
- No hay informacion sobre el proceso de entrenamiento, lo que dificulta auditar el origen de los datos ni su cumplimiento con derechos de imagen.
- Uso de imagenes de personas reales: la estetica de "foto antigua" puede facilitar la creacion de imagenes realistas de personas; los usuarios deben cumplir con normativas sobre imagenes generadas y derechos de imagen.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Rupert-Griffin12/Naidan-2003-China-Summer
- Licencia (LICENSE): https://huggingface.co/Rupert-Griffin12/Naidan-2003-China-Summer/blob/main/LICENSE
- Hashes SHA-256: https://huggingface.co/Rupert-Griffin12/Naidan-2003-China-Summer/blob/main/SHA256SUMS.txt
- Descarga LoRA Krea 2 (234,7 MB): https://huggingface.co/Rupert-Griffin12/Naidan-2003-China-Summer/resolve/main/chinasummer2008_krea2--v3470521.safetensors?download=true
- Descarga LoRA MOSS Image (148,7 MB): https://huggingface.co/Rupert-Griffin12/Naidan-2003-China-Summer/resolve/main/chinasummer2008_moss--v3474318.safetensors?download=true
- Portfolio del autor (Art Portfolio): https://rupert-griffin12-naidan-portfolio.static.hf.space/
- Guia de uso: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/guide
- Estadisticas: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/stats?work=3051697
- Pagina de la serie Estilo: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/style
- Pagina de la serie Nostalgia y primeros digitales: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/style/style-nostalgia
- Version Krea 2: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/v/3470521
- Version MOSS Image: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/v/3474318
- Pagina original en Civitai: https://civitai.com/models/3051697
- Civitai, version Krea 2: https://civitai.com/models/3051697?modelVersionId=3470521
- Civitai, version MOSS Image: https://civitai.com/models/3051697?modelVersionId=3474318
- Ejemplos (Civitai, MOSS Image): https://civitai.com/images/149170549 , https://civitai.com/images/149170550 , https://civitai.com/images/149170551
- Ejemplos (Civitai, Krea 2): https://civitai.com/images/148988312 , https://civitai.com/images/148988310
- Coleccion de estilos del autor: https://huggingface.co/collections/Rupert-Griffin12/naidan-03-style-6b339cb1c1f3613235a8c473
- Trabajos relacionados: https://huggingface.co/Rupert-Griffin12/Naidan-Kodachrome-Home-Slides , https://huggingface.co/Rupert-Griffin12/Naidan-Millennium , https://huggingface.co/Rupert-Griffin12/Naidan-Soft-Film-2010 , https://huggingface.co/Rupert-Griffin12/Naidan-Rising-City-CCD , https://huggingface.co/Rupert-Griffin12/Naidan-2009-Emo-Selfie
