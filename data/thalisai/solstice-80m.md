# ThalisAI/solstice-80m

## Resumen

Solstice 62M es un modelo de difusion texto-a-imagen desarrollado por ThalisAI, especializado en la generacion de sprites de pixel art de 32x32 pixeles con canal alfa (RGBA). A diferencia de los modelos de difusion genericos de gran escala, Solstice genera directamente la imagen a su resolucion final, sin necesidad de reescalado ni eliminacion de fondo posterior, produciendo transparencia binaria limpia de forma nativa. El modelo emplea una arquitectura transformer con formulacion de rectified flow y cuenta con 61,6 millones de parametros.

El modelo se distribuye bajo licencia Apache 2.0 y esta disenado para ser ligero y rapido: segun la documentacion del autor, el modelo Turbo de 20 pasos genera un sprite en 0,48 segundos con ONNX en una sola GPU, alcanzando aproximadamente 50 sprites por segundo en lotes de 64. Requiere entre 1 y 2 GB de memoria GPU para inferencia, lo que lo hace viable en tarjetas consumer de gama baja. El repositorio incluye pesos en formato safetensors y ONNX, soporte para LoRAs de estilos y materiales, y herramientas de integracion para ComfyUI y navegador via WebGPU.

Es relevante ahora porque cubre un nicho especifico del desarrollo de videojuegos indie y game jams: la generacion rapida de assets de pixel art coherentes y listos para usar en produccion, con un coste computacional minimo comparado con modelos de difusion de miles de millones de parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con rectified flow (difusion) |
| Parametros totales | 61,6 M (modelo de difusion); el repositorio incluye modelos de 73,1 M y 76,6 M en versiones anteriores |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors y ONNX; el text encoder puede ejecutarse en fp8) |
| Idiomas soportados | No disponible (prompts en ingles segun los ejemplos de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

Solstice 62M utiliza una arquitectura transformer con formulacion de rectified flow, un tipo de modelo de difusion que aprende trayectorias rectas entre ruido y datos, lo que permite reducir el numero de pasos de muestreo necesarios. El modelo esta disenado para generar directamente sprites RGBA de 32x32 pixeles, operando a la resolucion final sin etapas de superresolucion ni postprocesado de transparencia.

El entrenamiento se realizo sobre captions detallados y tambien sobre nombres cortos (como "a red potion" o "corgi"), lo que permite usar tanto prompts descriptivos largos como etiquetas breves. La model card menciona variantes Turbo con 20, 10, 5 y 2 pasos de muestreo, asi como un modelo Regular. El sistema se complementa con text encoders propios (Solstice Prism de 60M y 140M parametros) que sustituyen a T5Gemma-2b para reducir el consumo de memoria de aproximadamente 6 GB a 1,0-1,4 GB. No se especifica el numero de tokens de entrenamiento ni la composicion detallada del dataset en la informacion disponible.

## Capacidades

- Generacion de sprites de pixel art de 32x32 pixeles en formato RGBA con transparencia binaria limpia.
- Generacion directa a resolucion final, sin reescalado ni eliminacion de fondo.
- Soporte de prompts cortos ("a red potion", "corgi") y descripciones detalladas.
- Inferencia rapida: 0,48 s por sprite con el modelo Turbo de 20 pasos en ONNX; aproximadamente 50 sprites por segundo en lotes de 64.
- Soporte de LoRAs: estilos, materiales, personajes, LoRAs festivos, herramientas (Doodle, Portrait, Tileset) y sliders.
- Generacion de tilesets de 16 tiles a partir de dos nombres de material (mediante el Solstice Tileset LoRA).
- Capacidades avanzadas descritas en el cookbook: bloqueo de paleta, imagen y doodle a sprite, sliders, bucles de idle, ciclos de caminado, turnarounds e intercambio de equipamiento.
- Ejecucion en navegador via WebGPU, en ComfyUI mediante nodos personalizados y en Python.
- No se menciona soporte de tool calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).

## Casos de uso

- Generacion de assets para game jams: el modelo produce sprites de 32x32 listos para usar en menos de un segundo por sprite, lo que permite iterar rapidamente sobre ideas visuales durante el desarrollo de un prototipo.
- Creacion de tilesets para juegos 2D: con el Solstice Tileset LoRA se genera un conjunto de 16 tiles de terreno a partir de dos nombres de material, acelerando la construccion de mapas.
- Animaciones de personajes: la model card documenta tecnicas para generar bucles de idle, ciclos de caminado y turnarounds, utiles para dotar de animacion basica a sprites de personajes.
- Intercambio de equipamiento en sprites: las tecnicas de equipment swaps permiten modificar el equipo visual de un personaje sin regenerar el sprite completo, adecuado para sistemas de inventario o progresion.
- Integracion en pipelines de ComfyUI: los Pixel Art Nodes permiten incorporar la generacion de sprites en flujos de trabajo de ComfyUI con soporte de LoRAs y tilesets, descargando los archivos automaticamente en el primer uso.
- Generacion en navegador para herramientas de diseno: el Space WebGPU permite probar y generar sprites sin instalacion, util para prototipado rapido o herramientas accesibles a disenadores sin entorno tecnico.
- Entrenamiento de LoRAs personalizados en hardware modesto: con 1,9 GB de VRAM a batch 8 (3,4 GB a batch 16) y aproximadamente dos minutos con `--compile`, es viable entrenar estilos propios en tarjetas de 4 GB.
- Generacion de packs de assets para game jams: la model card menciona un "game-jam asset pack" como caso documentado en el cookbook de tecnicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card incluye datos de rendimiento de inferencia (0,48 s por sprite con Turbo 20 pasos en ONNX, aproximadamente 50 sprites por segundo en lotes de 64, consumo de 1,0-1,4 GB con text encoder Prism frente a unos 6 GB con T5Gemma-2b), pero no tablas comparativas con metricas estandar como FID, CLIP score u otras.

