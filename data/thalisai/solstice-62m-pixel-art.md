# ThalisAI/solstice-62m-pixel-art

## Resumen

Solstice 62M es un modelo de difusion texto-a-imagen especializado en sprites de pixel art de 32x32 píxeles con canal alfa (RGBA), desarrollado por ThalisAI. Su propuesta diferencial es generar el sprite directamente a su tamano real, con transparencia binaria limpia: sin reescalado posterior ni eliminacion de fondo, lo que elimina los artefactos típicos de los pipelines que reducen imagenes grandes a resolucion de pixel art.

Arquitectonicamente es un transformer de difusion con rectified flow, de tan solo 61,6M de parametros, publicado en fase beta y disponible en formatos ONNX y safetensors. Se acompana de codificadores de texto propios (Solstice Prism 60M y 140M) que reducen el consumo de memoria hasta 1,0-1,4 GB de VRAM, frente a los aproximadamente 6 GB necesarios si se usa T5Gemma-2b como encoder.

Su relevancia practica radica en la eficiencia: la variante Turbo de 20 pasos dibuja un sprite en 0,48 s con ONNX en una GPU y unas 50 imagenes por segundo en lotes de 64; con el motor Flare sobre GPU Blackwell se alcanzan 38 ms por sprite (~510 sprites/s en B300) y hasta ~4900 sprites/s con la variante Turbo de 2 pasos. Ademas, permite entrenar LoRAs en tarjetas de 4 GB de VRAM, lo que lo situa como una opcion accesible para pipelines de generacion de assets de videojuego.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion con rectified flow |
| Parametros totales | 61,6M (el repositorio conserva versiones antiguas de 73,1M y 76,6M) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repositorio incluye ONNX y safetensors; se menciona el uso del text encoder en fp8) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX y safetensors |

## Arquitectura y entrenamiento

Solstice 62M es un modelo de difusion basado en transformer que emplea rectified flow como formulacion de entrenamiento, un paradigma que simplifica las trayectorias entre ruido y datos frente a la difusion clasica y favorece la convergencia en pocos pasos. El modelo genera directamente tensores RGBA de 32x32, lo que explica que la salida ya incluya transparencia correcta sin postprocesado.

La model card menciona que el modelo se entreno con captions detallados y tambien con nombres cortos (por ejemplo, "a red potion" o "corgi"), de modo que ambos tipos de prompt funcionan. No se especifica el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO. Se publica junto a encoders de texto propios (Solstice Prism 60M y 140M, basados en T5Gemma-2b) y un ecosistema de LoRAs para estilos, materiales, personajes, festivos, tilesets y retratos, entrenables con un script incluido en aproximadamente 15 minutos (o unos 2 con `--compile`).

## Capacidades

- Generacion de sprites pixel art RGBA de 32x32 a tamano real, con transparencia binaria limpia.
- Texto-a-imagen con prompts cortos o descripciones detalladas.
- Inferencia en pocos pasos: versiones Regular y Turbo de 20, 10, 5 y 2 pasos.
- Tilesets de terreno de 16 piezas a partir de dos nombres de material, mediante el LoRA de tilesets.
- Conversiones adicionales: imagen a sprite, doodle a sprite, bloqueo de paleta y sliders de control.
- Animacion: bucles idle, ciclos de andar, turnarounds y cambios de equipamiento.
- Soporte de LoRAs de estilo, personajes, festivos y herramientas (Doodle, Portrait, Tileset).
- Ejecucion en navegador via WebGPU, en ComfyUI con Pixel Art Nodes y en Python.
- No se documentan capacidades de tool calling, agentes, razonamiento multilingue ni vision de entrada.

## Casos de uso

- Generacion de assets para videojuegos indie: produccion de sprites de personajes y objetos a 32x32 con alfa, directamente utilizables en el motor sin recorte previo, gracias a la salida RGBA nativa.
- Prototipado rapido de arte en game jams: la velocidad de inferencia (decenas de sprites por segundo en lotes) permite iterar sobre cientos de variantes en minutos.
- Creacion de tilesets completos: con el Solstice Tileset LoRA se genera un conjunto de 16 piezas de terreno a partir de dos materiales, adecuado para mapas 2D coherentes.
- Animacion sencilla de personajes: bucles idle, walk cycles y turnarounds usando los flujos documentados en el cookbook de tecnicas del repositorio.
- Integracion en ComfyUI: nodos de Pixel Art Nodes permiten encadenar generacion, LoRAs y tilesets dentro de un grafo ya existente de produccion de imagen.
- Personalizacion por estudio: entrenamiento de LoRAs propios (estilos, personajes, paletas) en tarjetas de 4 GB de VRAM en unos minutos, viable en equipos de desarrollo modestos.
- Pruebas rapidas en el navegador: el Space de WebGPU permite evaluar el modelo sin instalar dependencias, util para validar prompts y estilos antes de montar un pipeline local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, FID, CLIP score u otros) en la informacion disponible. Los unicos datos cuantitativos de rendimiento son de velocidad de inferencia:

