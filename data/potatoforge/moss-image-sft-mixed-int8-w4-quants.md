# PotatoForge/Moss-Image-SFT-Mixed-INT8-W4-Quants

## Resumen

Moss-Image-SFT-Mixed-INT8-W4-Quants es un paquete de cuantizaciones de un solo archivo del modelo de difusion MOSS-Image SFT (base: Comfy-Org/MOSS-Image), publicado por PotatoForge y orientado a su uso en ComfyUI. El objetivo es reducir el peso del checkpoint original a unos 4 GB mediante una mezcla de pesos INT8 y de 4 bits, de modo que el modelo pueda ejecutarse en GPUs de consumo con poca VRAM. El repositorio incluye dos variantes: v1 (W4A4 ConvRot MSE + INT8 ConvRot) y v2 (W4A8 GPTQ + INT8 ConvRot).

La relevancia actual radica en que permite ejecutar un modelo de generacion de imagenes de tipo diffusion en tarjetas de gama media o baja: el autor reporta pruebas en una NVIDIA GTX 1660 Super de 6 GB con 32 GB de RAM del sistema. La licencia es Apache 2.0 y los pesos se distribuyen en formato safetensors de un solo archivo, listo para colocarse en `ComfyUI/models/diffusion_models`.

No se dispone de informacion sobre arquitectura interna, numero de parametros del modelo base, longitud de contexto ni idiomas soportados en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de difusion text-to-image; detalles internos no publicados) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 ConvRot; W4A4 ConvRot MSE; W4A8 GPTQ (4 bits pesos, 8 bits activaciones) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (diffusion-single-file, compatible con ComfyUI) |

Detalles de los archivos incluidos:

| Archivo | Tamano | Esquema |
|---|---|---|
| `moss_image_sft_int8_mixed_v1.safetensors` | ~3,99 GB (3,72 GiB) | v1: 107 familias de tensores W4A4 ConvRot MSE + 61 familias INT8 ConvRot |
| `moss_image_sft_mixed_w4a8gptq_int8_v2.safetensors` | ~3,97 GB (3,70 GiB) | v2: 84 familias W4A8 GPTQ + 84 familias INT8 ConvRot |

## Arquitectura y entrenamiento

La informacion disponible describe unicamente el proceso de cuantizacion, no la arquitectura del modelo base MOSS-Image SFT. Se sabe que es un modelo de difusion para generacion de imagenes (pipeline `text-to-image`) y que la cuantizacion se realizo con la herramienta PotatoForge. En la variante v1 se aplica W4A4 ConvRot con minimizacion de error cuadratico medio (MSE) a 107 familias de tensores y se mantienen 61 familias en INT8 ConvRot. En la variante v2 se aplican 84 familias W4A8 GPTQ (pesos de 4 bits, activaciones de 8 bits) y 84 familias en INT8 ConvRot.

El autor indica que las decisiones de precision se validaron contra el modelo INT8 oficial y que el resto de tensores permanecen sin cambios. No se dispone de datos sobre el entrenamiento del modelo base: numero de tokens, composicion del dataset, uso de RLHF/DPO ni tecnicas de decodificacion especulativa. El flujo de trabajo recomendado emplea el LoRA DMD de 8 pasos de Lodestone (`lodestones/MOSS-Image-SFT-8-steps-dmd`) a fuerza 0.8, aunque dicho LoRA no se incluye en el repositorio.

## Capacidades

- Generacion de imagenes a partir de texto (text-to-image) mediante difusion.
- Ejecucion en ComfyUI como checkpoint de un solo archivo en `ComfyUI/models/diffusion_models`.
- Compatible con flujos de muestreo rapido: el autor reporta resultados con 8 o 12 pasos, CFG 1, sampler Euler / Simple, usando el LoRA DMD de 8 pasos a fuerza 0.8.
- La variante v2 requiere una version de ComfyUI con soporte para W4A8.
- No se documentan capacidades de vision, audio, tool calling, agentes, razonamiento multilingue ni modo de pensamiento; no aplican al tipo de modelo segun la informacion disponible.

## Casos de uso

