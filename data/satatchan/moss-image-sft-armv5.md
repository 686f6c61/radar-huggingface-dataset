# satatchan/MOSS-Image-SFT-armV5

## Resumen

MOSS-Image-SFT-armV5 es un modelo de difusion para generacion y edicion de imagenes derivado de OpenMOSS-Team/MOSS-Image-SFT. Lo publica el usuario satatchan en Hugging Face y consiste en el transformer del modelo base con un LoRA llamado armV5 (procedente de akhaliq/MOSS-Image-Edit-HQ) fusionado a fuerza 1.0. El resto de ficheros del repositorio son los originales del proveedor, sin modificar.

El modelo resuelve la tarea de edicion de imagenes guiada por instrucciones, en la linea del modelo base MOSS-Image, y su interes practico esta en que ofrece una variante ya fusionada que puede cargarse directamente en ai-toolkit o en ComfyUI sin necesidad de aplicar el LoRA por separado. Ademas, incluye una version del transformer cuantizada a int8 en el formato propietario de Comfy-Org (convrot), pensada para despliegue en ComfyUI.

La informacion disponible es escasa: no hay model card detallada, ni datos de entrenamiento, ni benchmarks, ni licencia explicita mas alla de la referencia a la licencia del proveedor del modelo base. El repositorio ocupa 32,6 GB y el transformer cuenta con 5.082.308.624 parametros segun los safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (diffusion transformer) para generacion/edicion de imagenes, segun el pipeline MOSSImagePipeline de diffusers |
| Parametros totales | 5.082.308.624 (transformer; el repo completo incluye otros componentes) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (pesos originales) e int8 por fila con rotacion Hadamard en bloques de 256 (formato convrot de ComfyUI) |
| Idiomas soportados | no disponible |
| Licencia | no disponible (el autor indica que se aplica la licencia del proveedor del modelo base) |
| Formato de pesos | safetensors (diffusers); incluye variante int8 convrot en layout ComfyUI |

## Arquitectura y entrenamiento

El modelo es un diffusion transformer (DiT) para edicion de imagenes, integrado en diffusers mediante MOSSImagePipeline y heredado del modelo base OpenMOSS-Team/MOSS-Image-SFT. La unica modificacion respecto al original es la fusion del LoRA armV5 (akhaliq/MOSS-Image-Edit-HQ) en el transformer a fuerza 1.0; el resto de componentes (VAE, text encoder, scheduler, tokenizer) son los del proveedor sin cambios.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens o pasos, ni sobre tecnicas de alineacion (RLHF, DPO) aplicadas al modelo base. La innovacion tecnica documentada es la variante int8 convrot: las 168 capas lineales de los bloques se cuantizan a int8 por fila, con rotacion Hadamard en bloques de 256 y marcadores comfy_quant, mientras el resto de pesos permanece en bf16. El autor indica que se construyo con el mismo algoritmo que el fichero de Comfy-Org y se verifico contra el fichero de Comfy sobre los pesos SFT sin modificar.

## Capacidades

- Edicion de imagenes guiada por instrucciones, heredada del modelo base MOSS-Image-SFT.
- Generacion de imagenes a partir de prompts, segun el pipeline MOSSImagePipeline.
- Fusion de estilo/edicion especifica aportada por el LoRA armV5 (procedente de MOSS-Image-Edit-HQ).
- Carga directa en ai-toolkit mediante `model.name_or_path: satatchan/MOSS-Image-SFT-armV5`.
- Uso en ComfyUI con el fichero int8 convrot en `models/diffusion_models/`.
- Compatibilidad con el flujo de cuantizacion de ai-toolkit (`quantize: true`, `qtype: convrot8`).
- Soporte de tool calling, agentes, razonamiento multi-paso, vision, audio o modo thinking: no disponible (es un modelo de difusion de imagenes, no un LLM).

## Casos de uso

