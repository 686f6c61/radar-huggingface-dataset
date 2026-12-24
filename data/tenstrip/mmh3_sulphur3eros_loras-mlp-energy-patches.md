# TenStrip/MMH3_Sulphur3Eros_Loras-MLP-energy-patches

## Resumen

MMH3_Sulphur3Eros_Loras-MLP-energy-patches es una coleccion de adaptadores LoRA destilados y reorganizados por el usuario TenStrip a partir de LoRAs de terceros para el modelo base Comfy-Org/MiniMax-H3-Image, pensados para usarse sobre modelos fusionados o afinados como FusionCow/Sulphur-3. El repositorio no contiene un modelo generativo completo, sino una serie de LoRAs de tipo text-to-video reducidas mediante una tecnica propia de "energy downranking" que conserva unicamente las capas MLP.

El objetivo declarado es mejorar el apilamiento de LoRAs sobre modelos H3 ya fusionados: al limitar el rango maximo a 32 y eliminar las capas de atencion, se busca evitar el colapso de la salida (desenfoque extremo, rejillas cuadradas, ignorancia de prompt) que el autor atribuye al sobreapilamiento de capas de atencion en los bloques 10-30. El repositorio pesa 1,3 GB y acumula 107 likes con 0 descargas registradas en el momento de la consulta.

El contenido esta marcado como not-for-all-audiences: los LoRAs proceden de Civitai y cubren conceptos explicitos de video adulto (audio, movimiento, anatomia y fisica de fluidos). La licencia y los idiomas no estan disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptadores de bajo rango) sobre transformer de difusion MiniMax-H3 para video; extraccion MLP-only con rango reducido por energia |
| Parametros totales | No disponible (el repo ocupa 1,3 GB; cada LoRA es un archivo safetensors independiente) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No existe entrenamiento nuevo: los LoRAs son extracciones posteriores al entrenamiento de adaptadores originales publicados en Civitai por distintos autores (HearmemanAI, The_Midnight_Lab, MisticRain69, tazmannner379, blo01, ComfyTinker, definitelynotadog, alternative_penguin, Felldude, entre otros). El procedimiento consiste en filtrar las capas de atencion y conservar unicamente las MLP, aplicando un umbral de energia (por ejemplo 0,995) para reducir el rango por debajo de 8-32.

El script proporcionado (`resize_lora.py`) admite los modos `--mode energy`, `--energy-threshold`, `--new-rank`, `--rank-floor`, `--include-category mlp`, `--dry-run` y `--verbose`. El autor indica que un rango 8 con fidelidad del 90-95 % suele ser suficiente y que un rango superior a 32 en un LoRA H3 degrada la trayectoria del modelo. La premisa tecnica —que las capas MLP toleran mejor el apilamiento que las de atencion y preservan audio y movimiento— es, segun el propio autor, una observacion empirica no contrastada.

## Capacidades

- Modificacion de video text-to-video e image-to-video sobre modelos MiniMax-H3 ya fusionados, mediante LoRAs de concepto.
- Refuerzo de movimiento, fisica corporal y audio generado (voces, sonidos de sexo) en la generacion de video.
- Control de atributos mediante sliders de fuerza (por ejemplo, un slider de tamano mamario con rango aproximado de -4 a +4).
- Estilo anime/hentai 2D, estilizacion 3D y animacion reforzada (LoRA VBVR Pro v2).
- Conceptos explicitos: eyaculacion, penetracion, juguetes y fisica de fluidos, orientados a prompts detallados.
- Soporte de apilamiento combinado de varios LoRAs con fuerzas calibradas por el autor (0,4-1,0 habitual, hasta 2,0 en VBVR Pro v2).
- No dispone de tool calling, agentes, razonamiento multi-paso, vision ni capacidades multilingues propias: es un adaptador, no un modelo conversacional.

## Casos de uso

- Produccion de video adulto con MiniMax-H3 fusionado: apilar dos o tres LoRAs reducidos (por ejemplo, HM Cumshot v4 + Cum Merge a 0,7) para obtener conceptos combinados sin que la salida colapse en desenfoque o rejilla.
- Sustitucion de LoRAs de alto rango (128) en flujos ComfyUI: usar la version destilada de VBVR Pro v2 a fuerza 1,0-2,0 para reforzar movimiento 3D o animado con un peso menor en disco.
- Afinado de modelos fusionados tipo Sulphur-3 o Eros v1: aplicar los parches MLP como modificadores sobre modelos que ya incorporan anatomia y movimiento, evitando reentrenar.
- Control de estilo en pipelines image-to-video: usar Anime NSFW v0.5 entre 0,7 y 1,0 para reforzar estetica 2D, audio y movimiento a partir de una imagen de entrada.
- Ajuste parametrico de atributos en generacion: aplicar el slider de tamano mamario con valores negativos o positivos para variar proporciones sin reescribir el prompt.
- Reproduccion de resultados publicados en Civitai: el repositorio conserva los nombres originales y enlaces para acreditar a los autores, lo que permite reproducir prompts y fuerzas documentadas.
- Flujos de pruebas rapidas con `--dry-run`: validar la fidelidad de una extraccion antes de distribuir un LoRA personalizado por debajo de rango 8.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo aporta una metrica interna de fidelidad de captura (90-95 % con rango 8 sobre el umbral de energia 0,995), que no es comparable con benchmarks estandar.

