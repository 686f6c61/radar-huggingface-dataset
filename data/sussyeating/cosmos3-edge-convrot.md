# SUSSYEATING/Cosmos3-Edge-ConvRot

## Resumen

Cosmos3-Edge ConvRot es una distribucion cuantizada en INT8, INT6 e INT4 del modelo NVIDIA Cosmos3-Edge, publicada por el usuario SUSSYEATING el 17 de diciembre de 2026. Cosmos3-Edge es un modelo omnimodal de la familia Cosmos de NVIDIA que combina un transformer multimodal (MoT, mixture of transformers) con 336 capas lineales repartidas entre 168 capas para comprension (Understanding, VLM) y 168 para generacion (Generation, difusion), lo que permite ejecutar tanto generacion de imagen y video como razonamiento visual en un unico checkpoint.

El problema que resuelve esta publicacion es el consumo de VRAM y el tamano de los pesos del modelo base en BF16 (6,74 GB solo el transformer): la cuantizacion ConvRot reduce el checkpoint de 6,74 GB a 3,92 GB (INT8, -41,8 %), 3,40 GB (INT6, -49,6 %) o 2,69 GB (INT4, -60,1 %), con un unico formato de bit por tier en las 336 capas lineales y sin capas de fallback a mayor precision. El repo completo ocupa 10 GB.

Es relevante ahora porque permite ejecutar generacion y comprension multimodal en GPU de consumo mediante ComfyUI (nodo personalizado ComfyUI-Cosmos3 con kernels CUDA nativos de comfy-kitchen) sin depender de ramas git de diffusers o transformers, y porque la evaluacion publicada en una NVIDIA L4 de 24 GB muestra una fidelidad muy alta frente al baseline BF16 (agreement top-1 del 97,8 % en INT8 y 92,6 % en INT4, coseno de 0,9839 en text-to-image INT8).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal MoT (mixture of transformers): 336 capas lineales, 168 para Understanding (VLM) y 168 para Generation (difusion) |
| Parametros totales | No disponible en la informacion proporcionada (el transformer BF16 ocupa 6,74 GB) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 (`int8_tensorwise`), INT6 (`w6a8_int8`), INT4 (`asym_w4a8_int8`); 336/336 capas en un mismo ancho de bit por tier |
| Idiomas soportados | No disponible |
| Licencia | `openmdw1.1-license` (etiqueta `license: other`), https://openmdw.ai/license/1-1/ |
| Formato de pesos | Safetensors de archivo unico (`diffusion-single-file`); tres checkpoints: `cosmos3-edge-int8-convrot.safetensors` (3,92 GB), `cosmos3-edge-int6-convrot.safetensors` (3,40 GB), `cosmos3-edge-int4-convrot.safetensors` (2,69 GB) |

## Arquitectura y entrenamiento

La arquitectura subyacente es NVIDIA Cosmos3-Edge, un modelo omnimodal de tipo MoT que reparte sus 336 capas lineales en dos mitades simetricas: 168 capas dedicadas a comprension multimodal (Transformers, pipeline any-to-any) y 168 capas dedicadas a generacion por difusion (Diffusers). Este diseno permite que un unico safetensors alimente tanto el pipeline de generacion (Image-to-Video, Text-to-Image, Action Forward Dynamics y Action Inverse Dynamics) como el modelo de razonamiento multimodal, con y sin etiquetas think.

Esta distribucion no aporta datos sobre el entrenamiento original de Cosmos3-Edge (numero de tokens, composicion del dataset, RLHF o DPO), por lo que ese extremo queda no disponible. La innovacion tecnica anadida por SUSSYEATING es la cuantizacion ConvRot, que aplica rotaciones de grano fino equivalentes por bloque para reducir el error de cuantizacion agresiva, manteniendo un unico formato de bit en todas las capas (sin capas fallback) y usando como backend de inferencia los kernels CUDA nativos de `comfy-kitchen`, ya sea via el nodo personalizado ComfyUI-Cosmos3 o el script Python `cosmos3_convrot.py`. Los checkpoints se evaluaron comparandolos frente al baseline BF16 en una NVIDIA L4 de 24 GB a traves de cinco modalidades.

