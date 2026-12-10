# visheratin/gemma4-26b-a4b-scene4d-v2b-smpo

## Resumen

Scene4D (`gemma4-26b-a4b-scene4d-v2b-smpo`) es un modelo vision-lenguaje de tipo MoE desarrollado por `@visheratin` mediante post-entrenamiento de `google/gemma-4-26B-A4B-it` con la herramienta White Circle Halo 1.3.0. Su proposito es actuar como compilador metrico de escenas 4D de extremo a extremo: convierte un brief de texto o una secuencia de fotogramas de video en un JSON `Scene4DDescription` con coordenadas metricas Y-up, estructuras estaticas, trayectorias de entidades dinamicas y rigs de camara, listo para compilarse en Blender Cycles.

El modelo se presenta dentro de la competicion White Circle Halo (pista `ft-gemma`) y resuelve un problema concreto de previsualizacion cinematografica: pasar de una idea en lenguaje natural a un blockout 3D fisicamente coherente y a prompts de generacion de video (Seedance 2.5, FLUX 3.1 Video, LTX-2.5) sin intervencion manual. La arquitectura es un transformer MoE multimodal con 25.805.936.206 parametros totales y aproximadamente 4B parametros activos (segun la nomenclatura A4B del modelo base), sobre el que se aplico un LoRA SFT con vision congelada, fusion de pesos, SMPO on-policy y una segunda fusion.

