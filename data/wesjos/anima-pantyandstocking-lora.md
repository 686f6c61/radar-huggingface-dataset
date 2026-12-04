# wesjos/Anima-PantyAndStocking-Lora

## Resumen

Anima-PantyAndStocking-Lora es un adaptador LoRA de estilo para la familia de modelos de difusion Anima, desarrollado por el usuario wesjos y publicado en Hugging Face. El adaptador impone una estetica concreta que el autor describe como "chibi / Zenless-Zone-Zero-style": cabezas grandes, rostros simplificados, lineart limpio y cel shading suave. Se trata, por tanto, de una pieza de personalizacion visual y no de un modelo generativo autonomo: requiere cargarse sobre el modelo base circlestone-labs/Anima (concretamente sobre Anima-Base-v1.0 en su variante Diffusers).

El repositorio es pequeno (0,1 GB) y contiene pesos en formato safetensors compatibles con la libreria diffusers y con ComfyUI. El pipeline declarado es text-to-image. La licencia figura como "other", sin que la model card detalle los terminos exactos, lo que obliga a revisar el repositorio antes de cualquier uso comercial.

Su relevancia es acotada pero clara para quien trabaje con la familia Anima: permite obtener de forma consistente un estilo cartoon de cabeza grande sin necesidad de prompt engineering extenso, y el propio autor indica que el efecto se activa por la descripcion del prompt, sin trigger word obligatoria. El modelo acumula 28 descargas y ningun "like" en el momento de la consulta, lo que lo situa como un experimento de nicho mas que como un adaptador consolidado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusion Anima |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo text-to-image) |
| Tipos de cuantizacion | no disponible (pesos del adaptador en safetensors; el modelo base admite las cuantizaciones propias de diffusers/ComfyUI) |
| Idiomas soportados | no disponible (los prompts de la galeria estan en ingles) |
| Licencia | other (sin detalle en la model card) |
| Formato de pesos | safetensors (archivo zzz_chibi_anima.safetensors) |
| Modelo base | circlestone-labs/Anima (Anima-Base-v1.0) |
| Libreria | diffusers |
| Tamano del repositorio | 0,1 GB |
| Pipeline | text-to-image |

## Arquitectura y entrenamiento

El adaptador es un LoRA, es decir, un conjunto de matrices de bajo rango que se inyectan en las capas del modelo base de difusion para modificar su comportamiento sin reentrenar los pesos completos. La model card no especifica sobre que modulos del UNet o del transformer se aplican las matrices, ni el rango utilizado, ni el numero de pasos de entrenamiento, ni la composicion del dataset. Tampoco se documenta si hubo regularizacion, captions automaticos o aumento de datos.

Lo unico verificable es el procedimiento de inferencia recomendado por el autor: sampler er_sde con scheduler simple, entre 30 y 40 pasos, CFG entre 4,0 y 4,5, y fuerza de LoRA entre 0,8 y 1,0 (0,6-0,7 cuando se apilan adaptadores hermanos como Anima-Genshin-TCG-Lora o Anima-SexyFeet-Lora). El autor senala que algunas imagenes de la galeria se generaron con un checkpoint anterior del mismo adaptador, pero que los pesos publicados son los finales. No se aporta informacion sobre innovaciones tecnicas adicionales.

## Capacidades

- Generacion de imagenes text-to-image con estetica chibi de cabeza grande y cel shading, condicionada por el modelo base Anima.
- Aplicacion de estilo mediante descripcion en el prompt, sin necesidad de trigger word; la palabra zenlesszonezero_chibi es opcional y sirve para forzar el efecto o combinarlo con otros adaptadores.
- Apilamiento con otros LoRA de la misma familia (Genshin TCG, SexyFeet) reduciendo la fuerza a 0,6-0,7.
- Compatibilidad con ComfyUI mediante LoraLoaderModelOnly y con diffusers mediante load_lora_weights.
- Resoluciones probadas por el autor: 832x1216, 1024x1024 y 1920x1280.
- Prompt negativo recomendado: worst quality, low quality, score_1, score_2, score_3, artist name, blurry, jpeg artifacts, chromatic aberration.
- No dispone de tool calling, razonamiento multi-paso, vision ni audio: es exclusivamente un adaptador de imagen.

## Casos de uso

