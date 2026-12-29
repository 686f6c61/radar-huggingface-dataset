# Rupert-Griffin12/Naidan-Hand-Painted-Dungeon-Adventure-Levels

## Resumen

Naidan-Hand-Painted-Dungeon-Adventure-Levels es un LoRA de generacion de imagen texto-a-imagen publicado por Rupert-Griffin12 dentro de la coleccion Naidan, orientado a producir mapas de mazmorra fantastica en vista cenital con estilo pintado a mano. El adaptador ha sido entrenado contra los modelos base Krea 2 y MOSS Image y se distribuye como archivos safetensors de un solo archivo, compatible con ComfyUI y con el ecosistema de difusion estandar.

El modelo resuelve un caso muy concreto: generar cartografia de niveles de juego con corredores, puertas cerradas con llave, mecanismos, monstruos, cofres, escaleras de salida y una barra de estado superior, con un pequeno aventurero masculino adulto integrado en el mapa. Su disparador es la palabra clave `dungeonadventuremale`, y funciona tanto en chino como en ingles, lo que lo hace util para equipos de desarrollo indie que necesitan prototipar niveles o ilustraciones de juego sin contratar arte dedicado.

Es relevante ahora porque los LoRA de un solo archivo y bajo peso (148-235 MB) permiten anadir capacidades de estilo muy especificas a checkpoints de difusion modernos sin reentrenar ni rehospedar modelos completos. El repo ocupa 0,4 GB y se actualizo el 29 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusion texto-a-imagen; modelo base Krea 2 y MOSS Image |
| Parametros totales | no disponible (peso del adaptador: 234,7 MB en version Krea 2; 148,7 MB en version MOSS Image) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; la model card menciona un checkpoint de prueba en fp8 y otro en bf16 |
| Idiomas soportados | zh (chino), en (ingles) |
| Licencia | no disponible en la informacion proporcionada; la model card enlaza a los terminos de uso de Civitai |
| Formato de pesos | safetensors (`diffusion-single-file`) |

## Arquitectura y entrenamiento

Se trata de un LoRA, es decir, un conjunto de matrices de bajo rango que se inyectan en las capas de atencion y proyeccion de un modelo de difusion base sin modificar sus pesos originales. La model card ofrece dos variantes del adaptador: una para Krea 2 (234,7 MB) y otra para MOSS Image (148,7 MB), ambas con el mismo disparador `dungeonadventuremale`. El pipeline declarado es `text-to-image` y la libreria `diffusion-single-file`, lo que implica que los archivos se cargan directamente como un unico safetensors sin necesidad de un repositorio de difusion completo.

No se publica informacion sobre el volumen de imagenes de entrenamiento, la composicion del dataset, el rango del LoRA, la tasa de aprendizaje ni si hubo tecnicas de alineacion como RLHF o DPO. Si se documentan configuraciones de inferencia verificadas en los ejemplos publicados: para Krea 2, checkpoint `darkbeast5c_fp8`, fuerza LoRA 0,85, 8 pasos, CFG 1, sampler Euler con schedule simple; para MOSS Image, checkpoint `pornmasterMoss_mix_v2`, fuerza LoRA 1, 35 pasos, CFG 3, sampler er_sde con schedule simple. La model card recomienda para MOSS un rango de fuerza 0,8-1,0 y una descripcion por regiones del mapa.

## Capacidades

- Generacion texto-a-imagen de mapas de mazmorra en vista cenital con estilo de pintura manual.
- Composicion de elementos de juego: corredores, puertas con cerradura y llave, mecanismos, monstruos, cofres, escaleras de salida y barra de estado superior.
- Representacion de un personaje aventurero masculino adulto como icono pequeno dentro del mapa.
- Control fino mediante prompt estructurado por regiones: corredor central, salas en las cuatro esquinas, numeros de UI en la parte superior.
- Soporte bilingue de prompts en chino y en ingles.
- Integracion en flujos ComfyUI y en pipelines de difusion que acepten LoRA en formato safetensors.
- No dispone de capacidades de razonamiento, codigo, tool calling, agentes ni vision de entrada; es exclusivamente un modelo de generacion de imagen.

## Casos de uso

- Prototipado de niveles para videojuegos indie: generar mapas cenitales completos con puertas, llaves y escaleras para testear mecanicas de exploracion antes de invertir en arte final.
- Concept art de mazmorras: producir ilustraciones de alta fidelidad para pitch decks, tiendas o material de marketing con la estetica pintada a mano del adaptador.
- Generacion de variantes de un mismo nivel: manteniendo el disparador y la descripcion por regiones, obtener multiples disposiciones de salas para un mismo capitulo del juego.
- Creacion de assets para juegos de mesa o rol: mapas imprimibles de calabozos con mobiliario, monstruos y tesoros para partidas de tablero.
- Diseno de UI de juego retro: el LoRA reproduce la barra de estado superior con numeros, util para mockups de interfaz de juegos de rol.
- Ilustracion de fanzines y novelas de fantasia: escenas de mazmorra con personajes y elementos narrativos sin necesidad de un ilustrador.
- Kit de inicio para artistas: base generativa que el ilustrador pule despues en su herramienta de edicion, ahorrando el trabajo de composicion inicial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta configuraciones de inferencia de muestra (pasos, CFG, sampler, checkpoint) sin metricas cuantitativas de calidad, FID, CLIP score ni evaluaciones humanas.

