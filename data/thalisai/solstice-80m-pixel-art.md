# ThalisAI/solstice-80m-pixel-art

## Resumen
Solstice (repositorio `ThalisAI/solstice-80m-pixel-art`, renombrado posteriormente a `ThalisAI/solstice-62m-pixel-art`) es un modelo de difusion texto-a-imagen de 61,6 M de parametros especializado en la generacion de sprites pixel art de 32x32 con canal alfa. Lo desarrolla ThalisAI y emplea una arquitectura de tipo transformer con rectified flow, orientada a producir el sprite a su tamano real con transparencia binaria limpia, sin reescalado ni eliminacion de fondo posterior. El modelo se distribuye bajo licencia Apache 2.0 y esta disponible en formatos ONNX y safetensors.

Su relevancia practica radica en su eficiencia: con el modelo Turbo de 20 pasos se genera un sprite en 0,48 s sobre una GPU con ONNX y unas 50 imagenes por segundo en lotes de 64; con el motor Flare sobre una Blackwell B300 el muestreo baja a 38 ms y unas 510 imagenes por segundo por lote, y el modelo Turbo de 2 pasos alcanza unas 4.900 imagenes por segundo. Ocupa entre 1 y 2 GB de memoria GPU cuando se combina con los codificadores de texto Solstice Prism de 60 M o 140 M en lugar de T5Gemma-2b.

El repositorio conserva su identificador antiguo por compatibilidad: los modelos previos r80-1202 y s80-1201 tenian 73,1 M y 76,6 M de parametros respectivamente y mantienen sus archivos propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion con rectified flow (text-to-image) |
| Parametros totales | 61,6 M (en los modelos actuales); 73,1 M y 76,6 M en las versiones r80-1202 y s80-1201 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se menciona fp8 para el codificador de texto en entrenamiento de LoRA) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX, safetensors |
| Resolucion de salida | 32x32 RGBA con transparencia binaria |
| Variantes | Regular, Turbo 20 pasos, Turbo 10, Turbo 5 y Turbo 2 pasos |
| Tamano del repositorio | 19,2 GB |

## Arquitectura y entrenamiento
El modelo utiliza un backbone de transformer con formulacion de rectified flow para la difusion, disenado especificamente para generar sprites pixel art directamente en resolucion 32x32 con canal alfa. El pipeline oficial es `text-to-image` y el modelo se distribuye tanto como pesos safetensors para entrenamiento e integracion en ComfyUI como en formato ONNX para inferencia optimizada. Se recomienda usar uno de los codificadores de texto Solstice Prism (60 M o 140 M) en lugar de T5Gemma-2b para reducir el pico de memoria de aproximadamente 6 GB a 1,0-1,4 GB.

El entrenamiento se realizo con captions detallados y tambien con nombres cortos (por ejemplo, "a red potion" o "corgi"), de modo que el modelo responde bien a prompts breves y largos. El repositorio incluye un script para entrenar LoRAs de forma local en torno a 2 GB de memoria en una GPU de 4 GB a batch 8, o aproximadamente 2 minutos con `--compile`. No se han publicado datos sobre numero de tokens de entrenamiento, composicion del dataset ni si hubo fases de RLHF, DPO o similar.

## Capacidades
- Generacion de sprites pixel art de 32x32 RGB con canal alfa binario a su tamano real.
- Generacion texto-a-imagen condicionada por prompt; admite prompts cortos y detallados.
- Variantes por numero de pasos: Regular y Turbo de 20, 10, 5 y 2 pasos, con distinto equilibrio velocidad-calidad.
- Soporte de LoRAs: estilos y materiales, personajes, LoRAs festivos, herramientas (Doodle, Portrait, Tileset) y sliders.
- Tecnicas adicionales documentadas: paleta bloqueada, picture-to-sprite y doodle-to-sprite, ciclos de reposo, walk cycles, turnarounds, intercambio de equipamiento y asset packs para game jams.
- Generacion de tilesets: la Solstice Tileset LoRA permite dibujar un set de 16 tiles a partir de dos nombres de material.
- Integracion en ComfyUI mediante nodos dedicados y ejecucion en navegador con WebGPU.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision de entrada ni tool calling.

## Casos de uso
- Produccion rapida de sprites para videojuegos 2D: generar assets 32x32 con canal alfa desde prompts textuales para prototipado o game jams, con coste computacional minimo y latencias subsegundo.
- Generacion por lotes para catalogos de assets: con unos 500 sprites/s en B200/B300 o unas 50 por segundo en ONNX con lotes de 64, un estudio puede poblar bibliotecas de assets en minutos.
- Pipelines de ComfyUI: los nodos Pixel Art Nodes permiten encadenar el modelo con LoRAs, tilesets y transformaciones dentro de un flujo de trabajo visual.
- Demos interactivas en el navegador: la Space WebGPU de ThalisAI ejecuta el modelo sin instalacion, util para prototipos artisticos y pruebas de prompts.
- Generacion de tilesets para mapas de terreno: con la LoRA Tileset se obtienen set de 16 tiles especificando dos materiales.
- Animaciones de personajes: las tecnicas de walk cycles, ciclos de reposo y turnarounds permiten generar conjuntos de frames sobre un sujeto coherente.
- Entrenamiento de LoRAs propios en GPUs modestas: el script incluido permite entrenar adaptadores de estilo o personaje en una tarjeta de 4 GB en unos minutos.
- Edicion asistida tipo doodle-to-sprite y picture-to-sprite para convertir bocetos o referencias en sprites finalizados.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. Si estan documentadas metricas operativas de inferencia:

