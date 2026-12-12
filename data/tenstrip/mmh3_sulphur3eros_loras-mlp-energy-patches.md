# TenStrip/MMH3_Sulphur3Eros_Loras-MLP-energy-patches

## Resumen

MMH3_Sulphur3Eros_Loras-MLP-energy-patches es una coleccion de LoRAs (Low-Rank Adapters) extraidos y reescalados por energia para el modelo de generacion de video MiniMax-H3, publicada por el usuario TenStrip en Hugging Face. No se trata de un modelo base, sino de un conjunto de adaptadores de bajo rango que modifican el comportamiento de modelos derivados de MiniMax-H3, concretamente las variantes Sulphur-3 y Eros, que ya incorporan anatomia, desnudos y movimientos generalizados.

La aportacion tecnica principal es el "energy downranking": un proceso de extraccion que conserva unicamente las capas MLP de cada LoRA original, descarta las capas de atencion y reduce el rango efectivo mediante un umbral de energia (por defecto 0.995). El autor sostiene que las LoRAs de H3 entrenadas tienden a apilarse en los bloques 10-30 tanto en atencion como en MLP, y que ese apilamiento desestabiliza el modelo hasta producir colapso visual (desenfoque extremo, rejillas cuadradas) o fallos de dialogo. Al quedarse solo con MLP y bajar el rango, los adaptadores se combinan mejor con modelos fusionados o ajustados.

El repositorio tiene 1,1 GB, esta etiquetado como `not-for-all-audiences` y `text-to-video`, y contiene una docena de LoRAs orientadas a contenido explicito para adultos, con enlaces a sus originales en Civitai. La licencia no esta disponible y el modelo no declara idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRAs de bajo rango extraidas de MiniMax-H3 (solo capas MLP, downranking por energia) |
| Parametros totales | no disponible (adaptadores, no modelo completo) |
| Parametros activos | no aplica |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el script de ejemplo genera rangos 4-8) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Los artefactos son adaptadores LoRA, no un transformer completo. Cada uno se obtiene del LoRA original mediante un script (`resize_lora.py`) que aplica un modo de energia con umbral configurable, un rango nuevo (por ejemplo 8) y un rango minimo (por ejemplo 4), incluyendo exclusivamente la categoria MLP y eliminando el resto de capas. El comando de referencia del autor es `--mode energy --energy-threshold 0.995 --new-rank 8 --rank-floor 4 --include-category mlp`. El autor recomienda validar la fidelidad con `--dry-run`: si la captura cae por debajo del 90-80 %, conviene subir el rango.

La motivacion del diseno es estructural: segun el autor, las LoRAs de H3 se apilan en los bloques 10-30 en atencion y MLP, y la diferencia de forma respecto al resto del modelo no modificado provoca un colapso acumulativo. Las capas MLP transportan buena parte del caracter de audio y movimiento y son mas robustas al apilamiento visual, por lo que conservarlas y recortar atencion reduce el riesgo. El rango maximo recomendado para una LoRA de H3 es aproximadamente 32. No se documentan datos de entrenamiento, numero de tokens ni procesos de RLHF o DPO, ya que los adaptadores heredan el comportamiento de los modelos base Sulphur-3 y Eros.

## Capacidades

- Modificacion de generacion texto-a-video e imagen-a-video sobre modelos derivados de MiniMax-H3 (Sulphur-3, Eros).
- Refuerzo de movimiento y audio: la LoRA Motion booster V2 funciona como control de intensidad de -2 (lento) a +2 (intensidad extrema).
- Estilizacion anime y hentai con refuerzo de audio y movimiento para i2v.
- Refuerzo de fisica de fluidos y eyaculacion (Cum Merge, combinacion de Furry Cumshot y HM Cumshot v2).
- Ajuste de interacciones corporales especificas (breast play, ass jiggle, missionary) condicionado a prompt.
- Refuerzo de conceptos explicitos complejos (penetracion, pullout) y de audio asociado.
- Capacidad de razonamiento visual limitada: VBVR Pro v2 aporta mejora de movimiento 3D o animado, con captura baja por provenir de un LoRA de rango 128.
- No soporta tool calling, function calling ni agentes: es un adaptador de difusion para video, no un LLM.

## Casos de uso

