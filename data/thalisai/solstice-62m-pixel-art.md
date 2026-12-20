# ThalisAI/solstice-62m-pixel-art

## Resumen

Solstice 62M es un modelo de difusion de tipo rectified-flow con backbone transformer, desarrollado por ThalisAI, especializado en generacion de sprites pixel-art de 32x32 pixeles con canal alfa (RGBA) y transparencia binaria limpia. Con 61,6 millones de parametros, genera la imagen a su tamano real sin reescalado ni eliminacion de fondo posterior, lo que lo diferencia de los pipelines habituales de text-to-image que producen imagenes grandes y requieren postprocesado.

El modelo esta disenado para ser ligero y rapido: la variante Turbo de 20 pasos dibuja un sprite en 0,48 s con ONNX en una sola GPU y alcanza unos 50 sprites por segundo en lotes de 64. Con el motor Flare sobre GPUs Blackwell de centro de datos, el muestreo baja a 38 ms por sprite y unos 510 sprites por segundo en lotes grandes (unos 4.900 por segundo con la variante Turbo de 2 pasos, solo sampler). Todo el modelo cabe en 1-2 GB de VRAM, y una LoRA se entrena en una tarjeta de 4 GB.

Es relevante ahora porque cubre un nicho concreto del desarrollo de videojuegos indie y game jams: generacion masiva de assets pixel-art coherentes, con soporte de LoRAs de estilo, personajes, tilesets y herramientas como palette lock, picture-to-sprite o doodle-to-sprite, distribucion Apache 2.0 y ejecucion en navegador via WebGPU o en ComfyUI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion con rectified flow (text-to-image) |
| Parametros totales | 61,6 M (modelo de difusion); el text encoder es externo (Solstice Prism 60M/140M o T5Gemma-2b) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de imagen; no hay ventana de contexto textual propia) |
| Tipos de cuantizacion | No especificados de forma explicita; se menciona fp8 para el text encoder en entrenamiento de LoRA y pesos en safetensors y ONNX |
| Idiomas soportados | No disponible (prompts en ingles en los ejemplos de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y ONNX |

## Arquitectura y entrenamiento

Solstice 62M emplea un transformer de difusion con formulacion rectified flow, un esquema que aprende trayectorias casi rectas entre ruido y datos y que permite reducir el numero de pasos de muestreo (de 20 pasos en la variante Turbo hasta 2 pasos en la variante Turbo 2-step). El modelo genera directamente sprites RGBA de 32x32 con transparencia binaria, evitando el downscaling y la eliminacion de fondo que exigen los modelos text-to-image convencionales.

El modelo se entreno con captions detallados y tambien con nombres cortos ("a red potion", "corgi"), de modo que acepta prompts breves o descriptivos. La model card no detalla el numero de tokens de entrenamiento ni la composicion del dataset. El repositorio incluye scripts para entrenar LoRAs en unos 15 minutos (o unos 2 minutos con `--compile`), y existe un ecosistema de LoRAs de estilo, materiales, personajes, festividades, tilesets y sliders. La version actual (d62-1211) sustituye a los modelos anteriores r80-1202 y s80-1201, de 73,1 M y 76,6 M de parametros respectivamente.

## Capacidades

- Generacion text-to-image de sprites pixel-art de 32x32 RGBA con transparencia binaria limpia.
- Acepta prompts cortos y captions detallados.
- Variantes Regular y Turbo (20, 10, 5 y 2 pasos) con distintos compromisos calidad/velocidad.
- Soporte de LoRAs: estilos, materiales, personajes, festividades, tilesets, retratos y sliders.
- Palette lock para fijar la paleta de color de la generacion.
- Picture-to-sprite y doodle-to-sprite (conversion de imagen o boceto a sprite).
- Generacion de tilesets de 16 tiles de terreno a partir de dos nombres de material (via Solstice Tileset LoRA).
- Tecnicas de animacion y assets: idle loops, walk cycles, turnarounds, equipment swaps y game-jam asset packs.
- Ejecucion en navegador via WebGPU, en ComfyUI mediante nodos y en Python.
- No dispone de tool calling, agentes ni capacidades de razonamiento textual: es un modelo de generacion de imagen.

## Casos de uso

- Generacion masiva de assets para game jams: con unos 50 sprites por segundo en lotes de 64 (ONNX, Turbo 20 pasos), el modelo permite poblar un prototipo de juego con cientos de sprites en minutos, manteniendo transparencia binaria lista para usar.
- Produccion de sprites para juegos indie 2D: genera sprites de 32x32 a su tamano real sin postprocesado, integrándose directamente en pipelines de atlas de texturas.
- Creacion de tilesets de terreno: la Solstice Tileset LoRA produce un conjunto de 16 tiles a partir de dos nombres de material, util para mapas de escenarios 2D.
- Animacion de personajes: con las tecnicas de idle loops, walk cycles y turnarounds documentadas en el cookbook, se pueden generar frames coherentes para animaciones basicas.
- Personalizacion de estilo con LoRAs: entrenar una LoRA en una tarjeta de 4 GB (1,9 GB a batch 8 con el text encoder en fp8 o en CPU) permite adaptar el modelo a la direccion artistica de un proyecto concreto en unos 15 minutos.
- Edicion y reestilizado de assets existentes: picture-to-sprite y doodle-to-sprite convierten bocetos o imagenes de referencia en sprites con la paleta y el estilo del modelo.
- Despliegue en herramientas de artista: el modelo funciona en ComfyUI mediante Pixel Art Nodes y en el navegador via WebGPU, lo que permite a artistas sin GPU dedicada generar sprites desde una pestana del navegador.
- Generacion de packs de assets para game jams y prototipado rapido: la combinacion de equipment swaps y game-jam asset packs permite variar equipamiento y generar conjuntos completos de assets coherentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta cifras de rendimiento de inferencia:

| Metrica | Valor |
|---|---|
| Sprite Turbo 20 pasos (ONNX, 1 GPU) | 0,48 s por sprite |
| Throughput Turbo 20 pasos (lotes de 64) | ~50 sprites/s |
| Sprite con motor Flare (B300) | 38 ms |
| Throughput Flare (B300, lotes grandes) | ~510 sprites/s |
| Sprite con motor Flare (B200) | 39 ms |
| Throughput Flare (B200, lotes grandes) | ~490 sprites/s |
| Throughput Turbo 2 pasos (Flare, B300) | ~4.900 sprites/s (solo sampler) |

## Requisitos de hardware

- VRAM para inferencia: 1-2 GB de GPU con un text encoder Solstice Prism (60M o 140M); unos 6 GB si se usa T5Gemma-2b.
- Entrenamiento de LoRA: 1,9 GB a batch 8 (3,4 GB a batch 16 por defecto) con el text encoder en fp8 o en CPU; cabe en tarjetas de 4 GB.
- GPUs recomendadas: cualquier GPU consumer con 2 GB o mas para inferencia; GPUs de centro de datos Blackwell (B200, B300) para maximizar throughput con el motor Flare.
- Cabe en GPU consumer: si, en tarjetas de 4 GB o superiores para inferencia y entrenamiento de LoRA.
- Opciones de despliegue: ONNX Runtime, WebGPU (Space en navegador), ComfyUI (Pixel Art Nodes), motor Flare (repositorio solstice-62m-flare) y Python via `pip install`.
- Latencia y throughput: ver tabla de benchmarks; 0,48 s por sprite en ONNX Turbo 20 pasos y 38 ms con Flare en B300.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Solstice 62M ocupa un nicho especifico (generacion de sprites pixel-art 32x32 RGBA con transparencia binaria y 61,6 M de parametros) para el que no se han encontrado alternativas equivalentes en la documentacion disponible. Los modelos text-to-image generalistas de mayor tamano no son comparables directamente en tamano, contexto ni formato de salida.

## Limitaciones y advertencias

- La model card etiqueta el modelo como "beta"; conviene validar la calidad en el caso de uso concreto antes de llevarlo a produccion.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la informacion disponible.
- Riesgo de alucinacion visual: como todo modelo generativo de imagen, puede producir sprites incoherentes o fuera de estilo; la model card muestra ejemplos con seed fija y sin seleccion, pero no reporta tasas de fallo.
- El modelo esta especializado en pixel-art de 32x32; no es adecuado para imagenes de mayor resolucion ni para otros estilos sin LoRAs.
- El idioma de los prompts no se especifica; los ejemplos de la model card estan en ingles, por lo que el soporte de otros idiomas no esta garantizado.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones de los text encoders externos (Solstice Prism o T5Gemma-2b), que se distribuyen en repositorios separados.
- El repositorio ocupa 19,2 GB, aunque el modelo de difusion es de 61,6 M de parametros; el peso del repo se debe a los multiples formatos (safetensors, ONNX) y variantes incluidas.
- El modelo fue renombrado desde `ThalisAI/solstice-80m-pixel-art`; los enlaces antiguos redirigen, pero los scripts que referencien el nombre anterior deben actualizarse.

## Enlaces

- Hugging Face: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Space WebGPU: https://huggingface.co/spaces/ThalisAI/solstice-62m-webgpu
- ComfyUI Pixel Art Nodes: https://github.com/thalismind/comfyui-pixel-art-nodes
- Motor Flare: https://github.com/thalismind/solstice-62m-flare
- Solstice Tileset LoRA: https://huggingface.co/ThalisAI/solstice-tileset-lora
- Solstice Portrait LoRA: https://huggingface.co/ThalisAI/solstice-portrait-lora
- Todas las LoRAs: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
- Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- Solstice Prism 140M: https://huggingface.co/ThalisAI/solstice-prism-140m-t5gemma2b
- Krea 2 Pixel Art LoRAs: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
- Solstice LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/
- Solstice Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Solstice Prompt Library: https://thalismind.github.io/solstice-prompt-library/
