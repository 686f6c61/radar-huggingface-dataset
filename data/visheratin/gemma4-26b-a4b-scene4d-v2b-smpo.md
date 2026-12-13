# visheratin/gemma4-26b-a4b-scene4d-v2b-smpo

## Resumen

Scene4D (`gemma4-26b-a4b-scene4d-v2b-smpo`) es un modelo vision-lenguaje de tipo MoE desarrollado por visheratin como post-entrenamiento del `google/gemma-4-26B-A4B-it`. El modelo se ha especializado mediante la herramienta White Circle Halo 1.3.0 (LoRA SFT con vision congelada, fusion, SMPO on-policy y fusion final) para actuar como compilador metrico de escenas 4D, editor de mundos en lenguaje natural y director de camara virtual. El resultado es un unico checkpoint capaz de generar JSON `Scene4DDescription` compilable directamente en Blender.

La relevancia del modelo radica en su enfoque de tarea unica con multiples etiquetas: cuatro etiquetas de tarea (`compile_4d`, `expand_4d`, `edit_4d`, `coverage_4d`) permiten al modelo compilar fotogramas de video con marca temporal, expandir un brief textual a una escena 4D completa, aplicar ediciones en lenguaje natural o dirigir nuevas coberturas de camara sobre un mundo inmutable. Todo ello con coordenadas metricas Y-up, estructuras estaticas, trayectorias de entidades dinamicas y rigs de camara listos para previsualizacion.

