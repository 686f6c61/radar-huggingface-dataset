# NidAll/MOSS-Image-SFT-4step-Merged

## Resumen

MOSS-Image SFT 4-step Merged es un checkpoint de generacion de imagenes (text-to-image) publicado por el usuario NidAll en Hugging Face. No se trata de un modelo entrenado desde cero, sino de una fusion (merge) de dos artefactos existentes: el modelo base OpenMOSS-Team/MOSS-Image-SFT y la LoRA de destilacion a 4 pasos de lvladikov (MOSS-SFT-Distill-4step-LoRA). El resultado es un unico fichero de pesos que ya incorpora la LoRA, de modo que no es necesario cargar un nodo LoRA adicional en ComfyUI.

El objetivo del modelo es acelerar la inferencia de MOSS-Image reduciendo el numero de pasos de muestreo a 4, manteniendo la calidad del modelo SFT original. Se distribuye en dos variantes: BF16 (10,16 GB) e INT8 con rotacion ConvRot (5,41 GB), esta ultima pensada para GPUs NVIDIA con tensor cores INT8 (SM 7.5 o superior) y una version de ComfyUI con soporte nativo de int8_tensorwise y ConvRot.

Es relevante para desarrolladores que despliegan generacion de imagenes en ComfyUI y necesitan latencias bajas: la destilacion a 4 pasos reduce drasticamente el coste computacional frente a los muestreos de decenas de pasos habituales. El autor advierte explicitamente de que no es un producto oficial de OpenMOSS ni de Comfy-Org. La licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de difusion text-to-image, MOSS-Image; detalles de backbone no especificados en la informacion) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica a text-to-image) |
| Tipos de cuantizacion | BF16; INT8 tensorwise con ConvRot (rotacion Hadamard por grupos de 256, simetrica por fila con mseclip) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16 e INT8) |

## Arquitectura y entrenamiento

El checkpoint es el resultado de fusionar la LoRA `moss_sft_4step_rank_64_lora_comfyui.safetensors` (rank 64, revision 2ec5241400bf) sobre los pesos BF16 de `moss_image_sft_bf16.safetensors` (Comfy-Org/MOSS-Image, revision 2929efe3cdd5). La fusion se realiza en fp32 con fuerza 1.0 aplicando la regla de runtime de ComfyUI `W + (alpha / rank) * up @ down`, y el resultado se redondea una sola vez a BF16 desde fp32. La variante INT8 se genera a partir de la fusion fp32 mediante rotacion Hadamard regular por grupos (ConvRot, grupo de 256) y cuantizacion INT8 simetrica por fila con mseclip, replicando la seleccion de capas y los metadatos del fichero INT8 oficial de Comfy-Org.

El autor documenta verificaciones de integridad: en BF16, la cabecera es identica a la del base, 211 tensores son byte a byte identicos y 168 tensores fusionados equivalen exactamente a bf16(W + ΔW) (mediana de ‖ΔW‖/‖W‖ de 0,0014). En INT8, la cabecera y todos los metadatos `comfy_quant` son identicos al fichero oficial, y las 168 capas cuantizadas reconstruyen el peso fp32 fusionado con un error relativo mediano de 0,0084 (maximo 0,0096), frente al 0,0086 del fichero oficial sobre el base sin fusionar. El sha256 remoto de ambos checkpoints coincide con los ficheros locales. El modelo se usa con 4 pasos, sampler `euler`, CFG 1 con BasicGuider y los sigmas manuales `1.0, 0.91, 0.717, 0.024, 0.0`.

## Capacidades

- Generacion de imagenes a partir de texto (text-to-image) con el modelo MOSS-Image SFT.
- Inferencia en 4 pasos de muestreo gracias a la LoRA de destilacion, con sampler `euler` y CFG 1.
- Resoluciones entrenadas de 768x512 a 1824x1024, tanto en orientacion horizontal como vertical, en multiplos de 16.
- Integracion directa en ComfyUI mediante el nodo Load Diffusion Model, sin nodo LoRA adicional.
- Variante INT8 para GPUs NVIDIA con tensor cores INT8 (SM 7.5+), con soporte nativo de int8_tensorwise y ConvRot en ComfyUI.
- No se documentan capacidades de vision, audio, tool calling, agentes ni razonamiento multilingue, por tratarse de un modelo de generacion de imagenes.

## Casos de uso

