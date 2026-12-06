# Pavithrakarriamma/Qwen-Image-2.1-Uncensored-Omni-Quantized

## Resumen

Qwen-Image-2.1-Uncensored-Omni-Quantized es una familia de pesos cuantizados del modelo de difusion Qwen-Image-2.1 de Alibaba Qwen, publicada por el usuario Pavithrakarriamma (bajo la marca ChatR Labs). El repositorio no contiene un modelo entrenado desde cero, sino un adaptador LoRA de rango 128 (denominado Omni) fusionado sobre el modelo base a fuerza 1.0 y posteriormente cuantizado en multiples formatos. El objetivo declarado es ofrecer generacion texto-a-imagen y edicion de imagen sin los filtros de contenido del modelo original, en versiones ligeras que quepan en hardware de consumo.

El modelo resuelve el problema de desplegar un modelo de difusion de gran tamano en GPUs con VRAM limitada, ofreciendo variantes GGUF desde Q4_0 (4,20 GB) hasta BF16 (14,23 GB), ademas de FP8, INT8, NVFP4 y NF4. La arquitectura subyacente es la de Qwen-Image-2.1, un transformer de difusion con 7.115 millones de parametros totales en el transformador, segun los pesos safetensors del repositorio.

Es relevante ahora porque combina dos tendencias: la cuantizacion agresiva para democratizar modelos de imagen grandes, y la publicacion de variantes sin censura que interesan a investigadores de seguridad y a creadores que necesitan control total sobre el contenido generado. El repositorio incluye ademas LoRAs Turbo de 4 y 8 pasos, workflows de ComfyUI y un marco de evaluacion abierto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (text-to-image e image editing) basado en Qwen-Image-2.1, con adaptador LoRA rango 128 fusionado |
| Parametros totales | 7.115.124.736 (transformador) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_0), FP8 E4M3, INT8 ConvRot, NVFP4, FP8 torchao, NF4 bitsandbytes, INT8 bitsandbytes, BF16 safetensors |
| Idiomas soportados | no disponible |
| Licencia | qwen-research (licencia "other", enlazada en LICENSE del repo) |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo es un transformer de difusion para generacion y edicion de imagenes. Sobre el modelo base Qwen/Qwen-Image-2.1 se fusiono un adaptador LoRA de rango 128 (Omni) a fuerza 1.0, y el resultado se cuantizo en los formatos listados. El repositorio solo incluye los pesos del transformador: el text encoder, el processor y el VAE deben tomarse del repositorio base. Los pesos corresponden al checkpoint de entrenamiento en el paso 90.000 (step90000), y la model card menciona resultados de benchmark para los pasos 32.000 y 90.000.

La innovacion principal es la ingenieria de cuantizacion: se ofrecen builds especificos para ComfyUI (GGUF, FP8 E4M3, INT8 ConvRot, NVFP4) y para Diffusers (FP8 torchao, NF4 e INT8 de bitsandbytes), cada uno con su propio layout (265 o 297 tensores). Ademas se publican LoRAs Turbo que reducen la generacion de los 35 pasos estandar con CFG 5.0 a 8 pasos con CFG 1.0 (unas 6-7 veces mas rapido) o a 4 pasos con CFG 1.0. No se detallan en la informacion disponible los datos de entrenamiento, el numero de tokens ni si hubo RLHF o DPO.

## Capacidades

- Generacion de imagenes a partir de texto (text-to-image).
- Edicion de imagenes (image editing) con el mismo modelo.
- Generacion acelerada mediante LoRAs Turbo: 8 pasos con CFG 1.0 o 4 pasos con CFG 1.0, frente a 35 pasos con CFG 5.0.
- Funcionamiento sin filtros de contenido (variante "uncensored"), orientada a contenido sin restricciones.
- Despliegue en ComfyUI mediante workflows incluidos (text-to-image BF16, 8 pasos Turbo y 35 pasos).
- Despliegue en Diffusers con builds FP8, NF4 e INT8.
- Compatibilidad con multiples niveles de cuantizacion para ajustar calidad y VRAM.
- No se documentan capacidades de tool calling, agentes ni audio en la informacion disponible.

## Casos de uso

