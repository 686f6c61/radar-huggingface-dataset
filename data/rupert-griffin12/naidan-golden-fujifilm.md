# Rupert-Griffin12/Naidan-Golden-Fujifilm

## Resumen

Naidan-Golden-Fujifilm (金色负片 · Golden Fujifilm) es un LoRA de estilo fotografico publicado por Rupert-Griffin12 dentro de la serie Naidan. No es un modelo de lenguaje ni un modelo fundacional: es un adaptador de bajo rango disenado para replicar la estetica de la pelicula Fujifilm de la era burbuja japonesa de los anos ochenta, con halos rosas y azules saturados, luces suaves, pequenos destellos azules en estrella, tonos menta y lavanda y grano fino.

El repositorio incluye dos variantes del adaptador en formato safetensors, una para cada checkpoint base: Krea 2 (234,7 MB) y MOSS Image (148,7 MB). Ambas se activan con el token de disparo `goldenfujifilm` y se utilizan con LoRA a intensidad 1.0. El modelo esta etiquetado para text-to-image y biblioteca `diffusion-single-file`, con soporte de prompts en ingles y chino.

Su relevancia es acotada pero practica: es un recurso de nicho para ilustradores y disenadores que trabajan en ComfyUI y buscan un look analogico concreto sin entrenar su propio LoRA. Con solo 18 descargas y 1 like a fecha de actualizacion, se trata de un lanzamiento reciente (creado el 29 de diciembre de 2026) y de alcance reducido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelos de difusion text-to-image; no es un modelo autonomo |
| Parametros totales | no disponible (el repo ocupa 0,4 GB; pesos por variante: 234,7 MB en Krea 2 y 148,7 MB en MOSS Image) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica; es un adaptador de difusion) |
| Tipos de cuantizacion | no disponible; los ficheros se distribuyen en safetensors (presumiblemente pesados en bf16/fp16, sin cuantizacion declarada) |
| Idiomas soportados | zh, en |
| Licencia | mitnc-1.0 (campo `license: other`, nombre `mitnc-1.0`) |
| Formato de pesos | safetensors (un fichero por variante: `goldenfujifilm_krea2--v3486675.safetensors` y `goldenfujifilm_moss--v3486694.safetensors`) |

## Arquitectura y entrenamiento

Se trata de un LoRA, es decir, un adaptador de bajo rango que se acopla a un modelo de difusion base ya entrenado. La model card no especifica el rango, los modulos objetivo (por ejemplo, atencion cruzada o proyecciones) ni el hiperparametro alpha del adaptador. Tampoco detalla el numero de imagenes del dataset de entrenamiento, la composicion del mismo ni si se aplico tecnicas como DPO o RLHF sobre el modelo de difusion; esto ultimo resulta poco comun en un LoRA de estilo.

Lo que si documenta la model card son las recetas de inferencia validadas para cada variante. Para Krea 2: checkpoint `darkbeast5C_K2T_bf16`, 8 pasos, CFG 1, muestreador Euler y planificador simple. Para MOSS Image: checkpoint `pornmasterMoss_mix_v2_bf16`, 35 pasos, CFG 3, muestreador er_sde y planificador simple. En ambos casos el LoRA se aplica a intensidad 1.0 y sin otros adaptadores cargados (algunas imagenes de ejemplo si suman otros LoRA, segun la propia model card).

El prompt recomendado por el autor es una concatenacion estricta: comienza con `goldenfujifilm,`, sigue con el numero de personas y los atributos de cada una (etnia, edad adulta 21-24, pelo, ropa), continua con la accion y el escenario, y termina con la frase de efecto usada en el entrenamiento: "Saturated pink and blue light blooms around the windows, with soft highlights, little blue starbursts, mint and lavender tones and fine grain."

## Capacidades

