# NikhilKanaparthi/data266-lab2-team45-naruto-lora-rank4

## Resumen

El modelo `NikhilKanaparthi/data266-lab2-team45-naruto-lora-rank4` es un adaptador LoRA (Low-Rank Adaptation) de rango 4 diseñado para orientar Stable Diffusion 1.5 hacia el estilo visual del anime Naruto. Lo desarrolla NikhilKanaparthi en el contexto de un proyecto de laboratorio del curso DATA 266 (equipo 45), y se distribuye como pesos de adaptador compatibles con la librería diffusers, no como un modelo generativo completo.

El adaptador resuelve un problema acotado: especializar un modelo texto-a-imagen de propósito general en un estilo concreto con un coste de entrenamiento mínimo. Con solo 797.184 parámetros entrenables y 0,583 horas de GPU en una RTX 5090, el adaptador reduce el KID frente a las imágenes de test de 0,172 (SD 1.5 base) a 0,036, a costa de perder algo de adherencia al prompt (CLIP score de 35,11 a 32,49).

Es relevante como ejemplo reproducible de fine-tuning eficiente en parámetros para estilización, y como caso de estudio de los compromisos entre fidelidad de estilo y seguimiento de instrucciones en adaptadores de bajo rango. No es un modelo de lenguaje ni un sistema multimodal general: es un adaptador de difusión para generación de imágenes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre Stable Diffusion 1.5 (UNet + VAE + text encoder CLIP) |
| Parametros totales | 797.184 parametros entrenables (adaptador); el modelo base SD 1.5 no se incluye en el repo |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo texto-a-imagen; sin ventana de contexto de texto) |
| Tipos de cuantizacion | no disponible (se usa en fp16 segun el ejemplo de la model card) |
| Idiomas soportados | no disponible (los prompts se procesan con el text encoder CLIP de SD 1.5, predominantemente ingles) |
| Licencia | CreativeML OpenRAIL-M |
| Formato de pesos | pesos de adaptador LoRA cargables con `load_lora_weights` en diffusers (repo de 0.0 GB) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Stable Diffusion 1.5, un modelo de difusion latente con un UNet, un VAE y un text encoder CLIP. La contribucion del LoRA es un conjunto de matrices de bajo rango de rango 4 inyectadas en las capas del UNet, con 797.184 parametros entrenables en total. El entrenamiento se realizo con el script `train_text_to_image_lora.py` de diffusers v0.31.0.

Los datos provienen del dataset `lambdalabs/naruto-blip-captions`, con 1221 imagenes divididas en 1098 de entrenamiento y 123 de test (semilla 266), redimensionadas a 512×512 y con captions generados por BLIP. La configuracion fue: learning rate 1e-4, 1000 pasos, batch 1 con acumulacion de gradiente 4, precision fp16, gradient checkpointing y semilla 266, con un coste total de 0,583 horas de GPU en una RTX 5090. No se documenta uso de RLHF ni DPO, algo esperable en un adaptador de estilizacion de este tipo.

## Capacidades

- Generacion de imagenes texto-a-imagen en el estilo visual del anime Naruto, partiendo de prompts en lenguaje natural.
- Estilizacion de escenas y personajes: el adaptador desplaza la distribucion de salida de SD 1.5 hacia paletas, trazos y composiciones propias del anime.
- Control de la fuerza del estilo mediante la escala de adaptador de diffusers (no documentada en la model card, pero disponible en la API de `load_lora_weights`).
- Compatibilidad con el ecosistema diffusers: se puede combinar con otros LoRA y con el pipeline estandar `StableDiffusionPipeline`.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo de difusion, no un LLM.
- No tiene modo thinking, vision de entrada ni audio.
- Capacidades multilingues no documentadas; la calidad dependera del text encoder CLIP de SD 1.5.

## Casos de uso

- Prototipado de arte conceptual con estetica anime: un estudio puede generar bocetos rapidos de personajes y escenarios en estilo Naruto para iterar sobre direccion artistica antes de encargar arte final, aprovechando el bajo coste de entrenamiento y la ligereza del adaptador.
- Docencia y practicas de fine-tuning: el adaptador sirve como ejemplo reproducible de entrenamiento LoRA con diffusers, con hiperparametros y metricas documentados, para cursos de generacion de imagenes.
- Investigacion sobre estilizacion: permite estudiar el compromiso entre fidelidad de estilo (KID) y adherencia al prompt (CLIP score) comparando rangos 4 y 16 sobre el mismo dataset.
- Generacion de assets para prototipos de videojuegos o fan projects no comerciales: sprites, retratos y fondos estilizados para maquetas internas, siempre que se respete la restriccion de uso no comercial del autor.
- Experimentos de composicion de adaptadores: combinarlo con otros LoRA de personaje o de iluminacion para evaluar como interactuan adaptadores de bajo rango en el mismo UNet.
- Evaluacion de sesgos y seguridad en modelos de difusion: el hecho de que el safety checker bloqueara 1 de 40 imagenes generadas lo convierte en un caso util para estudiar falsos positivos del clasificador NSFW inducidos por estilo.

