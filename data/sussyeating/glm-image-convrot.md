# SUSSYEATING/GLM-Image-ConvRot

## Resumen

GLM-Image ConvRot (INT8, INT6 e INT4) es un conjunto de checkpoints cuantizados en formato de archivo unico para ComfyUI del modelo generativo zai-org/GLM-Image, un sistema hibrido que combina un VLM autorregresivo de 9B con un decodificador de difusion DiT de 7B (16B de parametros en total, 34,08 GB en BF16). Lo desarrolla el usuario SUSSYEATING y esta orientado a text-to-image, image-to-image, edicion de imagenes y transferencia de estilo, con soporte de tipografia densa, infografias e imagenes bilingues zh/en.

Su relevancia es practica: reduce el peso del modelo entre un 46,9% (INT8, 18,10 GB) y un 67,4% (INT4, 11,10 GB), con el pico de VRAM bajando de 40,56 GB en BF16 a 24,60 GB (INT8), 21,98 GB (INT6) y 18,54 GB (INT4) a 1024x1024 y 50 pasos de DiT. Ademas reduce el tiempo de DiT de 22,05 s a 17,7-18,4 s, con metricas de fidelidad frente al baseline BF16 documentadas (PSNR DiT-only, SSIM y precision top-1 del VLM por teacher forcing).

La cuantizacion aplica ConvRot solo a las capas lineales del DiT de 7B y del VLM/ViT de 9B; embeddings, cabezas de salida, el codificador tipografico ByT5 y el VAE permanecen sin cuantizar (~1,68 GB de archivos de soporte descargados de zai-org/GLM-Image en la primera ejecucion).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: VLM autorregresivo de 9B (generador de tokens visuales) + decodificador de difusion DiT de 7B |
| Parametros totales | ~16B (9B VLM + 7B DiT) en el modelo base zai-org/GLM-Image |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 tensorwise, INT6 (w6a8_int8), INT4 (asym_w4a8_int8), con metodo ConvRot sobre capas lineales |
| Idiomas soportados | zh, en |
| Licencia | MIT |
| Formato de pesos | safetensors (archivo unico, diffusion-single-file) |

## Arquitectura y entrenamiento

El modelo base zai-org/GLM-Image es un sistema hibrido de dos etapas: un VLM autorregresivo de 9B que actua como prior y genera tokens visuales, seguido de un decodificador DiT de 7B que difumina sobre esa representacion. ConvRot no reentrena nada: cuantiza post-entrenamiento las capas lineales de ambos componentes (9B y 7B) y deja sin cuantizar los embeddings, las cabezas de salida, el codificador ByT5 (usado para tipografia) y el VAE. Los archivos de soporte (~1,68 GB) se descargan de zai-org/GLM-Image en la primera ejecucion.

No se especifican en la informacion disponible los datos de entrenamiento (tokens, composicion del dataset, uso de RLHF o DPO) del modelo base, ni innovaciones como decodificacion especulativa o atencion lineal. La innovacion verificable de esta publicacion es el esquema de cuantizacion (ConvRot) con tres niveles de compromiso calidad/memoria y su integracion con el streaming de pesos DynamicVRAM de ComfyUI (ComfyUI >= v0.45.0, via comfy-kitchen).

## Capacidades