- Ilustracion de personajes para proyectos de fan art: el adaptador reproduce de forma estable el estilo chibi de cabeza grande sobre personajes de Genshin Impact, Zenless Zone Zero u Honkai, como demuestran las muestras de la galeria con Furina, Miyabi, Ganyu, Mona, Nahida, Sparkle y Raiden Shogun.
- Creacion de avatares y stickers para comunidades y servidores de Discord: la estetica de lineart limpio y cel shading funciona bien a resoluciones cuadradas de 1024x1024, ideales para iconos.
- Prototipado rapido de key art para proyectos amateur: con 30 pasos y CFG 4,0-4,5 se obtienen resultados en una sola pasada, lo que permite iterar sobre variantes de pose y encuadre.
- Ilustracion de fondos y escenas horizontales: las muestras a 1920x1280 (personajes sentados en una veranda o en un jardin) muestran que el adaptador mantiene la coherencia en formatos apaisados.
- Integracion en pipelines de ComfyUI para generacion por lotes: al ser un safetensors compatible con LoraLoaderModelOnly, se puede encadenar con otros nodos de upscaling o controlnet del modelo base.
- Experimentacion con apilamiento de estilos: combinado con los LoRA hermanos del mismo autor a fuerza reducida, permite mezclar esteticas dentro de la familia Anima para explorar variaciones.
- Docencia y demostracion de tecnicas LoRA: el repositorio sirve como ejemplo practico de adaptador de estilo con instrucciones de inferencia concretas (sampler, pasos, CFG, fuerza).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas cuantitativas (FID, CLIP score, evaluaciones humanas) ni comparaciones numericas con otros adaptadores.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; depende enteramente del modelo base Anima-Base-v1.0, que debe cargarse en bfloat16 segun el ejemplo de diffusers. El adaptador en si ocupa 0,1 GB.
- GPU recomendadas: no disponibles en la informacion proporcionada. El ejemplo oficial usa torch_dtype=torch.bfloat16, lo que sugiere GPUs con soporte de bfloat16 (serie RTX 30xx/40xx, A100, H100).
- Cabe en GPU de consumo: previsiblemente si, al tratarse de un adaptador ligero, pero el requisito real lo marca el modelo base, cuyo tamano no se detalla.
- Opciones de despliegue: ComfyUI (LoraLoaderModelOnly + UNETLoader + KSampler) y diffusers (DiffusionPipeline + load_lora_weights). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de difusion.
- Latencia y throughput: no disponibles. El autor solo indica 30-40 pasos por generacion.

## Comparativa con modelos similares

| Modelo | Tipo | Modelo base | Contexto/resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wesjos/Anima-PantyAndStocking-Lora | LoRA de estilo | circlestone-labs/Anima | 832x1216, 1024x1024, 1920x1280 (probadas) | other | Hugging Face, 28 descargas |
| wesjos/Anima-Genshin-TCG-Lora | LoRA de estilo | circlestone-labs/Anima | no disponible | no disponible | Hugging Face (mismo autor) |
| wesjos/Anima-SexyFeet-Lora | LoRA de estilo | circlestone-labs/Anima | no disponible | no disponible | Hugging Face (mismo autor) |

No se dispone de datos de rendimiento comparativo entre estos adaptadores ni con LoRA de estilo de otras familias, por lo que la comparacion se limita a tipo, modelo base y disponibilidad.

## Limitaciones y advertencias

- La licencia "other" no se detalla en la model card: es imprescindible revisar los terminos del repositorio y del modelo base antes de cualquier uso comercial.
- El adaptador no es autonomo: sin el modelo base circlestone-labs/Anima no genera nada, y hereda las limitaciones, sesgos y restricciones de licencia de dicho modelo.
- Sesgos conocidos: no documentados. Al entrenarse sobre personajes de videojuegos, puede reproducir sesgos de representacion de dichas franquicias.
- Riesgo de alucinacion visual: como todo modelo de difusion, puede generar anatomia incorrecta, artefactos en manos y texto ilegible, especialmente fuera de las resoluciones y fuerzas de LoRA recomendadas.
- El autor advierte que algunas demos de la galeria usan framing de banador o pies descalzos; el contenido debe evaluarse segun el contexto de uso.
- La estetica chibi puede dominar en exceso el resultado si se usa fuerza 1.0 con prompts poco especificos; el autor recomienda 0,8-1,0 y bajar a 0,6-0,7 al apilar adaptadores.
- No hay garantias de soporte ni mantenimiento: el repositorio tiene 0 likes y 28 descargas, y no se documenta versionado ni changelog.
- Idiomas soportados no disponibles: la galeria usa prompts en ingles y no hay evidencia de buen rendimiento con prompts en castellano.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wesjos/Anima-PantyAndStocking-Lora
- Modelo base: https://huggingface.co/circlestone-labs/Anima
- Variante Diffusers del modelo base: https://huggingface.co/circlestone-labs/Anima-Base-v1.0-Diffusers
- LoRA hermano (Genshin TCG): https://huggingface.co/wesjos/Anima-Genshin-TCG-Lora
- LoRA hermano (SexyFeet): https://huggingface.co/wesjos/Anima-SexyFeet-Lora
- Pesos del adaptador: https://huggingface.co/wesjos/Anima-PantyAndStocking-Lora/resolve/main/zzz_chibi_anima.safetensors