- Postproduccion de video para adultos con modelos fusionados: aplicar las LoRAs sobre Sulphur-3 o Eros para reforzar movimiento y audio sin romper la estructura del modelo, gracias a que solo modifican capas MLP.
- Control de intensidad de movimiento en i2v: usar Motion booster V2 como slider de -2 a +2 para ajustar la energia del movimiento segun la escena.
- Estilizacion anime en pipelines de imagen-a-video: Anime NSFW v0.5 a fuerza 0.7-1.0 refuerza el estilo 2D, el audio y el movimiento cuando se combina con prompt e imagen de entrada.
- Refuerzo de fisica de fluidos en escenas explicitas: Cum Merge a fuerza 1.0 como reforzador de activacion para eyaculacion en planos corporales o faciales, requiriendo prompt directo sobre direccion y destino.
- Ajuste de interacciones corporales concretas: Breast play jiggle v2 o Ass Jiggle a fuerzas de 0.4-1.0 para detallar agarres o empujes segun el prompt.
- Experimentacion con apilamiento de LoRAs en modelos ajustados: el downranking permite combinar varios adaptadores con menor riesgo de colapso visual, algo util para quien investiga la estabilidad de merges en H3.
- Reutilizacion del script de extraccion: el flujo `resize_lora.py` sirve para reducir cualquier LoRA de H3 a su componente MLP con fidelidad controlada, como herramienta de investigacion sobre adaptadores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo aporta observaciones cualitativas sobre fidelidad de captura (90-95 % con rango 8) y sobre el efecto del apilamiento en los bloques 10-30.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Depende del modelo base MiniMax-H3 sobre el que se apliquen las LoRAs, no de los adaptadores (1,1 GB en total para todo el repositorio).
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible; el autor advierte que el script no esta optimizado para configuraciones de memoria reducidas.
- Opciones de despliegue: el autor menciona ModelUtils como alternativa para hacer downranking y eliminar capas no MLP; no se citan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un adaptador de difusion de video.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MMH3_Sulphur3Eros_Loras-MLP-energy-patches | Coleccion de LoRAs MLP para MiniMax-H3 | no disponible | no disponible | no disponible | Hugging Face (0 descargas, 86 likes) |
| LoRAs originales en Civitai (NSFW Unlocked, VBVR Pro v2, Anime NSFW v0.5, etc.) | LoRAs completas de rango alto | no disponible | no disponible | segun cada autor en Civitai | Civitai |
| FusionCow/Sulphur-3 | Modelo base fusionado de H3 | no disponible | no disponible | no disponible | Hugging Face |
| Comfy-Org/MiniMax-H3-Image | Modelo base de MiniMax-H3 | no disponible | no disponible | no disponible | Hugging Face |

La diferencia frente a los originales es el rango reducido, la eliminacion de capas de atencion y el menor tamano, orientados a mejorar el apilamiento sobre modelos fusionados.

## Limitaciones y advertencias

- Contenido explicito para adultos: el repositorio esta marcado `not-for-all-audiences` y todas las LoRAs estan disenadas para material NSFW.
- Licencia no disponible: no hay terminos claros para uso comercial; ademas, los originales provienen de Civitai con condiciones propias de cada autor.
- Dependencia de los modelos base: las LoRAs dependen de Sulphur-3 o Eros, que ya aportan anatomia y movimientos; usadas solas no reproducen esos conceptos.
- Riesgo de colapso si se sube el rango: el autor advierte que rangos superiores a 32 impactan en la trayectoria del modelo y que el exceso de apilamiento MLP produce salidas sin sentido, problemas de dialogo e ignorancia del prompt.
- Fuerzas de uso especificas por LoRA (0.2-1.0, 0.4-0.8, hasta 2.0 en VBVR Pro v2): aplicarlas fuera de rango degrada el resultado.
- El script no esta optimizado para poca memoria y la fidelidad de captura puede caer por debajo del 90-80 %, lo que exige subir el rango.
- Sin datos de benchmarks, idiomas ni sesgos; no hay evaluacion cuantitativa publicada.
- Enlace roto en la documentacion: la entrada de la LoRA "Pe..." queda truncada en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/TenStrip/MMH3_Sulphur3Eros_Loras-MLP-energy-patches
- Modelo base: https://huggingface.co/Comfy-Org/MiniMax-H3-Image
- Modelo base: https://huggingface.co/FusionCow/Sulphur-3
- NSFW Unlocked (The_Midnight_Lab): https://civitai.red/models/2925727/minimax-h3-nsfw-unlocked
- VBVR Pro v2 (MisticRain69): https://civitai.red/models/2497207/h3-ltx-23-i2v-t2v-video-reasoning-lora-vbvr?modelVersionId=3449495
- Anime NSFW v0.5 (tazmannner379): https://civitai.red/models/2861135/2d-anime-style-nsfw-lora-h3?modelVersionId=3386948
- Ass Jiggle (blo01): https://civitai.red/models/2880033/h3-ass-jiggle-i2v
- Breast play jiggle v2 (definitelynotadog): https://civitai.red/models/2856004/breast-play-and-jiggle-for-minimax-h3?modelVersionId=3278283
- Furry Cumshot: https://civitai.red/models/2854342/furry-cumshot-and-cum-physics-for-minimax-h3-ref2va?modelVersionId=3242952
- HM Cumshot v2: https://civitai.red/models/2857340/hmcumshot-cumshot-lora-for-minimax-h3
- FinalCut (Felldude): https://civitai.red/models/2970219/fast-animation-nsfw-minimaxh3?modelVersionId=3365799
- Lactation (2_as_1): https://civitai.red/models/3043582/lactation-lactating-breasts-minimax-h3?modelVersionId=3459759
- Missionary (nsfwstudio): https://civitai.red/models/3071886/missionary-minimax-h3-i2v-lora-or-renderoverse-edition?modelVersionId=3499342
- Motion booster V2 (FourBunny): https://civitai.red/models/2840146/faster-harder-shake-harder-or-h3-motion-boosteranime-edition-update?modelVersionId=3228867
