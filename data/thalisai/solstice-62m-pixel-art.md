# ThalisAI/solstice-62m-pixel-art

## Resumen

Solstice 62M es un modelo de difusion texto-a-imagen especializado en la generacion de sprites de pixel art a resolucion nativa de 32x32 píxeles, desarrollado por ThalisAI. A diferencia de los modelos generativos de imagen de gran escala, su proposito no es producir ilustraciones de alta resolucion, sino dibujar directamente sprites RGBA con transparencia binaria limpia, sin necesidad de reescalado posterior ni de eliminacion de fondo. Esta orientado a la produccion de assets para videojuegos y entornos de desarrollo de pixel art.

El modelo emplea una arquitectura transformer de difusion con formulacion rectified flow, con 61,6 millones de parametros en el difusor, y se apoya en un encoder de texto externo congelado. La variante recomendada, denominada Turbo 20-step, genera un sprite en aproximadamente 0,48 segundos con ONNX sobre una sola GPU, alcanzando unos 50 sprites por segundo en lotes de 64. Su tamano reducido permite ejecutarlo en torno a 1 GB de VRAM si se usa un encoder de texto ligero de la familia Solstice Prism (60M o 140M) en lugar del T5Gemma-2b original.

Es relevante ahora porque demuestra que tareas de generacion de imagen muy especializadas y de baja resolucion pueden resolverse con modelos de decenas de millones de parametros, con latencias subsegundo y despliegue viable en navegador mediante WebGPU. Incluye soporte de LoRAs entrenables en unos 15 minutos, un LoRA especifico para tilesets de terreno y nodos de ComfyUI, lo que lo convierte en una pieza practica dentro de pipelines de creacion de videojuegos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion con rectified flow (modelo de imagen) |
| Parametros totales | 61,6M en el difusor (la variante d62-1211); encoder de texto externo congelado |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (prompts cortos o captions detalladas; sin cifra publicada) |
| Tipos de cuantizacion | No disponible (se distribuyen pesos en safetensors y ONNX) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y ONNX |
| Resolucion de salida | 32x32 píxeles, RGBA con transparencia binaria |
| Encoder de texto | google/t5gemma-2b-2b-ul2 (congelado); alternativas Solstice Prism 60M / 140M |
| Pasos de muestreo | Variantes Regular, Turbo 20, 10, 5 y 2 pasos |
| Tamano del repo | 20,7 GB |

## Arquitectura y entrenamiento

El difusor sigue una arquitectura transformer de difusion con formulacion rectified flow, tomando como punto de partida Bhoidy/nyx-image-36m y escalando hasta 61,6M de parametros. El modelo opera directamente sobre la rejilla de 32x32 píxeles en RGBA, de modo que la transparencia se aprende como parte de la generacion y no como un postproceso. La condicion textual proviene de un encoder T5Gemma-2b-2b-ul2 congelado, aunque el modelo admite encoders ligeros de la familia Solstice Prism (60M y 140M) que reducen el consumo de VRAM de unos 6 GB a aproximadamente 1 GB con una calidad de sprite casi equivalente.

El entrenamiento combina captions detalladas con nombres cortos (por ejemplo, "a red potion" o "corgi"), lo que permite que tanto prompts breves como descripciones largas funcionen. Parte de los datos de entrenamiento se genero con Krea 2 y los LoRAs de pixel art de ThalisAI, con posterior revision y captioning manual por inspeccion visual. El modelo se distribuye en variantes de distinto numero de pasos (Regular y Turbo de 20, 10, 5 y 2 pasos), pensadas para distintos compromisos entre velocidad y calidad. No se especifica en la informacion disponible el numero total de tokens de entrenamiento ni si se aplicaron etapas de RLHF o DPO.

## Capacidades

- Generacion de sprites de pixel art a 32x32 píxeles en formato RGBA con transparencia binaria limpia.
- Generacion texto-a-imagen condicionada por prompts cortos o captions detalladas.
- Variantes de muestreo rapido: Turbo 20, 10, 5 y 2 pasos, con distinta fidelidad y latencia.
- Soporte de LoRAs: el modelo incluye el LoRA Ghost junto con el script que lo entreno, y hay LoRAs publicos para tilesets, retratos y degradados.
- Generacion de tilesets de terreno de 16 tiles a partir de dos nombres de material mediante el Solstice Tileset LoRA.
- Ejecucion en navegador mediante WebGPU, sin instalacion local.
- Integracion con ComfyUI a traves de los Pixel Art Nodes del autor.
- Exportacion a ONNX para inferencia optimizada.
- Capacidades multilingues: no disponible.
- Tool calling, agentes o razonamiento multi-paso: no disponible (el modelo es exclusivamente de generacion de imagen).

## Casos de uso

