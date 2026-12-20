# SimpleTuner/hdit-plus-512px-edit-moe-10e

## Resumen

`SimpleTuner/hdit-plus-512px-edit-moe-10e` es un ajuste fino (finetune) de rango completo derivado de `SimpleTuner/hdit-plus-512px-edit`, un modelo de difusion de la familia HDiT+ (Hybrid Diffusion Transformer) orientado a generacion y edicion de imagenes condicionada por texto y por una descripcion estructurada en JSON. Lo publica el proyecto SimpleTuner, una herramienta de entrenamiento de modelos de difusion, y se distribuye en formato diffusers con pesos safetensors.

El modelo resuelve tareas de text-to-image e image-to-image con un prompt estructurado que incluye descripcion de alto nivel, estilo, paleta de colores y descomposicion composicional con cajas delimitadoras (`bbox`) por elemento. Es relevante porque ejemplifica el uso de prompts JSON con control composicional explicito, algo poco comun en modelos de difusion de codigo abierto, y porque su nombre indica una variante MoE (mixture of experts) entrenada durante 10 epocas sobre un conjunto de datos mixto de imagenes y edicion.

El repositorio ocupa 363,7 GB y acumula 15.550 descargas, aunque la model card no publica el numero de parametros, la longitud de contexto ni los idiomas soportados. La licencia es `other`, sin terminos detallados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HDiT+ (Hybrid Diffusion Transformer), variante MoE segun el nombre del modelo; detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (prompt estructurado en JSON, sin limite documentado) |
| Tipos de cuantizacion | no disponible (la model card solo muestra carga en bf16) |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | safetensors (formato diffusers); se menciona tambien un archivo `.pt` para continuar el finetune |
| Pipeline | text-to-image (tambien etiquetado como image-to-image) |
| Tamano del repositorio | 363,7 GB |
| Tipo de prediccion | flow matching |
| Resoluciones de validacion | 256x256, 512x512, 1024x1024 |

## Arquitectura y entrenamiento

El modelo es un finetune de rango completo de `SimpleTuner/hdit-plus-512px-edit`, con arquitectura HDiT+ y prediccion por flow matching (`flow_matching[]`). El nombre indica una configuracion MoE, aunque la model card no detalla el numero de expertos, la politica de enrutamiento ni el numero de parametros. El text encoder no fue entrenado durante este finetune y puede reutilizarse el del modelo base para inferencia.

El entrenamiento se realizo durante 15.987 pasos con learning rate 0,0002 (esquema `constant_with_warmup`, 100 pasos de warmup), gradiente maximo 2,0, batch efectivo de 1024 (micro-batch 32, 1 paso de acumulacion, 32 GPUs), gradient checkpointing activado y optimizador `adamw_bf16` con `mup=true` y `eps=1e-8`. La precision de los parametros entrenables fue BF16 puro y la del modelo base `no_change`. La probabilidad de caption dropout fue del 0 %. Se activo el modo XM con 2 candidatos, seleccion por muestra, objetivo de ruido y block size 0.

El conjunto de datos combina fuentes sinteticas y reales: `monet-512`, `midjourney-v6-512`, `dalle3-512`, `scaleedit-edits`, `e621-2024`, `photo-aesthetics`, `photo-anatomy`, `multigen-depth`, `dw-pose`, `open-pose`, `danbooru-pose` y `cc12m-structured-128`. El numero de muestras aceptadas por dataset no se publica. El prompt de validacion es un JSON con descripcion de alto nivel, estilo, paleta y elementos con `bbox`, lo que confirma que el modelo espera prompts estructurados y no solo texto libre.

## Capacidades

- Generacion de imagenes a partir de texto (text-to-image) con prompts estructurados en JSON.
- Edicion de imagenes (image-to-image), segun las etiquetas del repositorio.
- Control composicional explicito mediante cajas delimitadoras (`bbox`) por elemento en el prompt.
- Especificacion de estilo, iluminacion, medio, estetica y paleta de colores en el prompt.
- Generacion a multiples resoluciones: 256x256, 512x512 y 1024x1024 en validacion.
- Inferencia con CFG (`guidance_scale=3.0` en validacion) y sampler `FlowMatchEulerDiscreteScheduler`.
- Pesos EMA disponibles en safetensors para inferencia y en `.pt` para continuar el finetune.
- Soporte de prompt negativo (vacio en el ejemplo de la model card).
- No se documentan capacidades de tool calling, agentes, vision de entrada ni audio.