## Requisitos de hardware

- VRAM estimada para inferencia: depende del checkpoint base. Un LoRA de 148-235 MB se carga sobre el modelo base, por lo que la VRAM la determina el checkpoint (Krea 2 o MOSS Image) y la resolucion de generacion, no el adaptador.
- GPU recomendadas: no disponibles en la informacion proporcionada. Los ejemplos usan checkpoints fp8 y bf16, lo que sugiere que se probaron en GPUs capaces de ejecutar modelos de difusion modernos (gama RTX 30/40 o superior); no se especifica modelo concreto.
- Cabe en GPU de consumo: no se confirma en la informacion. La variante fp8 documentada en los ejemplos sugiere viabilidad en GPU de consumo de gama alta, pero no hay dato oficial.
- Opciones de despliegue: ComfyUI (tag explicito `comfyui`), cualquier runtime que cargue safetensors como LoRA en un pipeline de difusion. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a modelos de difusion).
- Latencia y throughput: no disponibles. Los ejemplos publicados indican 8 pasos (Krea 2) y 35 pasos (MOSS Image), que orientan sobre el coste relativo de inferencia en cada base.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Naidan-Hand-Painted-Dungeon-Adventure-Levels | LoRA sobre difusion | adaptador 148,7-234,7 MB | no aplica | no disponible | Hugging Face y Civitai |
| Krea 2 (checkpoint base) | Modelo de difusion texto-a-imagen | no disponible | no aplica | no disponible | usado como base en ejemplos |
| MOSS Image (checkpoint base) | Modelo de difusion texto-a-imagen | no disponible | no aplica | no disponible | usado como base en ejemplos |
| Naidan-RPGMaker-Pixel-Style | LoRA de estilotematico similar | no disponible | no aplica | no disponible | Hugging Face, misma coleccion |

La comparativa directa es limitada porque el adaptador solo tiene sentido cargado sobre su modelo base; no hay datos de parametros, contexto ni benchmarks para los checkpoints de referencia en la informacion proporcionada. Los LoRA hermanos de la coleccion Naidan (RPGMaker Pixel Style, RealPixel RPG, Magic Tower Pixel Puzzle Floors) comparten autor y enfoque pero no se dispone de sus especificaciones tecnicas verificables.

## Limitaciones y advertencias

- Licencia no disponible en la informacion proporcionada. La model card enlaza a los terminos de uso de Civitai; cualquier uso comercial debe verificarse antes de distribuir imagenes generadas.
- No apto para generacion de texto, codigo ni tareas de razonamiento: es un adaptador de difusion puramente visual.
- Solo funciona con los modelos base para los que se entreno (Krea 2 y MOSS Image); usarlo con otros checkpoints puede degradar la calidad o romper la estetica.
- Requiere un prompt por regiones para composiciones complejas; sin estructura, el resultado puede no respetar la disposicion de salas, puertas y barra de estado.
- Sesgo de estilo: el modelo esta disenado para un tema concreto (mazmorra fantastica pintada a mano) y no es generalista.
- Riesgo de alucinacion visual: puede generar elementos incoherentes en la fisica del mapa (puertas sin tabique, escaleras sin salida, numeros de UI ilegibles) porque no hay garantia estructural.
- Los ejemplos publicados usan checkpoints de terceros (`darkbeast5c_fp8`, `pornmasterMoss_mix_v2`); la calidad final depende de estos y de sus propias licencias.
- La model card menciona que algunos ejemplos apilan otros LoRA, lo que puede afectar la reproducibilidad.
- El modelo no tiene evaluacion publicada, por lo que su rendimiento en produccion no esta verificado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Rupert-Griffin12/Naidan-Hand-Painted-Dungeon-Adventure-Levels
- Portafolio del autor: https://rupert-griffin12-naidan-portfolio.static.hf.space/
- Serie Games: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/games
- Guia de uso: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/guide
- Coleccion Naidan-Games: https://huggingface.co/collections/Rupert-Griffin12/naidan-06-games-6b339d23f07f7c529304ba7d
- Estadisticas de descargas: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/stats?work=3009845
- Version Krea 2 en Civitai: https://civitai.com/models/3009845?modelVersionId=3415567
- Version MOSS Image en Civitai: https://civitai.com/models/3009845?modelVersionId=3498621
- Terminos de uso en Civitai: https://civitai.com/models/3009845
- Ejemplo MOSS Image en Civitai: https://civitai.com/images/150894962
- Referencia Krea 2 en el portafolio: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/v/3415567
- Referencia MOSS Image en el portafolio: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/v/3498621
- Modelo relacionado RPGMaker Pixel Style: https://huggingface.co/Rupert-Griffin12/Naidan-RPGMaker-Pixel-Style
- Modelo relacionado RealPixel RPG: https://huggingface.co/Rupert-Griffin12/Naidan-RealPixel-RPG
- Modelo relacionado Magic Tower Pixel Puzzle Floors: https://huggingface.co/Rupert-Griffin12/Naidan-Magic-Tower-Pixel-Puzzle-Floors
