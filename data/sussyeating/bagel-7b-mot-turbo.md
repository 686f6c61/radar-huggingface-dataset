# SUSSYEATING/BAGEL-7B-MoT-Turbo

## Resumen

BAGEL-7B-MoT-Turbo es un checkpoint destilado en pasos (step-distilled) del modelo multimodal ByteDance-Seed/BAGEL-7B-MoT, publicado por el usuario SUSSYEATING en formato single-file `.safetensors` de 29,21 GB para su uso en ComfyUI. El modelo original es un transformer multimodal de tipo Mixture-of-Transformers (MoT) de 7.000 millones de parametros que unifica generacion de texto e imagen, edicion de imagenes y comprension visual en una sola arquitectura any-to-any.

La aportacion de esta variante Turbo es la reduccion drastica del coste de inferencia: pasa de 50 pasos Euler con CFG 4.0/2.0 a 8 pasos Euler con `CFG = 1.0` (`num_timesteps = 9`, `timestep_shift = 3.0`), lo que segun las metricas del autor supone aproximadamente 7,9x de aceleracion en text-to-image (3,98 s frente a 31,58 s) y 13,1x en edicion de imagen (3,09 s frente a 40,46 s) sobre una RTX PRO 6000 Blackwell de 96 GB. Conserva todas las capacidades del modelo base: T2I, T2I con razonamiento (etiquetas think), edicion de imagen y comprension de imagen.

