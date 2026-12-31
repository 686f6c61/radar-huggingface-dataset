# TenStrip/MMH3_Sulphur3Eros_Loras-MLP-energy-patches

## Resumen

MMH3_Sulphur3Eros_Loras-MLP-energy-patches es una coleccion de adaptadores LoRA extraidos y recomprimidos por el usuario TenStrip a partir de LoRAs populares para los modelos MiniMax-H3 (especificamente las variantes fusionadas Sulphur-3 y Eros). El objetivo tecnico es obtener versiones mas pequenas, de rango reducido y limitadas a capas MLP, que se apilen mejor sobre modelos ya fusionados o afinados sin degradar su estructura interna.

El problema que aborda es el colapso de calidad que aparece al combinar multiples LoRAs de rango alto entrenados sobre las mismas capas: el apilamiento excesivo en las capas de atencion y MLP de los bloques intermedios (aproximadamente 10-30) desplaza la activacion fuera de la distribucion esperada por el resto de la red, produciendo borrosidad extrema, rejillas cuadradas, salida incoherente, problemas de dialogo e ignorancia del prompt. La extraccion por "energy downranking" conserva solo las componentes de mayor energia de las capas MLP, reduciendo el rango maximo efectivo a unos 8-32 y disminuyendo el peso del archivo.

El repositorio tiene 1,3 GB, 116 likes y 0 descargas en el momento de la consulta, fue creado el 15 de noviembre de 2026 y actualizado el 30 de diciembre de 2026. Su pipeline declarado es text-to-video y esta etiquetado como no apto para todo publico. No es un modelo de lenguaje: es un conjunto de adaptadores para generacion de video e imagen a video.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptadores de bajo rango) sobre modelos de difusion MiniMax-H3; extraccion restringida a capas MLP |
| Parametros totales | No disponible (depende de cada LoRA; rangos objetivo de 4 a 8 en las extracciones, con rango maximo recomendado de 32 para H3) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelo de generacion de video; no hay ventana de contexto de texto) |
| Tipos de cuantizacion | No disponible; pesos en safetensors de precision estandar |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Los archivos son LoRAs no entrenados desde cero por el autor: se derivan de LoRAs comunitarios publicados en Civitai y se transforman mediante un script de linea de comandos (`resize_lora.py`) en modo `energy`. El proceso aplica un umbral de energia (por ejemplo 0,995), fija un rango objetivo (por ejemplo 8) con un suelo de rango (`rank-floor` 4), y conserva unicamente la categoria `mlp`, eliminando el resto de capas. El resultado es un adaptador de menor rango que captura aproximadamente el 90-95 % de la fidelidad del original segun el autor. Existe una opcion `--dry-run` para estimar la fidelidad antes de completar la extraccion, y el autor indica que la misma operacion puede hacerse con ModelUtils.

El razonamiento de diseno parte de una observacion empirica del autor: los LoRAs entrenados tienden a concentrarse en los bloques 10-30 tanto en capas de atencion como MLP, y el exceso de apilamiento en atencion es el principal causante del colapso visual. Las capas MLP transportan buena parte del caracter de audio y movimiento y toleran mejor el apilamiento, por lo que limitar los adaptadores a MLP permite sumar conceptos, movimiento y audio sin sobrecargar la estructura del modelo base. Los adaptadores dependen de modelos fusionados (Sulphur-3, Eros) que ya aportan anatomia, desnudez y movimientos generales, y actuan como modificadores o refuerzos sobre ellos. El repositorio incluye extracciones derivadas de LoRAs originales de autores como HearmemanAI, The_Midnight_Lab, MisticRain69, tazmannner379, blo01, ComfyTinker, definitelynotadog, alternative_penguin y Felldude, ademas de una mezcla propia (Cum Merge) entre Furry Cumshot y HM Cumshot v2.

## Capacidades

