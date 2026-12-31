# Rupert-Griffin12/Naidan-Shrunk-People

## Resumen

"Shrunk People" (缩小人物) es un LoRA de generacion de imagenes texto-a-imagen desarrollado por el usuario Rupert-Griffin12 dentro de su serie de arte "Naidan". Su proposito es inducir una composicion muy concreta: un personaje diminuto colocado sobre una mesa junto a un objeto cotidiano (un zapato, una palma, un llavero) que actua como referencia de escala, generando un contraste de tamano trabajo en pocas lineas de prompt.

El recurso se distribuye como dos ficheros `.safetensors` de un solo archivo (`diffusion-single-file`), uno entrenado para la familia de checkpoints Krea 2 (234,7 MB) y otro para MOSS Image (148,7 MB). No es un modelo base autonomo: necesita cargarse junto a un checkpoint SDXL/Krea o MOSS, especialmente en ComfyUI, y se activa con la frase disparadora `shrunkmaleconcept`.

Es relevante por su nicho: los LoRA de composicion y escala son utiles para ilustracion, storyboards y concept art, y este tipo de adaptadores ligeros (menos de 250 MB) permiten a ilustradores y estudios pequenos incorporar un estilo muy especifico sin reentrenar. La licencia MITNC-1.0 es inusual y excluye explicitamente a Anthropic y sus afiliados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelos de difusion texto-a-imagen; no se especifica el backbone exacto en la model card |
| Parametros totales | No disponible (el repo pesa 0,4 GB en total; los adaptadores individuales pesan 234,7 MB y 148,7 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (generacion de imagen) |
| Tipos de cuantizacion | No disponible; los ficheros se distribuyen como `.safetensors` |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | MITNC-1.0 (con exclusion de Anthropic y partes relacionadas en la clausula 2) |
| Formato de pesos | `.safetensors` en dos archivos: `shrunkmaleconcept_krea2--v3461407.safetensors` y `shrunkmaleconcept_moss--v3477718.safetensors` |

Datos adicionales del repo: ID `Rupert-Griffin12/Naidan-Shrunk-People`, creado el 2026-12-29, actualizado el 2026-12-31, 27 descargas y 1 like en la fecha de consulta. Tamano total del repositorio: 0,4 GB.

## Arquitectura y entrenamiento

Se trata de dos LoRA independientes entrenados sobre checkpoints de terceros. La model card no documenta el proceso de entrenamiento: no indica numero de imagenes, pasos, tasa de aprendizaje, resolucion, tipo de captions ni si se empleo DreamBooth, LoRA-clip o tecnicas similares. Tampoco especifica la arquitectura interna del backbone (UNet o DiT), aunque las etiquetas `krea2` y `moss-image` y la recomendacion de sampler `er_sde` apuntan a backbones de difusion contemporaneos con soporte de SDXL-like y flujos mas modernos.

Las configuraciones de inferencia si estan documentadas por el autor para cada version: para Krea 2 recomienda LoRA a fuerza 1, 8 pasos, CFG 1 y sampler Euler con schedule simple sobre el checkpoint `darkbeast5C_K2T_bf16`; para MOSS Image recomienda LoRA a fuerza 1, 35 pasos, CFG 3 y sampler `er_sde` con schedule simple sobre `pornmasterMoss_mix_v2_bf16`. Ambas configuraciones son "one recorded setup", es decir, una referencia observada en las imagenes de ejemplo, no necesariamente optima.

## Capacidades

- Generacion texto-a-imagen con un motivo especifico: figuras humanas reducidas a escala de miniatura sobre superficies domesticas.
- Control de composicion por prompt: la frase disparadora `shrunkmaleconcept` induce el patron de "personaje diminuto junto a objeto de referencia".
- Compatibilidad con dos backbones distintos: Krea 2 y MOSS Image, con ficheros separados para cada uno.
- Integracion en ComfyUI (etiqueta `comfyui`) y flujos de difusion de un solo archivo.
- Prompts en chino e ingles.
- Combinable con otros LoRA: los ejemplos de Krea 2 llevan una marca que indica que se apilaron otros adaptadores adicionales.
- No se documentan capacidades de vision, audio, tool calling, agentes ni razonamiento textual.

## Casos de uso

- Ilustracion editorial y de revista: generar rapidamente imagenes de "persona diminuta sobre escritorio" para articulos sobre productividad, miniatura, maquetas o mundos enanos, usando `shrunkmaleconcept` y un objeto de escala en el prompt.
- Concept art para animacion o videojuegos: producir referencias visuales de personajes reducidos en entornos cotidianos para explorar ideas de guion o diseño de niveles.
- Storyboarding de anuncios: escenas de producto donde un personaje enano interactua con un objeto de marca (un movil, un reloj, una zapatilla), con la escala reforzada por la composicion del LoRA.
- Portadas de podcast o YouTube: miniaturas llamativas con contraste de escala extremo, generando 4-8 variantes por sesion y seleccionando la mejor.
- Prototipado de arte para merchandising: bocetos de camisetas, postales o posters con el motivo de "persona diminuta", antes de pasar a ilustracion manual.
- Exploracion creativa en ComfyUI: apilamiento de este LoRA con otros adaptadores de estilo (como indican los ejemplos de Krea 2 con LoRA adicionales cargados) para obtener combinaciones nuevas de escala y estetica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al ser un LoRA de nicho para generacion de imagen, las metricas habituales (FID, CLIP score, MMLU) no aparecen en la model card. El autor solo aporta imagenes de ejemplo y configuraciones de inferencia reproducibles en Civitai.

## Requisitos de hardware

- Los adaptadores pesan 148,7 MB (MOSS) y 234,7 MB (Krea 2), por lo que el cuello de botella real es el checkpoint base sobre el que se cargan, no el LoRA.
- VRAM estimada: no disponible en la model card; depende del checkpoint base (`darkbeast5C_K2T_bf16`, `pornmasterMoss_mix_v2_bf16`) y de la resolucion de salida. Los checkpoints en `bf16` de estas familias suelen requerir entre 8 y 16 GB en funcion de la cuantizacion y del backend.
- GPU recomendadas: no disponibles especificamente; en la practica, cualquier GPU consumer con 8-16 GB (RTX 3060 12 GB, RTX 4070 Ti, RTX 4090) o GPU de datacenter (A100, H100) puede cargar el backbone.
- Cabe en GPU consumer si el checkpoint base se cuantiza o se usa el pipeline en FP16 en una GPU de 12 GB o superior; no hay datos confirmados por el autor.
- Opciones de despliegue: ComfyUI (referido en las etiquetas y en el README), y por formato `.safetensors` cualquier runtime de difusion de un archivo compatible con Krea 2 y MOSS Image. No se menciona vLLM, llama.cpp, Ollama ni TGI (no aplican a modelos de imagen de difusion).
- Latencia y throughput: no disponibles. Las recomendaciones del autor son 8 pasos para Krea 2 y 35 pasos para MOSS Image con LoRA a fuerza 1.

## Comparativa con modelos similares

No disponible. No se han encontrado en la informacion modelos comparables de la misma serie o de la misma categoria especifica (LoRA de escala de personajes reducidos). Obras relacionadas del mismo autor, orientadas a otras tematicas:

| Modelo | Tema | Licencia | Repositorio |
|---|---|---|---|
| Naidan-Real-RPG-Vista | Vista RPG realista | no disponible | Rupert-Griffin12/Naidan-Real-RPG-Vista |
| Naidan-Human-Built-Megastructure | Megastructuras hechas por el hombre | no disponible | Rupert-Griffin12/Naidan-Human-Built-Megastructure |
| Naidan-Giant-People-Real-Streets | Personas gigantes en calles reales | no disponible | Rupert-Griffin12/Naidan-Giant-People-Real-Streets |
| Naidan-Giant-Octopus-Wrap | Pulpo gigante envolviendo escenas | no disponible | Rupert-Griffin12/Naidan-Giant-Octopus-Wrap |

## Limitaciones y advertencias

- No es un modelo autonomo: sin un checkpoint base compatible (Krea 2 o MOSS Image) el LoRA no genera nada util. Usarlo con el backbone incorrecto no funciona con los ejemplos documentados.
- Los ficheros de ejemplo se entrenaron y probaron sobre checkpoints concretos (`darkbeast5C_K2T_bf16` y `pornmasterMoss_mix_v2_bf16`); la transferencia a otros checkpoints de la misma familia no esta verificada.
- La licencia MITNC-1.0 incluye una clausula que excluye a Anthropic y a las partes relacionadas definidas en su seccion 2. Si tu organizacion tiene relacion con esos terceros, revisa la licencia antes de usarlo. El texto completo esta en el fichero LICENSE del repositorio.
- Los derechos de terceros y las licencias upstream de los checkpoints base no se alteran; debes cumplir tambien la licencia de `darkbeast5C_K2T_bf16`, `pornmasterMoss_mix_v2_bf16` y de cualquier otro checkpoint que utilices.
- Riesgo de sesgos y de alucinacion visual: no se han publicado evaluaciones cuantitativas; la tematica "persona diminuta junto a objeto cotidiano" puede producir composiciones incoherentes en prompts ambiguos sobre escala.
- Cobertura de idiomas limitada a chino e ingles; no hay garantias con prompts en castellano.
- Repositorio con muy pocas descargas (27) y un like; no hay evidencia comunitaria de estabilidad, ni hilo de issues ni versiones corregidas mas alla de las dos versiones publicadas.
- El autor advierte que `shrunkmaleconcept` es una frase "starting point, with no requirement implied": no obliga a usarla, pero fuera de ella el efecto del LoRA puede ser debil o inconsistente.
- Algunos ejemplos del README remiten a Civitai sin etiquetas de contenido; revisa las condiciones de la plataforma y las del autor antes de publicar imagenes con personajes diminutos en contextos comerciales o sensibles.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Rupert-Griffin12/Naidan-Shrunk-People
- Fichero Krea 2: https://huggingface.co/Rupert-Griffin12/Naidan-Shrunk-People/resolve/main/shrunkmaleconcept_krea2--v3461407.safetensors
- Fichero MOSS Image: https://huggingface.co/Rupert-Griffin12/Naidan-Shrunk-People/resolve/main/shrunkmaleconcept_moss--v3477718.safetensors
- Licencia: https://huggingface.co/Rupert-Griffin12/Naidan-Shrunk-People/blob/main/LICENSE
- Sumas SHA-256: https://huggingface.co/Rupert-Griffin12/Naidan-Shrunk-People/blob/main/SHA256SUMS.txt
- Portafolio del autor: https://rupert-griffin12-naidan-portfolio.static.hf.space/
- Guia de uso: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/guide
- Serie Scenes: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/scenes
- Landscapes & scale: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/scenes/scenes-landscape
- Estadisticas: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/stats?work=3044870
- Version Krea 2 (portafolio): https://rupert-griffin12-naidan-portfolio.static.hf.space/#/v/3461407
- Version MOSS Image (portafolio): https://rupert-griffin12-naidan-portfolio.static.hf.space/#/v/3477718
- Ficha original en Civitai: https://civitai.com/models/3044870
- Versiones en Civitai: https://civitai.com/models/3044870?modelVersionId=3461407 y https://civitai.com/models/3044870?modelVersionId=3477718
- Imagenes de ejemplo en Civitai: https://civitai.com/images/149386673, https://civitai.com/images/149386672, https://civitai.com/images/149386675, https://civitai.com/images/148515833, https://civitai.com/images/148515831
- Coleccion HF del autor: https://huggingface.co/collections/Rupert-Griffin12/naidan-05-scenes-6b339ce32304652f8bc89099
- Obras relacionadas: https://huggingface.co/Rupert-Griffin12/Naidan-Real-RPG-Vista, https://huggingface.co/Rupert-Griffin12/Naidan-Human-Built-Megastructure, https://huggingface.co/Rupert-Griffin12/Naidan-Giant-People-Real-Streets, https://huggingface.co/Rupert-Griffin12/Naidan-Giant-Octopus-Wrap
