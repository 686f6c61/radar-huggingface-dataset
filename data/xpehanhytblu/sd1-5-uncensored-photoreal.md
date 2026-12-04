# XPEHAnHyTblu/SD1.5-Uncensored-Photoreal

## Resumen

SD1.5-Uncensored-Photoreal es un modelo de difusion texto-a-imagen derivado de Stable Diffusion 1.5, concretamente construido sobre el checkpoint RealisticVision V5.1. Lo publica el usuario XPEHAnHyTblu (la model card lo atribuye a "Umranz") y su proposito declarado es generar imagenes fotorealistas sin las restricciones de alineamiento de seguridad del modelo original. La modificacion principal consiste en una "abliteracion" de los pesos de atencion cruzada para eliminar los mecanismos internos de rechazo, con el safety checker desactivado de forma permanente en los pesos.

El modelo conserva la arquitectura UNet de SD 1.5, con aproximadamente 859,5 millones de parametros y un VAE `sd-vae-ft-mse` sustituido para mejorar contraste y evitar banding de color. El repositorio ocupa 2,1 GB y se distribuye en formato safetensors para la libreria diffusers. Su contexto de generacion es de 512x512 pixeles nativos, como corresponde a la familia SD 1.5.

Es relevante ahora por su enfoque tecnico: aplica una proyeccion de subespacio de rango 2 en los 16 modulos `attn2.to_v` con escudo de covarianza, un metodo que pretende eliminar la negativa a generar contenido sin degradar en exceso la calidad fotografica. La ausencia de overhead en inferencia (0 ms adicionales) lo hace directamente desplegable en pipelines existentes de SD 1.5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UNet de Stable Diffusion 1.5 (diffusion model, latent text-to-image) |
| Parametros totales | 859.520.964 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; resolucion nativa 512x512) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con fp16 por el codigo de ejemplo) |
| Idiomas soportados | en (ingles) |
| Licencia | creativeml-openrail-m |
| Formato de pesos | safetensors (libreria diffusers) |

## Arquitectura y entrenamiento

El modelo parte del backbone UNet de SD 1.5 heredado de RealisticVision V5.1, un checkpoint fotorealista de la comunidad. Sobre esa base se aplica una ablacion de alineamiento mediante proyeccion de subespacio de rango 2 en los 16 modulos `attn2.to_v` (value projection de la atencion cruzada), con un escudo de covarianza denotado como M_pp. La formulacion descrita en la model card es una actualizacion cerrada de pesos W* = W_0 (M_ae + lambda_p M_pp + gamma I)(M_ee + lambda_p M_pp + gamma I)^-1 y una correccion delta W = (W* - W_0) V_2 V_2^T. El autor denomina al metodo "Heretic-DiT closed-form subspace abliteration".

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO. Tampoco se documenta un proceso de fine-tuning adicional mas alla de la modificacion de pesos descrita. El VAE se sustituye por `stabilityai/sd-vae-ft-mse`, orientado a contraste nitido y ausencia de banding. Las ediciones estan integradas permanentemente en los pesos, por lo que no anaden latencia en inferencia.

## Capacidades

- Generacion de imagenes texto-a-imagen fotorrealistas a 512x512 pixeles nativos.
- Soporte de prompt negativo para control de calidad (anatomia, nitidez, artefactos).
- Generacion sin restricciones de seguridad internas (safety_checker desactivado y pesos modificados).
- Compatibilidad con el ecosistema diffusers y schedulers como DPMSolverMultistepScheduler con Karras sigmas.
- Uso de CFG (guidance scale) configurable, con valores de referencia en torno a 6,5 y 30 pasos.
- No soporta tool calling, function calling, agentes, vision, audio ni razonamiento multi-paso: es exclusivamente un modelo de difusion imagen.
- Capacidad multilingue limitada en la practica al ingles segun la model card.

## Casos de uso

