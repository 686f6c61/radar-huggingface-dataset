# Xylolabs/Ming-Image-0.2-Design-GGUF

## Resumen
Ming-Image-0.2-Design-GGUF es la version cuantizada en formato GGUF del modelo de generacion de imagenes Ming-Image-0.2-Design, desarrollado por inclusionAI (grupo Ant) y empaquetado por Xylolabs. El modelo base es un DiT (Diffusion Transformer) de 6B parametros especializado en generacion de diseno visual: composiciones complejas, iluminacion, renderizado de texto y disenos de interfaz. Esta version GGUF permite ejecutarlo en stable-diffusion.cpp y ComfyUI en hardware de consumo, reduciendo el peso del DiT a 4,13 GB en Q4_K_M.

La relevancia actual reside en que el modelo base lidera (segun la model card, evaluacion preliminar del 23 de noviembre) el ranking de modelos open-weight en text-to-image, y esta cuantizacion hace viable su uso local con calidad cercana a BF16: el Q4_K_M del DiT obtiene 17/18 en OCR de texto entrecomillado y 20,01 dB de PSNR frente a la referencia BF16. El repositorio incluye tanto el DiT como el text encoder cuantizado (11,82 GB en Q4_K_M), con scripts de inferencia para 11 pasos y flow shift 6.

El pipeline es text-to-image y requiere emparejarse con el VAE `ming_image_vae_bf16.safetensors` de Comfy-Org. La licencia es MIT, lo que facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) |
| Parametros totales | 6.154.901.056 (6B, DiT) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_M, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (DiT y text encoder por separado) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (DiT y text encoder); VAE en safetensors (bf16) |

## Arquitectura y entrenamiento
El modelo es un Diffusion Transformer (DiT) de 6B parametros para generacion de imagenes a partir de texto, con un text encoder separado que en este repositorio se distribuye tambien en GGUF. La inferencia recomendada usa 11 pasos de muestreo con flow shift 6, lo que indica un modelo de difusion basado en flow matching. El VAE debe tomarse de `Comfy-Org/Ming-Image` en formato bf16.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada. La model card del modelo base menciona mejoras en composicion compleja, iluminacion y renderizado de texto respecto a la generacion 0.1, y que la version 0.1-Design-Layer ya realizaba descomposicion en capas transparentes; la 0.2 refina esa descomposicion hasta partes de personajes. Tambien se indica integracion con Ling-3.2-flash para convertir conceptos de diseno en paginas interactivas.

## Capacidades
- Generacion de imagenes text-to-image orientada a diseno visual: composiciones complejas, iluminacion y renderizado de texto entrecomillado.
- Creacion de imagenes hero de e-commerce, borradores de diseno de UI y renderizados espaciales.
- Renderizado de texto en imagen con alta fidelidad: el text encoder Q4_K_M logra 17/18 en OCR de texto entrecomillado.
- Descomposicion en capas y partes de personajes (heredada y refinada respecto a Ming-Image-0.1-Design-Layer), para edicion y animacion posterior.
- Integracion con flujos de diseno web junto a Ling-3.2-flash para generar paginas interactivas.
- Ejecucion local en stable-diffusion.cpp y ComfyUI mediante GGUF.
- No se documentan capacidades de tool calling, agentes, vision de entrada ni modo thinking en la informacion disponible.

## Casos de uso
- Generacion de imagenes hero para e-commerce: el modelo produce composiciones complejas con iluminacion controlada y texto legible, adecuado para banners y fichas de producto donde el texto renderizado debe ser exacto (17/18 en OCR con Q4_K_M).
- Borradores de diseno de UI: a partir de una descripcion textual se generan mockups de interfaz que sirven como punto de partida para disenadores, aprovechando la mejora en composicion y texto del modelo 0.2.
- Renderizados espaciales y escenas de producto: la capacidad de composicion compleja permite generar escenas con multiples objetos y relaciones espaciales coherentes.
- Descomposicion en capas para edicion: las capacidades heredadas de layer decomposition permiten separar elementos de una imagen de diseno en capas transparentes y partes de personaje, utiles para animacion o retoque.
- Generacion de paginas web interactivas: combinado con Ling-3.2-flash, el modelo convierte conceptos de diseno en paginas funcionales, segun la model card del modelo base.
- Ejecucion local en ComfyUI para estudios de diseno: la cuantizacion Q4_K_M (DiT 4,13 GB + text encoder 11,82 GB) permite montar un pipeline de generacion en una workstation con GPU de consumo, sin depender de servicios en la nube.
- Prototipado rapido de material grafico con texto: el buen rendimiento en OCR hace viable generar carteles, portadas o slides con texto entrecomillado legible.