- Generacion de assets para videojuegos: produccion de sprites de personajes, objetos y enemigos a 32x32 con transparencia lista para importar directamente en motores como Godot o Unity, sin pasos de recorte ni reescalado.
- Creacion de tilesets de terreno: con el Solstice Tileset LoRA se genera un conjunto de 16 tiles a partir de dos materiales, agilizando la construccion de mapas en prototipos de juegos 2D.
- Iteracion rapida en diseno de personajes: la variante Turbo 20-step dibuja un sprite en 0,48 s, lo que permite explorar decenas de variantes por prompt en segundos y seleccionar la mejor.
- Pipelines automatizados de contenido: con unos 50 sprites por segundo en lotes de 64, el modelo puede alimentar generadores procedurales de assets o sistemas de variacion masiva de sprites para catalogos.
- Herramientas integradas en ComfyUI: los Pixel Art Nodes permiten incorporar la generacion de sprites dentro de flujos de trabajo de arte existentes, combinando el modelo con otros nodos de postproceso.
- Demos y herramientas web: el Space con WebGPU ejecuta el modelo en el navegador, util para prototipos, editores de pixel art online o aplicaciones educativas sin backend GPU.
- Ajuste fino por estudio: al poder entrenar un LoRA en unos 15 minutos, un equipo puede adaptar el estilo de sus sprites (paleta, contorno, proporciones) a partir de un conjunto reducido de ejemplos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos de rendimiento proporcionados son de velocidad: 0,48 s por sprite con el modelo Turbo 20-step usando ONNX en una GPU, y aproximadamente 50 sprites por segundo en lotes de 64.

## Requisitos de hardware

- VRAM estimada: unos 6 GB con el encoder T5Gemma-2b; aproximadamente 1 GB usando un encoder Solstice Prism de 60M o 140M.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM para la configuracion con Prism; una GPU de gama media o alta para la configuracion con T5Gemma-2b.
- Cabe en GPU de consumo: si, dado el reducido tamano del difusor (61,6M de parametros) y la opcion de encoder ligero.
- Opciones de despliegue: ONNX Runtime (variante recomendada para maxima velocidad), PyTorch con transformers y safetensors, ComfyUI mediante Pixel Art Nodes, y WebGPU en navegador a traves del Space oficial.
- Latencia y throughput: 0,48 s por sprite en Turbo 20-step con ONNX; aproximadamente 50 sprites por segundo en lotes de 64.
- Almacenamiento: el repositorio completo ocupa 20,7 GB, aunque la descarga efectiva depende de las variantes y encoders elegidos.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion de salida | Contexto/prompt | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice 62M | 61,6M (difusor) | 32x32 RGBA nativo | Prompts cortos o captions | Apache 2.0 | Hugging Face, ONNX, ComfyUI, WebGPU |
| Bhoidy/nyx-image-36m | 36M | No disponible | No disponible | No disponible | Hugging Face (punto de partida arquitectonico) |
| Krea 2 + LoRAs de pixel art | No disponible | No disponible | No disponible | No disponible | Hugging Face (usado para generar datos de entrenamiento) |

La comparacion con modelos genericos de texto-a-imagen de gran escala no resulta directa, ya que Solstice 62M esta especializado en una resolucion y un formato (32x32 RGBA) que esos modelos no producen de forma nativa. No se dispone de datos de benchmarks comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- Resolucion fija de 32x32 píxeles: no es adecuado para ilustracion de alta resolucion ni para assets de mayor tamano sin reescalado externo.
- Especializacion estrecha: entrenado para pixel art y sprites; su comportamiento fuera de ese dominio no esta documentado.
- El encoder de texto T5Gemma-2b esta sujeto a los terminos de Gemma y requiere aceptarlos y autenticarse en Hugging Face; para evitarlo hay que usar los encoders Solstice Prism.
- Riesgo de alucinacion visual: como modelo generativo, puede producir sprites con proporciones, colores o detalles inconsistentes con el prompt, especialmente en prompts ambiguos.
- Sesgos: no se documentan sesgos conocidos en la informacion disponible; al entrenarse en parte con datos sinteticos generados por Krea 2, podria heredar sesgos estilisticos de ese pipeline.
- Idiomas soportados no documentados: se desconoce el comportamiento con prompts en castellano u otros idiomas distintos del ingles.
- Sin datos publicados de benchmarks de calidad, lo que dificulta una evaluacion objetiva frente a alternativas.
- El repositorio incluye modelos antiguos (r80-1202, s80-1201) de mayor tamano; conviene verificar que se descarga la variante d62-1211 actual.
- Licencia Apache 2.0 permite uso comercial, pero debe revisarse la licencia del encoder de texto si se usa T5Gemma-2b.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Space WebGPU: https://huggingface.co/spaces/ThalisAI/solstice-62m-webgpu
- Nodos de ComfyUI (GitHub): https://github.com/thalismind/comfyui-pixel-art-nodes
- LoRA de tilesets: https://huggingface.co/ThalisAI/solstice-tileset-lora
- LoRA de retratos: https://huggingface.co/ThalisAI/solstice-portrait-lora
- LoRA de degradados: https://huggingface.co/ThalisAI/solstice-gradients-lora
- Encoder de texto Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- Encoder de texto Solstice Prism 140M: https://huggingface.co/ThalisAI/solstice-prism-140m-t5gemma2b
- LoRAs de pixel art de Krea 2: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
- Modelo base arquitectonico (nyx-image-36m): https://huggingface.co/Bhoidy/nyx-image-36m
- Encoder T5Gemma-2b-2b-ul2: https://huggingface.co/google/t5gemma-2b-2b-ul2
