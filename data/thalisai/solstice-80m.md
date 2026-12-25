# ThalisAI/solstice-80m

## Resumen

Solstice 62M es un modelo de difusion texto-a-imagen de 61,6 millones de parametros desarrollado por ThalisAI, disenado especificamente para generar sprites pixel-art de 32x32 con canal alfa RGBA y transparencia binaria limpia. A diferencia de los modelos de imagen generalistas, dibuja el sprite a su tamano final sin reescalado ni eliminacion de fondo posterior, lo que elimina dos pasos habituales en los pipelines de arte pixelado.

El modelo combina un transformer de difusion con formulacion rectified flow y se distribuye en formatos safetensors y ONNX, con licencia Apache 2.0. Su principal atractivo es la eficiencia: el modelo Turbo de 20 pasos genera un sprite en 0,48 s con ONNX en una unica GPU y alrededor de 50 sprites por segundo en lotes de 64, mientras que el motor Flare sobre GPU de centro de datos (B300/B200) alcanza 38-39 ms por sprite y cerca de 510 sprites por segundo en lotes grandes. La variante Turbo de 2 pasos llega a unos 4.900 sprites por segundo con Flare (solo sampler, sin codificador de texto).

El repositorio se renombro desde `ThalisAI/solstice-80m-pixel-art` a `ThalisAI/solstice-80m` para reflejar el tamano real de los modelos actuales (61,6M parametros); las versiones anteriores r80-1202 y s80-1201, de 73,1M y 76,6M, mantienen sus ficheros. El ecosistema incluye codificadores de texto ligeros (Solstice Prism 60M y 140M), LoRAs de estilos, personajes, tilesets y retratos, un nodo para ComfyUI y una demo WebGPU en el navegador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion con rectified flow |
| Parametros totales | 61,6M (modelos anteriores: 73,1M y 76,6M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ONNX y safetensors; el codificador de texto puede ejecutarse en fp8 |
| Idiomas soportados | no disponible (prompts de texto; el autor no declara lista de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y ONNX |

## Arquitectura y entrenamiento

Solstice 62M es un modelo de difusion basado en transformer con formulacion rectified flow, orientado a la generacion directa de sprites de 32x32 con canal alfa. El modelo de difusion tiene 61,6M parametros y se acompana de codificadores de texto externos: por defecto T5Gemma-2b (unos 6 GB de VRAM en total) o los codificadores propios Solstice Prism de 60M y 140M, que reducen el consumo a 1,0-1,4 GB con resultados similares.

El autor indica que el modelo se entreno con captions detalladas y tambien con nombres cortos ("a red potion", "corgi"), de modo que ambos estilos de prompt funcionan. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El entrenamiento de LoRAs sobre el modelo cabe en una tarjeta de 4 GB (1,9 GB de VRAM con batch 8 y el codificador de texto en fp8 o CPU), y el autor menciona un tiempo de aproximadamente dos minutos con `--compile` en una GPU rapida.

## Capacidades

- Generacion de sprites pixel-art de 32x32 con canal alfa RGBA y transparencia binaria limpia, sin reescalado ni eliminacion de fondo.
- Acepta prompts cortos ("a red potion") y captions detalladas.
- Variantes Regular y Turbo con configuraciones de 20, 10, 5 y 2 pasos de muestreo.
- Soporte de LoRAs: estilos y materiales, personajes, tematicas navidenas, herramientas (Doodle, Portrait, Tileset) y sliders.
- Generacion de tilesets de 16 piezas de terreno a partir de dos nombres de material mediante el LoRA Solstice Tileset.
- Tecnicas adicionales documentadas: bloqueo de paleta (palette lock), imagen-a-sprite, doodle-a-sprite, sliders de estilo, bucles de reposo (idle loops), ciclos de caminar (walk cycles), turnarounds y cambios de equipamiento.
- Ejecucion en navegador via WebGPU, en ComfyUI mediante Pixel Art Nodes, y en Python.
- No dispone de tool calling, razonamiento multi-paso ni capacidades de audio o vision (es un modelo texto-a-imagen).

## Casos de uso

- Generacion masiva de assets para videojuegos indie: con 50 sprites por segundo en lotes de 64 sobre una sola GPU (ONNX Turbo 20 pasos), un estudio pequeno puede poblar un catalogo de enemigos, objetos e items en minutos.
- Herramientas creativas integradas en el navegador: la demo WebGPU permite a disenadores probar prompts y paletas sin instalar nada, util para prototipado rapido de conceptos pixel-art.
- Pipelines de ComfyUI para artistas tecnicos: los Pixel Art Nodes permiten encadenar generacion, LoRAs de estilo y tilesets dentro de flujos de trabajo ya existentes, con descarga automatica de pesos.
- Generacion de tilesets para mapas: el Solstice Tileset LoRA produce un conjunto de 16 piezas de terreno a partir de dos materiales, suficiente para construir escenarios basicos por bioma.
- Animacion de sprites: el cookbook documenta idle loops, walk cycles y turnarounds, lo que permite crear hojas de animacion basicas a partir de un personaje generado.
- Personalizacion rapida con LoRAs: entrenar un LoRA de estilo o personaje en unos 15 minutos (o 2 con `--compile`) en una GPU de 4 GB permite adaptar el modelo a la direccion artistica de un proyecto concreto.
- Game jams y prototipado: la velocidad de generacion (38 ms por sprite con Flare sobre B300/B200) y la disponibilidad de una API Python sin registro hacen viable iterar cientos de variantes en una sesion de jam.
- Generacion de sprites condicionada por paleta: el bloqueo de paleta asegura coherencia cromatica con la paleta existente de un juego, util para mantener consistencia visual en lotes grandes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos de rendimiento aportados son de inferencia:

| Metrica | Valor |
|---|---|
| Latencia por sprite (ONNX, Turbo 20 pasos, 1 GPU) | 0,48 s |
| Throughput (ONNX, Turbo 20 pasos, batch 64) | ~50 sprites/s |
| Latencia por sprite (Flare, B300) | 38 ms |
| Throughput (Flare, B300, lotes grandes) | ~510 sprites/s |
| Latencia por sprite (Flare, B200) | 39 ms |
| Throughput (Flare, B200, lotes grandes) | ~490 sprites/s |
| Throughput (Flare, Turbo 2 pasos, B300) | ~4.900 sprites/s |
| VRAM con codificador Prism 60M/140M | 1,0-1,4 GB |
| VRAM con T5Gemma-2b | ~6 GB |

Nota: las cifras de Flare corresponden solo al sampler, sin incluir el codificador de texto.

## Requisitos de hardware

- VRAM estimada: 1,0-1,4 GB con los codificadores Solstice Prism (60M o 140M); unos 6 GB con T5Gemma-2b. El propio autor indica que el modelo corre en 1 a 2 GB de GPU.
- Entrenamiento de LoRAs: cabe en tarjetas de 4 GB (1,9 GB de VRAM con batch 8 y codificador en fp8 o CPU; 3,4 GB con batch 16).
- GPU recomendadas: cualquier GPU consumer moderna es suficiente para inferencia; para maximizar throughput en servidor, el autor referencia B300 y B200 con el motor Flare.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 2 GB o mas de VRAM disponible.
- Opciones de despliegue: ONNX Runtime, ComfyUI (Pixel Art Nodes), WebGPU en navegador, motor Flare (repositorio del autor) y scripts Python con `pip install`.
- Latencia y throughput: 0,48 s por sprite con ONNX (Turbo 20 pasos); 38-39 ms con Flare en B300/B200; ~50 sprites/s en batch 64 con ONNX; ~510 sprites/s con Flare en B300; ~4.900 sprites/s con Turbo 2 pasos en B300.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resolucion / tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice 62M | 61,6M | no disponible | sprites 32x32 RGBA | Apache 2.0 | Hugging Face, ONNX, WebGPU, ComfyUI |
| Modelos anteriores Solstice r80-1202 / s80-1201 | 73,1M / 76,6M | no disponible | sprites pixel-art | Apache 2.0 | mismo repositorio (carpetas anteriores) |
| Solstice Prism 60M / 140M | 60M / 140M | no disponible | codificadores de texto para Solstice | Apache 2.0 | Hugging Face |
| Krea 2 Pixel Art LoRAs | no disponible (LoRAs) | no disponible | estilos pixel-art sobre Krea 2 | no disponible | Hugging Face |

No se dispone en la informacion proporcionada de datos de otros modelos de generacion de pixel-art comparables en parametros, contexto o rendimiento.

## Limitaciones y advertencias

- Es un modelo especializado en sprites pixel-art de 32x32; no debe esperarse calidad en imagenes fotorrealistas ni en resoluciones mayores.
- No se documentan sesgos conocidos ni evaluaciones de sesgo en la informacion disponible.
- Riesgo de alucinacion: al ser un modelo de difusion, puede generar sprites incoherentes o detalles no solicitados; el autor recomienda semillas fijas (por ejemplo, seed 42) en sus ejemplos.
- La informacion no especifica lista de idiomas soportados; los prompts de los ejemplos estan en ingles.
- La licencia Apache 2.0 permite uso comercial, pero los pesos y LoRAs derivados estan sujetos a esa misma licencia; el autor no declara restricciones adicionales.
- Las cifras de rendimiento de Flare corresponden solo al sampler y no incluyen el codificador de texto, por lo que el throughput real de un pipeline completo sera menor.
- El repositorio se renombro; enlaces y llamadas antiguas a `solstice-80m-pixel-art` redirigen, pero scripts fijados a la ruta anterior pueden requerir actualizacion.
- La model card se marca como beta; el autor mantiene versiones anteriores (r80-1202, s80-1201) con tamanos distintos, lo que puede causar confusion si se mezclan ficheros.
- El consumo de VRAM con el codificador T5Gemma-2b (~6 GB) es notablemente superior al de los codificadores Prism (1,0-1,4 GB); en entornos con poca memoria conviene usar estos ultimos.

## Enlaces

- Hugging Face: https://huggingface.co/ThalisAI/solstice-80m
- Demo WebGPU: https://huggingface.co/spaces/ThalisAI/solstice-62m-webgpu
- ComfyUI Pixel Art Nodes: https://github.com/thalismind/comfyui-pixel-art-nodes
- Motor Flare: https://github.com/thalismind/solstice-62m-flare
- LoRA de tilesets: https://huggingface.co/ThalisAI/solstice-tileset-lora
- LoRA de retratos: https://huggingface.co/ThalisAI/solstice-portrait-lora
- Todos los LoRAs de Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
- Codificador Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- Codificador Solstice Prism 140M: https://huggingface.co/ThalisAI/solstice-prism-140m-t5gemma2b
- Krea 2 Pixel Art LoRAs: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Prompt Library: https://thalismind.github.io/solstice-prompt-library/
