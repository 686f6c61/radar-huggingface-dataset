# wesjos/Anima-SexyFeet-Lora

## Resumen

Anima-SexyFeet-Lora es un adaptador LoRA de estilo y composicion para la familia de modelos de difusion Anima, desarrollada por CircleStone Labs en colaboracion con Comfy Org. Lo publica el usuario wesjos en Hugging Face y esta orientado a la generacion de imagenes text-to-image con enfasis en composiciones centradas en pies, con contenido NSFW explicito segun advierte el propio autor.

El adaptador no es un modelo autonomo: se carga sobre los checkpoints oficiales de Anima (`anima-base-v1.0`, `anima-aesthetic-v1.1` o `anima-turbo-v1.1`) mediante `LoraLoaderModelOnly` en ComfyUI o `load_lora_weights` en diffusers. El repositorio ocupa 0,2 GB e incluye el fichero `super_feet_anima.safetensors`, que es un adaptador exclusivo del bloque DiT (no contiene claves CLIP).

Su relevancia es limitada y de nicho: se trata de un LoRA comunitario de bajo coste computacional que demuestra como un adaptador pequeno puede transferirse entre variantes derivadas de una misma linea base (Base, Aesthetic y Turbo) sin reentrenamiento. La licencia es "other" y el autor indica explicitamente que el uso es no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre modelo de difusion DiT (familia Anima, CircleStone Labs + Comfy Org) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo text-to-image) |
| Tipos de cuantizacion | no disponible (adaptador en safetensors; la cuantizacion depende del checkpoint base) |
| Idiomas soportados | no disponible (prompts en ingles en los ejemplos de la model card) |
| Licencia | other (uso no comercial segun la model card) |
| Formato de pesos | safetensors (`super_feet_anima.safetensors`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de bajo rango aplicado sobre el bloque de difusion (DiT) del modelo base Anima. La model card especifica que el fichero no contiene claves CLIP, por lo que en ComfyUI debe cargarse con `LoraLoaderModelOnly` en lugar de `LoraLoader`; ComfyUI mapea el espacio de nombres `diffusion_model.*` mediante su ruta `diffusers2_lora`. No se detallan en la informacion disponible el rango del LoRA, el numero de pasos de entrenamiento, el dataset utilizado ni si hubo tecnicas de regularizacion o captioning especificas.

El adaptador se entreno sobre `anima-base-v1.0` y, segun el autor, transfiere correctamente a `anima-aesthetic-v1.1` y `anima-turbo-v1.1` porque ambas variantes derivan de la linea Base. La model card recomienda usar el checkpoint Base para maxima fidelidad y ajustar los parametros de muestreo segun la variante: `er_sde` / `simple`, 30-40 pasos y CFG 4,0-4,5 en Base y Aesthetic; 8-12 pasos y CFG 1,0 en Turbo. La fuerza del LoRA recomendada es 0,8-1,0 en solitario y 0,6-0,7 al apilar otros LoRAs de la misma familia.

## Capacidades

- Generacion de imagenes text-to-image mediante difusion, condicionada por prompts en lenguaje natural.
- Composiciones centradas en pies y detalle de pies (dedos, plantas) segun la descripcion del adaptador.
- Contenido NSFW explicito, advertido de forma destacada en la model card.
- Trigger word opcional: el efecto se activa por la descripcion del prompt; `sexyfeet_nsfw` existe como interruptor explicito pero no es obligatorio.
- Compatibilidad con tres checkpoints de la familia Anima (Base, Aesthetic, Turbo).
- Apilamiento con LoRAs hermanos de la misma familia (`Anima-Genshin-TCG-Lora`, `Anima-PantyAndStocking-Lora`) a fuerza reducida.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues declaradas.

## Casos de uso

- Ilustracion de personajes de videojuego o anime: el adaptador permite generar composiciones de cuerpo completo con enfasis en pies para personajes concretos (los ejemplos de la model card usan Robin y Sparkle de Honkai Star Rail, Hoshimi Miyabi de Zenless Zone Zero, Furina y Nahida de Genshin Impact) manteniendo el estilo del checkpoint Anima.
- Produccion de arte conceptual de nicho: para estudios o artistas que necesiten variaciones rapidas de poses y encuadres centrados en pies sin reentrenar un modelo completo, el LoRA se aplica en segundos sobre el checkpoint base.
- Experimentacion con transferencia de adaptadores: sirve como caso practico para evaluar como un LoRA entrenado sobre Base se comporta en variantes derivadas (Aesthetic y Turbo) y que ajustes de sampler, pasos y CFG requiere cada una.
- Flujos de trabajo en ComfyUI: se integra en grafos existentes con `LoraLoaderModelOnly` entre `UNETLoader` y `KSampler`, lo que permite combinarlo con otros adaptadores de la misma familia a fuerza 0,6-0,7.
- Investigacion sobre apilamiento de LoRAs: la model card documenta fuerzas recomendadas para stacking con los LoRAs hermanos, util para estudiar interferencias entre adaptadores de estilo.
- Generacion por lotes con diffusers: el ejemplo de codigo de la model card permite integrar el adaptador en scripts Python con `DiffusionPipeline` y `load_lora_weights`, util para generar datasets de imagenes de prueba a resoluciones de 512² a 1536².
- Evaluacion de licencias y filtrado de contenido: por su caracter NSFW y su licencia no comercial, es un caso de estudio para implementar politicas de moderacion y control de uso en plataformas que alojan adaptadores comunitarios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas cuantitativas (FID, CLIP score, evaluaciones humanas) ni comparaciones numericas con otros adaptadores.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica para el adaptador; depende del checkpoint Anima base sobre el que se cargue. El repositorio del LoRA ocupa 0,2 GB en disco.
- GPU recomendadas: no disponible en la informacion proporcionada. Los ejemplos de la model card se generaron a resoluciones de hasta 1920x1280, lo que sugiere GPU con VRAM suficiente para difusion a esa resolucion, pero no se indica el modelo concreto.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: ComfyUI (via `LoraLoaderModelOnly`) y diffusers (via `DiffusionPipeline.load_lora_weights`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de difusion.
- Latencia y throughput: no disponible. La model card indica 30 pasos con `er_sde` / `simple` en Base y Aesthetic, y 8-12 pasos con CFG 1,0 en Turbo, pero no reporta tiempos.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Anima-SexyFeet-Lora (wesjos) | LoRA sobre DiT Anima | no disponible | no aplica | sin benchmarks publicados | other (no comercial) | Hugging Face, 4207 descargas, 31 likes |
| Anima-Genshin-TCG-Lora (wesjos) | LoRA sobre DiT Anima | no disponible | no aplica | sin benchmarks publicados | no disponible | Hugging Face (LoRA hermano) |
| Anima-PantyAndStocking-Lora (wesjos) | LoRA sobre DiT Anima | no disponible | no aplica | sin benchmarks publicados | no disponible | Hugging Face (LoRA hermano) |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los adaptadores hermanos en la informacion proporcionada, por lo que la comparativa se limita a tipo de adaptador, familia base y disponibilidad.

## Limitaciones y advertencias

- Contenido NSFW explicito: la model card lo advierte de forma destacada; no es apto para entornos de produccion sin filtrado y moderacion.
- Licencia "other" con restriccion no comercial explicita segun la model card; cualquier uso comercial requiere revisar los terminos completos, que no se detallan en la informacion disponible.
- Adaptador DiT-only: no contiene claves CLIP, por lo que un uso incorrecto con `LoraLoader` en ComfyUI puede provocar fallos de carga o comportamiento inesperado.
- Dependencia del checkpoint base: el rendimiento depende de la variante de Anima utilizada; la model card solo garantiza maxima fidelidad sobre `anima-base-v1.0`.
- Trigger word opcional pero no determinista: el efecto se activa por descripcion del prompt, lo que puede provocar activaciones no deseadas en prompts que mencionen pies sin intencion de aplicar el estilo.
- Riesgo de sobreajuste a composiciones concretas: al ser un LoRA de estilo y composicion de nicho, puede degradar la diversidad de encuadres y poses.
- Sin datos de sesgos, idiomas soportados ni evaluaciones de seguridad en la informacion disponible.
- Fecha de creacion y actualizacion del repositorio (diciembre de 2026) posterior a la fecha habitual de referencia; se reproduce tal cual aparece en los metadatos.

## Enlaces

- Hugging Face: https://huggingface.co/wesjos/Anima-SexyFeet-Lora
- Modelo base: https://huggingface.co/circlestone-labs/Anima
- Variante diffusers del base: https://huggingface.co/circlestone-labs/Anima-Base-v1.0-Diffusers
- LoRA hermano: https://huggingface.co/wesjos/Anima-Genshin-TCG-Lora
- LoRA hermano: https://huggingface.co/wesjos/Anima-PantyAndStocking-Lora
- Fichero de pesos: https://huggingface.co/wesjos/Anima-SexyFeet-Lora/resolve/main/super_feet_anima.safetensors