Es relevante porque hace viable la generacion y edicion de imagenes de 1024x1024 con un modelo multimodal de 7B en un numero de pasos compatible con uso interactivo, manteniendo la licencia Apache 2.0 del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Transformers (MoT) multimodal, base BAGEL-7B-MoT |
| Parametros totales | 7B (heredados del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 en este repo; variantes INT8 / INT6 / INT4 en SUSSYEATING/BAGEL-7B-MoT-Turbo-ConvRot |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors single-file (29,21 GB) |

## Arquitectura y entrenamiento

El modelo base BAGEL-7B-MoT emplea una arquitectura Mixture-of-Transformers (MoT) que procesa conjuntamente tokens de texto e imagen dentro de un mismo transformer, lo que permite tareas any-to-any (texto a imagen, imagen a texto, imagen a imagen, edicion). Esta variante Turbo es un finetune destilado en pasos del checkpoint base: el autor no detalla el procedimiento de destilacion ni el dataset utilizado, solo indica que reduce el numero de pasos de muestreo de 50 a 8 con `CFG = 1.0` y `timestep_shift = 3.0`, eliminando el coste de la doble pasada que implica classifier-free guidance.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. El checkpoint se distribuye como un unico `.safetensors` en BF16 pensado para cargarse con el nodo `ComfyUI-BAGEL` y el VAE oficial de FLUX (`ae.safetensors`).

## Capacidades

- Generacion de texto a imagen (T2I) a 1024x1024 en 8 pasos Euler.
- Generacion de texto a imagen con razonamiento intermedio mediante etiquetas think (modo thinking).
- Edicion de imagen (image editing) condicionada por instrucciones en lenguaje natural.
- Comprension de imagen (image-text-to-text / image understanding).
- Pipeline any-to-any: combinacion de entradas y salidas de texto e imagen.
- Muestreo configurable: `num_timesteps` de 9 (8 pasos) por defecto, con 6-7 pasos para previsualizaciones rapidas.
- No se documenta soporte de tool calling, function calling ni uso como agente multi-paso.

## Casos de uso

- Generacion rapida de ilustraciones en ComfyUI: con 8 pasos Euler y CFG 1.0 se obtienen imagenes de 1024x1024 en torno a 4-8 segundos en una GPU de 96 GB, lo que permite iterar sobre prompts en un flujo de trabajo interactivo.
- Edicion de imagenes por instruccion: el modelo modifica una imagen existente (por ejemplo, convertir una cabana a hora dorada en una escena invernal) en unos 3 segundos, adecuado para retoque asistido y variaciones creativas.
- Previsualizacion rapida con 5-6 pasos: util para explorar composiciones y semillas antes de lanzar la generacion final con mas pasos.
- Descripcion y analisis de imagenes: la capacidad de image understanding permite generar descripciones textuales de imagenes en 1,5 s, aprovechable en catalogacion o accesibilidad.
- Generacion con razonamiento visual: el modo con etiquetas think permite que el modelo razone sobre la escena antes de generar, util para prompts complejos con multiples objetos o relaciones espaciales.
- Prototipado de pipelines multimodales: al ser un unico archivo safetensors con licencia Apache 2.0, es sencillo integrarlo en pruebas de concepto de generacion y edicion sin depender de APIs externas.
- Despliegue en GPUs de consumo mediante las variantes cuantizadas ConvRot (INT8/INT6/INT4) publicadas por el mismo autor para GPUs de 12-24 GB.

## Benchmarks y rendimiento

Metricas publicadas por el autor en una RTX PRO 6000 Blackwell de 96 GB, a 1024x1024:

| Tarea (1024x1024) | Base BF16 (50 pasos, CFG 4.0/2.0) | Turbo BF16 (`num_timesteps=9`, CFG 1.0) | Aceleracion | VRAM pico |
|---|---|---|---|---|
| T2I Watch (`t2i_watch_s1337`) | 31,58 s | 3,98 s | 7,9x | 30,25 GB |
| T2I Cabin (`t2i_cabin_s42`, arranque en frio) | 35,81 s | 7,71 s | 4,6x | 30,08 GB |
| T2I + think (`t2i_think_s42`, 92 palabras) | 34,72 s | 6,88 s | 5,0x | 30,27 GB |
| Edicion de imagen (`edit_cabin_winter_s102`) | 40,46 s | 3,09 s | 13,1x | 31,26 GB |
| Comprension de imagen (`understand_cabin`) | 1,58 s | 1,53 s | 1,0x (salida identica) | 30,62 GB |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, FID, CLIP score, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 30-31 GB de pico segun las metricas del autor (30,08-31,26 GB).
- GPU recomendadas: RTX PRO 6000 Blackwell 96 GB (medida por el autor); cualquier GPU con 32 GB o mas de VRAM (A100 40/80 GB, H100, RTX 6000 Ada).
- No cabe en GPUs de consumo de 24 GB en BF16; para ello el autor publica las variantes cuantizadas INT8/INT6/INT4 en SUSSYEATING/BAGEL-7B-MoT-Turbo-ConvRot, orientadas a GPUs de 12-24 GB.
- Opciones de despliegue: ComfyUI con el nodo `ComfyUI-BAGEL` (ComfyUI >= v0.45.0) y el VAE oficial de FLUX (`ae.safetensors`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 3,98 s por imagen T2I de 1024x1024 y 3,09 s por edicion en la RTX PRO 6000 Blackwell; el arranque en frio anade unos 3,7 s (7,71 s frente a 3,98 s).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BAGEL-7B-MoT-Turbo (este) | 7B | no disponible | 8 pasos, CFG 1.0; 3,98 s T2I en RTX PRO 6000 | Apache 2.0 | Hugging Face, single-file safetensors |
| ByteDance-Seed/BAGEL-7B-MoT (base) | 7B | no disponible | 50 pasos, CFG 4.0/2.0; 31,58 s T2I en la misma GPU | Apache 2.0 | Hugging Face |
| SUSSYEATING/BAGEL-7B-MoT-Turbo-ConvRot | 7B (cuantizado INT8/INT6/INT4) | no disponible | Turbo cuantizado para GPUs de 12-24 GB | Apache 2.0 | Hugging Face |
| SUSSYEATING/BAGEL-7B-MoT-ConvRot | 7B (cuantizado) | no disponible | Base 50 pasos cuantizado, incluye nodo ComfyUI-BAGEL | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos frente a modelos de la misma categoria (por ejemplo, otros modelos any-to-any de 7B) en la informacion proporcionada.

## Limitaciones y advertencias

- Es un finetune derivado de un modelo base; no se documenta el procedimiento de destilacion, por lo que no hay garantia de que la calidad visual iguale al base en todos los prompts, solo se aportan comparativas visuales de cuatro ejemplos.
- El autor recomienda usar una semilla distinta a la de la imagen original al editar una imagen generada por BAGEL; reutilizar la misma semilla de ruido inicial empuja el resultado hacia la imagen sin editar.
- Con 5-6 pasos Euler la calidad es inferior y esta pensada solo para previsualizaciones.
- No hay informacion sobre sesgos, idiomas soportados ni riesgo de alucinacion en la comprension de imagen.
- El repo ocupa 29,2 GB y requiere el VAE oficial de FLUX (`ae.safetensors`) como dependencia adicional.
- La licencia Apache 2.0 permite uso comercial, pero el autor remite a `NOTICE` para la atribucion completa del modelo upstream.
- No se documenta soporte de tool calling ni de agentes, por lo que no es adecuado como backend de agentes multimodales.
- El modelo esta pensado para ComfyUI; no se documentan integraciones estandar de servidor de inferencia (vLLM, TGI).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SUSSYEATING/BAGEL-7B-MoT-Turbo
- Modelo base: https://huggingface.co/ByteDance-Seed/BAGEL-7B-MoT
- Variante cuantizada Turbo: https://huggingface.co/SUSSYEATING/BAGEL-7B-MoT-Turbo-ConvRot
- Variante cuantizada base con nodo ComfyUI: https://huggingface.co/SUSSYEATING/BAGEL-7B-MoT-ConvRot
- Checkpoint: `./bagel-7b-mot-turbo.safetensors` (29,21 GB)
- Logs de metricas: `./metrics/bagel_base_bf16.json` y `./metrics/bagel_turbo_bf16.json`
- Licencia y atribucion: `./LICENSE` y `./NOTICE` en el repositorio