- Generacion de ilustraciones en estaciones de trabajo con GPU de consumo: usando el GGUF Q4_0 (4,20 GB) o Q5_K_M (5,21 GB) en ComfyUI, se puede generar imagen en GPUs con 8-12 GB de VRAM sin renunciar al pipeline completo.
- Edicion de imagenes por lotes en Diffusers: el build NF4 (3,67 GB) permite cargar el transformador en memoria reducida y aplicar edicion sobre un conjunto de imagenes dentro de un script Python.
- Prototipado rapido de conceptos visuales: con el LoRA Turbo de 4 pasos y CFG 1.0, la generacion es aproximadamente 6-7 veces mas rapida que el flujo estandar de 35 pasos, lo que agiliza la iteracion sobre prompts.
- Investigacion en seguridad y alineacion: al ser una variante sin censura, sirve para estudiar el comportamiento del modelo base ante prompts sensibles y comparar con la version filtrada.
- Creacion de contenido artistico sin restricciones tematicas: el modelo esta pensado para autores que necesitan control total sobre el resultado, incluyendo tematicas que los modelos censurados rechazan.
- Integracion en pipelines de ComfyUI para produccion de assets: los workflows incluidos y los formatos FP8/INT8 ConvRot permiten montar un nodo de generacion dentro de flujos automatizados de creacion de recursos graficos.
- Despliegue en entornos con VRAM muy ajustada: el build NVFP4 (4,20 GB) o el NF4 (3,67 GB) permiten ejecutar el modelo en GPUs de gama media-baja, a costa de cierta perdida de calidad.

## Benchmarks y rendimiento

La model card menciona la publicacion de resultados de benchmark para los pasos 32.000 y 90.000, un leaderboard comparativo y un estandar de evaluacion abierto (omni-eval), pero no se incluyen cifras numericas concretas en la informacion disponible.

No se han publicado resultados de benchmarks numericos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo transformador): desde aproximadamente 3,67 GB (NF4) y 4,20 GB (Q4_0, NVFP4) hasta 14,23 GB (BF16). Hay que sumar la memoria del text encoder y del VAE, que se toman del repositorio base.
- GPU recomendadas: para BF16, GPUs con 24 GB o mas (RTX 4090, A100, H100); para FP8 e INT8, GPUs con soporte de esos formatos (Ada Lovelace en adelante para FP8); para GGUF Q4/Q5, GPUs de consumo con 8-12 GB.
- Cabe en GPU de consumo: si, con los builds GGUF Q4_0/Q4_K_M/Q5_K_M/Q6_K, FP8, INT8 ConvRot y NVFP4, en tarjetas como RTX 3060, 4060, 4070 o 4090 segun el formato.
- Opciones de despliegue: ComfyUI (GGUF, FP8 E4M3, INT8 ConvRot, NVFP4, BF16), Diffusers (FP8 torchao, NF4, INT8 bitsandbytes, BF16), y GGUF tambien en Diffusers.
- Latencia y throughput: no se proporcionan cifras absolutas; la model card indica que el flujo Turbo de 8 pasos es aproximadamente 6-7 veces mas rapido que el estandar de 35 pasos con CFG 5.0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formatos | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen-Image-2.1-Uncensored-Omni-Quantized | 7.115 M (transformador) | no disponible | GGUF, safetensors (FP8, INT8, NVFP4, NF4, BF16) | qwen-research | Variante sin censura con LoRAs Turbo |
| Qwen/Qwen-Image-2.1 (base) | no disponible en la informacion | no disponible | safetensors | qwen-research | Modelo original con filtros; requiere text encoder, processor y VAE |
| Otros modelos de difusion cuantizados | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia qwen-research puede restringir el uso comercial; es necesario revisar el archivo LICENSE del repositorio antes de desplegar en produccion.
- La variante "uncensored" elimina los filtros de contenido, lo que implica riesgos legales y eticos segun la jurisdiccion y el uso; no es apta para aplicaciones dirigidas al publico general sin moderacion adicional.
- El repositorio solo contiene los pesos del transformador; el text encoder, el processor y el VAE deben obtenerse del modelo base, lo que anade pasos de configuracion y posibles incompatibilidades de version.
- Los builds NVFP4 e INT8 de bitsandbytes presentan notas de calidad en la model card: NVFP4 con menor calidad y el INT8 de bitsandbytes limitado a edicion de imagen.
- La cuantizacion agresiva (Q4_0, NF4, NVFP4) puede degradar la fidelidad de la imagen y la coherencia de los prompts.
- Riesgo de alucinacion visual y de sesgos heredados del modelo base y de los datos de entrenamiento; no se documentan evaluaciones de sesgo en la informacion disponible.
- No se especifican los idiomas soportados por el text encoder, por lo que el rendimiento multilingue es incierto.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo dia (2026-12-05), por lo que no hay validacion de la comunidad.
- El autor del repositorio (Pavithrakarriamma) no coincide con la marca ChatR Labs que aparece en la model card; conviene verificar la procedencia de los pesos antes de usarlos en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Pavithrakarriamma/Qwen-Image-2.1-Uncensored-Omni-Quantized
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1
- Playground de ChatR AI: https://thechatr.ai/playground
- Sitio de ChatR AI: https://thechatr.ai
- Codigo y estandar de evaluacion: https://github.com/chatrlabs/omni-eval
- Estandar de benchmark: https://github.com/chatrlabs/omni-eval/blob/main/STANDARD.md
- LoRA Turbo de 8 pasos: https://huggingface.co/chatrlabs/Qwen-Image-2.1-Uncensored-Omni-LoRA-v0.1/blob/main/chatrlabs-omni-turbo-8step-fp32.safetensors