- Edicion de imagenes por instrucciones en produccion: el transformer fusionado permite aplicar el LoRA armV5 sin pasos adicionales de merge, lo que simplifica pipelines de edicion automatizada de fotos o ilustraciones.
- Prototipado rapido en ComfyUI: el fichero int8 convrot se coloca en `models/diffusion_models/` y reduce el uso de VRAM frente a bf16, adecuado para equipos con GPU de gama alta de consumo.
- Fine-tuning posterior con ai-toolkit: al estar ya fusionado, sirve como punto de partida estable para entrenar nuevos LoRA sobre la variante armV5 sin arrastrar la carga de aplicar el LoRA original.
- Generacion de variaciones de imagen con un estilo concreto: el LoRA armV5 aporta una direccion de edicion especifica que puede aprovecharse en tareas de retoque o restilizado por lotes.
- Evaluacion comparativa de LoRA de edicion: util para investigadores que quieran medir el efecto de la fusion a fuerza 1.0 frente a aplicar el LoRA en inferencia.
- Despliegue en entornos con VRAM limitada: la variante int8 convrot permite servir el modelo en GPUs donde el bf16 completo no cabria, manteniendo el resto de componentes en bf16.
- Integracion en pipelines de diffusers: al usar MOSSImagePipeline, puede encadenarse con otros componentes de diffusers para tareas de edicion multi-etapa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia, el transformer tiene 5.082.308.624 parametros; en bf16 son aproximadamente 10,2 GB solo para el transformer, a los que hay que sumar VAE, text encoder y activaciones. La variante int8 convrot reduce el peso de las capas lineales cuantizadas a la mitad aproximadamente en esas capas.
- GPU recomendadas: no disponible. Por tamano, se espera que requiera GPUs con 24 GB o mas de VRAM en bf16 (RTX 4090, A100, H100); la variante int8 podria caber en GPUs de 16-24 GB, aunque no hay confirmacion oficial.
- Cabe en GPU de consumo: probablemente en RTX 4090 (24 GB) con la variante int8; no confirmado para GPUs de 16 GB o menos.
- Opciones de despliegue: ComfyUI (fichero int8 convrot en `models/diffusion_models/`), ai-toolkit (`quantize: true`, `qtype: convrot8`), diffusers (MOSSImagePipeline con los pesos bf16).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| satatchan/MOSS-Image-SFT-armV5 | 5.082.308.624 (transformer) | no disponible | no disponible (licencia del proveedor) | Hugging Face, 34 descargas |
| OpenMOSS-Team/MOSS-Image-SFT (base) | no disponible en esta ficha | no disponible | no disponible | Hugging Face |
| akhaliq/MOSS-Image-Edit-HQ (origen del LoRA) | no disponible en esta ficha | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento para comparar con alternativas de la misma categoria; la comparativa se limita a la relacion de derivacion entre los tres modelos.

## Limitaciones y advertencias

- La model card es minima: no documenta dataset, proceso de entrenamiento, evaluacion ni limitaciones conocidas.
- Licencia no declarada de forma explicita; el autor remite a la licencia del proveedor del modelo base, por lo que el uso comercial depende de los terminos de OpenMOSS-Team/MOSS-Image-SFT.
- El LoRA armV5 se ha fusionado a fuerza 1.0 sin justificacion documentada; el efecto sobre la calidad de edicion no esta medido en la informacion disponible.
- La variante int8 convrot usa un formato propietario de Comfy-Org; su correcta carga fuera de ComfyUI o ai-toolkit no esta garantizada.
- Riesgo de sesgos y alucinaciones visuales inherente al modelo base, no cuantificado en esta ficha.
- Solo 34 descargas y 0 likes: modelo practicamente sin validacion por la comunidad.
- No hay informacion sobre idiomas de los prompts soportados.
- El repositorio ocupa 32,6 GB, lo que exige espacio en disco considerable para su descarga completa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/satatchan/MOSS-Image-SFT-armV5
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT
- Origen del LoRA: https://huggingface.co/akhaliq/MOSS-Image-Edit-HQ
- Referencia del formato int8 convrot: Comfy-Org/MOSS-Image (`moss_image_sft_int8_convrot.safetensors`)