## Requisitos de hardware

- VRAM estimada para inferencia: 1 a 2 GB de memoria GPU con el modelo de difusion de 61,6M parametros. Con text encoder Prism (60M o 140M) el consumo es de 1,0 a 1,4 GB; con T5Gemma-2b asciende a aproximadamente 6 GB.
- GPU recomendadas: no se especifican modelos concretos en la informacion disponible. El modelo cabe en tarjetas consumer de gama baja gracias a su bajo consumo de VRAM.
- Cabe en consumer GPU: si, con 1-2 GB de VRAM es viable en practicamente cualquier GPU consumer moderna.
- Entrenamiento de LoRA: 1,9 GB de GPU a batch 8 (3,4 GB a batch 16) con el text encoder en fp8 o en CPU; aproximadamente dos minutos con `--compile` en una GPU rapida.
- Opciones de despliegue: ONNX (0,48 s por sprite en una GPU), PyTorch, ComfyUI mediante Pixel Art Nodes, navegador via WebGPU (Space de Hugging Face), Python con `pip install`.
- Latencia y throughput: 0,48 s por sprite con Turbo 20 pasos en ONNX en una GPU; aproximadamente 50 sprites por segundo en lotes de 64. La model card muestra animaciones en tiempo real con PyTorch generando un sprite cada vez en una GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice 62M | 61,6 M | 32x32 RGBA | 0,48 s/sprite (Turbo 20 pasos, ONNX) | Apache 2.0 | Hugging Face, ComfyUI, WebGPU |
| Modelos de difusion genericos (p. ej. Stable Diffusion) | Miles de millones | Resolucion variable, requieren reescalado y eliminacion de fondo | No disponible para pixel art especifico | Variable | Amplia |
| Modelos de pixel art especializados | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos comparativos con alternativas especificas de pixel art en la informacion proporcionada. La principal diferencia frente a modelos de difusion genericos es la generacion directa a 32x32 RGBA con transparencia binaria y el bajo coste computacional (1-2 GB de VRAM frente a varios GB de los modelos de miles de millones de parametros).

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Riesgo de alucinacion: al ser un modelo de difusion de imagenes, el riesgo se traduce en sprites que no corresponden exactamente al prompt; la model card no cuantifica tasas de fallo.
- Limitaciones de contexto o idioma: los ejemplos de prompts estan en ingles; no se especifica soporte multilingue. La resolucion esta fijada a 32x32 pixeles, lo que limita el detalle maximo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y aviso de licencia.
- Caveats para produccion: el modelo esta orientado a pixel art de baja resolucion; no es adecuado para imagenes fotorealistas ni de alta resolucion. El repositorio ocupa 19,2 GB, aunque el modelo de difusion en si es pequeno. El nombre del repositorio cambio de `solstice-80m-pixel-art` a `solstice-62m`; los enlaces antiguos redirigen, pero conviene actualizar referencias. Las versiones anteriores (r80-1202 y s80-1201) tienen 73,1M y 76,6M parametros y conservan sus propios archivos.
- Dependencia de encoders externos: el uso de T5Gemma-2b eleva el consumo a unos 6 GB; para el rango de 1-2 GB es necesario usar los text encoders Prism de 60M o 140M.

## Enlaces

- Hugging Face: https://huggingface.co/ThalisAI/solstice-80m
- Space WebGPU: https://huggingface.co/spaces/ThalisAI/solstice-62m-webgpu
- ComfyUI Pixel Art Nodes: https://github.com/thalismind/comfyui-pixel-art-nodes
- Solstice Tileset LoRA: https://huggingface.co/ThalisAI/solstice-tileset-lora
- Solstice Portrait LoRA: https://huggingface.co/ThalisAI/solstice-portrait-lora
- Todos los LoRAs: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
- Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- Solstice Prism 140M: https://huggingface.co/ThalisAI/solstice-prism-140m-t5gemma2b
- Krea 2 Pixel Art LoRAs: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
- Cookbook de tecnicas: docs/techniques.md (referenciado en la model card)
- Releases anteriores: docs/older-releases.md (referenciado en la model card)
