# nulideyanjing123/comfyui-public-loras

## Resumen

`nulideyanjing123/comfyui-public-loras` es un repositorio de Hugging Face que actúa como espejo verificado de licencias de LoRAs publicos para ComfyUI. No es un modelo de lenguaje ni un modelo difusor completo, sino una coleccion de 40 archivos LoRA en formato safetensors que modifican modelos base de generacion de imagenes: Krea 2 y MOSS Image. El autor, nulideyanjing123, ha recopilado los adaptadores y ha documentado la atribucion original de cada uno con enlaces a Civitai.

El problema que resuelve es la trazabilidad de licencias: los LoRAs publicados en plataformas como Civitai pueden acabar redistribuidos sin indicar su origen, y este repositorio mantiene una tabla de atribucion con el fichero, el modelo base, la categoria funcional y la URL original. Es relevante ahora porque la generacion de imagenes con flujos ComfyUI depende intensamente de adaptadores LoRA y la verificacion de licencias es un requisito para su uso comercial.

El repositorio ocupa 11.4 GB y fue creado el 17 de diciembre de 2026, con ultima actualizacion el 18 de diciembre de 2026. Tiene 0 descargas y 0 likes en el momento de la consulta. No dispone de pipeline declarado ni de idiomas especificados, y la licencia figura como "other".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA sobre modelos base de difusion (Krea 2 y MOSS Image); arquitectura del modelo base no disponible |
| Parametros totales | No disponible (adaptadores LoRA individuales; el repo completo ocupa 11.4 GB) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica / no disponible (modelo de generacion de imagenes) |
| Tipos de cuantizacion | No disponible; los LoRA se distribuyen en safetensors, sin cuantizar |
| Idiomas soportados | No disponibles (los prompts dependen del modelo base) |
| Licencia | other (cada LoRA remite a la licencia de su pagina original en Civitai) |
| Formato de pesos | safetensors (.safetensors) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura de los modelos base Krea 2 y MOSS Image en la documentacion proporcionada, ni sobre datos de entrenamiento, numero de tokens, composicion del dataset o uso de RLHF/DPO. Los archivos incluidos son adaptadores LoRA (Low-Rank Adaptation) aplicables a dichos modelos base, con rangos variables: la model card menciona explicitamente `rank16` en `moss_anima_pure_text_slider_rank16.safetensors` y `rank2` en `moss_context_detaile_tweaker_20261018_rank2.safetensors`, y algunos nombres de fichero indican el paso de entrenamiento (`st2000`, `st5000`, `st6000`, `st8000`).

Los LoRAs cubren dos familias de modelo base. La familia Krea 2 agrupa 29 adaptadores y la familia MOSS Image agrupa 11. Las categorias funcionales declaradas en la tabla de atribucion son: "基础库" (biblioteca base), "二次元/细节增强" (anime y mejora de detalle), "游戏场景/概念图" (escenarios de juego y concept art), "游戏角色设计" (diseno de personajes de juego), "道具/武器/资产设计" (props, armas y diseno de assets) y "MOSS 提速工具" (herramienta de aceleracion para MOSS). Destaca `HaDeS-MOSS-Turbo-Fast-4steps-v0.1.safetensors`, orientado a reducir a 4 pasos el muestreo en MOSS Image.

## Capacidades

- Generacion de imagenes mediante adaptadores LoRA aplicados sobre Krea 2 o MOSS Image en ComfyUI.
- Estilizado artistico: adaptadores de estilo como `AfterveilWornMemoryStylev1.0Krea`, `BArtstyle-KREA2-V2-1024` o `krea2-masterpieces-v51`.
- Estetica anime y mejora de detalle: `Detailer-KREA2`, `AddMicroDetails_Krea2_v2`, `MJAnime_K2_v1-000025`, `Krea2_rda v1.2`, `ANIFR-MOSS-V1`, `MOSS_rda moss base1.0` y `SKP_MOS_Dv1`.
- Concept art y escenarios de juego: `Create Concept (Style) Krea2`, `EnvironmentalArt2_c2-st6000`, `houTuIllustrationLoLV1.0_Krea2RawV1.0`, `Aetherwild_MOSS_LoRA`.
- Diseno de personajes de juego: `Anime_character_sheet_krea_2`, `GachaStyleKrea2FINAL`, `dojen_moss_v1`.
- Diseno de props, armas y assets: `sint-isometric-krea2-v1`, `scythe-krea-2-epoch-06`, `WeaponBowByHailoKnight_krea2_3266392_epoch_10`, `KnifePistol-krea-2-epoch-09`, `MOSS_sintalbedo_moss_v2` y `Krea2_sintAlbedoTileableGame_krea10`.
- Control de atributos visuales: `moss_image_color_depth_control` (profundidad de color), `moss_context_detaile_tweaker_20261018_rank2` (ajuste de detalle) y `moss_anima_pure_text_slider_rank16` (slider de texto puro).
- Aceleracion de inferencia en MOSS Image: `HaDeS-MOSS-Turbo-Fast-4steps-v0.1`, orientado a 4 pasos.
- Estetica de cine: `TJFilmMoss_V1` y `电影胶片-TJFilmStyleKrea2_V2` (film analogico).
- No se declaran capacidades de texto, codigo, razonamiento, tool calling, agentes, audio ni vision mas alla de la generacion de imagen del modelo base.

