# QuantFunc/Qwen-Image-2.1-4bit

## Resumen

Qwen-Image-2.1-4bit es una cuantizacion de 4 bits del modelo de difusion Qwen-Image-2.1, desarrollado originalmente por el equipo Qwen (Alibaba) y empaquetado por QuantFunc. El modelo resuelve la generacion de imagenes a partir de texto (text-to-image) y la edicion de imagenes con multiples referencias (hasta 3 imagenes de referencia), manteniendo tipografia nitida en chino e ingles.

La relevancia de esta version cuantizada radica en su reduccion de huella: los pesos ocupan entre 3,51 y 3,91 GiB, alrededor de un 42-48 % menos que el baseline INT8 ConvRot nativo de ComfyUI (6,76 GiB) y aproximadamente 4 veces menos que en 16 bits. Ademas, incorpora la aceleracion de 4 pasos directamente en el checkpoint (sin necesidad de LoRA externo) y ofrece dos variantes segun la arquitectura de GPU: INT4 v3 para Turing, Ampere y Ada (SM75/SM86/SM89) y NVFP4 para Blackwell (SM120).

El resultado es un modelo utilizable en tarjetas de gama de consumo, incluida una RTX 5060 Ti de 8 GB, donde el autor reporta una aceleracion de hasta 22,67 veces frente al baseline nativo en generacion text-to-image de 4 pasos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion (pipeline `QwenImagePipeline` de diffusers); arquitectura interna no disponible |
| Parametros totales | No disponible (pesos cuantizados de 3,51-3,91 GiB en 4 bits) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | 4 bits: INT4 v3 (SM75/SM86/SM89) y NVFP4 (SM120) |
| Idiomas soportados | No disponibles como lista; la model card indica renderizado de texto en chino e ingles |
| Licencia | `other` (qwen-research), enlazada a la licencia de Qwen/Qwen-Image-2.1 |
| Formato de pesos | No disponible de forma explicita; el repositorio pesa 17,0 GB y se carga con diffusers |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base Qwen-Image-2.1 ni sus datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF/DPO). Lo que si se documenta es el proceso de cuantizacion realizado por QuantFunc: compresion a 4 bits de los pesos del modelo base con dos esquemas diferenciados, INT4 v3 para arquitecturas Turing, Ampere y Ada, y NVFP4 para Blackwell.

La innovacion tecnica destacable es doble. Por un lado, la aceleracion de 4 pasos esta integrada en el propio checkpoint, de modo que el muestreo se realiza en 4 pasos con `CFG = 1.0` y scheduler `res_multistep` o `simple`, sin apilar un LoRA de 4 pasos externo. Por otro, se ofrece una funcion de aceleracion multi-referencia (`refs_speedup`, activada por defecto en los flujos de trabajo de la version 0.0.30 del motor QuantFunc PC Engine) que reduce los tiempos de edicion con 2 y 3 imagenes de referencia.

## Capacidades

- Generacion de imagenes a partir de texto (text-to-image).
- Edicion de imagenes con multiples referencias, hasta 3 imagenes de referencia.
- Renderizado de tipografia en chino e ingles con alta nitidez.
- Fidelidad de sujeto consistente entre referencias.
- Muestreo acelerado en 4 pasos integrado en el checkpoint.
- Aceleracion multi-referencia (`refs_speedup`) para edicion con 2 y 3 referencias.
- Compatibilidad con ComfyUI mediante el nodo personalizado ComfyUI-QuantFunc.
- Compatibilidad con la libreria diffusers (`QwenImagePipeline`).
- No se documentan capacidades de vision, audio ni tool calling (no aplica a un modelo de difusion).

## Casos de uso

