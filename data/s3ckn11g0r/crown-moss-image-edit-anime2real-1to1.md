# S3ckn11g0r/CROWN-MOSS-Image-Edit-Anime2Real-1to1

## Resumen

CROWN-MOSS-Image-Edit-Anime2Real-1to1 es un adaptador LoRA de edición de imagen desarrollado por NineCrowns (S3ckn11g0r) sobre el modelo base OpenMOSS-Team/MOSS-Image-SFT. Su funcion es convertir ilustraciones de anime 2D con sombreado cel a retratos fotorrealistas de personas reales manteniendo una correspondencia 1:1 en pose, peinado, expresion facial, diseno del vestuario y composicion del fondo.

El adaptador se entrena a resolucion nativa de 1024x1536 con rango 64 y alpha 64, empleando condicionamiento dual de MOSS-Image Edit: tokens de vision del tower Qwen3.5-9B VL y latentes de referencia del VAE Flux2. El conjunto de entrenamiento consta de 514 pares curados de anime 2D a real 1:1. Los pesos se exportan en formato safetensors con la disposicion de claves divididas Q/K/V que espera ComfyUI, lo que permite cargarlo directamente en flujos de image-to-image.

Su relevancia actual radica en que resuelve un caso concreto y dificil dentro del image-to-image: la conversion de estetica anime a fotografia real sin perder la identidad estructural de la imagen original, un problema donde los modelos genericos suelen producir rostros de aspecto plastico o alterar la pose y el vestuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre MOSS-Image Edit; rango 64, alpha 64 |
| Parametros totales | No disponible (peso del archivo: 283,59 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; el peso se distribuye en bf16 (safetensors) |
| Idiomas soportados | No disponibles |
| Licencia | bespoke-lora-license (licencia personalizada del autor, enlazada a Civitai) |
| Formato de pesos | safetensors (claves divididas diffusion_model.layers.*.proj.{q,k,v,o,ffn_up_gate,ffn_down}) |
| Modelo base | OpenMOSS-Team/MOSS-Image-SFT |
| Modalidad | image-to-image (edicion de imagen) |
| Resolucion nativa de entrenamiento | 1024x1536 |
| Trigger words | crown_anime2real, A2R |
| Tamano del repositorio | 0,3 GB |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 64 y alpha 64 insertado sobre el modelo de edicion de imagen MOSS-Image-SFT. El condicionamiento es de doble via: por un lado, tokens de vision generados por el tower Qwen3.5-9B VL; por otro, latentes de referencia del VAE Flux2. La inicializacion parte de moss_image_edit_lora_rank_64_bf16. El entrenamiento se realizo en un cluster de 8 GPU NVIDIA B200 sobre 514 pares curados y deduplicados de imagen anime 2D a imagen real 1:1, a resolucion nativa de 1024x1536.

La innovacion tecnica principal es la preservacion estructural 1:1: el adaptador mantiene el estado de la boca (cerrada, sonrisa, sonrisa con dientes), la geometria del flequillo y peinado, los pliegues de la tela, los accesorios y el esquema de iluminacion del fondo, mientras reesculpe los rasgos estilizados (ojos, nariz, menton) en una estructura osea humana realista con poros de piel, pestanas individuales y hebras de pelo diferenciadas. La exportacion en claves Q/K/V separadas es una decision de compatibilidad con ComfyUI, no una modificacion arquitectonica del modelo base.

## Capacidades

- Edicion de imagen image-to-image con condicionamiento por imagen de referencia.
- Conversion de anime 2D cel-shaded a retrato fotorrealista de persona real.
- Preservacion 1:1 de pose, peinado, expresion facial, vestuario y composicion del fondo.
- Reconstruccion de anatomia facial humana realista (cuenca ocular, puente nasal, menton) y microtextura de piel.
- Generacion de cabello con hebras individuales y pestanas realistas.
- Mantenimiento del estado de la boca y de la geometria del flequillo de la referencia.
- Compatibilidad nativa con ComfyUI mediante claves proj.{q,k,v} separadas.
- No dispone de capacidades de texto, codigo, razonamiento, tool calling, agentes ni audio; es exclusivamente un adaptador de edicion de imagen.

## Casos de uso

- Redibujado fotorrealista de personajes de anime: a partir de una ilustracion 2D se obtiene un retrato realista con la misma pose y vestuario, util para concept art de produccion live-action o para previsualizacion de casting visual.
- Previsualizacion de adaptaciones a imagen real: estudios que quieren evaluar como se veria un personaje de anime en fotografia real antes de rodar o renderizar, manteniendo la composicion original como referencia.
- Creacion de assets para videojuegos y mods: conversion de sprites o ilustraciones 2D a retratos realistas para menus, fichas de personaje o material promocional.
- Edicion de imagen en flujos ComfyUI: integracion directa en pipelines de image-to-image con los pesos en formato de claves divididas, sin conversion previa.
- Prototipado de vestuario y caracterizacion: mantener el diseno de la ropa y los accesorios de la referencia 2D mientras se obtiene una lectura fotografica del resultado.
- Generacion de material para redes y portfolios: redibujado rapido de ilustraciones propias a estilo fotografico con control de la composicion original.
- Experimentacion con condicionamiento dual: caso de estudio para investigar el efecto combinado de tokens de vision Qwen3.5-9B VL y latentes Flux2-VAE en tareas de edicion de imagen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye comparativas visuales de showcase (8 pares de ejemplo generados con peso 0.95) sin metricas cuantitativas.

## Requisitos de hardware

- El adaptador pesa 283,59 MB en safetensors bf16; el requisito real de VRAM lo determina el modelo base MOSS-Image-SFT junto con Qwen3.5-9B VL y el VAE Flux2.
- El entrenamiento se realizo en 8 GPU NVIDIA B200, lo que indica que la inferencia del modelo base completo requiere hardware de datacenter.
- VRAM estimada para inferencia: no disponible en la informacion proporcionada.
- GPU recomendadas: no disponibles; por el modelo base y el tower de vision de 9B, se espera hardware de gama alta (A100/H100/B200) para ejecucion completa.
- Compatibilidad con GPU de consumo: no disponible; el tower Qwen3.5-9B VL y el VAE Flux2 hacen improbable la ejecucion completa en GPU consumer de gama media.
- Opciones de despliegue: ComfyUI (soporte nativo con claves Q/K/V divididas); tambien se ofrecen flujos en la nube en RunningHub (global y China).
- Parametros de inferencia recomendados: 1024x1536 o 1024x1024, 28-30 pasos, shift 5.0, CFG 3.2-3.5, peso LoRA 0.90-1.00 (showcase a 0.95).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencia estructural, el adaptador comparte categoria con otros LoRA de edicion de imagen sobre modelos de difusion, pero no se han encontrado cifras de parametros, contexto ni rendimiento de alternativas en la busqueda realizada.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CROWN-MOSS-Image-Edit-Anime2Real-1to1 | LoRA r64/alpha64 (283,59 MB) | No disponible | Sin benchmarks publicados | bespoke-lora-license | Hugging Face, RunningHub, Civitai |
| Alternativas | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Licencia personalizada (bespoke-lora-license) enlazada a la pagina de Civitai del autor; las condiciones de uso comercial no estan detalladas en la informacion disponible y deben consultarse antes de produccion.
- El adaptador esta especializado exclusivamente en la conversion anime 2D a real 1:1; fuera de ese dominio su comportamiento no esta documentado.
- Al ser un LoRA, depende de la version exacta del modelo base (moss_image_sft_bf16, qwen3.5_9b_bf16 y flux2-vae); cambios en el base pueden degradar el resultado.
- Riesgo de alucinacion visual: la reescultura de rasgos faciales puede introducir detalles no presentes en la referencia (textura de piel, iluminacion, accesorios) aunque el autor declara preservacion 1:1.
- El conjunto de entrenamiento es pequeno (514 pares), lo que limita la cobertura de estilos de anime, etnias, edades y tipos de vestuario.
- No hay datos de sesgos demograficos ni de evaluacion cuantitativa de fidelidad estructural.
- Los parametros de inferencia recomendados (CFG 3.2-3.5, peso 0.90-1.00, 28-30 pasos) son especificos del flujo del autor; desviarse de ellos puede reducir la fidelidad.
- El repositorio tiene 0 descargas en el momento de la consulta, por lo que no existe validacion comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/S3ckn11g0r/CROWN-MOSS-Image-Edit-Anime2Real-1to1
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT
- Civitai (pagina oficial): https://civitai.com/models/3045473
- Licencia (perfil del autor en Civitai): https://civitai.com/user/NineCrowns
- RunningHub Global - LoRA: https://www.runninghub.ai/model/public/2120440207093829634
- RunningHub Global - Workflow ComfyUI: https://www.runninghub.ai/workflow/2120529971210174465
- RunningHub Global - WebApp: https://www.runninghub.ai/ai-detail/2120530037594562562
- RunningHub China - LoRA: https://www.runninghub.cn/model/public/2120453063944265730
- RunningHub China - Workflow: https://www.runninghub.cn/workflow/2120527543831977985
- RunningHub China - WebApp: https://www.runninghub.cn/ai-detail/2120527673297555458
