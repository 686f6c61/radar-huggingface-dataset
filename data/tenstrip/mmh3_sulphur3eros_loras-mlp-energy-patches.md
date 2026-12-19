# TenStrip/MMH3_Sulphur3Eros_Loras-MLP-energy-patches

## Resumen

MMH3_Sulphur3Eros_Loras-MLP-energy-patches es una coleccion de adaptadores LoRA derivados por el usuario TenStrip a partir de LoRAs de terceros para el modelo de generacion de video MiniMax-H3, publicados en el repositorio de Hugging Face del autor bajo el identificador TenStrip/MMH3_Sulphur3Eros_Loras-MLP-energy-patches. No se trata de un modelo base, sino de un paquete de LoRAs reformateados mediante una tecnica de "energy downranking" que reduce el rango maximo a valores en torno a 8-32 y restringe las capas modificadas a las capas MLP, eliminando las capas de atencion.

El problema que resuelve es el colapso de calidad que se produce al apilar varios LoRAs sobre un mismo modelo de video: segun el autor, los LoRAs entrenados tienden a concentrarse en los bloques 10-30 del modelo, tanto en atencion como en MLP, y el exceso de apilamiento en atencion empuja esos bloques fuera de la distribucion esperada, produciendo borrosidad extrema, artefactos de rejilla cuadrada o salidas destruidas. Al conservar solo las capas MLP con rango reducido, los LoRAs se vuelven mas pequenos, apilan mejor y actuan como modificadores sobre modelos ya fusionados como Sulphur3 o Eros.

El repositorio ocupa 1,3 GB, esta etiquetado como text-to-video y not-for-all-audiences, y su contenido es marcadamente NSFW: los LoRAs incluidos cubren conceptos explicitos, sonido y movimiento adulto. Se distribuye sin licencia declarada y sin idiomas declarados, y depende de los modelos base Comfy-Org/MiniMax-H3-Image y FusionCow/Sulphur-3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre modelo de generacion de video (base MiniMax-H3); extraccion limitada a capas MLP |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el script de extraccion admite rango configurable, p. ej. rango 8 con suelo de rango 4) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El paquete no entrena un modelo desde cero: aplica una transformacion post-hoc sobre LoRAs existentes. El script `resize_lora.py` ejecuta un modo `energy` con umbral de energia (por ejemplo 0.995), rango objetivo (por ejemplo 8), suelo de rango (por ejemplo 4) y filtro `--include-category mlp`, de modo que se conservan unicamente las capas MLP y se descartan las de atencion. El autor indica que un LoRA H3 no deberia superar rango 32, y que rangos menores reducen el riesgo de sobreapilamiento.

La motivacion tecnica declarada es que las capas MLP transportan buena parte del caracter de audio y movimiento y son mas robustas al apilamiento de cambios visuales, mientras que las capas de atencion son la causa habitual del colapso. Los LoRAs resultantes dependen de modelos fusionados (Sulphur3, Eros) que ya incorporan anatomia, desnudez y movimientos generales, y actuan como refuerzo o modificador. El autor recomienda validar la fidelidad con `--dry-run`: si el rango 8 captura aproximadamente el 90-95 % de la energia, se considera suficiente; si la captura cae por debajo del 80-90 %, conviene subir el rango. No se documentan datos de entrenamiento, numero de tokens, composicion del dataset ni uso de RLHF o DPO, porque no hay entrenamiento nuevo.

## Capacidades

- Modificacion de conceptos, movimiento y audio sobre modelos de video MiniMax-H3 fusionados, mediante LoRAs de bajo rango.
- Apilamiento de multiples LoRAs con menor riesgo de colapso que los LoRAs originales de rango alto.
- Refuerzo de conceptos explicitos NSFW (eyaculacion, lactancia, estilos anime/hentai, movimiento adulto) segun la lista de LoRAs incluida.
- Refuerzo de movimiento y audio en generacion imagen-a-video (i2v) y texto-a-video (t2v).
- Compatibilidad con flujos de trabajo de ComfyUI y con utilidades como ModelUtils para downranking y filtrado de capas.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingue: no disponible.

## Casos de uso

