# rootxhacker/HobbyLM-image-2

## Resumen

HobbyLM-image-2 es un modelo de generacion y edicion de imagenes de codigo abierto desarrollado por el usuario rootxhacker. Se trata de un DiT (Diffusion Transformer) de 333 millones de parametros con flow matching y un pequeno modulo de fusion de texto, disenado para funcionar en un unico conjunto de pesos que cubre tres tareas: text-to-image a 512 y 768 px, edicion por instruccion a 512 px y renderizado de texto a 512 px.

El modelo se presenta como un fine-tune del checkpoint anterior rootxhacker/HobbyLM-Image y destaca por su enfoque ligero: con solo 333M de parametros y un autoencoder de compresion 32x (DC-AE de SANA), busca ofrecer generacion de imagenes viable en hardware de consumo. Su rasgo diferencial es el renderizado de texto mediante un panel de glifos, que permite dibujar palabras entre comillas en la imagen generada, una capacidad poco comun en modelos de este tamano.

Es relevante ahora porque demuestra que un modelo sub-1B puede abordar tareas de edicion y spelling con resultados medibles (74% de palabras correctamente escritas en su benchmark propio) y porque incluye integracion con ComfyUI mediante un pack de nodos custom, lo que facilita su adopcion en flujos de trabajo practicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Flow-matching DiT con modulo de fusion de texto |
| Parametros totales | 333M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (texto: 64 tokens CLIP + 96 tokens Flan-T5) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | .pt (checkpoint PyTorch, model_v2_768u.pt) |

## Arquitectura y entrenamiento

El modelo es un Diffusion Transformer (DiT) de 333 millones de parametros entrenado con flow matching, acompanado de un pequeno modulo de fusion de texto. No incluye sus propios codificadores de texto ni autoencoder: requiere externamente `openai/clip-vit-large-patch14` (64 tokens) y `google/flan-t5-large` (96 tokens) como codificadores de texto, y `mit-han-lab/dc-ae-f32c32-sana-1.1-diffusers` como autoencoder (DC-AE con compresion 32x y 32 canales).

El DiT recibe un identificador de tarea que determina su modo de operacion: 0 para text-to-image en un panel, 1 para edicion en dos paneles (`[noisy target | source image]`) y 2 para renderizado de texto en dos paneles (`[noisy target | glyph panel]`), donde el panel de glifos contiene las palabras solicitadas en una fuente plana sobre fondo blanco. El entrenamiento se realizo mediante post-entrenamiento del checkpoint anterior rootxhacker/HobbyLM-Image. Los datos concretos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF/DPO) no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto a imagen (text-to-image) a resoluciones de 512 px y 768 px.
- Edicion de imagenes por instruccion a 512 px: recibe una imagen y una instruccion como "make the car blue" y devuelve la imagen editada en el mismo tamano y relacion de aspecto.
- Renderizado de texto a 512 px: las palabras entre comillas dobles en el prompt se dibujan en la imagen mediante el panel de glifos.
- Soporte de tres tareas desde un unico conjunto de pesos mediante task id.
- Generacion con parametros de muestreo configurables (Euler, pasos, CFG, timestep shift).
- Integracion con ComfyUI mediante cuatro nodos custom (Loader, Generate, Edit, Text).
- Interfaz de linea de comandos (`python -m hobby_image.inference`) y API Python.
- Capacidad multilingue limitada al ingles (tag de idioma: en).
- No dispone de tool calling, function calling ni capacidades de agente.

## Casos de uso

- Generacion rapida de imagenes para prototipado: con 333M de parametros, el modelo puede ejecutarse en GPUs de consumo para producir imagenes a 768 px en segundos, adecuado para iterar sobre conceptos visuales durante el diseno de productos o interfaces.
- Edicion de imagenes en pipelines creativos: la tarea de edicion por instruccion permite modificar imagenes existentes (cambiar colores, anadir objetos, alterar fondos) sin reentrenamiento, integrándose en flujos de retoque automatizado.
- Renderizado de rotulos y carteles: la capacidad de text rendering permite generar imagenes con palabras legibles en superficies planas (camisetas, senales de carretera, portadas de libros), util para mockups y material promocional.
- Integracion en ComfyUI: el pack de nodos custom permite incorporar generacion, edicion y texto en flujos de trabajo visuales existentes de ComfyUI, facilitando su uso por parte de artistas y disenadores sin escribir codigo.
- Generacion de datos sinteticos para entrenamiento: el modelo puede producir pares imagen-instruccion para aumentar datasets de edicion de imagenes o de reconocimiento de texto en escenas.
- Investigacion sobre modelos ligeros de difusion: con 333M de parametros y arquitectura DiT con flow matching, sirve como base para experimentos academicos sobre eficiencia, compresion con DC-AE y renderizado de texto en modelos sub-1B.
- Creacion de contenido para redes sociales: la generacion a 512 px y 768 px con CFG ajustable permite producir imagenes cuadradas o verticales de forma rapida y local, sin depender de servicios en la nube.

## Benchmarks y rendimiento

| Benchmark | model_v2_768 | model_v2_768u |
|---|---|---|
| GenEval 2 Soft-TIFA a 768 px, GM / AM | 15.99 / 59.55 | 15.92 / 61.06 |
| GEdit-Bench-EN (juez Qwen2.5-VL-72B), SC / PQ / O | no editing | 6.03 / 6.00 / 5.35 |
| Text benchmark, todas las palabras correctas | no puede deletrear | 74% |

