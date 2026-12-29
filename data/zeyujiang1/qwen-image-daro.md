# ZeyuJiang1/Qwen-Image-DaRo

## Resumen

Qwen-Image-DaRo es un checkpoint post-entrenado de generacion de imagenes texto-a-imagen derivado de Qwen/Qwen-Image, un modelo de difusion de 20.430.401.088 parametros con arquitectura MMDiT (multimodal diffusion transformer). Lo publica ZeyuJiang1 y se inicializa desde el checkpoint destilado de 8 pasos lightx2v/Qwen-Image-Lightning, aplicando encima el metodo DaRo (Data-aligned Rollout Distribution Matching), una tecnica de destilacion descrita en el articulo arXiv:2612.05783.

El objetivo del modelo es generar imagenes de alta calidad en solo 8 pasos de inferencia con classifier-free guidance desactivado (true_cfg_scale=1.0), reduciendo drasticamente el coste computacional frente al muestreo completo del modelo base. La innovacion consiste en alinear las trayectorias (rollouts) de la difusion con la distribucion real de los datos de entrenamiento en lugar de depender unicamente de un modelo profesor sintetico.

Es relevante ahora porque combina una arquitectura de 20B parametros con un regimen de 8 pasos, lo que permite despliegues de texto-a-imagen de alta fidelidad con latencia reducida. Se distribuye como pesos completos en bfloat16 (no como LoRA) bajo licencia Apache 2.0, con 2.193 descargas y 3 likes en el Hub a fecha de la ultima actualizacion (28 de diciembre de 2026).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MMDiT (multimodal diffusion transformer), pipeline text-to-image de Qwen-Image |
| Parametros totales | 20.430.401.088 (metadata del Hub; pesos completos del transformer) |
| Parametros activos | No es MoE; no disponible |
| Longitud de contexto | No disponible (modelo de difusion; no aplica ventana de contexto textual) |
| Tipos de cuantizacion | No se documentan cuantizaciones oficiales; los pesos se publican en bfloat16 |
| Idiomas soportados | No disponible (prompts en ingles en los ejemplos de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (pesos completos bf16 de QwenImageTransformer2DModel) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MMDiT de Qwen/Qwen-Image (20B parametros) y se inicializa desde lightx2v/Qwen-Image-Lightning, un checkpoint destilado para generacion en 8 pasos. Sobre esa base se aplica el post-entrenamiento DaRo (Data-aligned Rollout Distribution Matching), cuyo principio, segun el titulo del articulo, es alinear los rollouts de la difusion con la distribucion de los datos reales en lugar de usar exclusivamente una senal de un modelo profesor.

Los pesos publicados son completos del transformer (QwenImageTransformer2DModel), no un adaptador LoRA, de modo que no es necesario descargar el transformer base de 40 GB. El scheduler recomendado es FlowMatchEulerDiscreteScheduler con base_shift y max_shift iguales a log(3), shift_terminal=None y num_train_timesteps=1000. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon RLHF o DPO.

## Capacidades

- Generacion de imagenes texto-a-imagen en 8 pasos de inferencia con true_cfg_scale=1.0.
- Resoluciones y relaciones de aspecto oficiales de Qwen-Image: 1328x1328, 1664x928, 928x1664, 1472x1104, 1104x1472, 1584x1056 y 1056x1584.
- Destilacion de trayectorias de difusion para reducir el numero de pasos sin requerir classifier-free guidance.
- Compatibilidad con la libreria diffusers y carga directa del transformer mediante QwenImageTransformer2DModel.from_pretrained.
- No se documentan capacidades de edicion de imagen, inpainting, vision, tool calling, agentes ni modo thinking en la informacion disponible.

## Casos de uso

- Generacion rapida de ilustraciones: el regimen de 8 pasos con CFG=1.0 permite producir ilustraciones en estilo anime o realista con latencias bajas, util en flujos de trabajo iterativos de diseno.
- Prototipado de conceptos visuales: equipos de producto pueden generar variantes a 1056x1584 o 1328x1328 para validar direcciones artisticas antes de encargar produccion final.
- Creacion de material para marketing y redes sociales: con relaciones de aspecto nativas (16:9, 9:16, 1:1) el modelo cubre formatos de banner, story y post sin recortes.
- Integracion en pipelines automatizados de contenido: al cargarse solo el transformer de DaRo con diffusers, se puede incrustar en servicios que reutilizan texto encoder, tokenizer y VAE de Qwen/Qwen-Image.
- Evaluacion comparativa de tecnicas de destilacion: investigadores pueden usar el checkpoint y el espacio daro-arena para comparar calidad frente a Lightning u otras variantes con el mismo presupuesto de 8 pasos.
- Generacion de datasets sinteticos de imagenes: el modelo permite producir lotes de imagenes a partir de prompts de texto para entrenar o aumentar datasets de vision.
- Investigacion en alineacion de distribuciones: el dataset DaRo-MD y el paper asociado sirven para reproducir experimentos de matching entre rollouts de difusion y distribuciones de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: la model card indica los mismos requisitos que el pipeline oficial Qwen/Qwen-Image, es decir, 1 GPU de 80 GB en bfloat16; con offload a CPU en diffusers se puede ejecutar en GPUs mas pequenas.
- GPU recomendadas: A100/H100 de 80 GB para inferencia completa en bf16; GPUs de menor VRAM mediante offload de componentes.
- No se confirma que quepa en GPU de consumo (RTX 4090, 24 GB) sin offload; la model card solo menciona GPUs mas pequenas con CPU offload.
- Opciones de despliegue: libreria diffusers con transformers, accelerate y safetensors; el script de referencia esta en inference/infer_qwen_image_daro.py del repositorio GitHub.
- Latencia y throughput: no disponibles en la informacion proporcionada, aunque el uso de 8 pasos y CFG=1.0 reduce el coste frente al muestreo completo del modelo base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / pasos | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen-Image-DaRo | 20,43B | Difusion, 8 pasos recomendados | Apache 2.0 | Hugging Face (ZeyuJiang1) |
| Qwen/Qwen-Image | 20B (MMDiT) | Difusion, muestreo completo | No disponible | Hugging Face |
| lightx2v/Qwen-Image-Lightning | Pesos de Qwen-Image | Difusion destilada, 8 pasos | No disponible | Hugging Face |

Compara con modelos de la misma familia; no se dispone de datos de rendimiento de estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinacion visual y artefactos propios de modelos de difusion; no se documentan evaluaciones de fidelidad al prompt.
- Solo se valida con prompts en ingles en los ejemplos; no se documenta soporte multilingue.
- El modelo esta disenado especificamente para 8 pasos, CFG=1.0 y el scheduler FlowMatchEulerDiscreteScheduler con shift=log(3); usar otros parametros puede degradar la calidad.
- Requiere cargar ademas texto encoder, tokenizer y VAE de Qwen/Qwen-Image, que no vienen incluidos en este repositorio.
- No se documentan sesgos conocidos ni restricciones adicionales a la licencia Apache 2.0.
- El tamano del repositorio es de 81,7 GB, por lo que el almacenamiento y la transferencia deben dimensionarse en consecuencia.
- Uso en produccion: no se publican benchmarks ni metricas de latencia, por lo que la calidad debe validarse con el espacio live blind arena antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/ZeyuJiang1/Qwen-Image-DaRo
- Paper (arXiv): https://arxiv.org/abs/2612.05783
- Project page: https://baojudezeze.github.io/DaRo/
- GitHub: https://github.com/baojudezeze/DaRo
- Live blind arena: https://huggingface.co/spaces/ZeyuJiang1/daro-arena
- Dataset: https://huggingface.co/datasets/ZeyuJiang1/DaRo-MD
- Modelo base: https://huggingface.co/Qwen/Qwen-Image
- Checkpoint destilado base: https://huggingface.co/lightx2v/Qwen-Image-Lightning