- Generacion de video para adultos con control de conceptos: aplicar el LoRA de eyaculacion (HM Cumshot v4) a fuerza 0,7 junto con el Cum Merge para obtener fisica y aspecto del fluido en planos corporales o faciales sobre modelos Eros.
- Refuerzo de movimiento y audio en i2v: usar Anime NSFW v0.5 a fuerza 0,7-1,0 sobre una imagen de entrada para reforzar estilo 2D, sonido y movimiento en modelos Sulphur3.
- Incremento de movimiento general en escenas adultas: combinar FinalCut a 0,2-1,0 para aumentar movimiento, voz excitada y sonidos sexuales sin cambiar la estetica base.
- Ajuste fino de detalle anatomico: aplicar Breast play jiggle v2 a 0,4-1,0 para controlar el detalle de agarre con manos segun el prompt.
- Estilizacion y secuencias explicitas complejas: usar NSFW Unlocked a 0,4-0,8 para reforzar conceptos como penetracion o audio sin los efectos visuales indeseados que aparecen a fuerza 1,0.
- Mejora de razonamiento de movimiento en video: aplicar VBVR Pro v2 a fuerza 2,0 (su captura es baja porque el original tiene rango 128) para obtener movimiento mas 3D o animado.
- Flujo de trabajo de curacion de LoRAs: reejecutar `resize_lora.py` con distintos rangos y umbrales de energia para producir variantes mas ligeras y apilables de LoRAs propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 1,3 GB, pero el requisito real de VRAM depende del modelo base MiniMax-H3 y del pipeline de video, no del LoRA; no se proporcionan cifras de VRAM.
- No se indican GPU recomendadas (A100, H100, RTX 4090, etc.) en la informacion disponible.
- El autor advierte que el script de reempaquetado es una version simple de linea de comandos "no optimizada para configuraciones de memoria pequenas".
- Opciones de despliegue: ComfyUI (etiqueta base_model Comfy-Org/MiniMax-H3-Image) y ModelUtils para downranking y filtrado de capas; no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un LoRA de video.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Rango / tamano | Capas modificadas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MMH3_Sulphur3Eros_Loras-MLP-energy-patches | Paquete de LoRAs extraidos | Rango objetivo 8 (suelo 4), repo 1,3 GB | Solo MLP | no disponible | Hugging Face (TenStrip) |
| LoRAs originales de Civitai (HM Cumshot, NSFW Unlocked, VBVR Pro v2, etc.) | LoRAs individuales | Hasta rango 128 en VBVR Pro v2 | Atencion y MLP | segun autor original (no disponible) | Civitai |
| FusionCow/Sulphur-3 | Modelo base fusionado | no disponible | Modelo completo | no disponible | Hugging Face |
| Comfy-Org/MiniMax-H3-Image | Modelo base de imagen/video | no disponible | Modelo completo | no disponible | Hugging Face |

La diferencia clave frente a los LoRAs originales es el rango reducido y la restriccion a capas MLP, que segun el autor mejora el apilamiento y evita el colapso, a costa de depender de un modelo base ya fusionado.

## Limitaciones y advertencias

- Contenido explicitamente NSFW: el repositorio esta etiquetado not-for-all-audiences y todos los LoRAs listados son de tematica sexual adulta.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; ademas, los LoRAs derivan de trabajos de terceros en Civitai cuyos terminos no se detallan.
- Dependencia de modelos base concretos: los LoRAs estan pensados para Sulphur3 o Eros fusionados; su comportamiento en otros modelos H3 no esta documentado.
- Riesgo de sobreapilamiento: el autor advierte de que el exceso de MLP produce salidas sin sentido, problemas de dialogo e ignorancia del prompt, y el exceso de atencion produce borrosidad, rejilla cuadrada o salida destruida.
- Fuerzas de uso muy variables segun el LoRA (desde 0,2 hasta 2,0), lo que exige ajuste manual por caso.
- Captura de energia incompleta en LoRAs de rango muy alto (VBVR Pro v2, rango 128): el resultado no reproduce el efecto completo del original.
- El script de reempaquetado no esta optimizado para memoria reducida.
- No hay datos de sesgos, alucinacion, idiomas ni evaluacion cuantitativa.
- Algunos enlaces originales de Civitai pueden haber desaparecido (el autor indica que no encuentra el modelo FinalCut original).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/TenStrip/MMH3_Sulphur3Eros_Loras-MLP-energy-patches
- Modelo base Comfy-Org/MiniMax-H3-Image: https://huggingface.co/Comfy-Org/MiniMax-H3-Image
- Modelo base FusionCow/Sulphur-3: https://huggingface.co/FusionCow/Sulphur-3
- HM Cumshot (HearmemanAI): https://civitai.red/models/2857340/hmcumshot-cumshot-lora-for-minimax-h3?modelVersionId=3515758
- NSFW Unlocked (The_Midnight_Lab): https://civitai.red/models/2925727/minimax-h3-nsfw-unlocked
- VBVR Pro v2 (MisticRain69): https://civitai.red/models/2497207/h3-ltx-23-i2v-t2v-video-reasoning-lora-vbvr?modelVersionId=3449495
- Anime NSFW v0.5 (tazmannner379): https://civitai.red/models/2861135/2d-anime-style-nsfw-lora-h3?modelVersionId=3386948
- Ass Jiggle (blo01): https://civitai.red/models/2880033/h3-ass-jiggle-i2v
- Breast play jiggle v2 (definitelynotadog): https://civitai.red/models/2856004/breast-play-and-jiggle-for-minimax-h3?modelVersionId=3278283
- Cum Facial (alternative_penguin): https://civitai.red/models/2909163/minimax-cumshot?modelVersionId=3290361
- Furry Cumshot: https://civitai.red/models/2854342/furry-cumshot-and-cum-physics-for-minimax-h3-ref2va?modelVersionId=3242952
- FinalCut (Felldude): https://civitai.red/models/2970219/fast-animation-nsfw-minimaxh3?modelVersionId=3365799
- Lactation (2_as_1): https://civitai.red/models/3043582/lactation-lactating-breasts-minimax-h3?modelVersionId=3459759
