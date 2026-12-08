# wesjos/Anima-ZenlessZoneZero-Lora

## Resumen

Anima-ZenlessZoneZero-Lora es un LoRA de estilo para la familia de modelos de difusion Anima, desarrollada por CircleStone Labs en colaboracion con Comfy Org. Lo publica el usuario wesjos en Hugging Face y su proposito es reproducir el estilo artistico del videojuego *Zenless Zone Zero*: colores saturados y contrastados, lineas gruesas y limpias, escenarios urbanos con rotulacion y personajes estilizados, incluidas criaturas tipo Bangboo.

El modelo no es un modelo generativo autonomo, sino un adaptador que se carga sobre los checkpoints base de Anima (`anima-base-v1.0` o `anima-aesthetic-v1.1`) mediante la libreria diffusers o ComfyUI. Se distribuye en tres variantes de rango (r16, r32 y r64) en formato safetensors, con un tamano de repositorio de aproximadamente 1,5 GB.

Es relevante para quienes ya trabajan con la familia Anima y necesitan un estilo visual concreto sin reentrenar el modelo base: el LoRA se aplica con una palabra de activacion (`zenlesszonezero_style`) y funciona tanto con ella como sin ella, segun indica el autor. El modelo tiene un uso muy nicho y su licencia es "other", por lo que conviene revisar los terminos antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusion Anima |
| Parametros totales | no disponible (tres variantes de rango: r16, r32, r64) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo text-to-image) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (los prompts de demo estan en ingles) |
| Licencia | other |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El adaptador es un LoRA de estilo pensado para inyectarse en los bloques de atencion del UNet de los modelos Anima. El repositorio incluye tres rangos distintos (r16, r32 y r64), lo que permite elegir entre un adaptador mas ligero y otro con mayor capacidad de captura de estilo. La model card no detalla el dataset de entrenamiento, el numero de pasos, la composicion de las imagenes ni si se aplicaron tecnicas de regularizacion o captions especificos; solo se indica que el objetivo es el estilo visual de *Zenless Zone Zero*.

Las recomendaciones de inferencia del autor son: sampler `er_sde` con scheduler `simple`, 30 pasos, CFG 4.0 y resolucion en torno a 1 megapixel (1088x1920 o 1216x832, que coinciden con los buckets de entrenamiento). La fuerza sugerida es 1.0 para la linea r16, 0.8 para la r64 (que segun el autor se pasa a 1.0) y 0.9 como punto de partida para la r32, que no fue ajustada contra renders.

## Capacidades

- Generacion de imagenes text-to-image con el estilo visual de *Zenless Zone Zero* aplicado sobre los checkpoints Anima.
- Transferencia de estilo sobre personajes de otras franquicias: las demos incluyen personajes de Genshin Impact, Honkai Star Rail y Hololive renderizados con la estetica del LoRA.
- Reproduccion de elementos caracteristicos del juego: colores saturados, lineas gruesas, escenarios urbanos con rotulacion y criaturas tipo Bangboo.
- Activacion mediante la palabra clave `zenlesszonezero_style`, aunque el autor senala que funciona como un empuje fuerte y no como un interruptor obligatorio.
- Compatibilidad con ComfyUI (via `LoraLoaderModelOnly`) y con diffusers (`load_lora_weights`).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues en el sentido de un LLM: es exclusivamente un adaptador de difusion para imagen.

## Casos de uso