- Diseno publicitario impreso y digital: generacion de carteles y anuncios (la model card muestra ejemplos de diseno floral y poster gastronomico chino) con texto legible en chino e ingles, gracias al renderizado tipografico bilingue.
- Edicion de producto con multiples referencias: combinar hasta 3 imagenes de referencia para mantener la consistencia del sujeto en variaciones de producto, aprovechando `refs_speedup` para reducir el tiempo de iteracion.
- Generacion de imagenes en equipos de gama de consumo: despliegue local en una RTX 5060 Ti de 8 GB con NVFP4, donde el checkpoint cabe en 5,14 GiB de VRAM pico y logra 1,34 s por imagen a 4 pasos (frente a 30,34 s del baseline nativo).
- Prototipado rapido en ComfyUI: flujos de trabajo de diseno iterativo en 4 pasos con `CFG = 1.0`, sin necesidad de gestionar LoRA externos, usando el nodo ComfyUI-QuantFunc.
- Retratos y fotografia generativa: la model card incluye ejemplos de retrato; util para agencias que necesitan bocetos fotograficos de alta fidelidad sin infraestructura de GPU de datacenter.
- Servicios de generacion de imagenes en servidores con GPUs antiguas: la variante INT4 v3 funciona en Tesla T4 de 15 GB (Turing), reduciendo el coste de inferencia frente a GPUs de ultima generacion.
- Pipelines de edicion automatizada de imagenes en produccion: integracion via diffusers o el SDK de Python de QuantFunc para procesar lotes de imagenes con referencias multiples.

## Benchmarks y rendimiento

Los datos publicados comparan QuantFunc 4-bit frente al baseline nativo de ComfyUI `UNETLoader` con INT8 ConvRot (6,76 GiB de pesos) y el LoRA oficial de 4 pasos adjunto, usando la misma condicion, semillas y planificacion de muestreo. El motor utilizado es QuantFunc PC Engine >= 0.0.30.

| GPU (arquitectura) | Formato | `t2i_1k` 4-step | `edit_2ref` (sin / con `refs_speedup`) | `edit_3ref` (sin / con `refs_speedup`) | VRAM pico nativo → 4-bit (t2i / rs1 / edit_3ref) |
|---|---|---:|---:|---:|---:|
| Turing SM75 (RTX 20-series / Tesla T4 15 GB) | INT4 v3 | 4,21x (19,93 s → 4,73 s) | 7,59x (8,25 s) / 10,20x (6,14 s) | 8,47x (11,05 s) / 10,96x (8,53 s) | 12,86 → 6,59 / 10,26 / 12,70 GiB |
| Ampere SM86 (RTX 30-series / NVIDIA A10 24 GB) | INT4 v3 | 1,70x (2,68 s → 1,58 s) | 2,00x (3,07 s) / 2,63x (2,34 s) | 2,07x (4,01 s) / 2,58x (3,22 s) | 9,03 → 6,62 / 10,40 / 12,80 GiB |
| Ada SM89 (RTX 40-series / L40S 48 GB) | INT4 v3 | 1,59x (0,83 s → 0,52 s) | 1,60x (1,04 s) / 2,12x (0,78 s) | 1,66x (1,35 s) / 2,04x (1,10 s) | 17,08 → 6,83 / 10,59 / 13,02 GiB |
| Blackwell SM120 (RTX 50-series / RTX PRO 6000) | NVFP4 | 1,60x (0,52 s → 0,33 s) | 1,65x (0,63 s) / 2,21x (0,47 s) | 1,77x (0,78 s) / 2,16x (0,64 s) | 17,32 → 7,16 / 10,95 / 13,37 GiB |
| Windows SM120 (RTX 5060 Ti 8 GB) | NVFP4 | 22,67x (30,34 s → 1,34 s) | 5,79x (6,56 s) / 9,23x (4,12 s) | No disponible | 6,39-6,95 → 5,14 GiB (-1,82 GiB) |

