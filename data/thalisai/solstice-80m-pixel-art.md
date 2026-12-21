# ThalisAI/solstice-80m-pixel-art

## Resumen

Solstice 62M es un modelo de difusion de tipo rectified flow con arquitectura transformer, desarrollado por ThalisAI, especializado en la generacion de sprites pixel art de 32x32 con canal alfa (RGBA) a partir de texto. El modelo fue renombrado desde `ThalisAI/solstice-80m-pixel-art` a `ThalisAI/solstice-62m-pixel-art` para reflejar el tamano real de la version actual (61,6M de parametros); las versiones anteriores r80-1202 y s80-1201 eran ligeramente mayores (73,1M y 76,6M).

Su relevancia radica en que genera sprites a su tamano real con transparencia binaria limpia, sin necesidad de reescalado ni eliminacion de fondo, y funciona en un rango de 1 a 2 GB de memoria GPU cuando se combina con los codificadores de texto Solstice Prism (60M o 140M) en lugar de T5Gemma-2b. El modelo esta disponible en formato ONNX y safetensors, con soporte para WebGPU en navegador, nodos de ComfyUI y scripts de Python.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion rectified flow |
| Parametros totales | 61,6M (modelo de difusion) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo text-to-image, no aplica ventana de contexto) |
| Tipos de cuantizacion | no disponible explicitamente; se menciona fp8 para el text encoder en entrenamiento de LoRA |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

Solstice 62M emplea una arquitectura de difusion basada en transformer con formulacion de rectified flow, disenada para generar imagenes de 32x32 pixeles en formato RGBA. El modelo se entrena con captions detallados y tambien con nombres cortos (por ejemplo, "a red potion" o "corgi"), lo que permite flexibilidad en la longitud y el estilo de los prompts. No se dispone de informacion detallada sobre el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

Una innovacion destacable es la integracion con los codificadores de texto Solstice Prism (60M y 140M, basados en T5Gemma-2b) que sustituyen al codificador T5Gemma-2b completo, reduciendo el consumo de VRAM de unos 6 GB a 1,0-1,4 GB con resultados casi identicos. El modelo dispone de variantes Regular y Turbo (20, 10, 5 y 2 pasos), y se ofrece un motor de inferencia denominado Flare para tarjetas Blackwell de centro de datos, que alcanza 38 ms por sprite y unas 510 imagenes por segundo en lotes grandes con un B300 (39 ms y 490 por segundo en B200). La variante Turbo 2-step llega a unas 4.900 imagenes por segundo en ese motor.

## Capacidades

- Generacion de sprites pixel art RGBA de 32x32 a partir de texto, con transparencia binaria limpia.
- Soporte de prompts cortos y captions detallados.
- Variantes de inferencia Regular y Turbo con distintos numeros de pasos (20, 10, 5, 2).
- Compatibilidad con LoRAs: estilos, materiales, personajes, LoRAs festivos, herramientas (Doodle, Portrait, Tileset) y sliders.
- Generacion de tilesets de 16 tiles a partir de dos nombres de material mediante el LoRA Tileset.
- Capacidades extendidas mas alla del prompting: bloqueo de paleta (palette lock), conversion de imagen y doodle a sprite, bucles de idle, ciclos de caminado (walk cycles), turnarounds y swaps de equipamiento.
- Ejecucion en navegador mediante WebGPU, en ComfyUI mediante nodos y en Python.
- No es un modelo de lenguaje: no soporta tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Generacion rapida de assets para videojuegos indie: el modelo produce sprites de 32x32 con transparencia correcta en menos de medio segundo por imagen (0,48 s con ONNX en una GPU), lo que permite iterar sobre disenos de personajes y objetos en tiempo real durante el desarrollo.
- Creacion de tilesets para mapas: con el LoRA Tileset, a partir de dos nombres de material se obtiene un conjunto de 16 tiles de terreno, adecuado para prototipado rapido de niveles en juegos 2D.
- Animaciones de personajes: las tecnicas documentadas permiten generar bucles de idle, ciclos de caminado y turnarounds, utiles para equipos pequenos que necesitan animaciones basicas sin animador dedicado.
- Integracion en pipelines de ComfyUI: los nodos Pixel Art permiten encadenar generacion, LoRAs y postprocesado dentro de un flujo de trabajo visual, con descarga automatica de archivos en el primer uso.
- Prototipado en el navegador: el Space WebGPU permite probar prompts y estilos sin instalacion, util para disenadores que quieren validar ideas antes de montar un entorno local.
- Entrenamiento de LoRAs personalizados: el script incluido permite entrenar un LoRA en unos 15 minutos (o unos 2 minutos con `--compile`) en una GPU de 4 GB, lo que facilita adaptar el modelo a un estilo artistico o a una IP concreta.
- Generacion de paquetes de assets para game jams: las tecnicas de palette lock, swaps de equipamiento y packs de assets permiten producir un conjunto coherente de sprites en poco tiempo.
- Conversion de bocetos a sprite: la funcionalidad de doodle a sprite permite transformar dibujos rapidos en sprites finales, agilizando el flujo de diseno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos de rendimiento proporcionados son de velocidad de inferencia:

