# Xylolabs/Ming-Image-0.2-Design-GGUF

## Resumen

Ming-Image-0.2-Design-GGUF es una version cuantizada en formato GGUF del modelo de generacion de imagenes inclusionAI/Ming-Image-0.2-Design, publicada por Xylolabs. El paquete incluye el transformer de difusion (DiT) y el codificador de texto (el MoE Ling-mini-2.0 con su conector, proyecciones y torre de vision), pero no el VAE, que debe descargarse por separado desde Comfy-Org. El modelo base esta disenado especificamente para generacion de diseno visual: composiciones complejas, iluminacion, renderizado de texto, imagenes hero de comercio electronico, borradores de interfaz de usuario y renderizados espaciales.

La relevancia de esta publicacion radica en que permite ejecutar un modelo de diseno de 6B parametros de DiT en hardware de consumo mediante cuantizacion GGUF, con integracion directa en ComfyUI (a traves de ComfyUI-GGUF) y en stable-diffusion.cpp. El repositorio ocupa 98,1 GB e incluye multiples niveles de cuantizacion (Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q3_K_M, Q2_K) tanto para el DiT como para el codificador de texto, con metricas de fidelidad frente a BF16 publicadas por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion transformer (DiT) + codificador de texto Ling-mini-2.0 (MoE) con conector, proyecciones y torre de vision |
| Parametros totales | 6.154.901.056 (metadatos del Hub; corresponden al DiT) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q3_K_M, Q2_K (DiT); Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q3_K_M (text encoder) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (DiT y text encoder); VAE en safetensors BF16 externo |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de transformer de difusion (DiT) de 6B parametros para la generacion de imagenes, acompanado de un codificador de texto basado en Ling-mini-2.0, un modelo MoE que incluye conector, proyecciones y torre de vision. La version publicada por Xylolabs convierte los pesos originales a GGUF, fusiona las proyecciones Q/K/V del DiT en un unico tensor, renombra los tensores al esquema de ComfyUI y los cuantiza. No se incluye el VAE; se debe usar `ming_image_vae_bf16.safetensors` de Comfy-Org.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card original menciona que esta version mejora la composicion compleja, la iluminacion y el renderizado de texto respecto a Ming-Image-0.1-Design, y que la descomposicion en capas se refina hasta partes de personajes para edicion y animacion posteriores. Para diseno web, el modelo trabaja junto a Ling-3.2-flash para convertir conceptos de diseno en paginas interactivas.

## Capacidades

- Generacion de texto a imagen (text-to-image) orientada a diseno visual.
- Composicion compleja de escenas, control de iluminacion y renderizado de texto en la imagen.
- Creacion de imagenes hero para comercio electronico, borradores de diseno de interfaz de usuario y renderizados espaciales.
- Descomposicion de imagenes de diseno en capas transparentes (capacidad heredada de la linea Ming-Image-0.1-Design-Layer, refinada hasta partes de personajes).
- Integracion con Ling-3.2-flash para convertir conceptos de diseno en paginas web interactivas.
- Ejecucion local mediante ComfyUI (con ComfyUI-GGUF) y stable-diffusion.cpp.
- No se documentan capacidades de tool calling, agentes, modo thinking ni entrada de audio.

## Casos de uso

- Generacion de imagenes hero para comercio electronico: el modelo produce composiciones de producto con iluminacion controlada y texto renderizado, adecuado para banners y fichas de producto sin recurrir a servicios en la nube.
- Borradores de diseno de interfaz de usuario: a partir de una descripcion textual se generan mockups de UI que sirven como punto de partida para disenadores, ejecutables en local con ComfyUI.
- Renderizados espaciales y arquitectonicos: la mejora en composicion compleja e iluminacion permite generar vistas de espacios interiores o escenas 3D estilizadas para presentaciones.
- Descomposicion en capas para animacion: el modelo separa imagenes de diseno en capas transparentes hasta el nivel de partes de personajes, proporcionando assets editables para pipelines de animacion y postproduccion.
- Generacion de paginas web interactivas: combinado con Ling-3.2-flash, convierte conceptos de diseno en paginas web funcionales, util en prototipado rapido de sitios.
- Creacion de presentaciones (PPT): la model card original referencia una skill de image-to-editable-ppt, que permite transformar imagenes generadas en presentaciones editables.
- Despliegue en hardware de consumo: gracias a las cuantizaciones Q4_K_M (4,13 GB el DiT) y Q3_K_M (3,41 GB), es posible ejecutar el modelo en GPUs consumer con VRAM limitada mediante stable-diffusion.cpp o ComfyUI-GGUF.

## Benchmarks y rendimiento

Metricas de fidelidad frente a BF16 publicadas por el autor (16 prompts a 1024 x 1024; el error es la L2 relativa de la prediccion del DiT por paso, LPIPS y PSNR comparan las imagenes finales, y la comprobacion de texto lee el texto entrecomillado):

