# ThalisAI/solstice-80m-pixel-art

## Resumen

Solstice 62M (beta) es un modelo de difusion de flujo rectificado (rectified flow) para generacion de sprites de pixel art de 32×32 píxeles con canal alfa, desarrollado por ThalisAI. El repositorio, originalmente publicado como `ThalisAI/solstice-80m-pixel-art` y renombrado a `ThalisAI/solstice-62m-pixel-art`, contiene un modelo de difusion transformer de 61,6 millones de parametros que genera sprites RGBA a su tamano real, con transparencia binaria limpia, sin reescalado ni eliminacion de fondo posterior.

Su relevancia radica en la eficiencia: con solo 61,6M de parametros dibuja un sprite en 0,48 s con ONNX en una GPU y aproximadamente 50 sprites por segundo en lotes de 64, todo dentro de 1-2 GB de memoria GPU. Se distribuye con pesos en safetensors y ONNX bajo licencia Apache 2.0, e incluye un ecosistema de LoRAs (estilos, personajes, tilesets, retratos), codificadores de texto ligeros (Solstice Prism 60M y 140M) y soporte para ComfyUI, WebGPU y Python.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion transformer con rectified flow |
| Parametros totales | 61,6M (modelo de difusion); el repositorio incluye variantes historicas de 73,1M y 76,6M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de texto a imagen; ventana de prompt no especificada) |
| Tipos de cuantizacion | No disponible (se menciona fp8 para el text encoder en entrenamiento de LoRA) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y ONNX |

## Arquitectura y entrenamiento

Solstice 62M es un modelo de difusion basado en transformer con formulacion de rectified flow, disenado especificamente para generar sprites de pixel art de 32×32 píxeles con canal alfa a resolucion nativa. La arquitectura emplea un transformer de difusion de 61,6M de parametros que opera directamente sobre la rejilla de 32×32, evitando el reescalado y la eliminacion de fondo que requieren los pipelines convencionales de texto a imagen.

El modelo se entrena con codificadores de texto propios (Solstice Prism 60M o 140M) como alternativa ligera a T5Gemma-2b, lo que reduce el consumo de memoria de aproximadamente 6 GB a 1,0-1,4 GB. Acepta tanto prompts cortos ("a red potion", "corgi") como descripciones detalladas. El repositorio incluye scripts para entrenar LoRAs en tarjetas de 4 GB (1,9 GB a batch 8, 3,4 GB a batch 16) en unos 15 minutos, o unos 2 minutos con `--compile`. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de sprites de pixel art de 32×32 con canal alfa y transparencia binaria limpia.
- Generacion a resolucion nativa sin reescalado ni postprocesado de fondo.
- Acepta prompts cortos y descripciones detalladas.
- Variantes Turbo con 20, 10, 5 y 2 pasos de muestreo para distintos compromisos de velocidad y calidad.
- Soporte de LoRAs: estilos, materiales, personajes, LoRAs festivos, herramientas (Doodle, Portrait, Tileset) y sliders.
- Generacion de tilesets de 16 tiles a partir de dos nombres de material mediante el Solstice Tileset LoRA.
- Funciones mas alla del prompting: bloqueo de paleta, imagen y doodle a sprite, sliders, bucles de idle, ciclos de caminado, turnarounds e intercambio de equipamiento.
- Ejecucion en navegador via WebGPU, en ComfyUI mediante nodos y en Python.
- No se dispone de informacion sobre tool calling, capacidades de agentes ni soporte multilingue.

## Casos de uso

