# ThalisAI/solstice-80m-pixel-art

## Resumen

Solstice 62M (publicado originalmente como `ThalisAI/solstice-80m-pixel-art`) es un modelo de difusion texto-a-imagen especializado en sprites de pixel art, desarrollado por ThalisAI. Genera directamente sprites RGBA de 32x32 pixeles con transparencia binaria limpia, sin reescalado ni eliminacion de fondo posterior. El modelo de difusion tiene 61,6M de parametros y usa una arquitectura transformer con rectified flow, partiendo de la arquitectura de `Bhoidy/nyx-image-36m` y un text encoder T5Gemma-2b congelado (aunque existen encoders alternativos de 60M y 140M, Solstice Prism, que reducen el uso de VRAM).

Su relevancia radica en el rendimiento y el coste: dibuja un sprite en 0,48 s con ONNX en una sola GPU (unos 50 sprites por segundo en lotes de 64) y cabe en 1-2 GB de VRAM con los encoders pequenos. Ademas, permite entrenar LoRAs en tarjetas de 4 GB y se distribuye en formatos safetensors y ONNX, con soporte para WebGPU en navegador, ComfyUI y Python. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion con rectified flow |
| Parametros totales | 61,6M (modelo de difusion); el text encoder T5Gemma-2b es aparte y esta congelado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada de texto; no se especifica limite) |
| Tipos de cuantizacion | no disponible (se menciona fp8 para el text encoder en entrenamiento de LoRA) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y ONNX |
| Tamano del repo | 37,7 GB |
| Resolucion de salida | 32x32 pixeles, RGBA con transparencia binaria |
| Pipeline | text-to-image |

## Arquitectura y entrenamiento

El modelo de difusion sigue una arquitectura transformer con rectified flow, tomando como punto de partida `Bhoidy/nyx-image-36m`. El text encoder por defecto es `google/t5gemma-2b-2b-ul2`, congelado durante el entrenamiento; existen variantes mas ligeras (Solstice Prism de 60M y 140M) que reducen el consumo de VRAM a 1,0-1,4 GB frente a los ~6 GB con T5Gemma-2b. El modelo genera directamente sprites de 32x32 con canal alfa, evitando el reescalado y la eliminacion de fondo que requieren otros flujos.

Se entreno con captions detallados y tambien con nombres cortos ("a red potion", "corgi"), de modo que acepta prompts de ambas longitudes. El repositorio incluye variantes Turbo de 20, 10, 5 y 2 pasos, asi como scripts para entrenar LoRAs propios en unos 15 minutos (o unos 2 minutos con `--compile`). No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF/DPO.

## Capacidades

- Generacion de sprites pixel art de 32x32 RGBA con transparencia binaria limpia.
- Text-to-image con prompts cortos o captions detallados.
- Variantes Turbo de 2, 5, 10 y 20 pasos para controlar el compromiso velocidad/calidad.
- Soporte de LoRAs (mas de 25 publicados: estilos, materiales, personajes, retratos y tilesets).
- Generacion de tilesets de 16 tiles de terreno a partir de dos nombres de material (via LoRA Tileset).
- Ejecucion en navegador mediante WebGPU, en ComfyUI mediante nodos, y en Python.
- Exportacion a ONNX para inferencia optimizada.
- Entrenamiento de LoRAs en tarjetas de 4 GB (1,9 GB a batch 8 con encoder en fp8 o CPU).

## Casos de uso

- Generacion de assets para videojuegos indie: el modelo produce sprites 32x32 con alfa limpio listos para motores como Godot o Unity, sin pasos de postprocesado de fondo.
- Prototipado rapido de personajes y objetos: con prompts cortos ("a red potion", "corgi") se obtienen decenas de variantes en segundos gracias a los ~50 sprites/s en lotes de 64.
- Creacion de tilesets para mapas: el LoRA Tileset genera un conjunto de 16 tiles de terreno a partir de dos nombres de material, util para escenarios 2D.
- Pipelines de generacion masiva en CI/CD o servidores: la exportacion ONNX y el bajo consumo (1-2 GB de VRAM) permiten ejecutar el modelo en GPUs modestas o compartidas.
- Aplicaciones web interactivas: el Space WebGPU permite generar sprites en el navegador sin instalacion, adecuado para demos o editores online.
- Personalizacion de estilo mediante LoRA: entrenar un LoRA propio en ~15 minutos (o ~2 con `--compile`) en una GPU de 4 GB para adaptar el modelo a un estilo artistico concreto.
- Generacion de retratos pixel art: el LoRA Portrait produce retratos de personaje con la misma resolucion y transparencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Datos de rendimiento operativo proporcionados por el autor:

