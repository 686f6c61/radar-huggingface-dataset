# Steve7823/MiniMax-H3

## Resumen

MiniMax-H3 es un modelo de generacion de video y audio de MiniMax, distribuido en este repositorio como un repackaging en archivos unicos para ComfyUI. El modelo original vive en MiniMaxAI/MiniMax-H3 y esta pensado para tareas de texto a video (t2v), imagen a video (i2v) y referencia a video (r2v), con variantes que anaden audio (fl2va, ref2va). Este repositorio, publicado por el usuario Steve7823, no entrena un modelo nuevo: convierte y organiza pesos en formatos de cuantizacion consumibles por ComfyUI.

La relevancia de esta ficha es practica: permite desplegar un pipeline de generacion de video de gran escala en local sin depender del repositorio original, con opciones de cuantizacion que reducen el requisito de VRAM (int8_convrot, fp8_scaled, w6a8, nvfp4_awq). El repo ocupa 534,7 GB e incluye no solo los modelos de difusion, sino tambien el text encoder Qwen3-VL-32B, VAEs de video y audio, LoRAs turbo, un ControlNet Union y una coleccion de embeddings de estilo.

No se dispone de datos de parametros, contexto ni benchmarks en la informacion proporcionada; todos esos campos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion para video (variantes fl2va y ref2va) con text encoder Qwen3-VL-32B y VAEs separados de video y audio |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16, int8_convrot, fp8_scaled, w6a8, nvfp4_awq (text encoder), pruned (variantes podadas) |
| Idiomas soportados | no disponible |
| Licencia | minimax-h3-community-license-agreement (license: other) |
| Formato de pesos | safetensors (archivos unicos para ComfyUI) |

## Arquitectura y entrenamiento

La informacion disponible describe un pipeline de difusion para generacion de video con dos familias de checkpoints: `fl2va` (probablemente frame/latent to video con audio) y `ref2va` (reference to video con audio). Cada familia se ofrece en version completa y podada (`pruned`), y en cuatro precisiones: bf16, int8_convrot, fp8_scaled y w6a8. El text encoder es Qwen3-VL-32B, convertido a `nvfp4_awq` desde cybermotaz/Qwen3-VL-32B-Instruct-NVFP4; la model card indica que esta cuantizacion nvfp4 no requiere GPU Blackwell.

El pipeline incluye dos VAEs diferenciados: `minimax_h3_video_vae_int8_convrot.safetensors` para video y `minimax_h3_audio_vae_fp32.safetensors` para audio, lo que confirma que el modelo genera video y audio de forma conjunta en las variantes `*va`. Se distribuyen LoRAs turbo de 4 y 8 pasos (fl2v y ref2v) para acelerar la inferencia, y un ControlNet Union podado (`minimax_h3_fun_controlnet_union_pruned`) para condicionamiento adicional.

No se dispone de informacion sobre numero de tokens de entrenamiento, composicion del dataset, ni si hubo RLHF o DPO. Tampoco hay datos sobre innovaciones tecnicas especificas mas alla de las cuantizaciones y LoRAs descritas.

## Capacidades

- Generacion de video a partir de texto (t2v), imagen (i2v) y referencia (r2v), con workflows oficiales en ComfyUI.
- Generacion conjunta de video y audio en las variantes `fl2va` y `ref2va` (VAE de audio dedicado).
- Aceleracion por LoRA turbo: 4 pasos (768p) y 8 pasos para fl2v; 4 pasos para ref2v.
- Condicionamiento adicional mediante ControlNet Union (version podada).
- Estilizacion mediante embeddings preentrenados: `art_is_explosion`, `blooming_flowers`, `bullet_time`, `dark_magic`, `fire_breath`, `four_seasons`, `kiss_camera`, `spiral_ascent`, `storm_magic`, `truman_show`. Se invocan en el nodo CLIPTextEncode con la sintaxis `embedding:<nombre>`.
- Variantes Pika H3 Flex (fl2va y ref2va) como LoRAs adicionales.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingues en la informacion disponible.

## Casos de uso