- Generacion de imagenes text-to-image a traves de la aplicacion de un LoRA sobre checkpoints de difusion (Krea 2 y MOSS Image), no de forma autonoma.
- Reproduccion de una estetica fotografica concreta: pelicula Fujifilm de los anos ochenta, tonos dorados y rosados, halos de luz, destellos azules en estrella, grano fino.
- Aplicacion selectiva por escena: la model card indica que funciona mejor con luces altas o sol directo, y en escenarios como skyline nocturno, fiestas, izakayas, pistas de esqui y descapotables.
- Compatibilidad con ComfyUI (etiqueta `comfyui`) y con ficheros unicos de difusion (`diffusion-single-file`).
- Prompts en ingles y en chino.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: no es un modelo de lenguaje.
- No incluye funcionalidades de thinking mode, audio ni vision (mas alla de la generacion de imagen).

## Casos de uso

- Ilustracion editorial con estetica retro: aplicar el LoRA a prompts con sunsets o luces directas para obtener imagenes con halos rosas y azules y destellos en estrella, adecuado para articulos sobre fotografia analogica o cultura pop japonesa de los ochenta.
- Diseno de carteles de fiesta nocturna: la model card identifica fiestas, izakayas y skyline nocturno como escenarios recomendados; el LoRA introduce grano fino y luces saturadas que dan un aspecto de foto de epoca sin trabajo de postprocesado.
- Creacion de moodboards y material de estilo: los prompts documentados en la model card son un punto de partida para generar sets coherentes con una direccion de arte fijada.
- Prototipado de escenas de viaje o deporte: pistas de esqui y descapotables son escenarios explicitamente mencionados, lo que permite generar imagenes de referencia que luego se retocan en un editor.
- Enriquecimiento de un estilo para proyectos personales: al ser un LoRA, puede combinarse con otros adaptadores de la misma serie Naidan (Faded Cool Film, Cross Process Film, Pink Infrared Film, Boomtown Film) para construir paletas coherentes.
- Pruebas de concepto de generacion en ComfyUI: la receta concreta (8 pasos, CFG 1, Euler simple para Krea 2) permite iterar rapido en un equipo domestico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks cuantitativos (FID, CLIP score, LPIPS ni evaluaciones humanas) en la informacion disponible. La model card unicamente documenta cualitativamente las recetas de inferencia y muestra imagenes de ejemplo.

## Requisitos de hardware

- VRAM estimada: no disponible. Al ser un LoRA, el consumo depende del modelo base seleccionado (Krea 2 o MOSS Image) y del frame o resolucion de generacion; el adaptador en si pesa 234,7 MB o 148,7 MB.
- GPU recomendadas: no disponibles. En la practica, la inferencia de difusion en modelos base como Krea 2 o MOSS Image suele requerir GPU con al menos 8-12 GB de VRAM, pero la model card no lo especifica.
- Compatibilidad con consumer GPU: no confirmada por el autor; el punto de control de prueba de Krea 2 (`darkbeast5C_K2T_bf16`) usa bf16, lo que sugiere un requisito de VRAM elevado si se ejecuta en precision completa.
- Opciones de despliegue: ComfyUI (etiqueta explicita), y cualquier cargador que admita LoRA safetensors sobre modelos de difusion. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un LoRA de difusion.
- Latencia y throughput: no disponibles. Las recetas publicadas indican 8 pasos para Krea 2 y 35 pasos para MOSS Image, lo que sugiere tiempos de generacion menores en la variante de Krea 2.

## Comparativa con modelos similares

| Modelo | Categoria | Tamano del adaptador | Base compatible | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Naidan-Golden-Fujifilm | LoRA de estilo fotografico | 234,7 MB (Krea 2) / 148,7 MB (MOSS) | Krea 2, MOSS Image | mitnc-1.0 | Hugging Face + Civitai |
| Naidan-Faded-Cool-Film | LoRA de estilo fotografico | no disponible | no disponible | no disponible | Hugging Face |
| Naidan-Cross-Process-Film | LoRA de estilo fotografico | no disponible | no disponible | no disponible | Hugging Face |
| Naidan-Pink-Infrared-Film | LoRA de estilo fotografico | no disponible | no disponible | no disponible | Hugging Face |
| Naidan-Boomtown-Film-Late-80s-Color-Negative | LoRA de estilo fotografico | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de comparativas cuantitativas ni de modelos externos equivalentes documentados en la informacion proporcionada.