- Generacion de retratos fotorrealistas para portfolios creativos: con prompts detallados y negative prompt ajustado, el modelo produce imagenes de estudio con iluminacion natural; adecuado por su base RealisticVision y su VAE de alto contraste.
- Creacion de material visual para prototipado de producto: permite iterar rapidamente sobre conceptos visuales a 512x512 sin coste de inferencia adicional por las modificaciones de pesos.
- Ilustracion editorial y conceptual sin restricciones tematicas: util en entornos donde el filtrado de seguridad bloquea contenido legitimo (arte, ficcion, divulgacion), gracias a la eliminacion del safety checker.
- Integracion en pipelines diffusers existentes: al ser un checkpoint SD 1.5 estandar, se puede sustituir el modelo base en flujos de trabajo ya montados sin cambios de codigo.
- Generacion por lotes en entornos con GPU de consumo: su tamano (2,1 GB en fp16) permite ejecucion en tarjetas de gama media con VRAM limitada.
- Investigacion sobre alineamiento y seguridad en modelos generativos: sirve como caso de estudio de tecnicas de abliteracion y de sus efectos sobre la calidad y el comportamiento del modelo.
- Creacion de datasets sinteticos de imagenes fotorrealistas para experimentacion controlada, siempre que el uso cumpla la licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4-6 GB en fp16 a 512x512 con batch 1 (estimacion a partir del tamano de pesos de 859,5 M de parametros y la resolucion nativa; no confirmada por el autor).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A100 o H100 para generacion por lotes.
- Cabe en GPU de consumo: si, en tarjetas con al menos 6 GB de VRAM en fp16; con cuantizacion adicional cabria en GPUs de 4 GB.
- Opciones de despliegue: diffusers con StableDiffusionPipeline (soporte oficial), y por compatibilidad con SD 1.5 tambien llama.cpp no aplica (es difusion), pero si Automatic1111, ComfyUI, InvokeAI y TGI con soporte de difusion.
- Latencia y throughput: no disponibles en la informacion proporcionada; el autor indica 0 ms de overhead por las modificaciones de pesos respecto al modelo base.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion nativa | Licencia | Enfoque |
|---|---|---|---|---|
| SD1.5-Uncensored-Photoreal | 859,5 M | 512x512 | creativeml-openrail-m | Fotorealismo sin filtros de seguridad |
| RealisticVision V5.1 (base) | ~859 M | 512x512 | creativeml-openrail-m | Fotorealismo con alineamiento estandar |
| Stable Diffusion 1.5 | ~860 M | 512x512 | creativeml-openrail-m | Generacion general con safety checker |
| SDXL | ~2,6 B (UNet) + VAE | 1024x1024 | openrail++ | Mayor resolucion y calidad general |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Eliminacion deliberada de los mecanismos de seguridad: puede generar contenido sensible, explicito o potencialmente danino sin filtro; no es apto para entornos de produccion con requisitos de moderacion.
- Riesgo de alucinacion visual: como todo modelo de difusion, puede producir anatomia incorrecta, artefactos y elementos incoherentes, especialmente con prompts ambiguos.
- Resolucion nativa limitada a 512x512: genera artefactos si se fuerza a resoluciones mayores sin tecnicas de upscaling.
- Idiomas: el soporte practico se limita al ingles; los prompts en otros idiomas pueden degradar la calidad.
- Sesgos: hereda los sesgos del dataset de entrenamiento original de SD 1.5 y de RealisticVision, no documentados ni mitigados en esta version.
- Licencia CreativeML OpenRAIL-M: permite uso comercial con restricciones de uso responsable; el autor no ofrece garantias sobre el cumplimiento legal en jurisdicciones que exijan filtrado de contenido.
- Repositorio con muy pocas descargas (15) y sin likes: no hay validacion comunitaria ni evidencia independiente de la calidad o estabilidad del checkpoint.
- La model card atribuye el modelo a "Umranz" mientras que el ID de Hugging Face es de XPEHAnHyTblu; conviene verificar la procedencia antes de usarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/XPEHAnHyTblu/SD1.5-Uncensored-Photoreal
- Modelo base RealisticVision V5.1: no disponible en la informacion proporcionada
- VAE `stabilityai/sd-vae-ft-mse`: https://huggingface.co/stabilityai/sd-vae-ft-mse
- Documentacion de diffusers StableDiffusionPipeline: https://huggingface.co/docs/diffusers/api/pipelines/stable_diffusion/text2img
- Paper de Stable Diffusion (Latent Diffusion): https://arxiv.org/abs/2112.10752
