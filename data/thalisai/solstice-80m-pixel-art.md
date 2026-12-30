# ThalisAI/solstice-80m-pixel-art

## Resumen

Solstice 80M Pixel Art es un modelo de generacion de imagenes texto-a-imagen especializado en sprites de pixel art, desarrollado por ThalisAI. A pesar del identificador del repositorio (80m), la model card describe el modelo como Solstice 62M 1.0 (edicion navidenia), con 61,8 millones de parametros en las variantes Turbo y Guidance y 61,6 millones en el modelo profesor. Genera sprites RGBA de 32x32 pixeles con transparencia binaria limpia directamente a su tamano real, sin reescalado ni eliminacion de fondo posterior.

El modelo emplea una arquitectura de diffusion transformer con rectified flow y se distribuye en formatos safetensors y ONNX, con licencia Apache 2.0. Su relevancia actual radica en que ofrece generacion de sprites en menos de medio segundo con ONNX en una sola GPU (0,49 s por sprite con el modelo Turbo de 20 pasos) y aproximadamente 49 sprites por segundo en lotes de 64 con PyTorch y `--cuda-graph`. Con el encoder de texto Solstice Prism funciona en 1,0-1,4 GB de memoria GPU y puede ejecutarse en navegador mediante WebGPU.

El ecosistema incluye LoRAs (estilos, materiales, personajes, herramientas como Doodle, Portrait y Tileset), integracion con ComfyUI mediante Pixel Art Nodes, scripts de entrenamiento y destilacion, y un motor de inferencia llamado Flare.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion transformer con rectified flow |
| Parametros totales | 61,8 M (Turbo y Guidance); 61,6 M (profesor) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se menciona una variante FP8 del encoder de texto T5Gemma, no del modelo de imagen) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo es un diffusion transformer con formulacion de rectified flow, disenado para generar sprites de pixel art de 32x32 pixeles con canal alfa. La model card indica que fue entrenado con captions detalladas y tambien con nombres cortos (por ejemplo, "a red potion", "corgi"), de modo que ambos tipos de prompt funcionan, y que las palabras de vista y orientacion ("front view", "facing the viewer") dirigen el sprite. Se menciona que el modelo 1.0 se destila en variantes Turbo (20 pasos y 2 pasos) y Guidance a partir de un modelo profesor de 61,6 M de parametros.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. Se indica que existen scripts de entrenamiento, destilacion y exportacion en el repositorio, y que se puede entrenar un LoRA propio con tan solo 4 GB de memoria GPU, o en 1.000 pasos en menos de 2 minutos con la configuracion rapida. El modelo se distribuye con el encoder de texto Solstice Prism 60M y admite tambien T5Gemma-2b (el encoder con el que se entreno, con acceso restringido) o una copia no restringida en FP8 de 2,6 GB.

## Capacidades

- Generacion texto-a-imagen de sprites pixel art de 32x32 pixeles en RGBA con transparencia binaria.
- Acepta prompts cortos ("a red potion") y captions detalladas.
- Control de vista y orientacion mediante palabras en el prompt.
- Generacion por lotes (`--batch 8`, `--prompts-file`) para producir multiples sprites por ejecucion.
- Soporte de LoRAs: estilos, materiales, personajes, LoRAs navidenios, herramientas (Doodle, Portrait, Tileset) y sliders.
- Integracion con ComfyUI via Pixel Art Nodes, con soporte de LoRAs y tilesets.
- Ejecucion en navegador mediante WebGPU y en Python (script `generate.py` o diffusers).
- Decodificacion rapida y destilacion: variante Turbo de 2 pasos para borradores a 0,047 s por sprite.
- Soporte de ONNX ademas de Safetensors.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision de entrada, audio ni modo de pensamiento.

## Casos de uso

- Generacion masiva de assets para videojuegos 2D: el modelo produce sprites de 32x32 con transparencia binaria lista para usar en motores como Godot o Unity, sin postprocesado de recorte de fondo. Con ~49 sprites por segundo en lotes de 64 con PyTorch y `--cuda-graph`, es viable poblar bibliotecas de assets completas en pocos minutos.
- Produccion de tilesets y prototipado rapido de niveles: el LoRA de Tileset y los prompts de vista permiten generar variantes de terreno y objetos para prototipos jugables antes de invertir en arte final.
- Integracion en pipelines de ComfyUI para artistas: mediante Pixel Art Nodes, el modelo se inserta en flujos existentes junto con LoRAs y tilesets, con descarga automatica de archivos en el primer uso.
- Aplicaciones web interactivas sin backend GPU dedicado: la demo WebGPU permite generar sprites en el navegador del usuario, util para editores de avatares o juegos basados en web.
- Ajuste de estilo con LoRA propio: con 4 GB de memoria GPU y hasta 1.000 pasos en menos de 2 minutos en la configuracion rapida, estudios pequenos pueden adaptar el modelo a su direccion de arte concreta.
- Generacion de iconos y sprites tematicos para eventos o promociones: los LoRAs navidenios y de personajes permiten producir series tematicas coherentes en lotes a partir de un archivo de prompts.
- Borrador acelerado en pipelines de juego: la variante Turbo de 2 pasos (0,047 s por sprite) sirve para previsualizaciones en tiempo real durante diseno, reservando la variante de 20 pasos para los assets finales.