| Metrica | Valor |
|---|---|
| Turbo 20 pasos con ONNX, 1 GPU | 0,48 s por sprite; ~50 sprites/s en lotes de 64 |
| Flare engine, B300 | 38 ms por sprite; ~510 sprites/s en lotes grandes |
| Flare engine, B200 | 39 ms por sprite; ~490 sprites/s en lotes grandes |
| Turbo 2 pasos con Flare | ~4900 sprites/s |
| VRAM de inferencia con Solstice Prism | 1,0-1,4 GB |
| VRAM con T5Gemma-2b | ~6 GB |
| VRAM de entrenamiento LoRA | 1,9 GB a batch 8; 3,4 GB a batch 16 |

Las cifras de Flare corresponden solo al muestreador, sin el codificador de texto.

## Requisitos de hardware

- VRAM de inferencia: entre 1,0 y 1,4 GB usando un Solstice Prism de 60M o 140M como encoder; unos 6 GB si se usa T5Gemma-2b.
- Cabe en GPU de consumo: si, incluso en tarjetas con 2 GB de VRAM; el entrenamiento de LoRAs cabe en 4 GB (1,9 GB a batch 8).
- GPU de centro de datos: los datos de velocidad maxima mencionan B200 y B300 con el motor Flare; no se especifican cifras para A100 o H100.
- Despliegue: ONNX, WebGPU en navegador, ComfyUI (Pixel Art Nodes), Python, y el motor Flare (enlace en la model card).
- Latencia y throughput: 0,48 s por imagen (Turbo 20 pasos, ONNX), 38-39 ms por imagen con Flare en Blackwell, ~50 sprites/s en lotes con ONNX y ~4900 sprites/s con Turbo 2 pasos.

## Comparativa con modelos similares

No se dispone de modelos comparables en la informacion proporcionada; la model card no incluye comparativas con otros generadores de pixel art (por ejemplo, adaptaciones de Stable Diffusion o modelos especializados de sprite generation).

## Limitaciones y advertencias

- Estado beta: el modelo se publica como beta y la model card menciona renombrado del repositorio (antes `solstice-80m-pixel-art`) y cambios de tamano entre versiones.
- Ausencia de benchmarks: no hay datos cuantitativos de calidad (FID, precision, satisfaccion de prompt), por lo que el rendimiento artistico debe validarse empiricamente.
- Resolucion fija: la generacion es de 32x32; escenas o sprites de mayor resolucion requieren reescalado manual.
- Idiomas: no se documenta el soporte multilingue de los prompts; el autor no indica idiomas.
- Riesgo de alucinacion visual: como modelo de difusion, puede generar contenido no solicitado o incoherente; los sliders y la paleta bloqueada ayudan a mitigarlo, pero no lo eliminan.
- Dependencia del ecosistema: muchas capacidades (tilesets, animacion, conversiones) dependen de LoRAs y de un cookbook de tecnicas especifico, no del modelo base por si solo.
- Licencia Apache 2.0 permisiva para uso comercial; deben revisarse las licencias de los LoRAs individuales y del text encoder (T5Gemma-2b, con sus propios terminos).
- Tamano del repositorio: 19,2 GB, lo que implica descargas pesadas pese al reducido tamano de los modelos.

## Enlaces

- Modelo: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Space WebGPU: https://huggingface.co/spaces/ThalisAI/solstice-62m-webgpu
- Pixel Art Nodes (ComfyUI): https://github.com/thalismind/comfyui-pixel-art-nodes
- Tileset LoRA: https://huggingface.co/ThalisAI/solstice-tileset-lora
- Portrait LoRA: https://huggingface.co/ThalisAI/solstice-portrait-lora
- Todos los LoRAs: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
- Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- Solstice Prism 140M: https://huggingface.co/ThalisAI/solstice-prism-140m-t5gemma2b
- Motores y herramientas: https://github.com/thalismind/solstice-62m-flare
- Atlas de LoRAs: https://thalismind.github.io/solstice-lora-atlas/
- Atlas de embeddings: https://thalismind.github.io/solstice-embedding-atlas/
- Biblioteca de prompts: https://thalismind.github.io/solstice-prompt-library/
- Modelos antiguos: docs/older-releases.md (dentro del repositorio)
- Cookbook de tecnicas: docs/techniques.md (dentro del repositorio)