- Text-to-image en resoluciones como 1024x1024 y 1280x768, con 50 pasos de DiT y guidance_scale=1.5 en los ejemplos publicados.
- Image-to-image y edicion de imagenes de una sola entrada (cambio de estacion, iluminacion, etc.).
- Transferencia de estilo (ilustracion a tinta y acuarela).
- Preservacion de identidad: mantener un sujeto de referencia en una escena nueva.
- Consistencia multiimagen y multisujeto (por ejemplo, un reloj dentro de una cabina).
- Generacion de tipografia y texto en imagen (posters tipo "Alps Express") con codificador ByT5 sin cuantizar.
- Infografias densas y escenas macro detalladas (reloj mecanico).
- Contenido bilingue chino/ingles dentro de la misma imagen.
- Modo "AR Prior Only": generacion solo con el VLM, sin decodificador DiT.
- Integracion en ComfyUI mediante nodos dedicados para cada modalidad y un stack de referencias.
- Uso standalone con diffusers a traves de `glm_image_convrot.py`.
- No se documentan capacidades de tool calling, function calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Prototipado rapido de ilustraciones en un PC con RTX 4090 o similar de 24 GB: el tier INT6 (21,98 GB de pico) entra en GPUs de 24 GB, permitiendo generar a 1024x1024 con 50 pasos sin salir del equipo.
- Edicion de fotografia geopolitica: convertir una imagen de una cabina en hora dorada a una version invernal crepuscular con el nodo de edicion I2I, util para fondos de producto y catalogos estacionales sin fotografo.
- Carteleria y tipografia: posters con texto en chino e ingles en la misma pieza gracias al codificador ByT5 no cuantizado, adecuado para material promocional de mercados asiaticos y europeos.
- Infografias y material divulgativo: generar infografias densas para presentaciones o blogs, donde el modo INT8 conserva PSNR de 45,92 dB en la cabina de referencia frente a INT4 (32,41 dB).
- Transferencia de estilo para ilustracion editorial: convertir fotos en estilo acuarela y tinta a traves del nodo de estilo, con coste de memoria de 21,98 GB en INT6.
- Coherencia de marca o producto: colocar un reloj o un objeto concreto en una escena distinta manteniendo consistencia multisujeto, util para mockups publicitarios.
- Integracion en un pipeline Node/API con ComfyUI: el pack ComfyUI-GLM-Image mas el streaming DynamicVRAM permiten servir el modelo en GPUs de 8 a 96 GB, desde una RTX 3060 de 12 GB usando INT4 (18,54 GB de pico, con streaming) hasta una RTX PRO 6000 de 96 GB.
- Investigacion sobre cuantizacion de modelos generativos hibridos: los tres tiers con metricas PSNR/SSIM y teacher-forced top-1/KL permiten medir el impacto de ConvRot frente a BF16.

## Benchmarks y rendimiento

Evaluacion del autor en RTX PRO 6000 Blackwell 96 GB, 1024x1024, 50 pasos de DiT, frente a BF16 de zai-org/GLM-Image (no hay MMLU, HumanEval ni GSM8K porque el modelo es de generacion de imagen):

| Tier | Pico VRAM | Tiempo DiT | PSNR DiT-only (cabin / poster / watch) | SSIM DiT-only | Top-1 VLM / KL |
|---|---|---|---|---|---|
| BF16 baseline | 40,56 GB | 22,05 s | referencia | 1,0000 | 100,0% / 0,0000 |
| INT8 ConvRot | 24,60 GB | 17,70 s | 45,92 / 43,44 / 40,26 dB | 0,9981 / 0,9970 / 0,9968 | 92,40% / 0,0902 |
| INT6 ConvRot | 21,98 GB | 18,41 s | 40,76 / 38,25 / 35,98 dB | 0,9967 / 0,9927 / 0,9934 | 91,55% / 0,0941 |
| INT4 ConvRot | 18,54 GB | 17,74 s | 32,41 / 28,56 / 29,46 dB | 0,9836 / 0,9607 / 0,9761 | 89,85% / 0,1017 |

Tomar con cautela: son mediciones del autor, en una sola GPU y sobre tres prompts; no hay benchmark publico independiente.

## Requisitos de hardware