## Limitaciones y advertencias

- La model card advierte de que el texto en letreros de neon tiende a salir borroso; no es adecuado para tareas con texto legible en la imagen.
- Requiere un prompt muy estructurado: token de disparo al inicio, descripcion de personas, accion, escenario y frase de efecto al final. Un prompt fuera de ese formato puede degradar el resultado.
- Los escenarios recomendados son concretos (luces altas, sol directo, skyline nocturno, fiestas, izakayas, pistas de esqui, descapotables); fuera de ellos el estilo puede no aparecer con fuerza o introducir artefactos.
- Sesgos no documentados: la model card no analiza sesgos de representacion ni sesgos culturales.
- Riesgo de alucinacion: no aplica de forma directa al ser un modelo de difusion, pero si existe riesgo de artefactos visuales y de generacion incoherente en composiciones complejas o con muchas personas.
- Contexto e idioma: los prompts funcionan en ingles y chino; no hay informacion sobre el comportamiento en castellano ni sobre longitudes maximas de prompt.
- Restricciones de licencia: la licencia es `mitnc-1.0` (campo `license: other`), no MIT estandar. No se detallan en la informacion proporcionada las condiciones exactas de uso comercial; conviene consultar el fichero LICENSE antes de desplegarlo en produccion.
- Al ser un LoRA, su rendimiento depende del modelo base; los checkpoints de prueba citados (`darkbeast5C_K2T_bf16`, `pornmasterMoss_mix_v2_bf16`) no son los oficiales por defecto de cada familia.
- El modelo tiene un numero muy bajo de descargas (18) y de likes (1), por lo que no hay validacion comunitaria amplia.

## Enlaces

- Hugging Face: https://huggingface.co/Rupert-Griffin12/Naidan-Golden-Fujifilm
- Licencia: https://huggingface.co/Rupert-Griffin12/Naidan-Golden-Fujifilm/blob/main/LICENSE
- Checksums SHA-256: https://huggingface.co/Rupert-Griffin12/Naidan-Golden-Fujifilm/blob/main/SHA256SUMS.txt
- Version Krea 2: https://huggingface.co/Rupert-Griffin12/Naidan-Golden-Fujifilm/resolve/main/goldenfujifilm_krea2--v3486675.safetensors?download=true
- Version MOSS Image: https://huggingface.co/Rupert-Griffin12/Naidan-Golden-Fujifilm/resolve/main/goldenfujifilm_moss--v3486694.safetensors?download=true
- Guia de uso: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/guide
- Portafolio, serie de estilo: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/style
- Portafolio, peliculas y procesado: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/style/style-emulsion
- Estadisticas de descargas: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/stats?work=3063053
- Civitai, modelo: https://civitai.com/models/3063053
- Civitai, version Krea 2: https://civitai.com/models/3063053?modelVersionId=3486675
- Civitai, version MOSS Image: https://civitai.com/models/3063053?modelVersionId=3486694
- Imagenes de ejemplo: https://civitai.com/images/150035608, https://civitai.com/images/150035619, https://civitai.com/images/150035638, https://civitai.com/images/150034952, https://civitai.com/images/150034962
- Obras relacionadas: https://huggingface.co/Rupert-Griffin12/Naidan-Faded-Cool-Film, https://huggingface.co/Rupert-Griffin12/Naidan-Cross-Process-Film, https://huggingface.co/Rupert-Griffin12/Naidan-Pink-Infrared-Film, https://huggingface.co/Rupert-Griffin12/Naidan-Boomtown-Film-Late-80s-Color-Negative