## Benchmarks y rendimiento

Evaluacion con 40 imagenes por modelo (20 prompts × 2 semillas, 30 pasos, guidance 7.5), segun la model card:

| Metrica | SD 1.5 base | Adaptador rango 4 | Adaptador rango 16 |
|---|---|---|---|
| KID frente a imagenes de test (menor es mejor) | 0,172 | **0,036** | 0,051 |
| CLIP score (mayor es mejor) | **35,11** | 32,49 | 30,48 |
| Diversidad LPIPS | 0,648 | 0,694 | 0,751 |
| Tasa de victoria humana vs base (estilo / ajuste al prompt; 25 pares ciegos, 3 evaluadores) | — | **0,84 / 0,64** | — |

## Requisitos de hardware

- VRAM estimada para inferencia: la del pipeline completo de SD 1.5 en fp16, aproximadamente 4-6 GB, mas el pequeno overhead del adaptador LoRA (menos de 1 GB adicional en la mayoria de configuraciones).
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM. El entrenamiento se realizo en una RTX 5090, pero la inferencia es mucho mas ligera.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4070, RTX 4090 y equivalentes; tambien en GPUs de portatil con 8 GB si se usa fp16 y atencion eficiente.
- Opciones de despliegue: diffusers (pipeline `StableDiffusionPipeline` con `load_lora_weights`), ComfyUI y Automatic1111/Forge mediante carga de LoRA, y ONNX o TensorRT si se exporta el pipeline.
- Latencia y throughput: no disponibles en la informacion proporcionada. El unico dato de computo es el entrenamiento (0,583 horas de GPU en RTX 5090 para 1000 pasos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (rango 4) | 797.184 entrenables | 512×512 | KID 0,036; CLIP 32,49 | CreativeML OpenRAIL-M | Hugging Face, 33 descargas |
| Adaptador rango 16 (mismo proyecto) | no disponible | 512×512 | KID 0,051; CLIP 30,48 | CreativeML OpenRAIL-M | Referenciado en la model card, no enlazado |
| SD 1.5 base | ~860 M (UNet) | 512×512 | KID 0,172; CLIP 35,11 | CreativeML OpenRAIL-M | Hugging Face (runwayml/stable-diffusion-v1-5) |
| SDXL base | ~2,6 B (UNet) | 1024×1024 | no disponible en esta informacion | CreativeML OpenRAIL++-M | Hugging Face |

## Limitaciones y advertencias

- Menor adherencia al prompt que el modelo base, especialmente con prompts detallados dentro del dominio; el CLIP score cae de 35,11 a 32,49.
- El safety checker bloqueo 1 de 40 imagenes generadas (frente a 0 del base): el estilo puede disparar falsos positivos del clasificador NSFW.
- Entrenado sobre arte anime con derechos de autor: las salidas pueden imitar un estilo comercial reconocible y personajes existentes; el autor prohibe explicitamente el uso comercial y hacer pasar el resultado por obra oficial.
- La similitud CLIP maxima con la imagen de entrenamiento mas cercana fue de 0,79 en 10 comprobaciones, sin copias cercanas detectadas, pero no se puede descartar memorizacion de imagenes del dataset.
- Hereda los sesgos y la licencia CreativeML OpenRAIL-M de Stable Diffusion 1.5, incluidos los sesgos de representacion del dataset original.
- Proyecto de curso con fines de investigacion y educacion no comercial segun el autor; verificar la compatibilidad de la licencia OpenRAIL-M con cualquier uso previsto en produccion.
- Solo 33 descargas y 0 likes en el momento de la consulta: no hay evidencia de validacion por parte de la comunidad.
- Resolucion nativa de 512×512; no se documenta soporte para resoluciones mayores ni para ControlNet u otras condiciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NikhilKanaparthi/data266-lab2-team45-naruto-lora-rank4
- Imagenes generadas: https://huggingface.co/datasets/NikhilKanaparthi/data266-lab2-team45-generations
- Modelo base: https://huggingface.co/runwayml/stable-diffusion-v1-5
- Dataset de entrenamiento: https://huggingface.co/datasets/lambdalabs/naruto-blip-captions
- Script de entrenamiento: https://github.com/huggingface/diffusers/blob/main/examples/text_to_image/train_text_to_image_lora.py
- Licencia CreativeML OpenRAIL-M: https://huggingface.co/spaces/CompVis/stable-diffusion-license
