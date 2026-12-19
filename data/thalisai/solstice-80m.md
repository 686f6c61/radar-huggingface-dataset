# ThalisAI/solstice-80m

## Resumen

Solstice 62M es un modelo de difusion de flujo rectificado (rectified flow) basado en transformer, desarrollado por ThalisAI, especializado en generacion de sprites pixel-art de 32x32 pixeles con canal alfa (RGBA). El modelo recibe texto y produce sprites a su tamano real, con transparencia binaria limpia, sin necesidad de reescalado posterior ni eliminacion de fondo. Con 61,6 millones de parametros, es un modelo deliberadamente compacto: la version Turbo de 20 pasos genera un sprite en 0,48 segundos con ONNX en una sola GPU y alcanza unos 50 sprites por segundo en lotes de 64.

El repositorio, originalmente llamado `ThalisAI/solstice-80m-pixel-art`, fue renombrado a `solstice-80m` para reflejar el tamano de los modelos actuales (61,6M parametros); las versiones anteriores r80-1202 y s80-1201 eran algo mayores (73,1M y 76,6M). El modelo se distribuye bajo licencia Apache 2.0 y se puede ejecutar en tres entornos: en el navegador via WebGPU, en ComfyUI mediante nodos personalizados y en Python. Ademas, se puede entrenar un LoRA en una GPU de 4 GB, lo que lo hace interesante para flujos de trabajo de generacion de assets de videojuego en equipos modestos.

