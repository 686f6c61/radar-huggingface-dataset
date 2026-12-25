# Xylolabs/Ming-Image-0.2-Design-GGUF

## Resumen
Ming-Image-0.2-Design-GGUF es la versión cuantizada en formato GGUF del modelo de generación de imágenes por texto `inclusionAI/Ming-Image-0.2-Design`, publicada por Xylolabs. Se trata de un modelo de difusión de tipo DiT (Diffusion Transformer) de aproximadamente 6.000 millones de parámetros, acompañado de un codificador de texto Ling-mini-2.0 y una torre de visión, orientado específicamente a generación de diseño visual: composiciones complejas, iluminación, renderizado de texto legible y borradores de interfaz (UI), imágenes hero de comercio electrónico y renderizados espaciales.

La relevancia del artefacto está en que permite ejecutar este modelo de diseño en `llama.cpp` (vía `stable-diffusion.cpp`) y en ComfyUI mediante el nodo ComfyUI-GGUF, sin necesidad de hardware de gama alta. Xylolabs fusiona las proyecciones Q/K/V del DiT en un único tensor, renombra los tensores al diseño de ComfyUI y ofrece múltiples niveles de cuantización con métricas de fidelidad frente a BF16 (error L2 relativo, LPIPS y PSNR) con prompt de texto incluido.

El repositorio tiene un tamaño total de 98,2 GB (suma de todas las variantes cuantizadas) y la licencia es MIT, heredada del modelo base. No se dispone de datos sobre idiomas soportados en los metadatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) con codificador de texto Ling-mini-2.0 y torre de visión |
| Parametros totales | ~6.154.901.056 (metadatos del Hub, pesos completos) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q3_K_M, Q2_K (DiT); Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q3_K_M (text encoder) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (tokenizer.json y script .dgl incluidos) |

## Arquitectura y entrenamiento
El modelo es un Diffusion Transformer de unos 6.000 millones de parámetros que actúa sobre representaciones latentes generadas junto con el VAE externo `ming_image_vae_bf16.safetensors` (publicado por Comfy-Org). La canalización completa incluye un codificador de texto Ling-mini-2.0 para procesar el prompt y una torre de visión, lo que habilita condicionamiento adicional por imagen en la variante base. Los pesos originales están en BF16; la conversión a GGUF aplica fusión de las proyecciones Q/K/V del DiT en un tensor único, renombrado a la disposición esperada por ComfyUI y cuantización por bloques.

No se dispone de datos sobre el número de tokens, composición del dataset, uso de RLHF/DPO ni método de muestreo concreto (pasos, flow shift) en la información proporcionada más allá de la guía de uso (`11 steps`, `flow shift 6`) para `stable-diffusion.cpp`. La model card indica mejoras respecto a la generación anterior (`Ming-Image-0.1-Design`) en composición compleja, iluminación y renderizado de texto, y una evaluación preliminar de 23 de noviembre que lo sitúa primero entre modelos de pesos abiertos en una tabla clasificatoria de text-to-image (sin cifras detalladas en la información disponible).

## Capacidades
- Generación de imágenes por texto en resolución de 1024 x 1024 (evaluación reportada a esa resolución).
- Composición compleja de escenas y control de iluminación.
- Renderizado de texto legible dentro de la imagen: la model card incluye una métrica de "text check" que verifica si el texto entrecomillado del prompt aparece en la imagen.
- Generación de diseño visual: imágenes hero de comercio electrónico, borradores de UI (diseño de interfaz), renderizados espaciales y presentaciones (PPT editable, según skills publicados).
- Descomposición de capas y partes de personaje (heredada de la línea Ming-Image-0.1-Design-Layer y refinada para partes de personaje).
- Integración con flujos agénticos: la model card propone combinar el modelo con `Ling-3.2-flash` para convertir conceptos de diseño en páginas interactivas.
- Soporte de cuantización múltiple para ajustar calidad/VRAM.
- No se reportan capacidades de vídeo, audio ni tool calling nativo en los metadatos.