## Requisitos de hardware

- Los LoRAs son adaptadores: la VRAM depende del modelo base MiniMax-H3 y de la resolucion y duracion del video, no del propio adaptador.
- El repositorio completo ocupa 1,3 GB en disco; cada LoRA individual es de decenas o centenas de MB, muy por debajo de los originales de rango 128.
- GPU recomendadas: no disponible para el modelo base. El script de reescalado es CPU/GPU ligero y el autor advierte que no esta optimizado para configuraciones de poca memoria.
- No cabe en consumer GPU por si solo: requiere cargar el modelo H3 fusionado completo, cuyos requisitos no se detallan en la informacion disponible.
- Despliegue: flujos ComfyUI (el autor menciona ModelUtils como alternativa grafica al script); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a pesos de adaptadores de difusion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| MMH3_Sulphur3Eros_Loras-MLP-energy-patches | Coleccion de LoRAs MLP-only | No disponible (1,3 GB total) | No disponible | Fidelidad interna 90-95 % a rango 8 | No disponible | Hugging Face (0 descargas, 107 likes) |
| LoRAs originales de Civitai (HM Cumshot, VBVR Pro v2, etc.) | LoRAs de rango completo (hasta 128) | No disponible | No disponible | Mayor fuerza por unidad, mayor riesgo de colapso al apilar | Segun autor en Civitai: no disponible | Civitai |
| FusionCow/Sulphur-3 | Modelo base fusionado | No disponible | No disponible | No disponible | No disponible | Hugging Face |
| Comfy-Org/MiniMax-H3-Image | Modelo base H3 | No disponible | No disponible | No disponible | No disponible | Hugging Face |

## Limitaciones y advertencias

- Contenido not-for-all-audiences: los LoRAs cubren material sexual explicito y pueden no ser apropiados para entornos de trabajo ni para uso comercial sin revision.
- Licencia no disponible: no es posible determinar si se permite uso comercial; los derechos de los LoRAs originales pertenecen a sus autores en Civitai.
- La tecnica de downranking energetico y la hipotesis sobre el apilamiento de capas de atencion son observaciones del autor sin validacion publicada.
- La fidelidad de captura del 90-95 % implica perdida deliberada de parte del concepto original; fuerzas de uso distintas a las recomendadas pueden degradar la salida.
- Riesgo de artefactos conocidos por el autor: desenfoque extremo, rejilla cuadrada, salida incoherente, problemas de dialogo e ignorancia de prompt cuando se sobreapilan LoRAs o se superan rangos o fuerzas.
- Los modelos fusionados Sulphur-3 o Eros v1 son dependencias implicitas: los LoRAs actuan como modificadores y no incorporan anatomia ni movimiento por si mismos.
- Varias afirmaciones del README no estan cuantificadas y algunas referencias a LoRAs originales estan marcadas como no encontradas o desaparecidas de Civitai.
- El script no esta optimizado para memoria baja; el repositorio no incluye documentacion de requisitos del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/TenStrip/MMH3_Sulphur3Eros_Loras-MLP-energy-patches
- Modelo base: https://huggingface.co/Comfy-Org/MiniMax-H3-Image
- Modelo base fusionado: https://huggingface.co/FusionCow/Sulphur-3
- HM Cumshot (HearmemanAI): https://civitai.red/models/2857340/hmcumshot-cumshot-lora-for-minimax-h3?modelVersionId=3515758
- NSFW Unlocked (The_Midnight_Lab): https://civitai.red/models/2925727/minimax-h3-nsfw-unlocked
- VBVR Pro v2 (MisticRain69): https://civitai.red/models/2497207/h3-ltx-23-i2v-t2v-video-reasoning-lora-vbvr?modelVersionId=3449495
- Anime NSFW v0.5 (tazmannner379): https://civitai.red/models/2861135/2d-anime-style-nsfw-lora-h3?modelVersionId=3386948
- Ass Jiggle (blo01): https://civitai.red/models/2880033/h3-ass-jiggle-i2v
- Breast size slider (ComfyTinker): https://civitai.red/models/2920106/boobslider-breast-size-slider-minimax-h3?modelVersionId=3309568
- Breast play jiggle v2 (definitelynotadog): https://civitai.red/models/2856004/breast-play-and-jiggle-for-minimax-h3?modelVersionId=3278283
- Cum Facial (alternative_penguin): https://civitai.red/models/2909163/minimax-cumshot?modelVersionId=3290361
- Furry Cumshot (usado en Cum Merge): https://civitai.red/models/2854342/furry-cumshot-and-cum-physics-for-minimax-h3-ref2va?modelVersionId=3242952
- FinalCut (Felldude): https://civitai.red/models/2970219/fast-animation-nsfw-minimaxh3?modelVersionId=3365799