| Cuantizacion | Parte | Tamano | Error vs BF16 | LPIPS | PSNR | Text check |
|---|---|---:|---:|---:|---:|---:|
| Q8_0 | DiT | 6,66 GB | 0,0137 | 0,0508 | 28,21 dB | 15/18 |
| Q6_K | DiT | 5,55 GB | 0,0346 | 0,0559 | 26,63 dB | 16/18 |
| Q5_K_M | DiT | 5,14 GB | 0,0465 | 0,0841 | 24,48 dB | 17/18 |
| Q4_K_M | DiT | 4,13 GB | 0,0842 | 0,1434 | 20,01 dB | 17/18 |
| Q3_K_M | DiT | 3,41 GB | 0,1438 | 0,1748 | 19,03 dB | 17/18 |
| Q2_K | DiT | 2,65 GB | 0,2523 | 0,2792 | 16,12 dB | 15/18 |
| Q8_0 | Text encoder | 19,31 GB | 0,0239 | 0,0661 | 26,94 dB | 15/18 |
| Q6_K | Text encoder | 15,60 GB | 0,0250 | 0,0617 | 25,95 dB | 16/18 |
| Q5_K_M | Text encoder | 14,25 GB | 0,0263 | 0,0514 | 26,68 dB | 14/18 |
| Q4_K_M | Text encoder | 11,82 GB | 0,0319 | 0,0739 | 24,45 dB | 17/18 |
| Q3_K_M | Text encoder | 9,62 GB | 0,0442 | 0,0871 | 23,17 dB | 16/18 |

## Requisitos de hardware

- VRAM estimada para inferencia: depende de la cuantizacion. El DiT en Q4_K_M ocupa 4,13 GB y en Q3_K_M 3,41 GB; el text encoder en Q4_K_M ocupa 11,82 GB y en Q3_K_M 9,62 GB. A estos hay que sumar el VAE BF16 y los buffers de activacion.
- GPU recomendadas: para las cuantizaciones mas bajas (Q3_K_M/Q4_K_M del DiT y del text encoder) es posible usar GPUs consumer de gama alta (por ejemplo, RTX 4090 de 24 GB) con el text encoder en cuantizaciones bajas; para Q8_0 del text encoder (19,31 GB) se requiere una GPU de 24 GB o superior, como A100 o H100.
- Cabe en GPU consumer: si, con cuantizaciones Q3_K_M o Q4_K_M, siempre que la VRAM total cubra DiT + text encoder + VAE + activaciones.
- Opciones de despliegue: ComfyUI v0.46.0 o superior con ComfyUI-GGUF (los ficheros del text encoder requieren el PR #486 de ComfyUI-GGUF); stable-diffusion.cpp master-1141-e637c7b o superior con el script DGL incluido (11 pasos, flow shift 6).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros (DiT) | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Ming-Image-0.2-Design (GGUF, este) | 6B | no disponible | MIT | Hugging Face (Xylolabs) |
| Ming-Image-0.2-Design (original) | 6B | no disponible | MIT | Hugging Face (inclusionAI) |
| Ming-Image-0.1-Design | 6B | no disponible | no disponible | Hugging Face (inclusionAI) |
| Ming-Image-0.1-Design-Layer | 6B | no disponible | no disponible | Hugging Face (inclusionAI) |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El VAE no esta incluido en el repositorio; es obligatorio descargar `ming_image_vae_bf16.safetensors` de Comfy-Org para ejecutar el modelo.
- Las cuantizaciones bajas (Q2_K, Q3_K_M) degradan notablemente la fidelidad: Q2_K alcanza un error relativo de 0,2523 y un PSNR de 16,12 dB, frente a 0,0137 y 28,21 dB de Q8_0.
- El text encoder en Q8_0 ocupa 19,31 GB, lo que puede exceder la VRAM de GPUs consumer de 24 GB junto con el DiT y el VAE.
- La integracion en ComfyUI requiere ComfyUI-GGUF con el PR #486 para los ficheros del text encoder, lo que implica usar una version no fusionada en el momento de la publicacion.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion en texto renderizado ni limitaciones de idioma.
- La licencia MIT permite uso comercial, pero el modelo base es de inclusionAI y se recomienda revisar la licencia original y sus avisos.
- El repositorio ocupa 98,1 GB, lo que puede suponer un coste significativo de almacenamiento y descarga.
- No se documentan datos de entrenamiento ni evaluaciones estandar (MMLU, HumanEval, etc.) por tratarse de un modelo de generacion de imagen.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/Ming-Image-0.2-Design-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Ming-Image-0.2-Design
- Modelo Ming-Image-0.1-Design: https://huggingface.co/inclusionAI/Ming-Image-0.1-Design
- Modelo Ming-Image-0.1-Design-Layer: https://huggingface.co/inclusionAI/Ming-Image-0.1-Design-Layer
- VAE BF16: https://huggingface.co/Comfy-Org/Ming-Image/blob/main/vae/ming_image_vae_bf16.safetensors
- ComfyUI-GGUF: https://github.com/city96/ComfyUI-GGUF
- PR #486 de ComfyUI-GGUF: https://github.com/city96/ComfyUI-GGUF/pull/486
- Skill de diseno UI: https://github.com/inclusionAI/ling-cookbook/tree/main/resources/recommended-skills/ling-ui-design
- Skill de image-to-editable-ppt: https://github.com/inclusionAI/ling-cookbook/tree/main/resources/recommended-skills/image-to-editable-ppt
- Demo de Ming-Image-0.1-Design: https://huggingface.co/spaces/hugging-apps/ming-image-0-1-design-demo
- Demo de Ming-Image-0.1-Design-Layer: https://huggingface.co/spaces/Xiaolong-Wang/Ming-Image-0.1-Design-Layer
- Blog de Ming-Image-0.1-Design: https://mp.weixin.qq.com/s/VGdtxfM8kbHIQJw50VD_Sw
