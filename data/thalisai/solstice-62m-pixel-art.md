# ThalisAI/solstice-62m-pixel-art

## Resumen

Solstice 62M es un modelo de difusion de flujo rectificado (rectified flow) de 61,6 millones de parametros especializado en la generacion de sprites de pixel art de 32x32 pixeles con canal alfa, es decir, transparencia binaria limpia sin necesidad de recorte de fondo ni reescalado posterior. Lo desarrolla ThalisAI y se distribuye bajo licencia Apache 2.0, con pesos en safetensors y ONNX, lo que facilita su despliegue tanto en Python como en navegador (WebGPU) y en ComfyUI.

Su relevancia actual radica en la eficiencia: con apenas 61,6M de parametros cabe en 1-2 GB de VRAM, dibuja un sprite en 0,48 s con ONNX en una sola GPU y alcanza unos 50 sprites por segundo en lotes de 64. Con el motor Flare sobre GPUs de centro de datos (B300/B200) baja a 38-39 ms por sprite y llega a unos 4.900 sprites por segundo con la variante Turbo de 2 pasos. Ademas, permite entrenar LoRAs en tarjetas de 4 GB, lo que lo hace accesible para flujos de trabajo de desarrollo de videojuegos indie.

El modelo se acompania de una familia de LoRAs (estilos, personajes, tilesets, retratos, sliders) y de dos codificadores de texto propios, Solstice Prism de 60M y 140M, que reducen el consumo de memoria frente a T5Gemma-2b (1,0-1,4 GB frente a unos 6 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion con rectified flow (text-to-image) |
| Parametros totales | 61,6 M (modelo de difusion); el codificador de texto es externo (Prism 60M/140M o T5Gemma-2b) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (prompts cortos y largos; sin longitud de contexto declarada) |
| Tipos de cuantizacion | no disponible de forma explicita; se menciona fp8 para el codificador de texto durante entrenamiento de LoRA |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y ONNX |

## Arquitectura y entrenamiento

Solstice 62M es un modelo de difusion basado en transformer que emplea formulacion de rectified flow, una variante de difusion que aprende trayectorias mas rectas entre ruido y datos, lo que permite muestrear con menos pasos (la variante Turbo llega a 2 pasos). El modelo genera directamente imagenes RGBA de 32x32 pixeles, de modo que la transparencia forma parte de la salida y no requiere postprocesado.

El entrenamiento se realizo sobre captions detallados y tambien sobre nombres cortos ("a red potion", "corgi"), por lo que admite prompts muy breves y descripciones largas. No se dispone de datos publicos sobre el numero de tokens, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card menciona versiones anteriores (r80-1202 y s80-1201, de 73,1M y 76,6M) y renombrado del repositorio desde `solstice-80m-pixel-art`. Existe una variante Turbo de 20, 10, 5 y 2 pasos, y un motor de muestreo propio llamado Flare.

## Capacidades

- Generacion de texto a imagen especializada en pixel art: sprites RGBA de 32x32 con transparencia binaria limpia.
- Acepta prompts cortos ("a red potion") y captions detallados.
- Variantes de muestreo Regular y Turbo (20, 10, 5 y 2 pasos) para equilibrar calidad y velocidad.
- Soporte de LoRAs: estilos, materiales, personajes, LoRAs festivos, herramientas (Doodle, Portrait, Tileset) y sliders.
- Generacion de tilesets de 16 tiles a partir de dos nombres de material mediante el LoRA Tileset.
- Tecnicas avanzadas: palette lock, picture-to-sprite y doodle-to-sprite, idle loops, walk cycles, turnarounds y equipment swaps.
- Ejecucion en navegador via WebGPU, en ComfyUI mediante nodos propios y en Python.
- No se declaran capacidades de tool calling, agentes, razonamiento multi-paso ni vision de entrada.

## Casos de uso

- Produccion de assets para videojuegos indie: generar sprites 32x32 con alfa limpio directamente, sin recorte de fondo, integrables en pipelines de atlas de texturas.
- Generacion masiva de variantes en lote: con unos 50 sprites por segundo en lotes de 64 (ONNX) o hasta 4.900 sprites/s con Turbo 2 pasos en B300, es viable poblar bibliotecas de assets o prototipar sets completos.
- Creacion de tilesets: el LoRA Tileset produce un conjunto de 16 tiles de terreno a partir de dos materiales, util para mapas de juegos 2D.
- Animacion basica: idle loops, walk cycles y turnarounds permiten obtener frames coherentes para personajes.
- Edicion y control creativo: palette lock fija la paleta del estudio, y picture-to-sprite o doodle-to-sprite convierten bocetos o imagenes de referencia en sprites.
- Prototipado en navegador: el Space WebGPU permite probar prompts sin instalacion, util para disenadores que no usan Python.
- Personalizacion por estudio: entrenar LoRAs propios en una GPU de 4 GB en unos 15 minutos (o unos 2 con `--compile`) para fijar el estilo visual de un juego.
- Intercambio de equipamiento: equipment swaps para reutilizar una base de personaje con distintas armas o armaduras.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos de rendimiento son de velocidad de muestreo:

| Escenario | Tiempo por sprite | Throughput |
|---|---|---|
| ONNX, Turbo 20 pasos, 1 GPU | 0,48 s | ~50 sprites/s (lotes de 64) |
| Flare, B300, sampler | 38 ms | ~510 sprites/s (lotes grandes) |
| Flare, B200, sampler | 39 ms | ~490 sprites/s (lotes grandes) |
| Flare, Turbo 2 pasos, B300 | no disponible | ~4.900 sprites/s |

Nota: las cifras de Flare corresponden solo al sampler, sin el codificador de texto.

## Requisitos de hardware

- VRAM de inferencia: 1-2 GB con el modelo de difusion de 61,6M; 1,0-1,4 GB usando un codificador Prism (60M o 140M); unos 6 GB si se usa T5Gemma-2b.
- Entrenamiento de LoRA: 1,9 GB a batch 8 y 3,4 GB a batch 16 con el codificador en fp8 o en CPU; cabe en tarjetas de 4 GB.
- GPU recomendadas: cualquier GPU consumer con 2 GB o mas para inferencia; B200/B300 para el maximo throughput con Flare.
- Despliegue: ONNX Runtime, WebGPU (Space oficial), ComfyUI (Pixel Art Nodes), motor Flare y script Python de quickstart.
- Latencia: 0,48 s por sprite con ONNX y Turbo 20 pasos; 38-39 ms por sprite con Flare en B300/B200.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. Como referencia cualitativa, la familia Solstice incluye versiones anteriores de mayor tamano (r80-1202 de 73,1M y s80-1201 de 76,6M) y LoRAs compatibles, pero no se ofrecen cifras de rendimiento frente a otros generadores de pixel art.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice 62M | 61,6 M | no disponible | 0,48 s/sprite (ONNX Turbo 20) | Apache 2.0 | Hugging Face, ONNX, WebGPU, ComfyUI |
| Solstice r80-1202 | 73,1 M | no disponible | no disponible | Apache 2.0 | releases anteriores |
| Solstice s80-1201 | 76,6 M | no disponible | no disponible | Apache 2.0 | releases anteriores |

## Limitaciones y advertencias

- Modelo en estado beta segun la model card; pueden producirse cambios en pesos y API.
- Resolucion fija de 32x32: no esta pensado para sprites de mayor tamano sin reescalado posterior.
- No se declaran idiomas soportados; el comportamiento multilingue de los prompts no esta documentado.
- No hay datos publicados sobre sesgos, tasa de alucinacion ni calidad cuantitativa frente a alternativas.
- El nombre del repositorio cambio de `solstice-80m-pixel-art` a `solstice-62m-pixel-art`; enlaces antiguos redirigen, pero conviene actualizar referencias.
- El consumo de memoria depende del codificador de texto elegido: T5Gemma-2b eleva el uso a unos 6 GB frente a 1,0-1,4 GB con Prism.
- Las cifras de throughput de Flare excluyen el codificador de texto y corresponden a hardware de centro de datos, no a GPUs consumer.
- Licencia Apache 2.0 permite uso comercial, pero no se detallan restricciones adicionales sobre los LoRAs de terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Space WebGPU: https://huggingface.co/spaces/ThalisAI/solstice-62m-webgpu
- Nodos ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
- LoRA Tileset: https://huggingface.co/ThalisAI/solstice-tileset-lora
- LoRA Portrait: https://huggingface.co/ThalisAI/solstice-portrait-lora
- Todos los LoRAs: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
- Codificador Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- Codificador Prism 140M: https://huggingface.co/ThalisAI/solstice-prism-140m-t5gemma2b
- LoRAs de Krea 2 Pixel Art: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Prompt Library: https://thalismind.github.io/solstice-prompt-library/
- Motor Flare: https://github.com/thalismind/solstice-62m-flare