- Generacion de imagenes en equipos con GPU de gama baja: al ocupar alrededor de 4 GB en disco y haberse probado en una GTX 1660 Super de 6 GB, permite crear ilustraciones o conceptos visuales en hardware de consumo sin necesidad de GPUs de datacenter.
- Prototipado de pipelines de difusion en ComfyUI: la integracion como diffusion-single-file simplifica la carga del modelo y permite iterar rapidamente con distintos samplers, resoluciones y LoRAs.
- Generacion rapida con pocos pasos: combinado con el LoRA DMD de 8 pasos a fuerza 0.8, sirve para producir imagenes en 8 o 12 pasos, adecuado para vistas previas y exploracion de ideas.
- Creacion de assets para proyectos personales o pequenos estudios: la licencia Apache 2.0 facilita el uso en proyectos comerciales y la redistribucion de los pesos cuantizados.
- Pruebas comparativas de cuantizacion: las dos variantes (v1 W4A4 y v2 W4A8 GPTQ) permiten evaluar el compromiso entre calidad y velocidad en un mismo flujo de trabajo.
- Despliegue en entornos con VRAM limitada pero RAM abundante: el escenario probado (6 GB de VRAM y 32 GB de RAM) es representativo de estaciones de trabajo modestas o portatiles con GPU dedicada de entrada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El unico dato de rendimiento reportado por el autor es una velocidad aproximada de 5,7 s/it en una NVIDIA GTX 1660 Super de 6 GB con 32 GB de RAM, con los ajustes de prueba de v1: 8/12 pasos, CFG 1, Euler / Simple y resolucion de 696 x 1048.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el autor lo probo en una GPU de 6 GB de VRAM (GTX 1660 Super) con 32 GB de RAM del sistema.
- GPU recomendadas: no disponibles; el unico hardware reportado es la GTX 1660 Super de 6 GB.
- Cabe en GPU de consumo: si, segun la prueba reportada en una GTX 1660 Super de 6 GB.
- Opciones de despliegue: ComfyUI (formato diffusion-single-file); la variante v2 necesita una version de ComfyUI con soporte W4A8. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: aproximadamente 5,7 s/it en GTX 1660 Super con 8/12 pasos, CFG 1, Euler / Simple y resolucion 696 x 1048 (variante v1).

## Comparativa con modelos similares

| Modelo | Tamano del archivo | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|
| PotatoForge/Moss-Image-SFT-Mixed-INT8-W4-Quants (v1) | ~3,99 GB | W4A4 ConvRot MSE + INT8 ConvRot | Apache 2.0 | Probado en GTX 1660 Super 6 GB |
| PotatoForge/Moss-Image-SFT-Mixed-INT8-W4-Quants (v2) | ~3,97 GB | W4A8 GPTQ + INT8 ConvRot | Apache 2.0 | Requiere ComfyUI con soporte W4A8 |
| Comfy-Org/MOSS-Image (modelo base) | no disponible | INT8 oficial (referencia) | no disponible en la informacion proporcionada | Modelo de referencia contra el que se valido la cuantizacion |

No se dispone de datos de parametros, contexto ni rendimiento de los modelos comparados en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 4 bits puede introducir perdida de calidad frente al modelo INT8 oficial; el autor indica que las precisiones se probaron contra el modelo INT8, pero no se publican metricas cuantitativas de calidad.
- La variante v2 requiere una version de ComfyUI con soporte para W4A8; sin ella no podra cargarse.
- El flujo de trabajo recomendado depende del LoRA DMD de 8 pasos de Lodestone, que no esta incluido en el repositorio; sin el, el comportamiento y la velocidad pueden diferir.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion visual, idiomas soportados ni limitaciones del modelo base.
- Aunque la licencia es Apache 2.0, el modelo base Comfy-Org/MOSS-Image tiene una licencia no especificada en la informacion disponible; conviene verificar sus terminos antes de un uso comercial.
- Los datos de rendimiento provienen de una unica GPU (GTX 1660 Super) y no son extrapolables a otros entornos sin medir.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/PotatoForge/Moss-Image-SFT-Mixed-INT8-W4-Quants
- Modelo base: https://huggingface.co/Comfy-Org/MOSS-Image
- Herramienta de cuantizacion PotatoForge: https://github.com/bakapotatolord/potatoforge-quantization
- LoRA DMD de 8 pasos (no incluido): https://huggingface.co/lodestones/MOSS-Image-SFT-8-steps-dmd
