# Xylolabs/Ming-Image-0.2-Design-GGUF

## Resumen

Ming-Image-0.2-Design-GGUF es la version cuantizada en formato GGUF del modelo de generacion de imagenes Ming-Image-0.2-Design, desarrollado por inclusionAI y convertido por Xylolabs. Se trata de un modelo de difusion basado en arquitectura DiT (Diffusion Transformer) de 6B de parametros, disenado especificamente para generacion de diseno visual: imagenes de producto para e-commerce, borradores de interfaz de usuario y renderizados espaciales. El modelo base incluye un codificador de texto Ling-mini-2.0 y un vision tower, y esta pensado para funcionar junto a un VAE externo (ming_image_vae_bf16.safetensors).

Esta version GGUF permite ejecutar el modelo en llama.cpp, ComfyUI (mediante ComfyUI-GGUF) y stable-diffusion.cpp, reduciendo los requisitos de memoria frente a los pesos BF16 originales. El repositorio ofrece cuantizaciones desde Q8_0 hasta Q2_K tanto para el DiT como para el codificador de texto, con datos de fidelidad (LPIPS, PSNR y error relativo L2) medidos frente a la referencia BF16. Con 20.177 descargas y licencia MIT, es una opcion practica para integrar generacion de diseno en flujos locales sin GPU de gama alta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) con codificador de texto Ling-mini-2.0 y vision tower |
| Parametros totales | 6.154.901.056 (metadatos Hub; 6B en DiT segun model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q3_K_M, Q2_K (DiT y text encoder) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (safetensors para el VAE externo) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura DiT (Diffusion Transformer) de 6B de parametros para la generacion de imagenes, acompanada de un codificador de texto Ling-mini-2.0 y un vision tower. La conversion a GGUF fusiona las proyecciones Q/K/V del DiT en un unico tensor y renombra los tensores al layout de ComfyUI antes de cuantizarlos. El tokenizer.json se mantiene identico al original.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card indica que esta version mejora la composicion compleja, la iluminacion y el renderizado de texto respecto a Ming-Image-0.1-Design, y que la descomposicion en capas se refina hasta partes de personajes para edicion y animacion posteriores. Para el flujo de texto a imagen, stable-diffusion.cpp recomienda 11 pasos con flow shift 6.

## Capacidades

- Generacion de imagenes de diseno visual a partir de texto (text-to-image).
- Composicion compleja, control de iluminacion y renderizado de texto en imagenes.
- Creacion de imagenes hero de e-commerce, borradores de diseno de UI y renderizados espaciales.
- Descomposicion de imagenes de diseno en capas transparentes, refinada hasta partes de personajes (heredada de la linea 0.1).
- Integracion con Ling-3.2-flash para convertir conceptos de diseno en paginas interactivas.
- Ejecucion en ComfyUI (Unet Loader GGUF y CLIPLoader GGUF tipo qwen_image) y en stable-diffusion.cpp.
- No se documenta soporte de tool calling, agentes ni razonamiento multi-paso en la informacion disponible.

## Casos de uso

- Imagenes hero de e-commerce: generar imagenes de producto con composicion e iluminacion controladas mediante prompts de texto, usando la cuantizacion Q4_K_M o Q5_K_M para equilibrar calidad y memoria en una GPU de consumo.
- Borradores de diseno de UI: producir bocetos de interfaz a partir de descripciones textuales y, combinados con Ling-3.2-flash, convertirlos en paginas interactivas.
- Renderizados espaciales: crear visualizaciones de espacios y escenas con composicion compleja, aprovechando la mejora declarada en iluminacion y composicion de la version 0.2.
- Descomposicion en capas para edicion: separar una imagen de diseno en capas transparentes, incluidas partes de personajes, para alimentar flujos de edicion o animacion posteriores.
- Generacion local en ComfyUI: integrar el DiT GGUF y el text encoder GGUF en un pipeline de ComfyUI (>= v0.46.0 con ComfyUI-GGUF) para prototipado rapido sin depender de servicios en la nube.
- Automatizacion por linea de comandos: ejecutar stable-diffusion.cpp con el script ming-image-0.2-txt2img.dgl para generar lotes de imagenes en pipelines reproducibles.
- Prototipado con presupuesto de VRAM reducido: usar cuantizaciones Q3_K_M o Q2_K del DiT (3,41 GB y 2,65 GB respectivamente) cuando la memoria es limitada, aceptando la perdida de fidelidad documentada.

## Benchmarks y rendimiento

Datos de fidelidad frente a BF16 sobre 16 prompts a 1024 x 1024 (error relativo L2 de la prediccion del DiT por paso; LPIPS y PSNR sobre la imagen final; text check sobre texto entrecomillado):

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

La model card del modelo base indica que, en una evaluacion preliminar del 23 de noviembre, Ming ocupa el primer puesto entre los modelos de pesos abiertos en el leaderboard text-to-image de Artificial Analysis. No se detallan las puntuaciones concretas ni los modelos comparados en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende de la cuantizacion. DiT Q8_0 6,66 GB, Q4_K_M 4,13 GB, Q2_K 2,65 GB; text encoder Q8_0 19,31 GB, Q4_K_M 11,82 GB, Q3_K_M 9,62 GB. A esto se suma el VAE BF16 externo y las activaciones.
- GPU recomendadas: no se especifican en la informacion disponible. Por tamano de pesos, el text encoder en Q8_0 (19,31 GB) no cabe en GPUs de consumo de 16 GB; las cuantizaciones Q4_K_M o Q3_K_M del text encoder (11,82 GB y 9,62 GB) son mas viables en GPUs de 16-24 GB.
- Cabe en GPU de consumo: si, con cuantizaciones bajas combinadas (por ejemplo DiT Q4_K_M o inferior y text encoder Q3_K_M), aunque el VAE y las activaciones anaden consumo no cuantificado en la ficha.
- Opciones de despliegue: llama.cpp, ComfyUI >= v0.46.0 con ComfyUI-GGUF (PR #486 para el text encoder), stable-diffusion.cpp >= master-1141-e637c7b.
- Latencia y throughput: no disponibles. La configuracion recomendada en stable-diffusion.cpp es de 11 pasos con flow shift 6.

## Comparativa con modelos similares

| Modelo | Parametros (DiT) | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|
| Ming-Image-0.2-Design-GGUF | 6B | Generacion de diseno visual (cuantizado GGUF) | MIT | Hugging Face (Xylolabs) |
| Ming-Image-0.2-Design | 6B | Generacion de diseno visual | MIT | Hugging Face (inclusionAI) |
| Ming-Image-0.1-Design | 6B | Generacion de diseno visual | no disponible | Hugging Face (inclusionAI) |
| Ming-Image-0.1-Design-Layer | 6B | Descomposicion en capas editables | no disponible | Hugging Face (inclusionAI) |

La version 0.2 mejora composicion compleja, iluminacion y renderizado de texto respecto a la 0.1, segun la model card. La variante GGUF anade compatibilidad con llama.cpp, ComfyUI y stable-diffusion.cpp a costa de la perdida de fidelidad cuantificada en la tabla de benchmarks. No se dispone de datos de modelos comparables de otros desarrolladores en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce perdida de fidelidad medible: el error relativo L2 del DiT pasa de 0,0137 en Q8_0 a 0,2523 en Q2_K, y el PSNR baja de 28,21 dB a 16,12 dB.
- El text check (lectura de texto entrecomillado) no es perfecto en ninguna cuantizacion: el mejor resultado es 17/18 y Q5_K_M del text encoder baja a 14/18.
- El modelo requiere un VAE externo (ming_image_vae_bf16.safetensors de Comfy-Org/Ming-Image) que no esta incluido en el repositorio GGUF.
- El repositorio ocupa 98,1 GB en total; es necesario descargar solo los archivos de la cuantizacion elegida.
- No se documentan sesgos conocidos, idiomas soportados ni riesgo de alucinacion en la informacion disponible.
- La licencia MIT permite uso comercial, pero conviene revisar el archivo LICENSE copiado en el repositorio y las condiciones del modelo base.
- El flujo recomendado en stable-diffusion.cpp (11 pasos, flow shift 6) es especifico de esta integracion; otros valores pueden degradar la calidad.
- La evaluacion del leaderboard es preliminar (23 de noviembre) y no incluye puntuaciones detalladas en la informacion disponible.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/Ming-Image-0.2-Design-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Ming-Image-0.2-Design
- Version anterior: https://huggingface.co/inclusionAI/Ming-Image-0.1-Design
- Version de descomposicion en capas: https://huggingface.co/inclusionAI/Ming-Image-0.1-Design-Layer
- VAE: https://huggingface.co/Comfy-Org/Ming-Image/blob/main/vae/ming_image_vae_bf16.safetensors
- Guia de ejecucion: https://modelzoo.xylolabs.com/m/ming-image-0.2-design-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- ComfyUI-GGUF: https://github.com/city96/ComfyUI-GGUF
- PR de ComfyUI-GGUF para text encoder: https://github.com/city96/ComfyUI-GGUF/pull/486
- Skill de diseno: https://github.com/inclusionAI/ling-cookbook/tree/main/resources/recommended-skills/ling-ui-design
- Skill de PPT: https://github.com/inclusionAI/ling-cookbook/tree/main/resources/recommended-skills/image-to-editable-ppt
- Demo Ming-Image-0.1-Design: https://huggingface.co/spaces/hugging-apps/ming-image-0-1-design-demo
- Demo Ming-Image-0.1-Design-Layer: https://huggingface.co/spaces/Xiaolong-Wang/Ming-Image-0.1-Design-Layer
- Blog Ming-Image-0.1: https://mp.weixin.qq.com/s/VGdtxfM8kbHIQJw50VD_Sw
- Leaderboard Artificial Analysis: https://artificialanalysis.ai/image/leaderboard/text-to-image