- Pico de VRAM medido: 24,60 GB en INT8, 21,98 GB en INT6 y 18,54 GB en INT4 (frente a 40,56 GB en BF16) a 1024x1024 y 50 pasos.
- GPU de 96 GB: RTX PRO 6000 Blackwell, con cualquiera de los tres tiers; tambien A100/H100 de 80 GB.
- GPU de 24 GB: RTX 4090 / RTX 3090 caben en INT6 e INT4; INT8 (24,60 GB) queda justo por encima sin streaming.
- GPUs consumer de 12-16 GB: solo con el streaming de pesos DynamicVRAM de ComfyUI (compatible con 8-96 GB segun el autor), en INT4 es la opcion mas razonable.
- Requisitos: ComfyUI >= v0.45.0, GPU CUDA, paquete comfy-kitchen y el custom node ComfyUI-GLM-Image.
- Despliegue: ComfyUI (nativo, con DynamicVRAM); uso standalone con diffusers via `glm_image_convrot.py`. vLLM, llama.cpp, Ollama y TGI no aplican porque no es un LLM de texto.
- Latencia y throughput: DiT de 17,7-18,4 s por imagen de 1024x1024 en la RTX PRO 6000, practicamente independiente del tier. No hay datos de latencia en GPU menor.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Formato | Licencia | Estado |
|---|---|---|---|---|---|
| GLM-Image ConvRot INT8/INT6/INT4 | Hibrido VLM+DiT cuantizado | 9B + 7B | safetensors unico | MIT | disponible en este repo |
| zai-org/GLM-Image BF16 | Hibrido VLM+DiT sin cuantizar | 9B + 7B | safetensors | no disponible | disponible (modelo base) |
| Otras cuantizaciones de GLM-Image para ComfyUI | cuantizacion post-entrenamiento | no disponible | no disponible | no disponible | no disponible en la informacion buscada |

No se han encontrado en la informacion proporcionada otros modelos comparables de la misma categoria con datos verificables; el unico termino de comparacion solido es el propio BF16 de zai-org/GLM-Image, con las cifras de la tabla anterior.

## Limitaciones y advertencias

- Cuantizacion agresiva en INT4: la perdida de fidelidad es notable (PSNR 32,41 y 28,56 dB frente a 45,92 y 43,44 dB en INT8; SSIM de 0,9607 en el prompt de poster), lo que puede degradar tipografia y detalles finos.
- INT6 e INT4 mantienen un 91,55% y un 89,85% de top-1 del VLM en teacher forcing, por debajo del 92,40% de INT8; en prompts con texto o muchos sujetos la deriva es acumulativa.
- Riesgo de alucinacion visual y errores de texto en imagenes generadas: no hay filtro, evaluacion de seguridad ni metricas de alucinacion documentadas.
- Sesgos: no se describe la composicion del dataset ni sesgos demograficos o culturales del modelo base; el soporte multilingue se limita a zh y en.
- Longitud de contexto y detalles de entrenamiento del modelo base no disponibles en la informacion.
- Licencia MIT del cuantizado, pero el modelo base zai-org/GLM-Image no tiene licencia indicada en esta busqueda: verificar antes de uso comercial en produccion.
- Requiere ComfyUI >= v0.45.0, GPU CUDA y comfy-kitchen; el streaming DynamicVRAM en GPUs de 8-12 GB implica latencia adicional por la transferencia de pesos, no cuantificada.
- Dependencia de archivos de soporte (~1,68 GB) descargados en la primera ejecucion desde zai-org/GLM-Image: sin conexion la primera ejecucion falla.
- El repo pesa 44,3 GB porque incluye los tres tiers; en produccion conviene descargar solo el par DiT + VLM elegido.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SUSSYEATING/GLM-Image-ConvRot
- Modelo base: https://huggingface.co/zai-org/GLM-Image
- Custom node pack: https://github.com/SUSSYEATING/ComfyUI-GLM-Image
- ComfyUI Registry: https://registry.comfy.org/nodes/comfyui-glm-image
- Script standalone: `glm_image_convrot.py` (en el propio repo)
- Informes de metricas: `./metrics/glm_bf16.json`, `./metrics/glm_int8.json`, `./metrics/glm_int6.json`, `./metrics/glm_int4.json` (en el repo)
- Comparativas visuales: carpeta `./comparisons/` del repo