- Generacion de video texto-a-video e imagen-a-video sobre modelos MiniMax-H3 fusionados (Sulphur-3 y Eros).
- Modificacion de conceptos especificos mediante LoRAs de baja fuerza: estilos 2D/anime, movimientos de camara y cuerpo, fisica de fluidos, cambios de proporciones mediante sliders.
- Refuerzo de audio y de caracteristicas de movimiento, aprovechando que las capas MLP concentran gran parte de la informacion de audio y motion.
- Apilamiento de varios adaptadores con menor riesgo de colapso frente a LoRAs de rango completo, gracias a la restriccion a MLP y al rango reducido.
- Control de fuerza por adaptador recomendado entre 0,2 y 1,0 en la mayoria de casos, con excepciones como el LoRA de razonamiento VBVR Pro v2, cuyo rango original es 128 y que requiere valores cercanos a 2,0 para alcanzar fuerza completa.
- Compatibilidad con flujos ComfyUI (el modelo base declarado es Comfy-Org/MiniMax-H3-Image).
- No hay evidencia de soporte de tool calling, agentes, razonamiento textual ni capacidades multilingues: el pipeline declarado es exclusivamente text-to-video.

## Casos de uso

- Refuerzo de movimiento en generacion de video: aplicar un adaptador de movimiento general a fuerza 0,2-1,0 sobre Sulphur-3 o Eros para aumentar la naturalidad del movimiento sin reentrenar ni sustituir el modelo fusionado.
- Composicion de varios estilos simultaneos: combinar adaptadores de estilo anime, movimiento y audio con fuerzas moderadas (0,4-0,8) aprovechando que la extraccion MLP reduce el colapso que aparece al apilar LoRAs de rango completo.
- Ajuste de proporciones en imagen-a-video: usar el adaptador de variacion de tamano (con rango de fuerza aproximado de -4 a +4, valores tipicos -2 y +2) para controlar proporciones sin distorsionar la salida cuando la fuerza no es extrema.
- Post-procesado de LoRAs existentes: convertir un LoRA propio o de terceros con `resize_lora.py --mode energy --include-category mlp` para obtener una version de rank 8 con un 90-95 % de fidelidad y menor huella en disco y en memoria.
- Investigacion sobre apilamiento de adaptadores: validar con `--dry-run` la fidelidad capturada antes de integrar un LoRA, y estudiar el efecto del rango y de la restriccion a MLP sobre la estabilidad del modelo.
- Produccion de video con requisitos de coherencia de prompt: usar los adaptadores en combinacion con prompts directos de movimiento, ya que el autor advierte que el adaptador refuerza pero no sustituye la descripcion explicita de la accion y su direccion.
- Repositorio de referencia para flujos en ComfyUI: servir como punto de partida para quien quiera reproducir o ampliar mezclas (el autor invita a enviar fusiones con el nombre original o enlace en el mensaje de la contribucion).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica cualitativa aportada por el autor es la fidelidad de captura de la extraccion, estimada en 90-95 % para un rango 8 y un umbral de energia de 0,995, medida mediante `--dry-run` en lugar de con un conjunto de evaluacion estandar.

## Requisitos de hardware

- Tambien es un repositorio de adaptadores LoRA, no de un modelo completo: los adaptadores se cargan junto con el modelo base MiniMax-H3 (Sulphur-3 o Eros), cuya memoria de inferencia determina el requisito real.
- Tamano del repositorio: 1,3 GB en total, repartido entre los archivos safetensors a rango bajo; cada adaptador individual ocupa una fraccion de ese total.
- VRAM para inferencia: no disponible en la informacion proporcionada; depende del checkpoint base y de la resolucion y duracion del video generado.
- GPU recomendadas: no disponibles. El autor indica explicitamente que su script de linea de comandos no esta optimizado para configuraciones de poca memoria.
- Cabe en GPU de consumo: no disponible; la ejecucion de MiniMax-H3 con video es en la practica un flujo de alta memoria, pero no hay cifras confirmadas en la informacion aportada.
- Opciones de despliegue: ComfyUI (modelo base Comfy-Org/MiniMax-H3-Image) y cualquier runtime que soporte LoRA en safetensors sobre MiniMax-H3; no se declara soporte confirmado para vLLM, llama.cpp, Ollama ni TGI, que no corresponden a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Rango / tamano | Restriccion de capas | Dependencia de modelo base | Licencia |
|---|---|---|---|---|---|
| MMH3_Sulphur3Eros_Loras-MLP-energy-patches (este) | Coleccion de LoRA delgados | Rango objetivo 4-8; repo de 1,3 GB | Solo MLP | Sulphur-3 y Eros (MiniMax-H3) | No disponible |
| VBVR Pro v2 (MisticRain69) | LoRA de razonamiento/movimiento | Rango original 128 | Completo | MiniMax-H3 | No disponible en la informacion |
| NSFW Unlocked (The_Midnight_Lab) | LoRA generalista | Rango alto con impacto visual notable | Completo | MiniMax-H3 | No disponible en la informacion |
| FinalCut (Felldude) | LoRA de movimiento y audio | No disponible | Completo | MiniMax-H3 | No disponible en la informacion |