## Casos de uso
- Generación de imágenes hero de comercio electrónico: el modelo está entrenado específicamente para composición y texto legible, de modo que un anuncio con titular integrado en la imagen evita post-procesado tipográfico. Adecuado por la métrica de "text check" reportada (hasta 17/18 en Q4_K_M y Q5_K_M).
- Borradores de fabricación de UI: a partir de una descripción textual se obtiene una maqueta de pantalla de aplicación, reutilizable como referencia para desarrollo front-end. Se puede encadenar con `Ling-3.2-flash` para pasar de maqueta a página funcional.
- Renderizado espacial arquitectónico: descripciones de interiores con condiciones de iluminación específicas, donde el modelo reporta mejoras frente a Ming-Image-0.1-Design.
- Producción de plantillas de presentación: los skills publicados en `ling-cookbook` (image-to-editable-ppt) permiten partir de una imagen generada y convertirla en PPT editable.
- Descomposición en capas para animación y edición: el modelo separa elementos (incluidas partes de personaje) en capas transparentes que se pueden reutilizar en herramientas de edición, lo que responde a flujos de diseño iterativos donde no se quiere regenerar la imagen completa.
- Inferencia en local sobre estaciones de trabajo con ComfyUI: al estar cuantizado en GGUF de Q2_K a Q8_0 y con guía explícita de instalación (diT en `models/diffusion_models`, text encoder en `models/text_encoders`), un equipo con RTX 4090 puede ejecutar la generación sin servidores externos.
- Procesamiento por lotes en infraestructura moderada: la variante Q4_K_M (DiT 4,13 GB + TE 11,82 GB) permite iterar prompts con calidad razonable (LPIPS 0,1434, PSNR 20,01 dB frente a BF16).
- Evaluación de fidelidad de cuantizaciones: el repositorio incluye BENCHMARKS.md con la metodología, útil como caso de uso interno para decidir qué nivel de cuantización desplegar según tolerancia a la pérdida visual.

## Benchmarks y rendimiento
La model card reporta resultados de fidelidad frente a BF16 sobre 16 prompts a 1024 x 1024:

| Cuantizacion | Parte | Tamano | Error vs BF16 (L2 rel.) | LPIPS | PSNR | Text check |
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

No se han publicado resultados de benchmarks de calidad absoluta (FID, CLIPScore, MMLU u otros) en la información disponible. La única indicación de rendimiento comparativo es la afirmación de la model card de que, en una evaluación preliminar del 23 de noviembre, el modelo base ocupa el primer puesto entre modelos de pesos abiertos en un leaderboard general de text-to-image, sin cifras concretas.