## Benchmarks y rendimiento

La model card no publica metricas cuantitativas de benchmarks estandar (MMLU, HumanEval, GSM8K u otros). El unico dato comparativo disponible es una evaluacion ciega: tres de cuatro modelos de vision frontera prefieren la version 1.0 sobre la beta en una prueba ciega de 144 pares de sprites, con el 58 % de los veredictos no empatados a favor de 1.0. Tambien se reportan mediciones de velocidad:

| Metrica | Valor |
|---|---|
| Turbo 20-step, ONNX, una GPU | 0,49 s por sprite |
| Turbo 20-step, PyTorch, lotes de 64 con `--cuda-graph` | ~49 sprites/s |
| Turbo 2-step (borrador) | 0,047 s por sprite |
| Motor Flare en GPU Blackwell de centro de datos (solo sampler, beta) | ~4.900 sprites/s |

No se han publicado resultados de benchmarks en la informacion disponible para tareas estandar de generacion de imagenes.

## Requisitos de hardware

- Memoria GPU: 1,0 a 1,4 GB con el encoder de texto Solstice Prism 60M; unos 6 GB si se usa T5Gemma-2b (el encoder de entrenamiento, con acceso restringido); 2,6 GB con la copia FP8 no restringida de T5Gemma.
- GPU recomendadas: la model card menciona "una GPU" para la medicion ONNX de 0,49 s y tarjetas Blackwell de centro de datos para el motor Flare (~4.900 sprites/s solo sampler). No se nombran modelos concretos como A100, H100 o RTX 4090.
- Cabe en GPU de consumo: si, por la baja huella de memoria (1,0-1,4 GB con Prism); la model card no especifica modelos concretos de GPU de consumo.
- Opciones de despliegue: Python (`generate.py` o diffusers), ONNX, ComfyUI con Pixel Art Nodes, navegador via WebGPU y el motor Flare. Se menciona soporte de CPU (`device="cpu"` en el ejemplo de Python).
- Latencia y rendimiento: 0,49 s/sprite (Turbo 20-step, ONNX, una GPU), 0,047 s/sprite (Turbo 2-step), ~49 sprites/s en lotes de 64 con PyTorch y `--cuda-graph`, ~4.900 sprites/s con Flare en Blackwell (solo sampler, beta). No se detalla throughput en CPU.

## Comparativa con modelos similares

No se han identificado en la informacion proporcionada modelos comparables de generacion de sprites pixel art de tamano y enfoque equivalentes.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice 80M Pixel Art (62M 1.0) | 61,8 M (Turbo/Guidance) | No disponible | 0,49 s/sprite (Turbo 20-step, ONNX) | Apache 2.0 | Hugging Face, ONNX, WebGPU, ComfyUI |
| Alternativas | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Tamano de salida fijo: el modelo genera sprites de 32x32 pixeles; no se documenta soporte para otras resoluciones.
- Alucinacion y control fino: como modelo generativo de 62 M de parametros, la fidelidad a prompts complejos o detallados puede variar; la model card solo avala prompts cortos y captions detalladas.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Idiomas: la model card no especifica los idiomas soportados; los ejemplos de prompt estan en ingles y no hay evidencia de soporte multilingue.
- Encoder de entrenamiento con acceso restringido: T5Gemma-2b esta gated; para uso sin restricciones hay que recurrir a la copia FP8 o a Solstice Prism, lo que puede afectar a la fidelidad respecto al entrenamiento.
- Discrepancia de nomenclatura: el identificador del repositorio dice "80m" pero la model card describe 62M; conviene verificar los pesos exactos antes de fijar requisitos de memoria.
- Los datos de Flare (~4.900 sprites/s) se midieron sobre la version beta, que la model card afirma tener la misma arquitectura.
- Licencia Apache 2.0: permisiva para uso comercial, pero no se detallan restricciones adicionales sobre los LoRAs publicados por terceros.
- Para produccion: la evaluacion comparativa disponible es una prueba ciega cualitativa con modelos de vision frontera, sin benchmarks cuantitativos publicos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ThalisAI/solstice-80m-pixel-art
- Space WebGPU: https://huggingface.co/spaces/ThalisAI/solstice-62m-webgpu
- ComfyUI Pixel Art Nodes: https://github.com/thalismind/comfyui-pixel-art-nodes
- LoRAs de Solstice: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
- Solstice Prompt Library: https://thalismind.github.io/solstice-prompt-library/
- Motor Flare: https://github.com/thalismind/solstice-62m-flare
- Encoder Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- Discord de Thalis AI: https://discord.gg/jnnJCNwfhY
- Documentacion de LoRA (referenciada en la model card): docs/lora-quickstart.md#pick-a-training-setup
- Documentacion de uso y encoders de texto: docs/usage.md#text-encoders