| Configuracion | Latencia / throughput |
|---|---|
| ONNX, Turbo 20 pasos, 1 GPU | 0,48 s por sprite; ~50 sprites/s en lotes de 64 |
| Flare, B300, Turbo 20 pasos | 38 ms por sprite; ~510 sprites/s en lotes grandes |
| Flare, B200, Turbo 20 pasos | 39 ms por sprite; ~490 sprites/s en lotes grandes |
| Flare, Turbo 2 pasos | ~4.900 sprites/s (muestreo sin codificador de texto) |

## Requisitos de hardware
- VRAM estimada para inferencia: entre 1 y 2 GB de GPU combinando 61,6 M de parametros del modelo con los codificadores Prism de 60 M o 140 M; alrededor de 6 GB con T5Gemma-2b.
- Entrenamiento LoRA: 1,9 GB en batch 8 y 3,4 GB en batch 16 con codificador en fp8 o en CPU; cabe en GPUs de 4 GB.
- GPU recomendadas: cualquier GPU moderna de consumo (RTX 40xx y similares) es suficiente; para alto throughput, GPUs de datacenter B200 y B300 con el motor Flare.
- Despliegue: ONNX Runtime, motor Flare (repo `thalismind/solstice-62m-flare`), ComfyUI mediante Pixel Art Nodes, Space WebGPU en navegador y Python via `pip install`.
- Latencia y throughput: 0,48 s por sprite en ONNX Turbo 20 pasos; 38-39 ms en Flare sobre B200/B300; hasta ~4.900 sprites/s con Turbo 2 pasos (solo muestreo).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice 62M | 61,6 M (73,1 M en r80-1202) | No disponible | 32x32 RGBA | Apache 2.0 | HF, ONNX, safetensors, ComfyUI, WebGPU |
| Modelos de difusion texto-a-imagen generales (p. ej. SDXL) | ~2.600 M (UNet) | No disponible | 1024x1024 RGB | Variable segun variante | Amplia, pero no especializados en pixel art |
| Modelos especializados en pixel art de otros autores | No disponible | No disponible | Variable | Variable | No disponible en la informacion proporcionada |

No hay datos suficientes para una comparativa cuantitativa con modelos equivalentes; los unicos datos solidos son los del propio Solstice.

## Limitaciones y advertencias
- Resolucion fija de 32x32 RGBA, adecuada para sprites pero no para ilustraciones de mayor tamano.
- En la ficha original el nombre hacia referencia a 80 M, pero los modelos actuales tienen 61,6 M; los tamanos antiguos (r80-1202, s80-1201) siguen disponibles con sus archivos propios.
- No se documentan sesgos especificos ni comportamiento en idiomas distintos del ingles; los prompts de ejemplo estan en ingles.
- No se documentan metricas de calidad objetivas (FID, CLIP score, etc.) en la informacion disponible.
- Riesgo de alucinacion no evaluado en la model card.
- El tamano del repositorio es de 19,2 GB, por lo que la descarga completa requiere espacio y ancho de banda considerables.
- La licencia Apache 2.0 permite uso comercial sin restricciones adicionales conocidas, pero conviene revisar LoRAs de terceros derivados del modelo.
- Las cifras de rendimiento sobre B200/B300 corresponden al muestreo sin codificador de texto y no representan el coste total del pipeline.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/ThalisAI/solstice-80m-pixel-art (redirige a solstice-62m-pixel-art)
- Space WebGPU: https://huggingface.co/spaces/ThalisAI/solstice-62m-webgpu
- Nodos ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
- Motor Flare: https://github.com/thalismind/solstice-62m-flare
- LoRA Tileset: https://huggingface.co/ThalisAI/solstice-tileset-lora
- LoRA Portrait: https://huggingface.co/ThalisAI/solstice-portrait-lora
- Todos los LoRAs: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
- Codificador Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- Codificador Prism 140M: https://huggingface.co/ThalisAI/solstice-prism-140m-t5gemma2b
- Krea 2 Pixel Art LoRAs: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Prompt Library: https://thalismind.github.io/solstice-prompt-library/
- Releases anteriores y documentacion: docs/older-releases.md, docs/techniques.md y prompts/everyday-36.txt en el propio repositorio