## Benchmarks y rendimiento
La model card publica una evaluacion de precision de cuantizacion sobre 16 prompts, comparando predicciones del DiT frente a BF16 por paso (L2 relativa), imagenes finales (LPIPS y PSNR) y OCR de texto entrecomillado:

| Cuantizacion | Parte | Tamano | L2 relativa ↓ | LPIPS ↓ | PSNR ↑ | OCR ↑ |
|---|---|---:|---:|---:|---:|---:|
| Q2_K | DiT | 2,65 GB | 0,2523 | 0,2792 | 16,12 dB | 15/18 |
| Q3_K_M | DiT | 3,41 GB | 0,1438 | 0,1748 | 19,03 dB | 17/18 |
| Q4_K_M | DiT | 4,13 GB | 0,0842 | 0,1434 | 20,01 dB | 17/18 |
| Q5_K_M | DiT | 5,14 GB | 0,0465 | 0,0841 | 24,48 dB | 17/18 |
| Q6_K | DiT | 5,55 GB | 0,0346 | 0,0559 | 26,63 dB | 16/18 |
| Q8_0 | DiT | 6,66 GB | 0,0137 | 0,0508 | 28,21 dB | 15/18 |
| Q3_K_M | Text encoder | 9,62 GB | 0,0442 | 0,0871 | 23,17 dB | 16/18 |
| Q4_K_M | Text encoder | 11,82 GB | 0,0319 | 0,0739 | 24,45 dB | 17/18 |
| Q5_K_M | Text encoder | 14,25 GB | 0,0263 | 0,0514 | 26,68 dB | 14/18 |
| Q6_K | Text encoder | 15,60 GB | 0,0250 | 0,0617 | 25,95 dB | 16/18 |
| Q8_0 | Text encoder | 19,31 GB | 0,0239 | 0,0661 | 26,94 dB | 15/18 |

Segun la model card, el modelo base Ming-Image-0.2-Design ocupa el primer puesto entre modelos open-weight en el leaderboard general de text-to-image (evaluacion preliminar del 23 de noviembre). No se incluyen en la informacion proporcionada resultados de benchmarks comparativos con otros modelos en tablas detalladas.

## Requisitos de hardware
- VRAM estimada: la configuracion recomendada Q4_K_M suma DiT (4,13 GB) + text encoder (11,82 GB) + VAE bf16; en total, aproximadamente 16-18 GB de VRAM para inferencia completa. Con Q3_K_M del text encoder (9,62 GB) baja a unos 14-15 GB. La configuracion mas ligera (DiT Q2_K + text encoder Q3_K_M) rondaria los 12-13 GB.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M o superior; RTX 3090 (24 GB) equivalente; A100/H100 para lotes o cuantizaciones Q8_0 sin restricciones.
- Cabe en GPU de consumo: si, en RTX 4090/3090 con Q4_K_M; en GPUs de 16 GB seria necesario bajar a Q2_K/Q3_K_M del DiT y Q3_K_M del text encoder.
- Opciones de despliegue: stable-diffusion.cpp (master-1141-e637c7b o posterior), ComfyUI v0.46.0 o posterior con ComfyUI-GGUF y PR #486 para el text encoder; carga del DiT con Unet Loader (GGUF) y del text encoder con CLIPLoader (GGUF) usando `qwen_image`.
- Latencia y throughput: no disponibles en la informacion proporcionada; la model card indica 11 pasos de muestreo con flow shift 6, pero sin mediciones de tiempo.

