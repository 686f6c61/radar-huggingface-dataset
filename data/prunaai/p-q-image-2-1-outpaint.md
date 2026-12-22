# PrunaAI/P-Q-Image-2.1-Outpaint

## Resumen

P-Q-Image-2.1-Outpaint es un conjunto de adaptadores LoRA desarrollados por PrunaAI para el modelo de difusion Qwen/Qwen-Image-2.1, orientados especificamente a la tarea de outpainting: extender una fotografia mas alla de sus bordes manteniendo intactos los pixeles originales. El usuario coloca la imagen sobre un lienzo mayor, pinta en gris plano (128, 128, 128) la zona que quiere rellenar y el adaptador continua la escena con la misma iluminacion, perspectiva, textura y paleta de color.

El modelo se distribuye como cuatro ficheros LoRA de rango 32, uno por variante: 6-step y 8-step (que se ejecutan sobre el LoRA de destilacion PrunaAI/P-Q-Image-2.1), turbo (sobre Qwen/Qwen-Image-2.1-Turbo) y base (sobre el modelo base a 40 pasos). Las variantes few-step generan en 6 u 8 pasos lo que la variante base hace en 40, y todas operan sin CFG (classifier-free guidance). Es relevante porque reduce drasticamente el coste de inferencia del outpainting de alta resolucion (hasta ~2 MP) sin sacrificar la integridad de la imagen original.

El repositorio ocupa 0,7 GB y se publica bajo licencia qwen-research, con dependencia de la libreria diffusers y del pipeline QwenImage21Pipeline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 32) sobre el transformer de difusion Qwen-Image-2.1 |
| Parametros totales | No disponible (LoRA de rango 32; el modelo base no se detalla en la informacion proporcionada) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de difusion de imagenes; el contexto textual depende del encoder del modelo base) |
| Tipos de cuantizacion | No disponible explicitamente; el ejemplo usa bfloat16 |
| Idiomas soportados | No disponibles |
| Licencia | qwen-research (license_name: qwen-research) |
| Formato de pesos | safetensors (LoRA) |

## Arquitectura y entrenamiento

El modelo no es una red completa, sino un conjunto de adaptadores LoRA de rango 32 que se cargan sobre el transformer de Qwen/Qwen-Image-2.1 mediante el pipeline QwenImage21Pipeline de diffusers. La tarea se formula como image-to-image: la imagen original se situa en un lienzo ampliado y la region a generar se marca con gris plano (128, 128, 128); el adaptador rellena esa zona condicionado por la instruccion textual y, opcionalmente, por una descripcion de la escena.

Las variantes few-step se apoyan en el LoRA de destilacion de PrunaAI (PrunaAI/P-Q-Image-2.1) o en el transformer destilado Qwen-Image-2.1-Turbo, y emplean schedules de sigmas especificos: la variante 6-step usa sigmas sin desplazar que el scheduler desplaza segun el tamano de imagen, mientras que 8-step y turbo usan sus sigmas tal cual se proporcionan. La variante base funciona sobre el modelo original a 40 pasos con el scheduler por defecto del pipeline. Todas las variantes se aplican con strength 1.0 y sin CFG. El entrenamiento se realizo para resoluciones de 1 a ~2 MP, generando a la superficie del lienzo. No se dispone de datos sobre el numero de tokens, composicion del dataset ni tecnicas de RLHF/DPO.

## Capacidades

- Outpainting y extension de imagen en cualquier lado (superior, inferior, izquierdo, derecho) y en cualquier cantidad.
- Preservacion pixel a pixel de la imagen original: el resultado es directamente utilizable.
- Coherencia de iluminacion, perspectiva, textura y color entre la region original y la generada.
- Generacion condicionada por instruccion textual, con descripcion de escena opcional.
- Inferencia few-step (6 u 8 pasos) sin CFG, lo que reduce el coste computacional.
- Compatibilidad con el ecosistema diffusers y con el pipeline QwenImage21Pipeline.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision analitica, audio ni modo thinking; es un modelo generativo de imagenes.

## Casos de uso