## Requisitos de hardware
- DiT solo: de 2,65 GB (Q2_K) a 6,66 GB (Q8_0) según cuantización.
- Text encoder Ling-mini-2.0: de 9,62 GB (Q3_K_M) a 19,31 GB (Q8_0); es la parte que domina el consumo de VRAM.
- VAE externo (~BF16, `ming_image_vae_bf16.safetensors`): tamaño no desglosado en la información disponible.
- Configuración mínima viable: Q3_K_M DiT + Q3_K_M TE ≈ 13 GB sumando pesos; se puede cargar en una RTX 4090 (24 GB) con margen para activaciones a 1024 x 1024.
- Configuración recomendada en consumer GPU (RTX 4090): DiT Q5_K_M o Q6_K (5–5,5 GB) + TE Q4_K_M (11,82 GB) ≈ 17 GB de pesos; alcanza 17/18 en text check con PSNR 24,48 dB frente a BF16.
- En GPUs de 16 GB (p. ej. RTX 4080 o similar): Q4_K_M DiT (4,13 GB) + Q4_K_M TE (11,82 GB) ≈ 16 GB de pesos, exigirá offload al sistema o batch mínimo.
- En GPUs de datacenter (A100 40/80 GB, H100 80 GB): Q8_0 completo (6,66 + 19,31 GB ≈ 26 GB) más overhead, holgado en A100 40 GB y H100.
- Sistemas con GPU de 8–12 GB: solo Q2_K DiT + Q3_K_M TE sobre administración agresiva de memoria; calidad reportada baja (PSNR 16,12 dB en DiT Q2_K).
- Opciones de despliegue: `stable-diffusion.cpp` ≥ master-1141-e637c7b (CLI con `sd-cli -M dgl --script ...`), ComfyUI ≥ v0.46.0 con ComfyUI-GGUF (PR #486 para el text encoder), y llama.cpp (referenciado en la model card).
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/tamano | Licencia | Disponibilidad |
|---|---|---|---|---|
| Ming-Image-0.2-Design (BF16, original) | 6B (DiT) | No disponible | MIT | Hugging Face: inclusionAI/Ming-Image-0.2-Design |
| Ming-Image-0.2-Design-GGUF (este) | 6B (DiT) | Variantes de 2,65–6,66 GB (DiT) y 9,62–19,31 GB (TE) | MIT | Hugging Face: Xylolabs/Ming-Image-0.2-Design-GGUF |
| Ming-Image-0.1-Design | 6B (DiT) | No disponible | No disponible en la información | Hugging Face: inclusionAI/Ming-Image-0.1-Design |
| Ming-Image-0.1-Design-Layer | 6B (DiT) | No disponible | No disponible en la información | Hugging Face: inclusionAI/Ming-Image-0.1-Design-Layer |

La diferencia relevante entre el original BF16 y el GGUF es el formato y las cuantizaciones, con métricas de fidelidad explícitas frente a la referencia. Frente a las versiones 0.1, la model card indica mejoras en composición compleja, iluminación y renderizado de texto, sin cifras comparativas publicadas.

## Limitaciones y advertencias
- La cuantización introduce pérdida medible: Q2_K del DiT baja a PSNR 16,12 dB y LPIPS 0,2792 frente a BF16, lo que puede degradar texto y detalles finos; Q3_K_M (PSNR 19,03 dB) también es agresivo. Recomendado Q4_K_M o superior para resultados de calidad.
- El text encoder Ling-mini-2.0 es la parte más pesada incluso cuantizado (9,62–19,31 GB); el requisito real de VRAM es mayor de lo que sugiere el tamaño del DiT.
- El modelo requiere un VAE externo (`ming_image_vae_bf16.safetensors`) que no está incluido en el repositorio; sin él, el flujo no funciona.
- Riesgo de alucinación textual: la métrica de text check, aunque alta en varias cuantizaciones (17/18 en Q4_K_M y Q5_K_M), no es perfecta; ciertos prompts con texto entrecomillado pueden fallar.
- Sesgos anticipables: el modelo está orientado a diseño visual y comercio electrónico; no hay información sobre sesgos demográficos o culturales.
- Idiomas soportados no documentados; el texto dentro de imagen parece estar orientado a caracteres latinos y CJK (por el origen del modelo y la mención de Ling-mini-2.0), pero no se confirma.
- La licencia MIT del modelo base se copia en el repositorio, pero la conversión GGUF introduce cambios de tensor (fusión Q/K/V) que pueden afectar la compatibilidad con herramientas distintas de ComfyUI y `stable-diffusion.cpp` (compatibilidad con otras librerías de difusión GGUF no verificada).
- La model card explica que el script `.dgl` y `tokenizer.json` son necesarios para `stable-diffusion.cpp`, y que ComfyUI requiere una versión ≥ v0.46.0; versiones antiguas fallarán.
- La referencia a "leaderboard" y el primer puesto entre modelos open-weight son datos preliminares sin tabla detallada en la información disponible; no debe considerarse un resultado verificado.

## Enlaces
- Modelo GGUF en Hugging Face: https://huggingface.co/Xylolabs/Ming-Image-0.2-Design-GGUF
- Modelo base BF16: https://huggingface.co/inclusionAI/Ming-Image-0.2-Design
- VAE (Comfy-Org): https://huggingface.co/Comfy-Org/Ming-Image/blob/main/vae/ming_image_vae_bf16.safetensors
- ComfyUI-GGUF (repositorio): https://github.com/city96/ComfyUI-GGUF
- ComfyUI-GGUF PR #486 (text encoder): https://github.com/city96/ComfyUI-GGUF/pull/486
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/ming-image-0.2-design-gguf/
- Repositorio de tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Ming-Image-0.1-Design: https://huggingface.co/inclusionAI/Ming-Image-0.1-Design
- Ming-Image-0.1-Design-Layer: https://huggingface.co/inclusionAI/Ming-Image-0.1-Design-Layer
- Skill de diseño UI (ling-cookbook): https://github.com/inclusionAI/ling-cookbook/tree/main/resources/recommended-skills/ling-ui-design
- Skill image-to-editable-ppt (ling-cookbook): https://github.com/inclusionAI/ling-cookbook/tree/main/resources/recommended-skills/image-to-editable-ppt
- Demo Ming-Image-0.1-Design: https://huggingface.co/spaces/hugging-apps/ming-image-0-1-design-demo
- Demo Ming-Image-0.1-Design-Layer: https://huggingface.co/spaces/Xiaolong-Wang/Ming-Image-0.1-Design-Layer
- Blog Ming-Image-0.1-Design: https://mp.weixin.qq.com/s/VGdtxfM8kbHIQJw50VD_Sw
- BENCHMARKS.md: ./BENCHMARKS.md (relativo al repo del Hub)
- Licencia MIT: ./LICENSE (relativo al repo del Hub)