## Comparativa con modelos similares

| Modelo | Parametros (DiT) | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|
| Ming-Image-0.2-Design (base) | 6B | Generacion de diseno visual | MIT | Hugging Face (inclusionAI) |
| Ming-Image-0.1-Design | 6B | Generacion de diseno visual | MIT | Hugging Face (inclusionAI) |
| Ming-Image-0.1-Design-Layer | 6B | Descomposicion en capas editables | MIT | Hugging Face (inclusionAI) |
| Ming-Image-0.2-Design-GGUF (este) | 6B | Generacion de diseno visual, cuantizada | MIT | Hugging Face (Xylolabs) |

La comparativa con modelos de otros autores (por ejemplo, otros DiT text-to-image open-weight) no esta disponible en la informacion proporcionada. La model card afirma que el modelo base lidera el leaderboard de open-weight en text-to-image, pero no se detallan los modelos comparados ni sus puntuaciones.

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; como modelo de generacion de imagenes, puede heredar sesgos de su dataset de entrenamiento no descrito.
- Riesgo de alucinacion: en generacion de imagenes, el equivalente es la generacion de texto o elementos inexistentes o mal formados; el OCR de 17/18 indica que el 1 de 18 prompts falla en renderizar el texto completo, y las cuantizaciones Q2_K y Q8_0 empeoran el OCR (15/18).
- Limitaciones de contexto o idioma: no se especifican idiomas soportados ni longitud de contexto; el renderizado de texto se evaluo con texto entrecomillado, sin datos sobre idiomas distintos del ingles.
- Restricciones de licencia: licencia MIT, sin restricciones conocidas para uso comercial; el VAE se toma de Comfy-Org/Ming-Image y debe verificarse su licencia por separado.
- Caveats para produccion: la cuantizacion Q4_K_M del text encoder pesa 11,82 GB, lo que domina el consumo de VRAM; se requiere stable-diffusion.cpp master-1141-e637c7b o posterior y ComfyUI v0.46.0 con ComfyUI-GGUF y el PR #486 para el text encoder. El modelo es de generacion de imagenes, no de texto, por lo que no aplica tool calling ni agentes. El modelo base es la generacion 0.2 y la evaluacion de leaderboard es preliminar (23 de noviembre), sin datos de benchmarks detallados en la informacion disponible.

## Enlaces
- Repositorio GGUF: https://huggingface.co/Xylolabs/Ming-Image-0.2-Design-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Ming-Image-0.2-Design
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/ming-image-0.2-design-gguf/
- stable-diffusion.cpp: https://github.com/leejet/stable-diffusion.cpp
- ComfyUI-GGUF: https://github.com/city96/ComfyUI-GGUF
- PR #486 de ComfyUI-GGUF: https://github.com/city96/ComfyUI-GGUF/pull/486
- VAE (Comfy-Org/Ming-Image): https://huggingface.co/Comfy-Org/Ming-Image/blob/main/vae/ming_image_vae_bf16.safetensors
- Modelo 0.1-Design: https://huggingface.co/inclusionAI/Ming-Image-0.1-Design
- Modelo 0.1-Design-Layer: https://huggingface.co/inclusionAI/Ming-Image-0.1-Design-Layer
- Blog del modelo 0.1: https://mp.weixin.qq.com/s/VGdtxfM8kbHIQJw50VD_Sw
- Skills de diseno: https://github.com/inclusionAI/ling-cookbook/tree/main/resources/recommended-skills/ling-ui-design
- Skills de PPT: https://github.com/inclusionAI/ling-cookbook/tree/main/resources/recommended-skills/image-to-editable-ppt
- Demo 0.1-Design: https://huggingface.co/spaces/hugging-apps/ming-image-0-1-design-demo
- Demo 0.1-Design-Layer: https://huggingface.co/spaces/Xiaolong-Wang/Ming-Image-0.1-Design-Layer