## Capacidades

- Text-to-Image (T2I) con resoluciones documentadas de 640x640 y 832x480.
- Image-to-Video (I2V) y, por extension, Text-to-Video, con generacion de secuencias de hasta 121 fotogramas.
- Multimodal VLM Understanding: respuesta sobre imagen y texto, con soporte de razonamiento extendido mediante etiquetas think y modo plano.
- Action Forward Dynamics (AFD): prediccion de videos condicionados por acciones (evaluado en datos UMI, 32 fotogramas).
- Action Inverse Dynamics (AID): inferencia de trayectorias de accion a partir de video (evaluado en conduccion autonoma, trayectorias de 9 dimensiones).
- Pipeline `any-to-any` declarado en la ficha de Hugging Face.
- Ejecucion en ComfyUI mediante el nodo ComfyUI-Cosmos3 y en Python con `comfy-kitchen`.
- Integracion con ecosistemas diffusers y transformers para tareas de generacion y de comprension respectivamente.

## Casos de uso

- Generacion de video a partir de imagen en estacion de trabajo de consumo: el tier INT8 reduce la VRAM pico en I2V de 13,28 GB (BF16) a 10,47 GB, y a 9,29 GB con INT4, permitiendo generar clips de 121 fotogramas en tarjetas de 12-16 GB mediante ComfyUI con una caida de fidelidad medida muy pequena (coseno 0,9936 en INT8 y 0,9854 en INT4 frente al baseline BF16).
- Previsualizacion de ideas creativas en produccion audiovisual: con text-to-image a 640x640 y 832x480 y un coste de 9,7 s (INT8) o 10,7 s (INT4) frente a 7,6 s en BF16, el modelo permite iterar prompts rapido en una L4 o GPU equivalente sin reservar un nodo de alta capacidad.
- Comprension visual de escenas para agentes: el modo VLM Understanding con razonamiento extendido (etiquetas think) y acuerdo top-1 del 97,8 % (INT8) frente al BF16 permite analizar imagenes en pipelines de agentes cuyas restricciones de memoria impiden cargar el checkpoint completo en precision nativa.
- Robotica basada en aprendizaje por imitacion: el modo Action Forward Dynamics evaluado en UMI (32 fotogramas) obtiene coseno 0,99994, SSIM 0,9968 y 46,46 dB PSNR con INT8, lo que lo hace viable para simular el efecto de una accion sobre la observacion antes de ejecutarla en un robot de laboratorio.
- Planificacion de trayectorias en conduccion autonoma: el modo Action Inverse Dynamics extrae trayectorias de 9 dimensiones a partir de video, con coseno 0,999993 y MAE de 0,00140 en INT8, util en pipelines de anotacion automatica o de verificacion de maniobras.
- Prototipado integrado generacion + comprension en ComfyUI: al cargar un unico safetensors que cubre T2V, I2V, T2I (con length=1) y razonamiento VLM, un flujo puede generar un fotograma, analizarlo y decidir el siguiente paso sin cambiar de modelo ni instalar ramas especificas de diffusers o transformers.
- Despliegue en contenedor de bajo perfil: con checkpoints de 2,69-3,92 GB, el modelo cabe en disco y en memoria unificada de laptops con GPU integrada o en nodos edge modestos, siempre que se acepte la cuantizacion (opcion INT6 con 98,1 % de agreement top-1).
- Investigacion academica reproducible: los JSON de metricas y las comparativas visuales de las cinco modalidades permiten validar cuantizaciones alternativas contra el baseline BF16 con muy poco gasto de VRAM y tiempo.

## Benchmarks y rendimiento

Los resultados publicados se midieron en una NVIDIA L4 de 24 GB, comparando los tres tiers contra el baseline BF16. El baseline no tiene numeros absolutos, que quedan como referencia.

### Razonamiento multimodal (6 sondas, con y sin etiquetas think)