## Casos de uso

- Pipeline de produccion artistica de videojuegos: incorporar `sint-isometric-krea2-v1` o `Krea2_sintAlbedoTileableGame_krea10` en ComfyUI para generar sprites isometricos o texturas repetibles (tileables) para assets del juego.
- Diseno de armas y props: usar `WeaponBowByHailoKnight_krea2_3266392_epoch_10` o `KnifePistol-krea-2-epoch-09` para iterar conceptualmente modelos de armas antes de pasar a modelado 3D.
- Concept art de escenarios: aplicar `EnvironmentalArt2_c2-st6000` o `Create Concept (Style) Krea2` para generar moodboards y conceptos de nivel con una direccion visual consistente.
- Generacion de fiches de personajes: emplear `Anime_character_sheet_krea_2` en ComfyUI para producir hojas de personaje con vistas multiples que sirvan de referencia al equipo de modelado.
- Postprocesado y mejora de detalle en generacion anime: encadenar `Detailer-KREA2` y `AddMicroDetails_Krea2_v2` al final del grafo para incrementar el nivel de detalle sin reentrenar el modelo base.
- Aceleracion de flujos MOSS en prototipado: usar `HaDeS-MOSS-Turbo-Fast-4steps-v0.1` para generar previsualizaciones rapidas en 4 pasos antes de una pasada final con mas pasos de muestreo.
- Control de color y profundidad en ilustracion: aplicar `moss_image_color_depth_control` para guiar la paleta y la profundidad de campo en piezas comerciales.
- Auditoria de licencias en equipos creativos: consultar la tabla de atribucion del repositorio para verificar el origen Civitai de cada LoRA antes de integrarlo en un flujo comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: no disponible de forma especifica. Depende del modelo base (Krea 2 o MOSS Image) y no de los adaptadores LoRA; los LoRA anaden una sobrecarga pequena sobre el modelo base.
- El repositorio completo ocupa 11.4 GB, pero en inferencia solo se carga el LoRA seleccionado junto al modelo base.
- GPU recomendadas: no disponibles en la documentacion proporcionada.
- Cabe en GPU de consumo: no disponible; depende del modelo base, no del LoRA.
- Opciones de despliegue: ComfyUI (etiqueta `comfyui` y uso previsto por la model card). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de difusion.
- Latencia y throughput: no disponibles. `HaDeS-MOSS-Turbo-Fast-4steps-v0.1` apunta a una inferencia en 4 pasos, pero no se documentan tiempos medidos.

## Comparativa con modelos similares

| Aspecto | Este repositorio | Repositorios de LoRA individuales en Hugging Face | Civitai (pagina original) |
|---|---|---|---|
| Contenido | 40 LoRAs de Krea 2 y MOSS Image con atribucion | 1 LoRA por repo, sin agregacion | Pagina de modelo con versionado y comentarios |
| Trazabilidad de licencia | Tabla de atribucion con URL original | Depende del autor individual | Licencia declarada en la plataforma |
| Formato | safetensors | safetensors | safetensors |
| Licencia | other (remision a la licencia original) | Variada | Variada |
| Descargas / popularidad | 0 descargas, 0 likes | Variable | Metrica de la plataforma |

No se dispone de modelos comparables adicionales en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia es "other" y cada adaptador queda sujeto a la licencia de su publicacion original en Civitai. Es obligatorio revisar cada termino antes de un uso comercial; el repositorio solo documenta la atribucion, no concede permisos.
- No es un modelo autonomo: requiere el modelo base Krea 2 o MOSS Image para funcionar, y las prestaciones dependen de dicho modelo.
- No se documentan sesgos, idiomas, resolucion de salida ni parametros de muestreo recomendados.
- Riesgo de alucinacion visual: como cualquier modelo de difusion, puede producir artefactos, anatomia incorrecta o incoherencias en las imagenes generadas.
- Los LoRA de rango bajo (`rank2`, `rank16`) tienen capacidad limitada para aprender conceptos complejos; pueden sobreajustar o degradar la coherencia si se aplica una fuerza elevada.
- No hay garantia de compatibilidad entre el LoRA y versiones concretas de ComfyUI o del modelo base.
- El repositorio no tiene descargas ni likes, por lo que no existe validacion comunitaria en el momento de la consulta.
- El contenido de la model card esta en chino; los nombres de fichero mezclan chino, ingles y transliteraciones, lo que complica el inventario automatizado.

