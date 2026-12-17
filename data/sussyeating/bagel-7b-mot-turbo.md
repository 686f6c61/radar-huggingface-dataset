# SUSSYEATING/BAGEL-7B-MoT-Turbo

## Resumen

BAGEL-7B-MoT-Turbo es un checkpoint destilado en pasos (step-distilled) del modelo multimodal any-to-any ByteDance-Seed/BAGEL-7B-MoT, publicado por el usuario SUSSYEATING en Hugging Face. Se distribuye como un unico archivo safetensors en BF16 (29,21 GB) pensado para su uso en ComfyUI mediante el nodo personalizado ComfyUI-BAGEL, junto con el VAE oficial de FLUX (`ae.safetensors`).

El modelo base BAGEL-7B-MoT es un transformer multimodal de 7.000 millones de parametros con arquitectura Mixture-of-Transformers (MoT) que unifica generacion de texto, generacion de imagen, edicion de imagen y comprension visual en un unico modelo. La variante Turbo aplica destilacion de pasos para reducir la generacion de imagen de 50 pasos con CFG 4.0/2.0 a 8 pasos Euler con CFG 1.0, manteniendo todas las capacidades originales (text-to-image, text-to-image con razonamiento think, edicion de imagen y comprension de imagen).

La relevancia actual radica en la aceleracion obtenida: segun las metricas del autor en una RTX PRO 6000 Blackwell de 96 GB, la generacion text-to-image pasa de 31,58 s a 3,98 s (7,9x) y la edicion de imagen de 40,46 s a 3,09 s (13,1x), con un pico de VRAM en torno a 30-31 GB a 1024x1024. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Transformers (MoT) multimodal, derivada de ByteDance-Seed/BAGEL-7B-MoT |
| Parametros totales | 7B (segun el nombre del modelo base BAGEL-7B-MoT) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 en este repositorio; versiones INT8/INT6/INT4 disponibles en SUSSYEATING/BAGEL-7B-MoT-Turbo-ConvRot |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (archivo unico `bagel-7b-mot-turbo.safetensors`, 29,21 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Mixture-of-Transformers (MoT) de ByteDance-Seed/BAGEL-7B-MoT, un diseno multimodal any-to-any que procesa y genera tanto texto como imagenes dentro de un mismo transformer. Sobre esa base, este checkpoint aplica destilacion de pasos (step distillation) para colapsar el muestreo de difusion: en lugar de 50 pasos con classifier-free guidance (CFG texto 4.0, CFG imagen 2.0), opera con 8 pasos Euler (`num_timesteps=9`, `timestep_shift=3.0`) y CFG 1.0, eliminando el coste de la doble pasada que implica el CFG. Segun el autor, sigue siendo utilizable con 5-6 pasos Euler (`num_timesteps=6-7`) para previsualizaciones rapidas.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO en el modelo base. El autor indica que se conservan todas las capacidades originales: text-to-image, text-to-image con razonamiento (etiquetas think), edicion de imagen y comprension de imagen. La destilacion no altera la salida de la tarea de comprension de imagen, que se mantiene identica a la del modelo base (1,53 s frente a 1,58 s).

## Capacidades

- Generacion de texto a imagen (text-to-image) a 1024x1024 en 8 pasos Euler con CFG 1.0.
- Generacion de texto a imagen con razonamiento previo mediante etiquetas think (el autor documenta un ejemplo con 92 palabras de razonamiento).
- Edicion de imagen (image-to-image) a partir de una imagen fuente y una instruccion textual.
- Comprension de imagen (image understanding), con salida identica a la del modelo base.
- Pipeline any-to-any: entrada y salida multimodal en un mismo modelo.
- Integracion con ComfyUI mediante el nodo ComfyUI-BAGEL (ComfyUI >= v0.45.0) y el VAE oficial de FLUX.
- No se documenta soporte de tool calling, function calling ni capacidades de agente multi-paso en la informacion disponible.

## Casos de uso

- Generacion rapida de imagenes en flujos de trabajo ComfyUI: con 8 pasos Euler y CFG 1.0, el modelo produce imagenes 1024x1024 en torno a 4 s en una RTX PRO 6000, lo que permite iterar prompts y semillas en tiempo casi interactivo dentro de un nodo de ComfyUI.
- Edicion de imagenes por instruccion textual: el modelo acepta una imagen fuente y una descripcion del cambio (por ejemplo, convertir una cabana a la hora dorada en una escena invernal al atardecer) y aplica la edicion en unos 3 s, adecuado para retoque asistido y variaciones de producto.
- Previsualizacion rapida con 5-6 pasos Euler: para explorar composiciones y prompts antes de lanzar una generacion final, reduciendo aun mas el coste computacional respecto a los 8 pasos.
- Generacion con razonamiento previo: el modo text-to-image con etiquetas think permite que el modelo planifique la escena antes de generar, util para prompts complejos con multiples objetos o relaciones espaciales.
- Comprension y descripcion de imagenes: el modelo puede analizar una imagen y responder preguntas sobre ella, reutilizable en pipelines de etiquetado, moderacion o generacion de captions.
- Prototipado de pipelines any-to-any: al unificar texto e imagen en un solo modelo, sirve para experimentar con flujos que alternan comprension, edicion y generacion sin cambiar de modelo.

## Benchmarks y rendimiento

Metricas publicadas por el autor en RTX PRO 6000 Blackwell 96 GB a 1024x1024:

| Tarea (1024x1024) | Base BF16 (50 pasos, CFG 4.0/2.0) | Turbo BF16 (`num_timesteps=9`, CFG 1.0) | Aceleracion | VRAM pico |
|---|---|---|---|---|
| T2I Watch (`t2i_watch_s1337`) | 31,58 s | 3,98 s | 7,9x | 30,25 GB |
| T2I Cabin (`t2i_cabin_s42`, arranque en frio) | 35,81 s | 7,71 s | 4,6x | 30,08 GB |
| T2I + think (`t2i_think_s42`, 92 palabras de think) | 34,72 s | 6,88 s | 5,0x | 30,27 GB |
| Edicion de imagen (`edit_cabin_winter_s102`) | 40,46 s | 3,09 s | 13,1x | 31,26 GB |
| Comprension de imagen (`understand_cabin`) | 1,58 s | 1,53 s | 1,0x (salida identica) | 30,62 GB |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los logs por ejecucion estan en `metrics/bagel_base_bf16.json` y `metrics/bagel_turbo_bf16.json`.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: en torno a 30-31 GB de pico a 1024x1024, segun las metricas del autor (30,08-31,26 GB).
- GPU recomendadas: RTX PRO 6000 Blackwell 96 GB (configuracion medida por el autor). Cualquier GPU con 32 GB o mas de VRAM deberia poder ejecutar el checkpoint BF16; no se han publicado medidas en otras GPU.
- No cabe en GPU de consumo de 24 GB o menos en BF16. Para ese rango el autor ofrece la variante cuantizada SUSSYEATING/BAGEL-7B-MoT-Turbo-ConvRot (INT8/INT6/INT4, pensada para GPU de 12-24 GB).
- Opciones de despliegue: ComfyUI con el nodo ComfyUI-BAGEL (ComfyUI >= v0.45.0) y el VAE oficial de FLUX (`ae.safetensors`). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 3,98 s por imagen T2I y 3,09 s por edicion a 1024x1024 en la RTX PRO 6000, con el flujo de 8 pasos Euler y CFG 1.0.
- Ajustes recomendados: `num_timesteps=9` (8 pasos Euler), `timestep_shift=3.0`, `cfg_text_scale=1.0`, `cfg_img_scale=1.0`, `cfg_interval=0.0`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SUSSYEATING/BAGEL-7B-MoT-Turbo | 7B (MoT) | no disponible | 8 pasos Euler, CFG 1.0; 3,98 s T2I y 3,09 s edicion a 1024x1024 en RTX PRO 6000 | Apache 2.0 | Hugging Face, ComfyUI |
| ByteDance-Seed/BAGEL-7B-MoT (base) | 7B (MoT) | no disponible | 50 pasos CFG 4.0/2.0; 31,58 s T2I y 40,46 s edicion a 1024x1024 en RTX PRO 6000 | Apache 2.0 | Hugging Face |
| SUSSYEATING/BAGEL-7B-MoT-Turbo-ConvRot | 7B (MoT), cuantizado INT8/INT6/INT4 | no disponible | no disponible | Apache 2.0 | Hugging Face, ComfyUI (12-24 GB GPU) |
| SUSSYEATING/BAGEL-7B-MoT-ConvRot | 7B (MoT), cuantizado, 50 pasos | no disponible | no disponible | Apache 2.0 | Hugging Face, ComfyUI |

## Limitaciones y advertencias

- Al ser un checkpoint destilado de 8 pasos, la calidad puede degradarse frente al modelo base de 50 pasos en prompts complejos; el autor recomienda 5-6 pasos solo para previsualizaciones.
- La edicion de imagen requiere una semilla distinta a la que genero la imagen fuente: reutilizar el mismo ruido inicial tiende a devolver la imagen sin editar.
- El modelo base BAGEL-7B-MoT es un modelo de difusion multimodal con riesgo de alucinacion visual y de sesgos heredados del dataset de entrenamiento; no se documentan analisis de sesgo en la informacion disponible.
- No se documentan idiomas soportados ni longitud de contexto; la informacion multilingue no esta disponible.
- Licencia Apache 2.0: permite uso comercial, pero se debe conservar la atribucion a ByteDance-Seed/BAGEL-7B-MoT segun el archivo NOTICE del repositorio.
- Requiere el VAE oficial de FLUX (`ae.safetensors`) y el nodo ComfyUI-BAGEL (ComfyUI >= v0.45.0); no es un checkpoint autonomo sin esas dependencias.
- El repositorio tiene 437 descargas y 0 likes, y fue creado en noviembre de 2026; es un finetune de terceros, no una publicacion oficial de ByteDance.
- No se documenta soporte de tool calling, agentes ni contexto largo; no debe asumirse para uso en produccion conversacional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SUSSYEATING/BAGEL-7B-MoT-Turbo
- Modelo base: https://huggingface.co/ByteDance-Seed/BAGEL-7B-MoT
- Variante cuantizada Turbo: https://huggingface.co/SUSSYEATING/BAGEL-7B-MoT-Turbo-ConvRot
- Variante cuantizada base con nodo ComfyUI-BAGEL: https://huggingface.co/SUSSYEATING/BAGEL-7B-MoT-ConvRot
- Checkpoint: `bagel-7b-mot-turbo.safetensors` (29,21 GB) en el repositorio
- Logs de metricas: `metrics/bagel_base_bf16.json` y `metrics/bagel_turbo_bf16.json`
- Licencia: `LICENSE` (Apache 2.0) y `NOTICE` en el repositorio
