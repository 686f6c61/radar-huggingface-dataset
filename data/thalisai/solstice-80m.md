# ThalisAI/solstice-80m

## Resumen

Solstice 80M (identificado en la model card como Solstice 62M 1.0, Christmas edition) es un modelo de generacion de imagenes texto-a-imagen desarrollado por ThalisAI, especializado en sprites de pixel art de 32x32 pixeles con canal alfa y transparencia binaria. El repositorio `ThalisAI/solstice-80m` publica los pesos en formato ONNX y safetensors bajo licencia Apache 2.0, con un tamano de repositorio de 28,9 GB que incluye multiples variantes del modelo, LoRAs y utilidades.

La arquitectura es un transformer de difusion con rectified flow, con aproximadamente 61,8 millones de parametros en las variantes Turbo y Guidance (61,6M en el modelo teacher). Su propuesta principal es ofrecer generacion de sprites pixel art de forma muy rapida y ligera: la variante Turbo de 20 pasos dibuja un sprite en 0,49 s con ONNX en una sola GPU, y la variante Turbo de 2 pasos alcanza 0,047 s por sprite en modo borrador. Con un codificador de texto Solstice Prism, el modelo completo cabe en 1,0-1,4 GB de memoria de GPU y puede ejecutarse en el navegador mediante WebGPU.