| Tier | KL media | Acuerdo top-1 | VRAM pico |
|---|---|---|---|
| BF16 Baseline | ref | ref | 5,46 GB |
| INT8 ConvRot | 0,00308 | 97,8 % | 4,13 GB |
| INT6 ConvRot | 0,00560 | 98,1 % | 3,89 GB |
| INT4 ConvRot | 0,04436 | 92,6 % | 3,53 GB |

### Image-to-Video (832x480; 121f oficial y 49f no vista)

| Tier | Oficial 121f: Cos / SSIM / PSNR / LPIPS | No vista 49f: Cos / SSIM / PSNR / LPIPS | Tiempo (121f / 49f) | VRAM pico |
|---|---|---|---|---|
| BF16 Baseline | ref | ref | 119,8 s / 44,3 s | 13,28 GB |
| INT8 ConvRot | 0,99360 / 0,7819 / 24,92 dB / 0,0775 | 0,99789 / 0,9271 / 29,39 dB / 0,0186 | 111,0 s / 41,2 s | 10,47 GB |
| INT6 ConvRot | 0,99431 / 0,8143 / 25,43 dB / 0,0731 | 0,99762 / 0,9227 / 28,86 dB / 0,0195 | 111,8 s / 41,7 s | 10,02 GB |
| INT4 ConvRot | 0,98535 / 0,6700 / 21,29 dB / 0,1464 | 0,99699 / 0,9075 / 27,85 dB / 0,0234 | 111,7 s / 41,7 s | 9,29 GB |

### Text-to-Image (3 escenas a 640x640 y 832x480)

| Tier | Cos media | SSIM media | PSNR media | LPIPS medio | Tiempo | VRAM pico |
|---|---|---|---|---|---|---|
| BF16 Baseline | ref | ref | ref | ref | 7,6 s | 9,70 GB |
| INT8 ConvRot | 0,98388 | 0,90768 | 23,06 dB | 0,0599 | 9,7 s | 6,89 GB |
| INT6 ConvRot | 0,97052 | 0,84342 | 20,04 dB | 0,1191 | 10,7 s | 6,43 GB |
| INT4 ConvRot | 0,94692 | 0,70972 | 16,58 dB | 0,2294 | 10,7 s | 5,70 GB |

### Action Forward Dynamics (UMI, 32f) y Action Inverse Dynamics (AV, 9 dim x 2 clips)

| Tier | AFD: Cos / SSIM / PSNR / LPIPS | AID: Cos / MAE / RMSE de trayectoria | Tiempo AID |
|---|---|---|---|
| BF16 Baseline | ref | ref | 42,6 s |
| INT8 ConvRot | 0,99994 / 0,9968 / 46,46 dB / 0,0012 | 0,999993 / 0,00140 / 0,00193 | 39,1 s |
| INT6 ConvRot | 0,99978 / 0,9904 / 41,74 dB / 0,0032 | 0,999992 / 0,00154 / 0,00211 | 39,3 s |
| INT4 ConvRot | 0,99643 / 0,9215 / 30,37 dB / 0,0312 | 0,999976 / 0,00287 / 0,00396 | 39,3 s |

No se han publicado benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Tamanos de checkpoint: 3,92 GB (INT8), 3,40 GB (INT6) y 2,69 GB (INT4); el repositorio completo ocupa 10,0 GB.
- VRAM pico medida en NVIDIA L4 (24 GB): VLM Understanding 4,13 GB (INT8), 3,89 GB (INT6) y 3,53 GB (INT4); I2V 10,47 / 10,02 / 9,29 GB; T2I 6,89 / 6,43 / 5,70 GB.
- GPU recomendadas: NVIDIA L4 de 24 GB (la referencia de la evaluacion), tarjetas Ampere, Ada o Hopper (RTX 30/40, A100, H100) con backend CUDA compatible con `comfy-kitchen`.
- Cabe en tarjetas de consumo: si, en tarjetas de 12 GB o superior para I2V a 832x480 y 121 fotogramas con INT8/INT6/INT4; en 8 GB solo caben las modalidades de menor pico (VLM Understanding y T2I con INT4, 5,70 GB).
- Opciones de despliegue: ComfyUI con el nodo personalizado ComfyUI-Cosmos3 (Registry: `comfy node install comfyui-cosmos3`), o Python directo con `cosmos3_convrot.py` y kernels CUDA de `comfy-kitchen`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados en L4: I2V 121 fotogramas aprox. 111 s (frente a 119,8 s de BF16), I2V 49 fotogramas aprox. 41-42 s (frente a 44,3 s), T2I aprox. 9,7-10,7 s (frente a 7,6 s), AID aprox. 39 s (frente a 42,6 s). No se publica throughput en fotogramas por segundo ni batched.