- Generacion de assets para videojuegos indie: el modelo produce sprites RGBA de 32×32 listos para usar en motores como Godot o Unity, con transparencia binaria correcta y sin necesidad de recortar fondos, lo que acelera la creacion de prototipos y game jams.
- Pipelines de generacion masiva de sprites: con aproximadamente 50 sprites por segundo en lotes de 64 y 1-2 GB de VRAM, es adecuado para generar catalogos completos de objetos, enemigos o iconos en una sola GPU consumer.
- Creacion de tilesets para mapas: el Solstice Tileset LoRA genera un conjunto de 16 tiles de terreno a partir de dos nombres de material, util para construir escenarios de juegos 2D de forma consistente.
- Animacion de personajes: las tecnicas de bucles de idle, ciclos de caminado y turnarounds permiten producir frames coherentes de animacion para sprites de personajes.
- Personalizacion de estilos mediante LoRA: entrenar un LoRA en unos 15 minutos (o 2 con `--compile`) en una tarjeta de 4 GB permite adaptar el modelo a un estilo visual concreto de un proyecto.
- Integracion en ComfyUI para artistas: los Pixel Art Nodes permiten usar el modelo dentro de flujos de trabajo visuales con LoRAs y tilesets, descargando los archivos automaticamente en el primer uso.
- Generacion en navegador para demos y herramientas web: el Space WebGPU permite probar el modelo sin instalacion, util para prototipado rapido o herramientas de diseno accesibles desde el navegador.
- Bloqueo de paleta y edicion controlada: las funciones de palette lock, sliders e imagen/doodle a sprite permiten mantener coherencia cromatica en un set de assets y convertir bocetos en sprites finales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos de rendimiento proporcionados son de inferencia: 0,48 s por sprite con el modelo Turbo de 20 pasos usando ONNX en una GPU, y aproximadamente 50 sprites por segundo en lotes de 64.

## Requisitos de hardware

- VRAM estimada para inferencia: 1,0-1,4 GB con un codificador de texto Solstice Prism (60M o 140M); aproximadamente 6 GB con T5Gemma-2b.
- GPU recomendadas: no se especifican modelos concretos; el modelo cabe en tarjetas consumer de gama baja y media.
- Cabe en GPU consumer: si, con 1-2 GB de VRAM; el entrenamiento de LoRA cabe en tarjetas de 4 GB (1,9 GB a batch 8, 3,4 GB a batch 16 con el text encoder en fp8 o en CPU).
- Opciones de despliegue: ONNX, PyTorch, WebGPU (en navegador), ComfyUI mediante Pixel Art Nodes, y Python via `pip install`.
- Latencia y throughput: 0,48 s por sprite con Turbo 20 pasos en ONNX sobre una GPU; aproximadamente 50 sprites por segundo en lotes de 64.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas con modelos equivalentes en la informacion proporcionada. Como referencia estructural, los modelos de difusion de texto a imagen habituales (como Stable Diffusion) manejan cientos de millones o miles de millones de parametros y resoluciones mayores, mientras que Solstice 62M se especializa en sprites de 32×32 con solo 61,6M de parametros y 1-2 GB de VRAM, pero no hay cifras comparativas disponibles para contrastar calidad o rendimiento.

## Limitaciones y advertencias

- Modelo en estado beta; la version actual corresponde a la release d62-1211 y pueden existir cambios.
- El repositorio fue renombrado de `solstice-80m-pixel-art` a `solstice-62m-pixel-art`; los enlaces antiguos redirigen, pero conviene actualizar referencias.
- El modelo esta especializado exclusivamente en pixel art de 32×32; no es un modelo de proposito general de texto a imagen.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion ni limitaciones de idioma en los prompts.
- No se especifica la ventana de contexto del codificador de texto ni el numero maximo de tokens de prompt.
- La licencia Apache 2.0 permite uso comercial, pero el modelo se distribuye como beta sin garantias explicitas de estabilidad.
- El repo ocupa 19,2 GB, lo que incluye multiples variantes, LoRAs y artefactos; la descarga completa puede ser costosa en disco.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Space WebGPU: https://huggingface.co/spaces/ThalisAI/solstice-62m-webgpu
- Nodos de ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
- Solstice Tileset LoRA: https://huggingface.co/ThalisAI/solstice-tileset-lora
- Solstice Portrait LoRA: https://huggingface.co/ThalisAI/solstice-portrait-lora
- Todos los LoRAs: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
- Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- Solstice Prism 140M: https://huggingface.co/ThalisAI/solstice-prism-140m-t5gemma2b
- Krea 2 Pixel Art LoRAs: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Prompt Library: https://thalismind.github.io/solstice-prompt-library/
- Cookbook de tecnicas: docs/techniques.md (en el repositorio)
- Releases anteriores: docs/older-releases.md (en el repositorio)