La relevancia actual reside en que demuestra que un VLM generalista puede especializarse en comprension de escenas 4D y direccion de camara virtual manteniendo casi intacta su capacidad general (0.924 frente a 0.932 del base en la evaluacion de retencion). El checkpoint final esta publicado bajo licencia Apache 2.0 y es compatible con endpoints y transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (vision-lenguaje), base Gemma 4 |
| Parametros totales | 25.805.936.206 |
| Parametros activos | Aproximadamente 4B (nomenclatura A4B del modelo base) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 (con enlace a la licencia Gemma 4 de Google) |
| Formato de pesos | Safetensors (transformers) |
| Tamano del repo | 51.7 GB |
| Pipeline | image-text-to-text |
| Modelo base | google/gemma-4-26B-A4B-it |
| Datasets de entrenamiento | visheratin/halo-scene4d-v2, halo-scene4d-smpo-v2b, halo-scene4d-sft |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-26B-A4B-it`, un VLM MoE con vision congelada durante el ajuste fino. El proceso de post-entrenamiento sigue una receta de cuatro fases: LoRA SFT sobre la torre de vision congelada, fusion de los adaptadores, SMPO (preferencia on-policy) sobre el modelo fusionado y una segunda fusion. Todo el pipeline es reproducible en un solo comando sobre una GPU H200 en aproximadamente 480 minutos dentro de la imagen `public.ecr.aws/whitecircle/halo:hopper-1.3.0`.

La innovacion principal es la definicion de cuatro etiquetas de tarea que se activan en la primera linea del turno del usuario sin necesidad de system prompt: `compile_4d` (fotogramas de video con marca temporal, hasta 16, a JSON completo de escena), `expand_4d` (brief de texto a JSON de escena 4D), `edit_4d` (instruccion de edicion en lenguaje natural mas `WorldState` serializado a diff JSON compacto) y `coverage_4d` (instruccion de direccion de camara mas `WorldState` a nuevo `CameraSetup`). El modelo conserva su capacidad general cuando no se usa ninguna etiqueta. El entrenamiento emplea datos de video reales (Objectron, ARKitScenes, SpatialVID, PandaSet, Argoverse 2) y elementos escritos a mano para las tareas de edicion y cobertura, sin solapamiento entre entrenamiento y evaluacion.

## Capacidades

- Generacion de texto y razonamiento general heredados del modelo base Gemma 4.
- Comprension de imagen y video: procesa hasta 16 fotogramas con marca temporal para reconstruir escenas.
- Compilacion de escenas 4D: produce JSON `Scene4DDescription` con geometria metrica, estructuras estaticas, entidades dinamicas y camara.
- Expansion de briefs: convierte una descripcion textual de escena y plano en un mundo 4D completo con coreografia de camara.
- Edicion de mundos: aplica diffs JSON compactos (`add`/`update`/`remove`) sobre un `WorldState` sin alterar el resto de la escena.
- Direccion de camara virtual: genera nuevos `CameraSetup` (orbitas, grullas, dollies, travelling) sobre un mundo inmutable.
- Salida estructurada: compatible con decodificacion `json_schema` en vLLM.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Sin modo thinking explicito ni soporte de audio documentado.

## Casos de uso

- Previsualizacion cinematografica automatizada: a partir de un brief de texto, el modelo genera un blockout 4D metrico que se compila en Blender Cycles y sirve como base para generar video fotorrealista con FLUX 3.1 Video o LTX-2.5. Es adecuado porque la geometria es metrica y coherente entre planos.
- Reconstruccion de escenas desde video: con `<compile_4d>` se procesan hasta 16 fotogramas de un clip real y se obtiene un JSON con trayectorias de camara y entidades, util para analisis de escenas de conduccion (PandaSet, Argoverse 2) o captura de interiores (ARKitScenes).
- Edicion iterativa de escenas: un director puede pedir "elimina el taxi amarillo" con `<edit_4d>` y el modelo devuelve un diff que deja invariante el resto del mundo, lo que permite iterar sobre un mismo mundo sin regenerarlo.
- Generacion de tomas alternativas: con `<coverage_4d>` se solicitan nuevos angulos (grulla ascendente, orbita, travelling) sobre la misma escena, lo que reduce el coste de rodaje virtual y mantiene la consistencia geometrica.
- Docencia y prototipado de direccion de fotografia: el modelo traduce instrucciones de camara en lenguaje natural a parametros concretos (`+47°`, `2.5 m → 8.0 m`), util para explorar encuadres sin software 3D.
- Pipelines de generacion de video con control de escena: al fijar la geometria en el JSON 4D y pasarla al generador de video, se evita la deriva espacial tipica de los modelos texto-a-video, lo que es relevante para produccion de anuncios y cortometrajes.
- Integracion en herramientas de previsualizacion: el modelo es compatible con endpoints y transformers, por lo que puede desplegarse como servicio detras de un estudio de previsualizacion interactivo (existe una demo en Lovable y un Space estatico).

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el benchmark `eval_v2` (328 items, 3 semillas, vLLM con `json_schema`, temperatura 0.2, `max_tokens=16384`):

| Benchmark / Split | Base gemma-4-26B-A4B-it | SFT v2b (semilla 0) | Final v2b-smpo (media ± SD) | Ganancia vs base |
|---|---:|---:|---:|---:|
| ALL eval_v2 (328) | 0.2477 ± 0.0013 | 0.6045 | 0.6092 ± 0.0086 | +0.3615 |
| compile_4d all (228) | 0.2271 ± 0.0064 | 0.5829 | 0.5820 ± 0.0067 | +0.3549 |
| Objectron (50) | 0.1939 | 0.7797 | 0.7882 | +0.5943 |
| ARKitScenes (50) | 0.1546 | 0.5737 | 0.5728 | +0.4183 |
| SpatialVID (50) | 0.2188 | 0.5576 | 0.5713 | +0.3525 |
| PandaSet (28) | 0.2676 | 0.5211 | 0.5263 | +0.2587 |
| Argoverse 2 (50) | 0.3184 | 0.4551 | 0.4266 | +0.1083 |
| edit_4d manual (50) | 0.4373 ± 0.0031 | 0.8759 | 0.8734 ± 0.0047 | +0.4362 |
| coverage_4d manual (50) | 0.1523 ± 0.0205 | 0.4316 | 0.4692 ± 0.0301 | +0.3169 |

Retencion de capacidad general (500 items held-out):

| Benchmark | Base | SFT v2b | Final v2b-smpo |
|---|---:|---:|---:|
| Overall (500) | 0.932 | 0.926 | 0.924 |
| GSM8K (200) | 0.965 | 0.980 | 0.975 |
| MMLU (200) | 0.890 | 0.860 | 0.855 |
| AI2D VLM (100) | 0.950 | 0.950 | 0.960 |

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 51.7 GB en safetensors (precision completa). En cuantizacion de 8 bits se estima alrededor de 26 GB; en 4 bits, alrededor de 14-16 GB, aunque no se han publicado cifras oficiales de cuantizacion.
- GPU recomendadas: el autor evalua con 1× H200 y menciona renderizado en Modal L4 GPU. Para inferencia en produccion se recomienda A100 80 GB o H100/H200 por el tamano del modelo.
- Cabe en GPU de consumo: si, en configuraciones de 4 bits en tarjetas con 24 GB o mas (RTX 4090, RTX 3090), aunque no hay datos publicados de latencia en estas configuraciones.
- Opciones de despliegue: vLLM (usado en la evaluacion con `json_schema`), transformers (libreria declarada), y presumiblemente llama.cpp y Ollama si se generan GGUF, aunque no se documentan en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Scene4D (este modelo) | 25.8B totales / ~4B activos | No disponible | VLM MoE especializado en escenas 4D y camara virtual | Apache 2.0 | Hugging Face, endpoints |
| google/gemma-4-26B-A4B-it | 25.8B totales / ~4B activos | No disponible | VLM MoE generalista | Gemma 4 license | Hugging Face |
| Modelos VLM generalistas de tamano similar | No disponible | No disponible | Comprension imagen-texto general | Variable | Variable |

El modelo base es el comparador directo mas relevante: Scene4D mejora en +0.3615 sobre `eval_v2` mientras pierde solo 0.008 en retencion general. No se dispone de comparaciones publicadas con otros modelos especializados en escenas 4D en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles segun la model card; el uso en castellano no esta validado.
- La salida esta fuertemente acoplada al esquema `Scene4DDescription` y a las cuatro etiquetas de tarea; fuera de ese contrato el modelo se comporta como el base, sin garantias de formato.
- Riesgo de alucinacion geometrica: el modelo puede generar coordenadas o trayectorias plausibles pero fisicamente inconsistentes, especialmente en escenas densas o con oclusiones.
- El rendimiento cae en Argoverse 2 (0.4266) y PandaSet (0.5263) respecto a Objectron (0.7882), lo que sugiere menor robustez en escenas de conduccion complejas.
- La licencia Apache 2.0 se acompania de un enlace a la licencia Gemma 4 de Google; conviene revisar las condiciones de uso comercial del modelo base antes de desplegarlo en produccion.
- El modelo depende de Blender Cycles y de generadores de video externos para el flujo completo; no genera video por si mismo.
- No hay informacion publicada sobre cuantizaciones, latencia ni consumo de VRAM en produccion, lo que dificulta el dimensionamiento.
- El checkpoint tiene solo 33 descargas y 0 likes en el momento de la consulta, por lo que su validacion por la comunidad es limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/visheratin/gemma4-26b-a4b-scene4d-v2b-smpo
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Dataset principal: https://huggingface.co/datasets/visheratin/halo-scene4d-v2
- Dataset SMPO: https://huggingface.co/datasets/visheratin/halo-scene4d-smpo-v2b
- Dataset SFT: https://huggingface.co/datasets/visheratin/halo-scene4d-sft
- Demo interactiva (Lovable): https://scene-take-story-studio.lovable.app/
- Space estatico en Hugging Face: https://huggingface.co/spaces/visheratin/scene4d-studio
- Repositorio White Circle Halo: https://github.com/whitecircle/halo
- Video demo: https://huggingface.co/visheratin/gemma4-26b-a4b-scene4d-v2b-smpo/resolve/main/assets/scene4d_flux31_launch.mp4
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