Resumen de mejoras del autor: reduccion de peso del 42,1 % (NVFP4, 1,73x) y del 48,0 % (INT4 v3, 1,92x) frente a INT8 ConvRot; ahorro de hasta 10,25 GiB de VRAM pico; aceleracion de 1,59x a 8,47x sin `refs_speedup` y de 2,04x a 10,96x con el activado. No se han publicado resultados de benchmarks de calidad de imagen (FID, CLIP score u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 5,14 GiB pico en RTX 5060 Ti 8 GB (t2i NVFP4); 6,59-7,16 GiB pico en t2i segun arquitectura; entre 10,26 y 10,95 GiB con `refs_speedup`; hasta 13,37 GiB en edicion con 3 referencias sin aceleracion.
- GPU compatibles: Turing SM75 (RTX 20-series, Tesla T4), Ampere SM86 (RTX 30-series, A10), Ada SM89 (RTX 40-series, L40S), Blackwell SM120 (RTX 50-series, RTX PRO 6000).
- Cabe en GPU de consumo: si, incluida la RTX 5060 Ti de 8 GB (variante NVFP4) y la RTX 20-series con variante INT4 v3.
- Opciones de despliegue: ComfyUI mediante el nodo ComfyUI-QuantFunc con QuantFunc PC Engine >= 0.0.30; Python mediante diffusers (`QwenImagePipeline`) y el SDK de Python de QuantFunc. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia estimada: 0,33 s por imagen a 4 pasos en Blackwell SM120; 0,52 s en Ada SM89; 1,58 s en Ampere SM86; 4,73 s en Turing SM75; 1,34 s en RTX 5060 Ti 8 GB.

## Comparativa con modelos similares

| Modelo | Formato de cuantizacion | Peso de los pesos | Pasos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| QuantFunc Qwen-Image-2.1-4bit | INT4 v3 / NVFP4 (4 bits) | 3,51-3,91 GiB | 4 (integrado) | qwen-research | Hugging Face, ComfyUI, diffusers |
| Baseline nativo ComfyUI INT8 ConvRot (Qwen-Image-2.1) | INT8 | 6,76 GiB | 4 con LoRA oficial externo | qwen-research | ComfyUI |
| Qwen-Image-2.1 en 16 bits | FP16/BF16 (no especificado) | ~4x mayor que la variante 4-bit | No disponible | qwen-research | Hugging Face |

No se dispone de datos de otros modelos de difusion de la misma categoria (por ejemplo, modelos de generacion de imagen con cuantizacion 4 bits de otros laboratorios) en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia `qwen-research`: no es licencia permisiva; hay que consultar los terminos del enlace a la licencia de Qwen/Qwen-Image-2.1 antes de cualquier uso comercial.
- La cuantizacion a 4 bits puede introducir perdida de calidad frente al modelo en 16 bits; no se publican metricas de calidad (FID, CLIP) en la informacion disponible.
- No se debe apilar un LoRA de 4 pasos externo sobre estos checkpoints, ya que la aceleracion de 4 pasos esta integrada y el apilado puede degradar los resultados.
- La variante INT4 v3 solo es compatible con SM75/SM86/SM89 y la NVFP4 solo con SM120; elegir la variante correcta es imperativo.
- Los tiempos de edicion con 3 referencias en Blackwell (RTX 5060 Ti 8 GB) no se reportan.
- No hay datos sobre sesgos, riesgo de alucinacion visual o idiomas adicionales al chino e ingles; la lista de idiomas soportados figura como no disponible.
- No se documentan restricciones especificas de contenido ni evaluaciones de seguridad en la informacion disponible.
- Latinencia y throughput solo estan medidos en el motor QuantFunc PC Engine; el rendimiento en diffusers o en otros backends no esta documentado.

## Enlaces

- Hugging Face: https://huggingface.co/QuantFunc/Qwen-Image-2.1-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1/blob/main/LICENSE
- Sitio web: https://www.quantfunc.com/
- ComfyUI-QuantFunc (repositorio): https://github.com/QuantFunc/ComfyUI-QuantFunc
- Python SDK: https://github.com/QuantFunc/Quantfunc-Python-SDK
- Perfil en Hugging Face: https://huggingface.co/QuantFunc
- ModelScope: https://www.modelscope.cn/profile/QuantFunc
- Civitai: https://civitai.com/user/quantfunc
- Discord: https://discord.gg/jCp9TpFWcn
- Showcase de imagenes (1): https://huggingface.co/QuantFunc/Qwen-Image-2.1-4bit/resolve/main/assets/qwen21_show.webp
- Showcase de imagenes (2): https://huggingface.co/QuantFunc/Qwen-Image-2.1-4bit/resolve/main/assets/qwen21_show2.webp
- Showcase de imagenes (3): https://huggingface.co/QuantFunc/Qwen-Image-2.1-4bit/resolve/main/assets/qwen21_show3.webp
- Showcase de imagenes (4): https://huggingface.co/QuantFunc/Qwen-Image-2.1-4bit/resolve/main/assets/qwen21_show4.webp