El modelo conserva capacidades generales de LLM/VLM sin etiqueta, con una retencion del 92,4 % en un conjunto de 500 items held-out (GSM8K, MMLU y AI2D), lo que lo hace util tanto como herramienta especializada como modelo conversacional de proposito general. Se distribuye bajo licencia Apache 2.0 y esta disponible en Hugging Face con pesos en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE vision-lenguaje (base: Gemma 4) |
| Parametros totales | 25.805.936.206 (25,8 B) |
| Parametros activos | no disponible (MoE con etiqueta A4B en el nombre base, valor exacto no confirmado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos originales en safetensors) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 (con enlace a la licencia Gemma 4 de Google) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 51,7 GB |
| Pipeline | image-text-to-text |
| Libreria | transformers |
| Modelo base | google/gemma-4-26B-A4B-it |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-26B-A4B-it`, un transformer MoE multimodal con capacidad de entrada imagen-texto. Sobre esa base se aplica un post-entrenamiento en dos etapas con White Circle Halo 1.3.0: primero un SFT con LoRA sobre la torre de vision congelada, seguido de una fusion de pesos; despues un SMPO on-policy (preferencia sobre politicas propias) y una fusion final. El resultado es un unico checkpoint que conserva la arquitectura MoE original y anade cuatro comportamientos especializados activados por etiquetas en la primera linea del turno de usuario.

Los datos de entrenamiento provienen de tres datasets del autor: `visheratin/halo-scene4d-v2`, `visheratin/halo-scene4d-smpo-v2b` y `visheratin/halo-scene4d-sft`. El benchmark de evaluacion `eval_v2` incluye 228 clips reales de video para `compile_4d` (procedentes de Objectron, ARKitScenes, SpatialVID, PandaSet y Argoverse 2), 50 items escritos a mano para `edit_4d` y 50 para `coverage_4d`, sin solapamiento entre entrenamiento y evaluacion. La receta es reproducible en un solo comando desde el modelo base en una GPU H200 en aproximadamente 480 minutos.

La innovacion tecnica principal es la compilacion de escenas 4D metricas directamente a JSON estructurado con esquema validado (`json_schema` structured decoding), lo que permite generar mundos Blender-compilables con geometria consistente entre tomas. El modelo tambien produce prompts para generacion de video downstream (Seedance 2.5, FLUX 3.1 Video, LTX-2.5) a partir del clay pass de Blender.

## Capacidades

- Compilacion de escenas 4D a partir de hasta 16 fotogramas de video con marca temporal (`compile_4d`), generando JSON `Scene4DDescription` con entorno, trayectoria metrica de camara, estructuras estaticas y keyframes de entidades dinamicas.
- Expansion de briefs textuales a escenas 4D completas (`expand_4d`), incluyendo disposicion espacial, movimiento y coreografia de camara.
- Edicion de mundos en lenguaje natural (`edit_4d`): aplica diffs JSON compactos con operaciones `add`, `update` y `remove` sobre entidades, dejando invariantes los elementos no tocados y la camara.
- Direccion de camara virtual (`coverage_4d`): genera nuevos `CameraSetup` sobre un mundo 4D inmutable (tomas alternativas, grullas, orbitas, travellings, seguimientos).
- Generacion de texto, razonamiento, matematicas y codigo en modo sin etiqueta (capacidad general del modelo base conservada).
- Capacidades VLM generales: respuesta a imagenes, AI2D y tareas de comprension visual.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explicitamente; el flujo por etiquetas permite encadenar tareas manualmente.
- Capacidades multilingues: solo ingles declarado.
- Capacidad especial: modo de compilacion estructurada con decodificacion JSON validada por esquema.

## Casos de uso

- Previsualizacion cinematografica automatizada: a partir de un brief textual, el modelo genera una escena 4D metrica que se compila en Blender Cycles como clay blockout, permitiendo a estudios de animacion y VFX iterar sobre layout y camara antes de producir assets finales.
- Generacion de video a partir de clay pass: el JSON 4D producido por `expand_4d` alimenta prompts para FLUX 3.1 Video o Seedance 2.5, manteniendo la geometria bloqueada entre tomas y reduciendo el coste de produccion de video generativo.
- Edicion de escenas en produccion: un artista puede eliminar, anadir o mover entidades con una instruccion en lenguaje natural (`"Remove the yellow taxi"`) y el modelo devuelve un diff JSON que preserva la invariancia del resto del mundo, integrándose en pipelines de edicion no destructiva.
- Direccion de camara virtual: sobre un mundo 4D ya construido, `coverage_4d` genera tomas alternativas (grullas ascendentes, orbitas, travellings) sin recompilar la escena, util para generar multiples angulos de un mismo momento narrativo.
- Reconstruccion 4D desde video real: `compile_4d` procesa hasta 16 fotogramas con marca temporal de datasets como Objectron o ARKitScenes y produce una descripcion 4D metrica, aplicable a digitalizacion de entornos y analisis de escenas.
- Asistente conversacional general: al conservar el 92,4 % de rendimiento en GSM8K, MMLU y AI2D, el modelo puede usarse como VLM conversacional en ingles para tareas de razonamiento y comprension visual sin etiqueta.
- Prototipado rapido en estudios de previsualizacion: la receta reproducible en una H200 y la disponibilidad de una studio interactiva (Lovable y HF Space) permiten a equipos pequenos generar y editar escenas 4D sin infraestructura dedicada.

## Benchmarks y rendimiento

Evaluacion held-out `eval_v2` (328 items, 3 semillas, vLLM con `json_schema`, `temperature=0.2`, `max_tokens=16384`):

| Benchmark / Split | Base gemma-4-26B-A4B-it | SFT v2b (seed 0) | Final v2b-smpo (media ± SD) | Ganancia vs base |
|---|---:|---:|---:|---:|
| ALL eval_v2 (328) | 0,2477 ± 0,0013 | 0,6045 | 0,6092 ± 0,0086 | +0,3615 |
| compile_4d all (228) | 0,2271 ± 0,0064 | 0,5829 | 0,5820 ± 0,0067 | +0,3549 |
| ↳ Objectron (50) | 0,1939 | 0,7797 | 0,7882 | +0,5943 |
| ↳ ARKitScenes (50) | 0,1546 | 0,5737 | 0,5728 | +0,4183 |
| ↳ SpatialVID (50) | 0,2188 | 0,5576 | 0,5713 | +0,3525 |
| ↳ PandaSet (28) | 0,2676 | 0,5211 | 0,5263 | +0,2587 |
| ↳ Argoverse 2 (50) | 0,3184 | 0,4551 | 0,4266 | +0,1083 |
| edit_4d hand-written (50) | 0,4373 ± 0,0031 | 0,8759 | 0,8734 ± 0,0047 | +0,4362 |
| coverage_4d hand-written (50) | 0,1523 ± 0,0205 | 0,4316 | 0,4692 ± 0,0301 | +0,3169 |

Retencion de capacidad general (500 items held-out):

| Benchmark | Base gemma-4-26B-A4B-it | SFT v2b | Final v2b-smpo |
|---|---:|---:|---:|
| Overall (500) | 0,932 | 0,926 | 0,924 |
| GSM8K (200) | 0,965 | 0,980 | 0,975 |
| MMLU (200) | 0,890 | 0,860 | 0,855 |
| AI2D VLM (100) | 0,950 | 0,950 | 0,960 |

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 51,7 GB en safetensors; en BF16 se requiere aproximadamente 52 GB de VRAM solo para pesos, mas overhead de activaciones y cache KV. Con cuantizacion a 8 bits se estima en torno a 26 GB, y a 4 bits en torno a 13-14 GB (estimaciones teoricas, no confirmadas por el autor).
- GPU recomendadas: el autor evalua en 1× H200; tambien se menciona Modal L4 GPU para el render de Blender. Para inferencia en BF16 se recomienda H100, H200 o A100 80 GB.
- Cabe en consumer GPU: en BF16 no cabe en RTX 4090 (24 GB). Con cuantizacion a 4 bits podria caber en RTX 4090 o RTX 3090, aunque no hay confirmacion del autor.
- Opciones de despliegue: vLLM con `json_schema` structured decoding (usado en la evaluacion); transformers como libreria nativa; llama.cpp, Ollama y TGI no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma4-26b-a4b-scene4d-v2b-smpo | 25,8 B (MoE) | no disponible | Compilacion 4D y direccion de camara | Apache 2.0 | Hugging Face |
| google/gemma-4-26B-A4B-it | 25,8 B (MoE) | no disponible | VLM generalista | Gemma 4 license | Hugging Face |
| Alternativas especializadas en 4D/escenas | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo declara soporte de ingles; el uso en castellano u otros idiomas no esta garantizado.
- La longitud de contexto no esta documentada, lo que limita la planificacion de pipelines con videos largos o escenas complejas.
- El modo especializado depende de etiquetas en la primera linea del turno (`compile_4d`, `expand_4d`, `edit_4d`, `coverage_4d`); un uso incorrecto de la etiqueta degrada el comportamiento.
- La evaluacion se ha realizado con decodificacion estructurada por esquema JSON; sin ese modo, la calidad del JSON generado puede degradarse.
- El modelo puede alucinar geometria o entidades no presentes en los fotogramas de entrada; la validacion del JSON contra el esquema y la compilacion en Blender son pasos necesarios en produccion.
- La retencion de capacidad general baja ligeramente respecto al base (MMLU de 0,890 a 0,855), por lo que en tareas generales puede ser algo inferior al modelo original.
- La licencia Apache 2.0 del repositorio remite a la licencia Gemma 4 de Google; conviene revisar los terminos de uso comercial del modelo base.
- El rendimiento en Argoverse 2 es notablemente inferior al de otros splits (0,4266 frente a 0,7882 en Objectron), lo que sugiere menor robustez en escenas de conduccion.
- El modelo tiene pocas descargas (60) y ningun like, por lo que su validacion por la comunidad es todavia limitada.
- No hay informacion sobre cuantizaciones oficiales, soporte de tool calling ni despliegue en llama.cpp/Ollama.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/visheratin/gemma4-26b-a4b-scene4d-v2b-smpo
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Writeup tecnico: https://huggingface.co/spaces/visheratin/scene4d-writeup
- Studio interactivo (Lovable): https://scene-take-story-studio.lovable.app/
- Mirror del Space en HF: https://huggingface.co/spaces/visheratin/scene4d-studio
- Dataset de evaluacion y entrenamiento: https://huggingface.co/datasets/visheratin/halo-scene4d-v2
- Dataset SMPO: https://huggingface.co/datasets/visheratin/halo-scene4d-smpo-v2b
- Dataset SFT: https://huggingface.co/datasets/visheratin/halo-scene4d-sft
- Herramienta White Circle Halo: https://github.com/whitecircle/halo
- Video demo: https://huggingface.co/visheratin/gemma4-26b-a4b-scene4d-v2b-smpo/resolve/main/assets/scene4d_flux31_launch.mp4
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