- Generacion de video publicitario a partir de una imagen de producto: usar el workflow i2v con `minimax_h3_fl2va_pruned_int8_convrot.safetensors` y el LoRA turbo de 4 pasos para obtener clips de 768p con audio en pocos pasos de difusion.
- Creacion de personajes consistentes en video: el workflow r2v con `minimax_h3_ref2va_*` permite mantener una referencia visual a lo largo del clip, util para series cortas o contenido de marca.
- Prototipado de escenas con audio sincronizado: las variantes `*va` generan video y audio con VAEs separados, adecuadas para cortinillas, doblaje o efectos sonoros integrados.
- Postproduccion con ControlNet: aplicar `minimax_h3_fun_controlnet_union_pruned` para condicionar la generacion a bocetos, profundidad o pose, integrable en un pipeline de VFX.
- Estilizacion rapida de clips: invocar embeddings como `embedding:bullet_time` o `embedding:dark_magic` en CLIPTextEncode para aplicar estilos preentrenados sin reentrenar.
- Despliegue en estaciones de trabajo con VRAM limitada: elegir `w6a8` o `fp8_scaled` cuando no se dispone de cu130 o de GPUs con soporte int8, manteniendo el pipeline en ComfyUI.
- Investigacion comparativa de cuantizaciones: el repo ofrece el mismo checkpoint en cuatro precisiones, lo que permite medir calidad frente a VRAM y latencia en un mismo workflow.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El repo ocupa 534,7 GB en disco, lo que sugiere checkpoints de gran tamano; las variantes `pruned` y las cuantizaciones int8/fp8/w6a8 reducen el requisito frente a bf16.
- GPU recomendadas: no disponible. La model card menciona que `nvfp4_awq` del text encoder no requiere GPU Blackwell, y que `int8_convrot` requiere PyTorch con cu130.
- Cabe en GPU consumer: no disponible; la existencia de variantes podadas y cuantizadas sugiere que el objetivo es acercarse a GPUs de gama alta consumer, pero no se confirma.
- Opciones de despliegue: ComfyUI (libreria declarada: diffusion-single-file), con workflows oficiales de Comfy-Org para t2v, i2v y r2v.
- Latencia y throughput: no disponible. Los LoRAs turbo de 4 y 8 pasos apuntan a reducir pasos de difusion, pero no se publican cifras.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de parametros, contexto ni rendimiento de MiniMax-H3 ni de alternativas, por lo que no es posible establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Licencia `minimax-h3-community-license-agreement` (license: other): es necesario revisar el texto en el repositorio original antes de cualquier uso comercial; no se detallan restricciones en la informacion disponible.
- Repositorio de terceros (Steve7823) con 0 descargas y 0 likes: no es el repositorio oficial; conviene verificar integridad de pesos frente a MiniMaxAI/MiniMax-H3.
- El text encoder Qwen3-VL-32B `nvfp4_awq` procede de una conversion de un tercero (cybermotaz); su calidad no esta validada en la informacion disponible.
- `int8_convrot` requiere PyTorch con cu130; `fp8_scaled` solo debe usarse si no es posible usar `int8_convrot`, segun la model card.
- No se documentan sesgos, riesgos de alucinacion visual, ni limitaciones de idioma o contexto.
- El tamano del repo (534,7 GB) implica requisitos de almacenamiento y ancho de banda considerables para descarga y despliegue.
- No se especifican requisitos minimos de VRAM ni tiempos de inferencia, lo que dificulta planificar produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Steve7823/MiniMax-H3
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Licencia: https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/LICENSE
- Variante Turbo: https://huggingface.co/lightx2v/Minimax-h3-Turbo
- ControlNet Union: https://huggingface.co/alibaba-pai/MiniMax-H3-Fun-Controlnet-Union
- Repo experimental: https://huggingface.co/Kijai/MiniMax-H3-experimental
- Text encoder Qwen3-VL-32B NVFP4: https://huggingface.co/cybermotaz/Qwen3-VL-32B-Instruct-NVFP4
- Workflow i2v: https://github.com/Comfy-Org/workflow_templates/blob/main/templates/video_minimax_h3_i2v.json
- Workflow r2v: https://github.com/Comfy-Org/workflow_templates/blob/main/templates/video_minimax_h3_r2v.json
- Workflow t2v: https://github.com/Comfy-Org/workflow_templates/blob/main/templates/video_minimax_h3_t2v.json
- Workflow Pika H3 Flex r2v: https://github.com/Comfy-Org/workflow_templates/blob/main/templates/video_pika_h3_flex_ref2va.json