Los adaptadores originales de Civitai listados en la model card son los comparables directos: este repositorio contiene versiones reducidas de ellos. No hay datos de rendimiento comparativo publicados.

## Limitaciones y advertencias

- Contenido no apto para todo publico: la etiqueta `not-for-all-audiences` aplica al repositorio completo y parte de los adaptadores estan orientados a contenido sexual explicito; su uso requiere politicas de moderacion y cumplimiento legal segun la jurisdiccion.
- Licencia no disponible: no se especifica bajo que condiciones pueden usarse, redistribuirse o integrarse en productos. Es un bloqueo para cualquier uso comercial y conviene consultar al autor y a los autores originales de Civitai antes de desplegar.
- Dependencia fuerte del modelo base: los adaptadores presuponen Sulphur-3 o Eros con anatomia y movimientos ya presentes; sobre el modelo MiniMax-H3 sin fusionar el efecto sera parcial o inexistente.
- El autor invita a dar credito a los autores originales de Civitai cuando se publique salida en esa plataforma; algunas referencias originales pueden haber desaparecido, lo que dificulta la trazabilidad.
- Las observaciones sobre los bloques 10-30 y el colapso por apilamiento son presentadas por el autor como empiricas y "sin fundamento teorico establecido" (textual: "Unfounded observation by my H3 experience").
- Las fuerzas de uso recomendadas son heuristica del autor y varian mucho entre adaptadores; aplicar valores altos (por ejemplo 1,0 en NSFW Unlocked o mas de 2,0 en casos de rango 128) puede afectar al prompt y a la estetica.
- Fidelidad no verificable por terceros: no se publican evaluaciones objetivas, solo estimaciones de captura de energia con `--dry-run`.
- Riesgo de artefactos conocidos al sobreapilar: borrosidad extrema, rejilla cuadrada, salida sin sentido, problemas de dialogo e ignorancia del prompt.
- No hay informacion sobre sesgos, idiomas ni comportamiento multilingue; el pipeline no genera texto de forma general.
- El script proporcionado no esta optimizado para maquinas con poca memoria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TenStrip/MMH3_Sulphur3Eros_Loras-MLP-energy-patches
- Modelo base (Comfy-Org): https://huggingface.co/Comfy-Org/MiniMax-H3-Image
- Modelo base (FusionCow/Sulphur-3): https://huggingface.co/FusionCow/Sulphur-3
- HM Cumshot, HearmemanAI: https://civitai.red/models/2857340/hmcumshot-cumshot-lora-for-minimax-h3?modelVersionId=3515758
- NSFW Unlocked, The_Midnight_Lab: https://civitai.red/models/2925727/minimax-h3-nsfw-unlocked
- VBVR Pro v2, MisticRain69: https://civitai.red/models/2497207/h3-ltx-23-i2v-t2v-video-reasoning-lora-vbvr?modelVersionId=3449495
- Anime NSFW v0.5, tazmannner379: https://civitai.red/models/2861135/2d-anime-style-nsfw-lora-h3?modelVersionId=3386948
- Ass Jiggle, blo01: https://civitai.red/models/2880033/h3-ass-jiggle-i2v
- Breast size slider, ComfyTinker: https://civitai.red/models/2920106/boobslider-breast-size-slider-minimax-h3?modelVersionId=3309568
- Breast play jiggle v2, definitelynotadog: https://civitai.red/models/2856004/breast-play-and-jiggle-for-minimax-h3?modelVersionId=3278283
- Cum Facial, alternative_penguin: https://civitai.red/models/2909163/minimax-cumshot?modelVersionId=3290361
- Furry Cumshot, autor original: https://civitai.red/models/2854342/furry-cumshot-and-cum-physics-for-minimax-h3-ref2va?modelVersionId=3242952
- FinalCut (Fast nsfw motion), Felldude: https://civitai.red/models/2970219/fast-animation-nsfw-minimaxh3?modelVersionId=3365799