- Ilustracion de fan art con estetica Zenless Zone Zero: aplicar el LoRA sobre Anima para generar retratos o escenas de personajes con el estilo del juego sin reentrenar el modelo base.
- Creacion de assets para proyectos personales de videojuego o comic: el estilo urbano y de rotulacion del LoRA sirve para fondos de tiendas, carteles y escenarios callejeros.
- Prototipado visual rapido en ComfyUI: con 30 pasos y CFG 4.0 se obtienen renders en torno a 1 MP en flujos de trabajo estandar, utiles para explorar direcciones artisticas antes de producir en alta resolucion.
- Transferencia de estilo cruzada: renderizar personajes de otras franquicias (como muestran las demos con personajes de Genshin o Hololive) con la paleta y el trazo del juego.
- Generacion de variaciones controladas por semilla: las demos documentan semilla, fuerza y checkpoint, lo que facilita reproducir y ajustar resultados en un pipeline de experimentacion.
- Integracion en pipelines de diffusers para automatizar lotes de imagenes con el estilo aplicado, por ejemplo en la generacion de un catalogo de ilustraciones de tematica urbana.
- Exploracion de estilos para artistas que quieran combinar el LoRA con otros adaptadores de la misma familia (Genshin TCG, Panty and Stocking, etc.) publicados por el mismo autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye renders de demostracion con sus ajustes (semilla, fuerza, checkpoint y resolucion), sin metricas cuantitativas como FID, CLIP score ni comparaciones numericas con otros LoRA.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; al ser un LoRA sobre Anima, los requisitos vienen determinados por el checkpoint base, no por el adaptador (que ocupa aproximadamente 1,5 GB en disco para las tres variantes).
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada en la model card; depende del checkpoint base Anima, no del LoRA.
- Opciones de despliegue: ComfyUI (flujo `UNETLoader` -> `LoraLoaderModelOnly` -> `KSampler`) y diffusers con `DiffusionPipeline.from_pretrained` y `load_lora_weights`.
- Latencia y throughput: no disponibles. Los ajustes de referencia son 30 pasos, CFG 4.0 y resolucion de aproximadamente 1 MP.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wesjos/Anima-ZenlessZoneZero-Lora | LoRA de estilo | Anima (CircleStone Labs + Comfy Org) | ~1 MP recomendado | other | Hugging Face y ModelScope |
| wesjos/Anima-Genshin-TCG-Lora | LoRA de estilo | Anima | no disponible | other | Hugging Face |
| wesjos/Anima-PantyAndStocking-Lora | LoRA de estilo | Anima | no disponible | other | Hugging Face |
| wesjos/Anima-SexyFeet-Lora | LoRA de estilo | Anima | no disponible | other | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos adaptadores; la comparacion se limita a tipo de modelo, base y licencia.

## Limitaciones y advertencias

- La model card advierte de contenido NSFW o sugestivo en algunos prompts de demostracion; las imagenes se publican sin recortar y las captions omiten deliberadamente esos terminos.
- Riesgo de sobreajuste del estilo: el autor indica que la variante r64 se pasa a fuerza 1.0 y recomienda 0.8; la r32 no ha sido ajustada contra renders, por lo que su comportamiento es menos predecible.
- La palabra de activacion es un empuje fuerte pero no obligatorio, lo que puede provocar inconsistencia en la aplicacion del estilo segun el prompt.
- No hay informacion sobre sesgos, composicion del dataset de entrenamiento ni evaluaciones de calidad o fidelidad.
- Licencia "other": no se especifican los terminos exactos de uso comercial; es imprescindible revisar las condiciones del autor y del modelo base Anima antes de producir.
- El LoRA depende de los checkpoints Anima (`anima-base-v1.0`, `anima-aesthetic-v1.1`); no funciona de forma autonoma ni con otras familias de difusion.
- No hay datos de benchmarks ni de rendimiento cuantitativo, por lo que la evaluacion de calidad es puramente visual.
- El repositorio tiene un numero muy bajo de descargas (180) y cero likes en el momento de la consulta, lo que limita la validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/wesjos/Anima-ZenlessZoneZero-Lora
- Modelo base: https://huggingface.co/circlestone-labs/Anima
- Checkpoint diffusers del base: https://huggingface.co/circlestone-labs/Anima-Base-v1.0-Diffusers
- Mirror en ModelScope: https://www.modelscope.cn/models/wesjos/Anima-ZenlessZoneZero-Lora
- LoRA hermano (Genshin TCG): https://huggingface.co/wesjos/Anima-Genshin-TCG-Lora
- LoRA hermano (Panty and Stocking): https://huggingface.co/wesjos/Anima-PantyAndStocking-Lora
- LoRA hermano (SexyFeet): https://huggingface.co/wesjos/Anima-SexyFeet-Lora
