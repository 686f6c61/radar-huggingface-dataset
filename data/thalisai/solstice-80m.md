# ThalisAI/solstice-80m

## Resumen

Solstice 80M (rebautizado como Solstice 62M) es un modelo de difusion texto-a-imagen desarrollado por ThalisAI, especializado en la generacion de sprites pixel-art de 32x32 pixeles con canal alfa (RGBA) y transparencia binaria limpia. A diferencia de los modelos generativos de proposito general, Solstice dibuja el sprite directamente a su tamano final, sin reescalado ni eliminacion de fondo posterior, lo que elimina dos pasos habituales en pipelines de arte pixelado.

El modelo emplea una arquitectura transformer con formulacion de rectified flow (difusion), con 61,6M de parametros en el modelo de difusion. Se distribuye en formatos safetensors y ONNX, y puede ejecutarse en navegador via WebGPU, en ComfyUI mediante nodos personalizados o en Python. Su reducido tamano permite inferencia en 1-2 GB de VRAM y entrenamiento de LoRAs en tarjetas de 4 GB.

Es relevante para desarrolladores de videojuegos independientes y artistas tecnicos porque ofrece generacion de assets a gran velocidad: 0,48 s por sprite con ONNX en una GPU (20 pasos, modelo Turbo), unas 50 imagenes por segundo en lotes de 64, y hasta 510 sprites/s con el motor Flare en una B300. El repositorio incluye LoRAs para tilesets, retratos y estilos, codificadores de texto ligeros (Solstice Prism 60M y 140M) y herramientas para ciclos de animacion, turnarounds e intercambio de equipo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion con rectified flow |
| Parametros totales | 61,6M (modelo de difusion); versiones anteriores: 73,1M (r80-1202) y 76,6M (s80-1201) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo texto-a-imagen; no se especifica longitud de prompt maxima) |
| Tipos de cuantizacion | No disponible (se menciona fp8 para el codificador de texto en entrenamiento LoRA) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX |
| Resolucion de salida | 32x32 pixeles RGBA |
| Tamano del repositorio | 19,2 GB |

## Arquitectura y entrenamiento

Solstice utiliza un transformer de difusion con formulacion de rectified flow, una variante de los modelos de difusion que aprende trayectorias mas rectas entre ruido y datos, lo que permite muestreo con menos pasos (hasta 2 pasos en la variante Turbo). El modelo de difusion tiene 61,6M de parametros y se acompana de codificadores de texto externos: T5Gemma-2b (unos 6 GB de VRAM) o los codificadores propios Solstice Prism de 60M y 140M, que reducen el uso de memoria a 1,0-1,4 GB con resultados casi identicos.

El entrenamiento se realizo sobre captions detallados y tambien sobre nombres cortos ("a red potion", "corgi"), de modo que el modelo responde bien a prompts breves o extensos. No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La innovacion tecnica destacable es la generacion directa a 32x32 con transparencia binaria, evitando el reescalado y la eliminacion de fondo, junto con la disponibilidad de un motor de muestreo propio (Flare) optimizado para GPUs de centro de datos.

## Capacidades

- Generacion texto-a-imagen de sprites pixel-art de 32x32 RGBA con transparencia binaria limpia.
- Soporte de prompts cortos y detallados.
- Variantes de muestreo Regular y Turbo (20, 10, 5 y 2 pasos).
- LoRAs de estilos, materiales, personajes, festividades y herramientas (Doodle, Portrait, Tileset, sliders).
- Generacion de tilesets de 16 tiles de terreno a partir de dos nombres de material (via LoRA Tileset).
- Conversiones picture-to-sprite y doodle-to-sprite.
- Bloqueo de paleta (palette lock), sliders de control, ciclos de idle, walk cycles, turnarounds e intercambio de equipo.
- Empaquetado de assets para game-jam.
- No dispone de tool calling, function calling, capacidades de agentes ni razonamiento multi-paso (es un modelo de generacion de imagen, no de texto).
- Capacidades multilingues: no disponible.

## Casos de uso