- Prototipado rapido de imagenes en ComfyUI: al no requerir nodo LoRA y usar 4 pasos, permite iterar sobre prompts con una latencia mucho menor que un muestreo completo, adecuado para exploracion de conceptos visuales.
- Generacion de ilustraciones en pipelines de contenido: la ventana de resoluciones entrenadas (hasta 1824x1024) cubre formatos horizontales y verticales habituales en blogs, redes y cabeceras web.
- Despliegue en GPUs de consumo: la variante INT8 de 5,41 GB reduce el requisito de VRAM y encaja en tarjetas con soporte de tensor cores INT8, lo que facilita ejecutar el modelo en estaciones de trabajo modestas.
- Generacion de assets para videojuegos o aplicaciones: la combinacion de 4 pasos y resoluciones multiplo de 16 permite producir lotes de imagenes de forma economica en terminos de computo.
- Automatizacion de banners y miniaturas: con CFG 1 y sigmas fijos, el comportamiento es determinista y facil de encadenar en scripts de generacion por lotes dentro de ComfyUI.
- Investigacion sobre destilacion de pasos: el checkpoint sirve como referencia reproducible para comparar la calidad de un muestreo de 4 pasos frente al modelo SFT original, dado que el autor documenta las comprobaciones de integridad de la fusion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: la variante BF16 ocupa 10,16 GB en disco y la INT8 5,41 GB; a ello hay que sumar la memoria de activaciones y del resto del pipeline de ComfyUI, no cuantificada en la informacion disponible.
- GPU recomendadas: para INT8 se requiere una GPU NVIDIA con tensor cores INT8 (SM 7.5 o superior), lo que incluye arquitecturas Turing, Ampere, Ada y Hopper (por ejemplo RTX 20xx en adelante, A100, H100).
- GPU de consumo: la variante INT8 esta pensada para caber en GPUs de consumo compatibles con SM 7.5+; la BF16 requiere tarjetas con al menos 10-12 GB de VRAM libre, aunque el dato exacto no esta disponible.
- Opciones de despliegue: ComfyUI con el nodo Load Diffusion Model; la variante INT8 necesita una version de ComfyUI con soporte nativo de int8_tensorwise y ConvRot. No se documentan otros runners (vLLM, llama.cpp, TGI) por tratarse de un modelo de difusion.
- Latencia y throughput: no disponibles; la model card solo indica que el muestreo se realiza en 4 pasos con sampler `euler`, CFG 1 y los sigmas manuales indicados.

## Comparativa con modelos similares

| Modelo | Tipo | Pasos | Formatos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NidAll/MOSS-Image-SFT-4step-Merged | text-to-image destilado | 4 | BF16, INT8 ConvRot | Apache-2.0 | Hugging Face (repo de 15,6 GB) |
| OpenMOSS-Team/MOSS-Image-SFT | text-to-image base (SFT) | no disponible | BF16 (y repack INT8 de Comfy-Org) | Apache-2.0 | Hugging Face |
| lvladikov/MOSS-SFT-Distill-4step-LoRA | LoRA de destilacion a 4 pasos | 4 | LoRA safetensors | Apache-2.0 | Hugging Face |

La comparativa se limita a los artefactos citados en la informacion disponible; no se dispone de datos de rendimiento comparado con otros modelos de generacion de imagenes.

## Limitaciones y advertencias

- No es un producto oficial de OpenMOSS ni de Comfy-Org; es una fusion y cuantizacion realizadas por un tercero (NidAll).
- Las limitaciones conocidas son las de la LoRA de destilacion; el autor remite a la model card de lvladikov/MOSS-SFT-Distill-4step-LoRA, no incluida en la informacion disponible.
- La variante INT8 exige GPU NVIDIA con SM 7.5+ y una version de ComfyUI con soporte nativo de int8_tensorwise y ConvRot; en entornos sin ese soporte no funcionara.
- Los ajustes de muestreo (4 pasos, `euler`, CFG 1, sigmas manuales `1.0, 0.91, 0.717, 0.024, 0.0`) deben mantenerse; desviarse de ellos puede degradar la calidad de forma no documentada.
- Las resoluciones de entrenamiento van de 768x512 a 1824x1024 en multiplos de 16; no se documenta el comportamiento fuera de ese rango.
- No se dispone de informacion sobre sesgos, idiomas soportados ni tasas de alucinacion visual; no hay datos de evaluacion cualitativa publicados en la informacion disponible.
- El repo tiene 0 descargas y 2 likes en el momento de la consulta, lo que indica una validacion comunitaria muy limitada.
- Licencia Apache-2.0: permite uso comercial, pero debe conservarse el aviso NOTICE de la LoRA de lvladikov y respetarse las atribuciones de OpenMOSS-Team y Comfy-Org.

## Enlaces

- Hugging Face: https://huggingface.co/NidAll/MOSS-Image-SFT-4step-Merged
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT
- LoRA de destilacion: https://huggingface.co/lvladikov/MOSS-SFT-Distill-4step-LoRA
- Repack de ComfyUI: https://huggingface.co/Comfy-Org/MOSS-Image
- Perfil del autor: https://huggingface.co/NidAll