Es relevante ahora porque demuestra que la generacion de imagenes especializada y de alta calidad visual (pixel art con transparencia limpia) no requiere modelos de miles de millones de parametros: un modelo de 62M entrenado especificamente para un dominio concreto puede superar en velocidad y ligereza a alternativas genericas, integrarse en pipelines de videojuegos y ejecutarse en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion con rectified flow |
| Parametros totales | 61,8M (Turbo y Guidance); 61,6M (teacher) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo texto-a-imagen; no hay contexto de texto definido) |
| Tipos de cuantizacion | No disponible explicitamente; se mencionan variantes FP8 del codificador de texto T5Gemma y pesos ONNX |
| Idiomas soportados | No disponible (prompts en ingles segun los ejemplos de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors y ONNX |

## Arquitectura y entrenamiento

Solstice 62M es un modelo de difusion basado en transformer con formulacion de rectified flow, disenado especificamente para generar sprites de pixel art de 32x32 pixeles en RGBA con transparencia binaria directa, sin necesidad de downscaling ni eliminacion de fondo posterior. El modelo se entrena con captions detallados y tambien con nombres cortos ("a red potion", "corgi"), lo que permite prompts de longitud variable y control direccional mediante palabras de vista y orientacion (view y facing).

La model card indica que el modelo se distribuye en varias variantes: Turbo (20 pasos y 2 pasos), Guidance y teacher, con 61,8M parametros en las variantes Turbo y Guidance y 61,6M en el teacher. El entrenamiento utiliza un codificador de texto T5Gemma-2b (gated, unos 6 GB de GPU) o una copia ungated de 2,6 GB en FP8, y existe un codificador propio mas ligero, Solstice Prism 60M, que permite ejecutar el pipeline completo en 1,0-1,4 GB de VRAM. La model card menciona scripts de entrenamiento, destilacion y exportacion, asi como soporte para entrenar LoRAs propios en tan solo 4 GB de GPU o en menos de 2 minutos con 1k pasos en la configuracion rapida. No se especifican en la informacion disponible el numero exacto de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de sprites de pixel art de 32x32 pixeles en RGBA con transparencia binaria limpia, sin postprocesado de recorte de fondo.
- Generacion texto-a-imagen especializada en un dominio concreto (pixel art y sprites), no generacion de imagenes fotorrealistas genericas.
- Acepta prompts cortos (nombres simples como "a red potion" o "corgi") y prompts largos con captions detalladas.
- Control direccional mediante palabras de vista y orientacion (view y facing) para orientar el sprite generado.
- Generacion por lotes: `--batch 8` para dibujar multiples semillas de un mismo prompt y `--prompts-file` para procesar ficheros de prompts.
- Soporte de LoRAs: estilos, materiales, personajes, LoRAs festivos, herramientas (Doodle, Portrait, Tileset) y sliders, entrenables por el usuario.
- Ejecucion en navegador mediante WebGPU, en ComfyUI con Pixel Art Nodes, desde Python (`generate.py` o diffusers) y como ONNX.
- No se mencionan capacidades de tool calling, agentes, razonamiento multi-paso ni vision; el modelo es exclusivamente texto-a-imagen.

## Casos de uso

- Generacion de assets para videojuegos indie: el modelo produce sprites de 32x32 con transparencia binaria directamente utilizables en motores 2D (Godot, Unity, GameMaker), eliminando el paso de recorte de fondo y ajuste de rejilla de pixeles.
- Prototipado rapido de personajes y objetos: con 0,49 s por sprite en Turbo 20 pasos o 0,047 s en Turbo 2 pasos, un disenador puede iterar decenas de variantes de un mismo prompt en segundos durante una sesion de brainstorming.
- Generacion masiva de tilesets y variaciones: la existencia de LoRAs especificos de Tileset y la capacidad de procesar ficheros de prompts permiten generar catalogos completos de sprites para un juego en pocos minutos.
- Integracion en pipelines de ComfyUI: mediante Pixel Art Nodes, el modelo se inserta en flujos de trabajo existentes de generacion de imagenes para combinar sprites con otras etapas (composicion, paletizado, exportacion).
- Aplicaciones web interactivas: gracias a WebGPU y a su bajo consumo de memoria (1,0-1,4 GB con Solstice Prism), el modelo puede ejecutarse en el navegador del usuario final para herramientas de creacion de sprites sin backend.
- Generacion de contenido estacional o tematico: los LoRAs festivos (la model card menciona la "Christmas edition") permiten producir sprites tematicos para eventos o promociones sin reentrenar el modelo base.
- Investigacion en modelos de difusion pequenos: al ser Apache 2.0 y publicar scripts de entrenamiento y destilacion, sirve como base reproducible para estudiar rectified flow y destilacion de pasos en modelos de menos de 100M de parametros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos estandar (MMLU, FID, CLIP score, etc.) en la informacion disponible. La model card si reporta datos de evaluacion cualitativa y de velocidad:

| Metrica | Valor reportado |
|---|---|
| Preferencia en test ciego (144 pares de sprites, 4 modelos de vision frontier) | 3 de 4 modelos prefieren la version 1.0; 58% de los veredictos no empatados |
| Velocidad Turbo 20 pasos (ONNX, 1 GPU) | 0,49 s por sprite |
| Velocidad Turbo 20 pasos (PyTorch, batch 64, `--cuda-graph`) | ~49 sprites por segundo |
| Velocidad Turbo 2 pasos (borrador) | 0,047 s por sprite |
| Velocidad con motor Flare (GPU Blackwell de centro de datos, solo sampler) | ~4.900 sprites por segundo |

## Requisitos de hardware

- VRAM estimada para inferencia: 1,0-1,4 GB de GPU con el codificador de texto Solstice Prism 60M; el codificador T5Gemma-2b original requiere unos 6 GB, y la copia ungated en FP8 unos 2,6 GB.
- GPU recomendadas: cualquier GPU moderna con al menos 2 GB de VRAM para el pipeline con Solstice Prism; para el modo `--cuda-graph` en PyTorch y lotes grandes se recomienda una GPU de gama alta (la model card menciona una GPU Blackwell de centro de datos para el motor Flare).
- Cabe en GPU de consumo: si, con 1,0-1,4 GB de VRAM cabe en practicamente cualquier GPU de consumo actual (RTX 3060, RTX 4060, etc.) e incluso en GPUs integradas con suficiente memoria compartida; la model card no detalla modelos concretos de GPU de consumo.
- Opciones de despliegue: ONNX Runtime, PyTorch (`generate.py` o diffusers), ComfyUI (Pixel Art Nodes), navegador con WebGPU, y el motor Flare para maximizar throughput.
- Latencia y throughput estimados: 0,49 s por sprite (Turbo 20 pasos, ONNX), 0,047 s por sprite (Turbo 2 pasos), ~49 sprites/s en batch 64 con PyTorch y `--cuda-graph`, y ~4.900 sprites/s solo sampler con Flare en Blackwell.
- Entrenamiento de LoRAs: posible en 4 GB de GPU, o 1k pasos en menos de 2 minutos en la configuracion rapida.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada (no se incluyen benchmarks ni especificaciones de alternativas). Como referencia estructural, el modelo se posiciona frente a generadores texto-a-imagen genericos de gran tamano (que no producen pixel art nativo ni transparencia binaria) y frente a modelos especializados de pixel art, pero no hay cifras disponibles para una comparacion cuantitativa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice 62M / 80M | 61,8M | No aplica | 0,49 s/sprite (Turbo 20 pasos) | Apache 2.0 | Hugging Face, ONNX, WebGPU, ComfyUI |
| Alternativas genericas texto-a-imagen | No disponible | No disponible | No disponible | No disponible | No disponible |
| Alternativas especializadas en pixel art | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Dominio muy restringido: el modelo solo genera sprites de pixel art de 32x32; no es adecuado para imagenes fotorrealistas, ilustraciones de alta resolucion ni otros estilos fuera de su dominio de entrenamiento.
- Idiomas: la model card solo muestra ejemplos de prompts en ingles; no hay informacion sobre soporte multilingue, por lo que se debe asumir que los prompts en castellano pueden degradar la calidad.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible, pero al ser un modelo entrenado con datos de sprites, puede reproducir sesgos de representacion de personajes y objetos presentes en el dataset.
- Riesgo de alucinacion visual: como todo modelo generativo, puede producir sprites incoherentes o con detalles incorrectos respecto al prompt, especialmente con prompts ambiguos o fuera de distribucion.
- Dependencia del codificador de texto: la calidad depende del codificador elegido; el T5Gemma-2b original es gated y requiere ~6 GB de GPU, mientras que la copia FP8 o Solstice Prism pueden introducir diferencias de calidad.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se deben respetar las condiciones de los componentes de terceros (por ejemplo, T5Gemma-2b es gated y tiene su propia licencia).
- Caveat de produccion: el repositorio ocupa 28,9 GB por incluir multiples variantes, LoRAs y utilidades; en despliegue hay que seleccionar solo los ficheros necesarios (`allow_patterns` en `snapshot_download`) para no descargar todo.
- Nomenclatura inconsistente: el ID del repositorio es `solstice-80m` pero la model card se refiere a "Solstice 62M"; conviene verificar que variante concreta se descarga antes de integrarla en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/ThalisAI/solstice-80m
- Space WebGPU: https://huggingface.co/spaces/ThalisAI/solstice-62m-webgpu
- Repositorio de codigo: https://github.com/thalismind/solstice-62m
- Nodos de ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
- Motor Flare: https://github.com/thalismind/solstice-62m-flare
- LoRAs de Solstice: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
- Biblioteca de prompts: https://thalismind.github.io/solstice-prompt-library/
- Discord de Thalis AI: https://discord.gg/jnnJCNwfhY
- Codificador de texto Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