- Generacion de sprites para juegos indie: el modelo produce sprites 32x32 RGBA listos para usar en motores como Godot o Unity sin postprocesado, gracias a su transparencia binaria directa y a la resolucion nativa de salida.
- Creacion rapida de prototipos de assets: con 0,48 s por sprite en ONNX y unas 50 imagenes por segundo en lotes de 64, permite generar catalogos completos de objetos, personajes y decorados durante la fase de diseno conceptual.
- Tilesets de terreno: mediante el LoRA Tileset, se genera un conjunto de 16 tiles a partir de dos nombres de material, util para construir mapas de plataformas o RPG en minutos.
- Animacion de personajes: los ciclos de idle, walk cycles y turnarounds permiten obtener frames de animacion basicos para personajes de juegos 2D sin dibujar manualmente cada fotograma.
- Integracion en pipelines de ComfyUI: los nodos Pixel Art Nodes permiten encadenar generacion, LoRAs y tilesets dentro de flujos de trabajo automatizados de produccion de arte.
- Generacion en navegador para demos interactivas: el Space WebGPU permite probar y generar sprites sin instalacion, adecuado para herramientas de creacion rapida o demos para usuarios finales.
- Entrenamiento de LoRAs personalizados en hardware modesto: con 1,9 GB de VRAM a batch 8 (3,4 GB a batch 16) y unos 2 minutos con `--compile`, estudios pequenos pueden adaptar el modelo a su propio estilo grafico.
- Intercambio de equipo y variaciones de personaje: las tecnicas de equipment swaps y sliders permiten generar variantes de un mismo personaje con distintos objetos o atributos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos de rendimiento proporcionados son de velocidad de inferencia:

| Metrica | Valor |
|---|---|
| Tiempo por sprite (Turbo 20 pasos, ONNX, 1 GPU) | 0,48 s |
| Throughput en lotes de 64 (Turbo 20 pasos, ONNX) | ~50 sprites/s |
| Tiempo por sprite (Flare, B300) | 38 ms |
| Throughput en lotes grandes (Flare, B300) | ~510 sprites/s |
| Throughput en lotes grandes (Flare, B200) | ~490 sprites/s (39 ms por sprite) |
| Throughput Turbo 2 pasos (Flare, B300) | ~4.900 sprites/s |

## Requisitos de hardware

- VRAM para inferencia: 1-2 GB con el modelo de difusion y un codificador Solstice Prism (60M o 140M); unos 6 GB si se usa T5Gemma-2b.
- GPU recomendadas: cualquier GPU consumer moderna con 2 GB o mas de VRAM para inferencia basica; GPUs de centro de datos (B200, B300) para maximizar throughput con el motor Flare.
- Cabe en GPU consumer: si, en tarjetas con 2 GB o mas de VRAM; el entrenamiento de LoRAs cabe en tarjetas de 4 GB.
- Opciones de despliegue: ONNX (runtime), WebGPU en navegador, ComfyUI (Pixel Art Nodes), Python (quickstart con `pip install`), motor Flare para GPUs de centro de datos.
- Latencia y throughput: 0,48 s por sprite con ONNX (Turbo 20 pasos); 38-39 ms por sprite con Flare en B300/B200; hasta ~4.900 sprites/s con Turbo 2 pasos en B300 (solo sampler, sin codificador de texto).

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas con modelos similares en la informacion proporcionada. Como referencia estructural, los modelos de difusion texto-a-imagen de proposito general (Stable Diffusion, FLUX) operan a resoluciones mucho mayores (512-1024 px) y con cientos de millones o miles de millones de parametros, mientras que Solstice esta especializado en 32x32 RGBA con un modelo de 61,6M de parametros. No se han encontrado alternativas directamente comparables en la informacion disponible.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en pixel-art de 32x32; no es adecuado para imagenes fotorrealistas ni resoluciones superiores.
- Riesgo de alucinacion y de resultados inconsistentes en prompts ambiguos o fuera del dominio de sprites pixel-art.
- No se especifican sesgos conocidos ni composicion del dataset de entrenamiento, lo que dificulta evaluar sesgos de representacion.
- Idiomas soportados no disponibles; se desconoce el rendimiento con prompts en castellano.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones de los LoRAs y codificadores asociados, que pueden tener licencias propias.
- El modelo esta marcado como beta; la nomenclatura del repositorio cambio (de solstice-80m-pixel-art a solstice-62m-pixel-art), lo que puede afectar a enlaces y scripts antiguos.
- Los datos de throughput con Flare corresponden solo al sampler, sin el codificador de texto, por lo que el rendimiento real en produccion sera menor.
- El repositorio ocupa 19,2 GB, lo que puede ser un inconveniente en entornos con almacenamiento limitado.

## Enlaces

- Hugging Face: https://huggingface.co/ThalisAI/solstice-80m
- Space WebGPU: https://huggingface.co/spaces/ThalisAI/solstice-62m-webgpu
- ComfyUI Pixel Art Nodes: https://github.com/thalismind/comfyui-pixel-art-nodes
- LoRA Tileset: https://huggingface.co/ThalisAI/solstice-tileset-lora
- LoRA Portrait: https://huggingface.co/ThalisAI/solstice-portrait-lora
- Todos los LoRAs: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
- Codificador Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- Codificador Solstice Prism 140M: https://huggingface.co/ThalisAI/solstice-prism-140m-t5gemma2b
- Krea 2 Pixel Art LoRAs: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Prompt Library: https://thalismind.github.io/solstice-prompt-library/
- Motor Flare: https://github.com/thalismind/solstice-62m-flare