## Comparativa con modelos similares

| Modelo | Tamano de pesos | Tipo | Licencia | Notas |
|---|---|---|---|---|
| Cosmos3-Edge ConvRot INT8 (este) | 3,92 GB | Transformer MoT cuantizado INT8 | openmdw1.1-license | 97,8 % agreement top-1 y coseno 0,9839 en T2I frente al BF16 |
| Cosmos3-Edge ConvRot INT6 (este) | 3,40 GB | Transformer MoT cuantizado INT6 | openmdw1.1-license | 98,1 % agreement top-1 y coseno 0,9705 en T2I |
| Cosmos3-Edge ConvRot INT4 (este) | 2,69 GB | Transformer MoT cuantizado INT4 | openmdw1.1-license | 92,6 % agreement top-1 y coseno 0,9469 en T2I |
| nvidia/Cosmos3-Edge (modelo base) | 6,74 GB transformer en BF16 | Transformer MoT sin cuantizar | no disponible | Baseline de la evaluacion; VLM 5,46 GB, I2V 13,28 GB y T2I 9,70 GB de VRAM pico |

No se dispone de datos de modelos comparables alternativos (mismo tamano o misma tarea) en la informacion proporcionada.

## Limitaciones y advertencias

- Solo tres tiers de cuantizacion: no existe version FP8 ni BF16 en esta publicacion, y cualquier degradacion inferior a INT6 afecta notablemente a T2I (PSNR 16,58 dB y LPIPS 0,2294 en INT4 frente a 23,06 dB y 0,0599 en INT8).
- Session de I2V con perdida mayor en secuencias oficiales que en escenas no vistas (SSIM 0,6700 en INT4 frente a 0,8143 en INT6 y 0,7819 en INT8), lo que sugiere sensibilidad a ciertas distribuciones de datos.
- El razonamiento multimodal pierde mas acuerdo con INT4 (92,6 % frente a 97,8 % en INT8), por lo que para VLM en produccion se recomienda INT8 o INT6.
- No se publica informacion sobre sesgos, idiomas soportados ni tasas de alucinacion; no hay ficha detallada de datos de entrenamiento en este repositorio.
- Licencia `openmdw1.1-license`: es necesario revisar el texto completo en https://openmdw.ai/license/1-1/ antes de un uso comercial; el campo `license` de Hugging Face figura como `other`.
- La inferencia depende de kernels CUDA nativos de `comfy-kitchen` y del nodo ComfyUI-Cosmos3; no hay soporte documentado para backends CPU, ROCm u otros aceleradores.
- No hay evidencia de que el repositorio mantenga actualizaciones continuadas: solo tiene 168 descargas y 0 likes en la fecha consultada, lo que aconseja fijar una revision concreta en produccion.
- Es un modelo derivado de un modelo base con sus propias limitaciones (riesgo de salida inapropiada en promptsinadecuados, sesgos de videos sinteticos); al ser cuantizacion agresiva de un modelo de generacion de video, se recomienda supervision humana del resultado antes de su difusion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SUSSYEATING/Cosmos3-Edge-ConvRot
- Modelo base: https://huggingface.co/nvidia/Cosmos3-Edge
- Nodo ComfyUI-Cosmos3: https://github.com/SUSSYEATING/ComfyUI-Cosmos3
- Registro de ComfyUI: https://registry.comfy.org/nodes/comfyui-cosmos3
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Metricas de evaluacion: `./metrics/cosmos3_edge_eval_summary.json` (en el repositorio)
- Script de inferencia: `./cosmos3_convrot.py` (en el repositorio)