| Metrica | Valor |
|---|---|
| Tiempo por sprite (Turbo 20-step, ONNX, 1 GPU) | 0,48 s |
| Throughput en lotes de 64 | ~50 sprites/s |
| VRAM con encoder Prism 60M/140M | 1,0-1,4 GB |
| VRAM con T5Gemma-2b | ~6 GB |
| VRAM entrenamiento LoRA (batch 8) | 1,9 GB |
| VRAM entrenamiento LoRA (batch 16) | 3,4 GB |

## Requisitos de hardware

- VRAM para inferencia: 1,0-1,4 GB con encoder Solstice Prism (60M o 140M); ~6 GB con T5Gemma-2b.
- GPU recomendadas: no se especifican modelos concretos; el autor indica "one GPU" para el dato de 0,48 s/sprite.
- Cabe en GPU consumer: si, con encoders Prism en tarjetas de 4 GB o superiores; el entrenamiento de LoRA cabe en 4 GB.
- Opciones de despliegue: ONNX, PyTorch, WebGPU (navegador), ComfyUI (Pixel Art Nodes), Python (quickstart con `pip install`).
- Latencia y throughput: 0,48 s por sprite (Turbo 20-step, ONNX); ~50 sprites/s en lotes de 64.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/Resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|
| Solstice 62M | 61,6M (difusion) + encoder | 32x32 RGBA | Apache 2.0 | HF, ONNX, WebGPU, ComfyUI |
| Bhoidy/nyx-image-36m | 36M | no disponible | no disponible | HF |
| Krea 2 Pixel Art LoRAs | no disponible | no disponible | no disponible | HF (LoRAs sobre Krea 2) |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Resolucion fija de 32x32: no apta para sprites de mayor tamano sin reescalado posterior.
- El modelo esta especializado en pixel art; no es un modelo de imagen generalista.
- El repositorio fue renombrado de `solstice-80m-pixel-art` a `solstice-62m-pixel-art`; los enlaces antiguos redirigen, pero las versiones r80-1202 y s80-1201 son mas grandes (73,1M y 76,6M) y conservan sus propios archivos.
- El tamano del repo (37,7 GB) es elevado en relacion con el modelo de difusion, probablemente por incluir multiples variantes, encoders y formatos.
- No se especifican idiomas soportados ni sesgos conocidos.
- Riesgo de alucinacion en la generacion de sprites: como todo modelo de difusion, puede producir artefactos o sprites que no correspondan al prompt.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones de los encoders y LoRAs asociados.

## Enlaces

- Hugging Face: https://huggingface.co/ThalisAI/solstice-80m-pixel-art (redirige a `solstice-62m-pixel-art`)
- Space WebGPU: https://huggingface.co/spaces/ThalisAI/solstice-62m-webgpu
- ComfyUI Pixel Art Nodes: https://github.com/thalismind/comfyui-pixel-art-nodes
- LoRA Tileset: https://huggingface.co/ThalisAI/solstice-tileset-lora
- LoRA Portrait: https://huggingface.co/ThalisAI/solstice-portrait-lora
- Todos los LoRAs: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
- Encoder Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- Encoder Prism 140M: https://huggingface.co/ThalisAI/solstice-prism-140m-t5gemma2b
- Krea 2 Pixel Art LoRAs: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
- Arquitectura base: https://huggingface.co/Bhoidy/nyx-image-36m
- Text encoder: https://huggingface.co/google/t5gemma-2b-2b-ul2