## Casos de uso

- Generacion de imagenes con control composicional: usar el prompt JSON con `bbox` para colocar objetos en posiciones concretas, util en prototipado de escenas y diseno de producto donde importa la ubicacion de cada elemento.
- Edicion de imagenes por descripcion: aprovechar la etiqueta image-to-image y el dataset `scaleedit-edits` para modificar escenas existentes mediante instrucciones estructuradas.
- Creacion de datasets sinteticos etiquetados: generar pares imagen-descripcion JSON con paleta y bounding boxes para entrenar detectores o modelos de captioning.
- Prototipado de estilos fotograficos: el campo `style_description` permite fijar iluminacion, medio y estetica, adecuado para explorar variaciones de estilo en pipelines de diseno.
- Generacion de imagenes a baja resolucion para iteracion rapida: la validacion a 256x256 permite ciclos de prueba economicos antes de renderizar a 1024x1024.
- Investigacion en modelos de difusion MoE: el checkpoint sirve como referencia reproducible de un finetune MoE con flow matching y prompt estructurado.
- Continuacion de finetune: el archivo `.pt` de EMA y los pesos completos permiten reanudar el entrenamiento con SimpleTuner sobre datos propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamano del repo es de 363,7 GB, pero la model card no desglosa el tamano de los pesos ni el numero de parametros, por lo que no se puede estimar con rigor.
- GPU recomendadas: no disponible. El ejemplo de inferencia usa `torch.bfloat16` y selecciona `cuda`, `mps` o `cpu` segun disponibilidad.
- Cabe en GPU de consumo: no disponible; el ejemplo no especifica requisitos minimos.
- Opciones de despliegue: pipeline `HDiTPlusPipeline` de `simpletuner.helpers.models.hdit_plus.pipeline`, compatible con `diffusers`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (son herramientas para LLM, no para difusion).
- Latencia y throughput: no disponibles. La validacion usa 30 pasos de inferencia con `FlowMatchEulerDiscreteScheduler` y CFG 3.0.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones de parametros de este modelo, y la informacion proporcionada no incluye modelos comparables de la misma familia HDiT+ ni de difusion con prompt JSON estructurado. Por tanto, la comparativa cuantitativa no esta disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| SimpleTuner/hdit-plus-512px-edit-moe-10e | no disponible | no disponible | other | Hugging Face (diffusers) |
| SimpleTuner/hdit-plus-512px-edit (base) | no disponible | no disponible | other | Hugging Face |
| Alternativas de difusion text-to-image | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, pero el dataset incluye `e621-2024` y la etiqueta `not-for-all-audiences`, lo que implica contenido para adultos y posibles sesgos derivados de esas fuentes.
- Riesgo de alucinacion visual y de fidelidad al prompt: no hay benchmarks publicados que cuantifiquen la adherencia al prompt estructurado.
- El modelo espera prompts en formato JSON con campos concretos; prompts de texto libre pueden degradar la calidad o ignorar la estructura composicional.
- Idiomas soportados no disponibles; no se garantiza el comportamiento multilingue.
- Licencia `other` sin terminos detallados en la informacion disponible: es imprescindible revisar el archivo de licencia del repositorio antes de cualquier uso comercial.
- El text encoder no fue entrenado en este finetune; reutilizar el del modelo base es obligatorio para inferencia correcta.
- Los pesos EMA pueden dar resultados mas redondeados pero parecer menos entrenados que el modelo completo.
- El tamano del repositorio (363,7 GB) implica requisitos de almacenamiento y transferencia elevados.
- No se documentan limitaciones de contexto ni de resolucion maxima mas alla de las resoluciones de validacion (hasta 1024x1024).

## Enlaces

- Hugging Face: https://huggingface.co/SimpleTuner/hdit-plus-512px-edit-moe-10e
- Modelo base: https://huggingface.co/SimpleTuner/hdit-plus-512px-edit
- Proyecto SimpleTuner (referenciado en la model card): no disponible como URL en la informacion proporcionada