| Metrica | Valor |
|---|---|
| Inferencia ONNX (Turbo 20-step, 1 GPU) | 0,48 s por sprite |
| Throughput ONNX (lotes de 64) | ~50 sprites/s |
| Inferencia Flare en B300 | 38 ms por sprite, ~510 sprites/s |
| Inferencia Flare en B200 | 39 ms por sprite, ~490 sprites/s |
| Throughput Flare Turbo 2-step | ~4.900 sprites/s |

## Requisitos de hardware

- VRAM estimada para inferencia: 1,0-1,4 GB con codificador Solstice Prism (60M o 140M); unos 6 GB con T5Gemma-2b.
- Entrenamiento de LoRA: 1,9 GB de VRAM a batch 8 (3,4 GB a batch 16 por defecto) con el text encoder en fp8 o en CPU; cabe en tarjetas de 4 GB.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM para inferencia; para el motor Flare se mencionan tarjetas Blackwell de centro de datos (B200, B300).
- Cabe en GPU consumer: si, en tarjetas de 4 GB o superiores.
- Opciones de despliegue: ONNX Runtime, WebGPU en navegador, nodos de ComfyUI (Pixel Art Nodes), scripts de Python, motor Flare.
- Latencia y throughput estimados: 0,48 s por sprite con ONNX (Turbo 20-step); 38-39 ms por sprite con Flare en B200/B300; hasta ~4.900 sprites/s con Turbo 2-step en Flare.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas con otros modelos de generacion de pixel art en la informacion proporcionada. Como referencia de categoria, Solstice 62M compite con modelos de difusion text-to-image de mayor tamano (como Stable Diffusion o Flux) que no estan especializados en pixel art ni ofrecen transparencia binaria nativa, pero no se han encontrado comparaciones cuantitativas en la informacion disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Solstice 62M | 61,6M | no aplica | Apache 2.0 | Hugging Face, ONNX, ComfyUI, WebGPU |
| Alternativas de pixel art | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo especializado exclusivamente en pixel art de 32x32; no es adecuado para generacion de imagenes fotorrealistas ni de alta resolucion.
- No es un modelo de lenguaje: no soporta razonamiento, codigo, tool calling ni conversacion multi-turno.
- No se dispone de informacion sobre sesgos del dataset de entrenamiento ni sobre riesgos de alucinacion en el sentido de generar sprites que no correspondan al prompt.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los terminos de los LoRAs y del codificador de texto asociado (T5Gemma-2b) por si tuvieran condiciones distintas.
- El modelo fue renombrado; las llamadas antiguas a `ThalisAI/solstice-80m-pixel-art` redirigen al nuevo repositorio, pero conviene actualizar las referencias.
- Los datos de rendimiento con el motor Flare corresponden solo al sampler, sin incluir el codificador de texto.
- El tamano del repositorio es de 19,2 GB, lo que puede suponer una descarga considerable en entornos con ancho de banda limitado.

## Enlaces

- Hugging Face: https://huggingface.co/ThalisAI/solstice-80m-pixel-art (redirige al repositorio actual)
- Space WebGPU: https://huggingface.co/spaces/ThalisAI/solstice-62m-webgpu
- Nodos ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
- LoRA Tileset: https://huggingface.co/ThalisAI/solstice-tileset-lora
- LoRA Portrait: https://huggingface.co/ThalisAI/solstice-portrait-lora
- Todos los LoRAs: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
- Codificador Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- Codificador Prism 140M: https://huggingface.co/ThalisAI/solstice-prism-140m-t5gemma2b
- LoRAs Krea 2 Pixel Art: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Prompt Library: https://thalismind.github.io/solstice-prompt-library/
- Motor Flare: https://github.com/thalismind/solstice-62m-flare