## Enlaces

- Hugging Face: https://huggingface.co/nulideyanjing123/comfyui-public-loras
- Civitai (AfterveilWornMemoryStylev1.0Krea): https://civitai.com/models/2833560?modelVersionId=3197671
- Civitai (BArtstyle-KREA2-V2-1024): https://civitai.com/models/29215?modelVersionId=3220090
- Civitai (K2_Anime_Flat_V20_nnegret): https://civitai.com/models/2741033?modelVersionId=3103017
- Civitai (KREA_MIDJ_1): https://civitai.com/models/2751419?modelVersionId=3095398
- Civitai (Krea2MythD4rkL1nes): https://civitai.com/models/2807075?modelVersionId=3165227
- Civitai (Krea2Rella_c1-st8000): https://civitai.com/models/2752705?modelVersionId=3096998
- Civitai (Krea2VividlySurreal): https://civitai.com/models/930804?modelVersionId=3147918
- Civitai (TJFilmMoss_V1 y TJFilmStyleKrea2_V2): https://civitai.com/models/2840370?modelVersionId=3413455
- Civitai (enaa97 style Krea2 v1 EP5): https://civitai.com/models/2628773?modelVersionId=3220582
- Civitai (feverdream-epoch-07): https://civitai.com/models/2675439?modelVersionId=3418563
- Civitai (krea2-masterpieces-v51): https://civitai.com/models/929497?modelVersionId=3077110
- Civitai (light_c1-st2000): https://civitai.com/models/2908126?modelVersionId=3289034
- Civitai (lzzytest_c1-st6000): https://civitai.com/models/3045511?modelVersionId=3470410
- Civitai (moss_anima_pure_text_slider_rank16): https://civitai.com/models/3008688?modelVersionId=3414043
- Civitai (moss_context_detaile_tweaker): https://civitai.com/models/3007815?modelVersionId=3412961
- Civitai (moss_image_color_depth_control): https://civitai.com/models/3010285?modelVersionId=3416153
- Civitai (si_(wooupp)_000001000): https://civitai.com/models/2767709?modelVersionId=3115551
- Civitai (z3zz4-k2-4_c1-st5000): https://civitai.com/models/2771337?modelVersionId=3120222
- Civitai (Detailer-KREA2): https://civitai.com/models/2729908?modelVersionId=3068874
- Civitai (AddMicroDetails_Krea2_v2): https://civitai.com/models/1377820?modelVersionId=3407019
- Civitai (MJAnime_K2_v1-000025): https://civitai.com/models/640247?modelVersionId=3503586
- Civitai (Krea2_rda v1.2 y MOSS_rda moss base1.0): https://civitai.com/models/2969802?modelVersionId=3381693
- Civitai (ANIFR-MOSS-V1): https://civitai.com/models/3048873?modelVersionId=3521112
- Civitai (Create Concept (Style) Krea2): https://civitai.com/models/1324671?modelVersionId=3443131
- Civitai (EnvironmentalArt2_c2-st6000): https://civitai.com/models/2863372?modelVersionId=3234708
- Civitai (houTuIllustrationLoLV1.0_Krea2RawV1.0): https://civitai.com/models/2876944?modelVersionId=3251198
- Civitai (Aetherwild_MOSS_LoRA): https://civitai.com/models/3037158?modelVersionId=3451319
- Civitai (Anime_character_sheet_krea_2): https://civitai.com/models/2626052?modelVersionId=3109106
- Civitai (GachaStyleKrea2FINAL): https://civitai.com/models/2905380?modelVersionId=3285656
- Civitai (dojen_moss_v1): https://civitai.com/models/3070892?modelVersionId=3497870
- Civitai (sint-isometric-krea2-v1): https://civitai.com/models/3054567?modelVersionId=3474384
- Civitai (scythe-krea-2-epoch-06): https://civitai.com/models/148333?modelVersionId=3429190
- Civitai (WeaponBowByHailoKnight_krea2_3266392_epoch_10): https://civitai.com/models/963061?modelVersionId=3319025
- Civitai (KnifePistol-krea-2-epoch-09): https://civitai.com/models/2993698?modelVersionId=3439965
- Civitai (MOSS_sintalbedo_moss_v2 y Krea2_sintAlbedoTileableGame_krea10): https://civitai.com/models/3049124?modelVersionId=3476030
- Civitai (HaDeS-MOSS-Turbo-Fast-4steps-v0.1): https://civitai.com/models/3038322?modelVersionId=3497918
- Civitai (SKP_MOS_Dv1): https://civitai.com/models/3005005?modelVersionId=3459744