La relevancia actual del modelo radica en su combinacion de tamano reducido (1-2 GB de VRAM con codificadores de texto ligeros), velocidad de inferencia y soporte de un ecosistema creciente de LoRAs (estilos, materiales, personajes, tilesets, retratos, sliders), todo bajo una licencia permisiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion con rectified flow |
| Parametros totales | 61,6M (modelo de difusion); el codificador de texto es externo (Solstice Prism 60M/140M o T5Gemma-2b) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo text-to-image; la longitud de prompt no se especifica) |
| Tipos de cuantizacion | No disponible (se menciona fp8 para el codificador de texto en entrenamiento de LoRA) |
| Idiomas soportados | No disponible (prompts en ingles en los ejemplos; no se declaran idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y ONNX |

## Arquitectura y entrenamiento

Solstice 62M es un modelo de difusion basado en transformer que utiliza rectified flow como formulacion de entrenamiento e inferencia. La arquitectura esta disenada para generar imagenes de 32x32 pixeles RGBA directamente, con transparencia binaria, evitando los pasos de postprocesado habituales en pipelines de pixel art (downscaling y eliminacion de fondo). El modelo de difusion tiene 61,6M parametros y se complementa con un codificador de texto externo: el autor ofrece dos variantes propias, Solstice Prism 60M y 140M (basadas en T5Gemma-2b), que sustituyen al T5Gemma-2b completo para reducir el consumo de VRAM de unos 6 GB a 1,0-1,4 GB con resultados casi identicos.

El entrenamiento se realizo con captions detallados y tambien con nombres cortos ("a red potion", "corgi"), de modo que el modelo funciona tanto con prompts largos como breves. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. El modelo se distribuye en variantes Regular y Turbo (20, 10, 5 y 2 pasos), lo que permite ajustar el compromiso entre calidad y velocidad. El ecosistema incluye scripts de entrenamiento de LoRA que permiten afinar el modelo en unos 15 minutos (o unos 2 con `--compile`) en una GPU de 4 GB.

## Capacidades

- Generacion text-to-image de sprites pixel-art de 32x32 pixeles en RGBA con transparencia binaria.
- Soporte de prompts cortos y largos (captions detallados y nombres breves).
- Variantes de inferencia con distinto numero de pasos: Regular y Turbo (20, 10, 5 y 2 pasos).
- Generacion por lotes de alta velocidad (hasta ~50 sprites/s en lotes de 64 con ONNX).
- Ecosistema de LoRAs: estilos, materiales, personajes, festividades, herramientas (Doodle, Portrait, Tileset) y sliders.
- Capacidades avanzadas documentadas en el cookbook: bloqueo de paleta (palette lock), conversion de imagen y doodle a sprite, bucles de idle, ciclos de caminado, turnarounds, intercambio de equipamiento y paquetes de assets para game jams.
- Generacion de tilesets de 16 tiles a partir de dos nombres de material mediante el LoRA Tileset.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni procesamiento de audio.

## Casos de uso

- Generacion de assets para videojuegos indie: el modelo produce sprites 32x32 RGBA listos para usar en motores como Godot o Unity, sin postprocesado de transparencia ni reescalado, lo que acelera la creacion de prototipos y game jams.
- Creacion de tilesets para mapas: con el Solstice Tileset LoRA se genera un conjunto de 16 tiles de terreno a partir de dos nombres de material, util para construir escenarios rapidamente.
- Animacion de personajes: las tecnicas documentadas de idle loops, walk cycles y turnarounds permiten generar fotogramas coherentes de animacion para sprites de personajes.
- Personalizacion de estilos mediante LoRA: entrenar un LoRA en una GPU de 4 GB (en unos 15 minutos, o 2 con `--compile`) permite adaptar el modelo a un estilo artistico concreto o a una IP propia sin reentrenar el modelo base.
- Integracion en pipelines de ComfyUI: los nodos Pixel Art Nodes permiten encadenar generacion de sprites, aplicacion de LoRAs y tilesets dentro de flujos de trabajo de ComfyUI, con descarga automatica de archivos en el primer uso.
- Generacion en el navegador para herramientas de diseno: la demo WebGPU permite a disenadores y artistas probar prompts y variaciones sin instalar nada, util para iteracion rapida de conceptos.
- Produccion masiva de sprites: con ~50 sprites/s en lotes de 64 y ONNX, el modelo es adecuado para generar bibliotecas grandes de assets o variaciones en pipelines automatizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos de rendimiento proporcionados son de inferencia: 0,48 s por sprite con la variante Turbo de 20 pasos usando ONNX en una GPU, y aproximadamente 50 sprites por segundo en lotes de 64. El consumo de memoria es de 1,0-1,4 GB con los codificadores Solstice Prism (60M o 140M) y de unos 6 GB con T5Gemma-2b. Para entrenamiento de LoRA: 1,9 GB de VRAM a batch 8 (3,4 GB a batch 16 por defecto) con el codificador de texto en fp8 o en CPU.

## Requisitos de hardware

- VRAM para inferencia: 1,0-1,4 GB con codificadores Solstice Prism 60M/140M; aproximadamente 6 GB con T5Gemma-2b.
- VRAM para entrenamiento de LoRA: 1,9 GB a batch 8 (3,4 GB a batch 16) con el codificador en fp8 o CPU; cabe en tarjetas de 4 GB.
- GPU recomendadas: no se especifican modelos concretos; el modelo cabe en cualquier GPU consumer con 2 GB o mas de VRAM, y el entrenamiento de LoRA cabe en tarjetas de 4 GB.
- Despliegue: ONNX (runtime mencionado para la inferencia rapida), PyTorch, WebGPU (demo en navegador), ComfyUI mediante Pixel Art Nodes y Python via `pip install`.
- Latencia y throughput: 0,48 s por sprite con Turbo 20 pasos en ONNX en una GPU; ~50 sprites/s en lotes de 64.
- No se mencionan vLLM, llama.cpp, Ollama ni TGI (son runtimes de LLM, no aplicables a un modelo de difusion).

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Solstice 62M es un modelo de difusion especializado en pixel art de 32x32 con un enfoque de tamano muy reducido (61,6M parametros) y licencia Apache 2.0; no se han encontrado en la informacion disponible alternativas de la misma categoria con datos comparables de parametros, contexto, rendimiento y licencia.

## Limitaciones y advertencias

- El modelo esta en fase beta segun la model card.
- Resolucion fija de 32x32 pixeles: no esta disenado para generar sprites de mayor resolucion ni imagenes generales.
- El modelo es text-to-image puro: no tiene capacidades de razonamiento, tool calling ni agentes.
- No se declaran idiomas soportados; los ejemplos de prompt estan en ingles, por lo que el comportamiento con otros idiomas no esta garantizado.
- No se documentan sesgos conocidos ni tasas de alucinacion; al ser un modelo de difusion, la fidelidad al prompt puede variar y no hay metricas publicadas.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las licencias de los LoRAs y codificadores de texto asociados, que se distribuyen en repositorios separados.
- El nombre del repositorio cambio de `solstice-80m-pixel-art` a `solstice-80m`; las versiones antiguas (r80-1202, s80-1201) tienen mas parametros (73,1M y 76,6M) y conservan sus propios archivos.
- El consumo de VRAM depende del codificador de texto elegido: con T5Gemma-2b sube a unos 6 GB frente a 1,0-1,4 GB con Solstice Prism.

## Enlaces

- Hugging Face: https://huggingface.co/ThalisAI/solstice-80m
- Demo WebGPU: https://huggingface.co/spaces/ThalisAI/solstice-62m-webgpu
- ComfyUI Pixel Art Nodes: https://github.com/thalismind/comfyui-pixel-art-nodes
- Solstice Tileset LoRA: https://huggingface.co/ThalisAI/solstice-tileset-lora
- Solstice Portrait LoRA: https://huggingface.co/ThalisAI/solstice-portrait-lora
- Todos los LoRAs: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
- Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- Solstice Prism 140M: https://huggingface.co/ThalisAI/solstice-prism-140m-t5gemma2b
- Krea 2 Pixel Art LoRAs: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
- Solstice LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/
- Solstice Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Solstice Prompt Library: https://thalismind.github.io/solstice-prompt-library/