Notas sobre los datos:

- GenEval 2: 800 prompts evaluados con juez Qwen3-VL-8B y codigo oficial. Diferencias inferiores a ~2 GM se consideran ruido.
- GEdit-Bench-EN: 606 ediciones en ingles, prompts oficiales de VIEScore, juez servido con vLLM. El mismo setup puntua los outputs de Step1X-Edit v1.0 en 7.43 / 7.25 / 7.01 frente a un publicado de 7.39 / 7.28 / 7.07.
- Text benchmark: 100 prompts propios (40 de una palabra, 40 de dos, 20 de tres) leidos por Qwen3-VL-8B. 74% tienen todas las palabras correctamente escritas y 68% coinciden exactamente sin texto sobrante. No es un benchmark publicado; los prompts con escenas complejas rinden peor (aproximadamente la mitad correctos).
- Emu Edit test set (checkpoint anterior model_v2_768t, 500 ediciones): CLIP-dir 0.090, CLIP-im 0.859, L1 0.120, DINO 0.787. InstructPix2Pix con el mismo codigo obtiene 0.075 / 0.852 / 0.123 / 0.772.
- Los datos comparativos con otros modelos sub-1B provienen de papers o model cards propios, con ajustes de generacion diferentes; los baselines de GenEval 2 de hobby se reportan a 256 px.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 333M de parametros en el DiT y el checkpoint de 2.7 GB del repositorio, se estima que cabe en GPUs de consumo, aunque los codificadores de texto (CLIP ViT-L y Flan-T5-large) y el DC-AE anaden requisitos adicionales de memoria.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por el tamano del modelo, es plausible su ejecucion en GPUs consumer (RTX 3060, RTX 4090), pero no se confirma en la documentacion.
- Cabe en consumer GPU: no confirmado explicitamente.
- Opciones de despliegue: inferencia via Python (`hobby_image.inference`), linea de comandos (`python -m hobby_image.inference`), nodos custom de ComfyUI (probados en ComfyUI 0.46.0 via endpoint `/prompt`), y Space de Hugging Face en el navegador. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Los ajustes de muestreo mencionados son Euler 50 pasos con CFG 4.5 y timestep shift 1.5 para text-to-image a 768 px, y text guidance 7.5 con image guidance 1.2 para edicion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HobbyLM-image-2 | 333M (DiT) | 512 px / 768 px | GenEval 2 GM 15.92, GEdit-Bench 6.03 / 6.00 / 5.35, 74% spelling | apache-2.0 | Hugging Face, Space, ComfyUI |
| Step1X-Edit v1.0 | no disponible | no disponible | GEdit-Bench 7.43 / 7.25 / 7.01 (setup comparable) | no disponible | no disponible |
| InstructPix2Pix | no disponible | no disponible | Emu Edit: CLIP-dir 0.075, CLIP-im 0.852, L1 0.123, DINO 0.772 | no disponible | no disponible |

La model card menciona comparaciones con otros modelos sub-1B en GenEval 2, pero los datos concretos de esos modelos no se detallan en la informacion disponible. En edicion, Step1X-Edit v1.0 obtiene puntuaciones superiores en GEdit-Bench-EN bajo el mismo setup de evaluacion, y en el Emu Edit test set HobbyLM-image-2 supera ligeramente a InstructPix2Pix en CLIP-dir, CLIP-im y DINO.

## Limitaciones y advertencias

- El renderizado de texto falla con frecuencia en neon, tiza, escritura a mano y palabras de siete o mas letras; sin el panel de glifos el modelo no puede deletrear.
- Los prompts con escenas complejas rinden peor en el benchmark de texto (aproximadamente la mitad correctos frente al 74% global).
- En edicion, la model card reporta 10 de 12 ediciones limpias: "Add a croissant beside the cup" reemplazo la taza y "change the background to a beach" cambio el suelo pero mantuvo los edificios.
- Solo soporta ingles como idioma.
- Requiere codificadores de texto y autoencoder externos que no estan incluidos en el repositorio, lo que anade dependencias y complejidad de despliegue.
- Los nodos de ComfyUI son wrappers que ejecutan el sampler propio del modelo y no se conectan a KSampler, CLIP Text Encode ni VAE Decode; no fueron probados manualmente en la interfaz de navegador.
- Los resultados de benchmarks son auto-reportados con una sola semilla y, en el caso del benchmark de texto, con prompts propios no publicados.
- Riesgo de alucinacion y sesgos: no se documentan sesgos conocidos ni tasas de alucinacion en la informacion disponible.
- Licencia apache-2.0: permite uso comercial, pero se recomienda verificar los terminos de los modelos externos requeridos (CLIP, Flan-T5, DC-AE) antes de produccion.

## Enlaces

- Hugging Face: https://huggingface.co/rootxhacker/HobbyLM-image-2
- Space de demostracion: https://huggingface.co/spaces/rootxhacker/HobbyLM-Image-2
- Modelo base: https://huggingface.co/rootxhacker/HobbyLM-Image
- Codificador de texto CLIP: https://huggingface.co/openai/clip-vit-large-patch14
- Codificador de texto Flan-T5: https://huggingface.co/google/flan-t5-large
- Autoencoder DC-AE: https://huggingface.co/mit-han-lab/dc-ae-f32c32-sana-1.1-diffusers