- Ampliacion de fotografias para formatos de impresion o redes sociales: se coloca la foto en un lienzo con la relacion de aspecto deseada y el LoRA rellena los margenes con la escena continuada, manteniendo la imagen original intacta.
- Restauracion de encuadres recortados: recuperar partes perdidas de una fotografia antigua o recortada extendiendo el fondo con coherencia de luz y textura.
- Creacion de fondos para diseno grafico: extender una imagen de producto o retrato para disponer de espacio negativo donde colocar texto o elementos de marca.
- Generacion de material para e-commerce: adaptar una foto de producto a distintos formatos (banner, story, cuadrado) sin reencuadrar ni perder el sujeto original.
- Produccion de key visuals y storyboards: ampliar una imagen de referencia para previsualizar escenas mas amplias antes de rodaje o render final.
- Flujos de edicion por lotes en pipelines de difusion: integrar el LoRA en un pipeline diffusers con la variante 6-step para procesar muchas imagenes con coste reducido (6 pasos sin CFG frente a 40 pasos).
- Prototipado rapido en investigacion de edicion de imagen: comparar variantes few-step frente a base para estudiar el compromiso entre velocidad y deriva (drift) en tareas de extension.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- GPU CUDA obligatoria (el quickstart indica explicitamente "Needs a CUDA GPU").
- VRAM estimada: no disponible en la informacion proporcionada; depende del modelo base Qwen-Image-2.1 cargado en bfloat16, no solo del LoRA (0,7 GB de repo).
- GPU recomendadas: no disponibles; el ejemplo usa torch_dtype=bfloat16 y pipe.to("cuda"), sin especificar modelos de GPU concretos.
- Compatibilidad con GPU de consumo: no confirmada en la informacion proporcionada.
- Opciones de despliegue: diffusers 0.41.0 con QwenImage21Pipeline, transformers 5.19.0, huggingface_hub 1.33.0, accelerate, peft, torch>=2.4.0. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un pipeline de difusion de este tipo).
- Latencia y throughput: no disponibles; la ventaja documentada es cualitativa (6 u 8 pasos frente a 40 pasos de la variante base, sin CFG).

## Comparativa con modelos similares

| Modelo | Tipo | Pasos | CFG | Licencia | Notas |
|---|---|---|---|---|---|
| P-Q-Image-2.1-Outpaint (6-step) | LoRA sobre Qwen-Image-2.1 + LoRA destilacion PrunaAI | 6 | No | qwen-research | Variante recomendada por defecto |
| P-Q-Image-2.1-Outpaint (8-step) | LoRA sobre Qwen-Image-2.1 + LoRA destilacion PrunaAI | 8 | No | qwen-research | Sigmas usados tal cual |
| P-Q-Image-2.1-Outpaint (turbo) | LoRA sobre Qwen-Image-2.1-Turbo | 8 | No | qwen-research | Para quien ya usa Turbo |
| P-Q-Image-2.1-Outpaint (base) | LoRA sobre Qwen-Image-2.1 base | 40 | No | qwen-research | Mas lento, sin drift de few-step |

No se dispone de datos de modelos alternativos de outpainting en la informacion proporcionada para una comparativa externa.

## Limitaciones y advertencias

- Licencia qwen-research: restringe el uso comercial; es necesario revisar el enlace de licencia del modelo base antes de desplegar en produccion.
- Las variantes few-step (6-step, 8-step, turbo) presentan deriva (drift) respecto a la variante base; la model card recomienda la variante base para evitar ese efecto.
- Cada variante few-step esta disenada para su modelo y schedule concretos: usar el LoRA con un modelo, numero de pasos o schedule de sigmas distintos puede degradar el resultado.
- Requiere GPU CUDA; no se documenta soporte para CPU ni otras aceleraciones.
- La generacion se limita al rango de resolucion entrenado (1 a ~2 MP); fuera de ese rango el comportamiento no esta garantizado.
- Riesgo de alucinacion visual: la region generada puede introducir elementos incoherentes con la escena original, especialmente con grandes areas a rellenar.
- No se dispone de informacion sobre sesgos, idiomas soportados ni evaluaciones cuantitativas de calidad.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un lanzamiento reciente (creado el 2026-12-22) sin validacion comunitaria extensa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/PrunaAI/P-Q-Image-2.1-Outpaint
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1
- LoRA de destilacion PrunaAI: https://huggingface.co/PrunaAI/P-Q-Image-2.1
- Variante Turbo del base: https://huggingface.co/Qwen/Qwen-Image-2.1-Turbo
- Licencia: https://huggingface.co/Qwen/Qwen-Image-2.1/blob/main/LICENSE
- Blog de lanzamiento: https://www.pruna.ai/blog/p-q-image-2.1-outpaint-launch
