# Xylolabs/Ming-Image-0.2-Design-GGUF

## Resumen

Ming-Image-0.2-Design-GGUF es la version cuantizada en formato GGUF del modelo de generacion de imagenes Ming-Image-0.2-Design, desarrollado por inclusionAI. Se trata de un modelo de difusion de tipo DiT (diffusion transformer) de 6B parametros disenado especificamente para generacion de diseno visual: composiciones complejas, renderizado de texto y jerarquias tipograficas, bocetos de interfaz y renderizados espaciales. Xylolabs publica esta conversion a GGUF para hacerlo ejecutable en stable-diffusion.cpp y ComfyUI, reduciendo el requisito de memoria desde los pesos BF16 originales.

La relevancia practica del modelo reside en su capacidad de renderizar texto entrecomillado dentro de la imagen: el text encoder cuantizado Q4_K_M obtiene 17/18 aciertos de OCR completo sobre 18 imagenes de prueba. Ademas, el modelo puede combinarse con Ling-3.2-flash para convertir disenos conceptuales en paginas interactivas, y la generacion previa de la familia (Ming-Image-0.1-Design-Layer) permite descomponer disenos en capas transparentes, lo que habilita flujos de edicion y animacion posteriores.

El repositorio incluye cuantizaciones del DiT (de 2,65 GB a 6,66 GB) y del text encoder (de 9,62 GB a 19,31 GB), con metricas de fidelidad frente a BF16 (error L2 relativo, LPIPS, PSNR y conteo OCR). La licencia es MIT, lo que facilita su uso comercial y su integracion en pipelines de diseno generativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (diffusion transformer) para text-to-image, con text encoder separado; el repo base declara `qwen_image` como tipo de encoder en ComfyUI |
| Parametros totales | 6.154.901.056 (metadatos del Hub); el README del modelo base indica 6B en el DiT |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de difusion, no aplica ventana de contexto de texto) |
| Tipos de cuantizacion | DiT: Q2_K, Q3_K_M, Q4_K_M, Q5_K_M, Q6_K, Q8_0. Text encoder: Q3_K_M, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | no disponibles (la model card no los enumera) |
| Licencia | MIT |
| Formato de pesos | GGUF; VAE auxiliar en safetensors (`ming_image_vae_bf16.safetensors`) |

## Arquitectura y entrenamiento

El modelo es un diffusion transformer (DiT) de 6B parametros para generacion text-to-image, acompanado de un text encoder independiente que en ComfyUI se carga como CLIPLoader con tipo `qwen_image`. La inferencia se ejecuta mediante el script DGL `ming-image-0.2-txt2img.dgl` de Xylolabs, con 11 pasos de muestreo a flow shift 6. El VAE es `ming_image_vae_bf16.safetensors`, publicado por Comfy-Org/Ming-Image.

Respecto al entrenamiento, la informacion disponible indica que Ming-Image-0.2-Design es una mejora sobre Ming-Image-0.1-Design con foco en composicion compleja, iluminacion y renderizado de texto. No se detallan el numero de tokens, la composicion del dataset ni el uso de tecnicas de RLHF o DPO. La version anterior, Ming-Image-0.1-Design-Layer, introdujo la descomposicion de imagenes de diseno en capas transparentes; el 0.2 refina esa descomposicion hasta partes de personajes, aportando activos para edicion y animacion. La evaluacion preliminar del modelo base (23 de noviembre) lo situa primero entre los modelos con pesos abiertos en el leaderboard general de text-to-image, segun la model card.

## Capacidades

- Generacion text-to-image orientada a diseno visual: composiciones complejas, iluminacion y jerarquias de diseno.
- Renderizado de texto en imagen, incluyendo texto entrecomillado, con metrica OCR reportada sobre 18 imagenes de prueba.
- Bocetos de interfaz (UI design drafts) y paginas de e-commerce hero.
- Renderizados espaciales de escenas.
- Descomposicion de imagenes de diseno en capas transparentes (heredada de 0.1-Design-Layer) y descomposicion por partes de personajes para edicion y animacion posterior.
- Integracion con Ling-3.2-flash para convertir conceptos de diseno web en paginas interactivas.
- Estilos de salida declarados: generacion de imagenes de diseno y scripting de UI/PPT a traves del cookbook de Ling.
- Ejecucion en stable-diffusion.cpp (CLI con scripts DGL) y en ComfyUI mediante ComfyUI-GGUF.
- No se documentan capacidades de vision de entrada (image-to-image), audio ni tool calling en la informacion disponible.

## Casos de uso

- Prototipado rapido de interfaces web: conseguir bocetos de UI con texto legible dentro de la imagen, usando los 17/18 aciertos de OCR del text encoder Q4_K_M para validar los rotulos antes de contratar maquetacion.
- Paginas de e-commerce: generar hero images y fichas de producto con texto de marca, aprovechando que el modelo esta afinado parahero de e-commerce y composicion compleja.
- Generacion de diapositivas y material de presentacion: la model card enlaza una skill especifica (`image-to-editable-ppt`) para producir slides a partir de imagenes generadas.
- Edicion y animacion de activos de diseno: gracias a la capacidad de separar capas transparentes y descomponer personajes por partes, se pueden exportar assets a flujos de postproduccion o animacion 2D.
- Renderizados espaciales para arquitectura e interiorismo: la capacidad declarada de renderizado espacial permite generar vistas de objetos y espacios a partir de descripciones textuales.
- Diseno conceptual con automatizacion en ComfyUI: el repo esta pensado para clonar flujos de nodos con Unet Loader (GGUF) y CLIPLoader (GGUF), de modo que un equipo puede encadenar el modelo con postprocesos y scripts de composicion.
- Generacion de paginas interactivas junto a Ling-3.2-flash: el modelo aporta la imagen de diseno y el LLM se encarga de convertirla en codigo HTML/CSS interactivo, segun la model card.
- Ejecucion local en hardware limitado: las cuantizaciones Q2_K (2,65 GB) y Q3_K_M (3,41 GB) del DiT permiten probar el modelo en GPUs consumer, aunque con degradacion medible (error L2 de 0,2523 y 0,1438 respectivamente).

## Benchmarks y rendimiento

Las metricas publicadas son comparativas frente a BF16 (error L2 relativo de las predicciones del DiT por paso, LPIPS y PSNR sobre las imagenes finales, y conteo de imagenes con el texto entrecomillado completo). No se publican resultados de benchmarks academicos (MMLU, HumanEval, etc.) por ser un modelo de difusion.

| Cuantizacion | Parte | Tamano | Error L2 relativo (menor mejor) | LPIPS (menor mejor) | PSNR (mayor mejor) | OCR (maximo 18) |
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

La tabla indica que el text encoder Q4_K_M (11,82 GB) obtiene 17/18 en OCR, superior a Abiray a 11,98 GB (13/18), y que las cuantizaciones Q5_K_M y Q8_0 del DiT reducen el error L2 hasta 0,0465 y 0,0137, al precio de descender en aciertos OCR a 15/18. La evaluacion del modelo base en el leaderboard general de text-to-image (23 de noviembre) lo sitúa primero entre modelos con pesos abiertos, segun la model card.

## Requisitos de hardware

- VRAM estimada: la suma de archivos del repo es de 98,2 GB, pero la ejecucion real depende de la cuantizacion elegida. El DiT Q4_K_M ocupa 4,13 GB y el text encoder Q4_K_M 11,82 GB; a ello hay que sumar el VAE en BF16 y los buffers de inferencia. Una combinacion Q4_K_M + Q4_K_M se acerca a 16 GB de VRAM sin contar overhead.
- GPUs recomendadas: no se especifican en la model card. Por tamanio, las combinaciones Q2_K/Q3_K_M del DiT junto con text encoders Q3_K_M (9,62 GB) pueden caber en GPUs de 24 GB (RTX 3090/4090, A10, L4, A6000); combinaciones Q4_K_M o superiores encajan con mayor holgura en A100 40/80 GB o H100.
- GPUs consumer: si cabe en tarjetas de 24 GB con cuantizaciones del DiT agresivas (Q2_K/Q3_K_M) y text encoders Q3_K_M/Q4_K_M; las cuantizaciones Q6_K/Q8_0 del text encoder (15,6 GB y 19,31 GB) exigen al menos 24 GB solo para el encoder, por lo que son poco viables en consumer.
- Opciones de despliegue: stable-diffusion.cpp `master-1141-e637c7b` o posterior, con el script DGL `ming-image-0.2-txt2img.dgl`; ComfyUI v0.46.0 o posterior con ComfyUI-GGUF y el PR #486 para el text encoder, usando Unet Loader (GGUF) para el DiT y CLIPLoader (GGUF) con tipo `qwen_image` para el text encoder. No se menciona soporte en vLLM, llama.cpp ni Ollama (no son runtimes aplicables a un modelo de difusion).
- Latencia y throughput: no disponibles. La model card no publica mediciones de velocidad; si indica el coste computacional en 11 pasos de muestreo a flow shift 6.

## Comparativa con modelos similares

| Modelo | Tarea | Parametros (DiT) | Peso/cuantizacion disponible | Texto en imagen (OCR de referencia) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Ming-Image-0.2-Design-GGUF (este repo) | Generacion de diseno visual | 6B (metadatos: 6.154.901.056) | GGUF Q2_K a Q8_0 (DiT y text encoder) | Hasta 17/18 (Q4_K_M en DiT y en text encoder) | MIT | Hugging Face, ComfyUI, stable-diffusion.cpp |
| Abiray | no disponible | no disponible | Text encoder de 11,98 GB citado en la comparativa | 13/18 | no disponible | no disponible |
| Ming-Image-0.1-Design | Generacion de diseno visual | 6B | Pesos originales; sin cuantizaciones GGUF documentadas en la informacion | no disponible | no disponible | Hugging Face, demo en Spaces |
| Ming-Image-0.1-Design-Layer | Descomposicion en capas editables | 6B | Pesos originales; sin cuantizaciones GGUF documentadas en la informacion | no disponible | no disponible | Hugging Face, demo en Spaces |

La comparativa con Abiray solo disponible en la metrica de OCR de la model card (17/18 frente a 13/18 con tamanos casi identicos). No hay datos publicados de otros modelos de diseno generativo de 6B en la informacion suministrada.

## Limitaciones y advertencias

- Sesgos: la informacion proporcionada no documenta sesgos especificos de generacion ni de composicion del dataset; no obstante, al ser un modelo de difusion entrenado con datos no descritos, los sesgos de generacion visual no estan auditados en la model card.
- Alucinacion y fidelidad tipografica: pese a que el OCR llega a 17/18, el acierto no es completo; las cuantizaciones bajas del DiT (Q2_K, Q8_0) bajan a 15/18, y la cuantizacion Q5_K_M del text encoder cae a 14/18. No conviene usar el modelo para texto exacto de marca sin revision humana.
- Calidad degradada por cuantizacion: el error L2 relativo sube de 0,0137 (Q8_0) a 0,2523 (Q2_K) en el DiT y de 0,0239 a 0,0442 en el text encoder; el LPIPS sube de 0,0508 a 0,2792 en el DiT. Las cuantizaciones Q2_K y Q3_K_M son adecuadas para pruebas, no para produccion visual.
- Dependencia de versiones concretas de software: stable-diffusion.cpp `master-1141-e637c7b` o posterior y ComfyUI v0.46.0 con ComfyUI-GGUF PR #486. En versiones anteriores el text encoder puede no cargar correctamente.
- Dependencia de activos externos: el VAE (`ming_image_vae_bf16.safetensors`) se descarga de Comfy-Org/Ming-Image y no se incluye en el repo; sin el no es posible generar imagenes.
- Idiomas: no disponibles en la model card. Aunque el text encoder usa una arquitectura tipo `qwen_image`, no se garantiza el comportamiento con prompts en castellano o en idiomas distintos del ingles.
- Licencia: MIT, permisiva para uso comercial; aun asi conviene revisar la licencia del modelo base `inclusionAI/Ming-Image-0.2-Design` y del VAE de Comfy-Org, que no se detallan en la informacion disponible.
- Modelo generativo: no puede utilizarse como clasificador de imagenes, extractor de texto OCR ni modelo de lenguaje; su entrada es unicamente texto y su salida es una imagen.
- La informacion sobre el rendimiento del modelo base en el leaderboard es preliminar (23 de noviembre) y no se aportan cifras numericas de la clasificacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Ming-Image-0.2-Design-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Ming-Image-0.2-Design
- Modelo base 0.1: https://huggingface.co/inclusionAI/Ming-Image-0.1-Design
- Modelo base 0.1-Layer: https://huggingface.co/inclusionAI/Ming-Image-0.1-Design-Layer
- VAE (Comfy-Org): https://huggingface.co/Comfy-Org/Ming-Image/blob/main/vae/ming_image_vae_bf16.safetensors
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/ming-image-0.2-design-gguf/
- stable-diffusion.cpp: https://github.com/leejet/stable-diffusion.cpp
- ComfyUI-GGUF: https://github.com/city96/ComfyUI-GGUF
- PR #486 de ComfyUI-GGUF: https://github.com/city96/ComfyUI-GGUF/pull/486
- Cookbook (skill de diseno UI): https://github.com/inclusionAI/ling-cookbook/tree/main/resources/recommended-skills/ling-ui-design
- Cookbook (skill de PPT editable): https://github.com/inclusionAI/ling-cookbook/tree/main/resources/recommended-skills/image-to-editable-ppt
- Demo de la version 0.1: https://huggingface.co/spaces/hugging-apps/ming-image-0-1-design-demo
- Demo de la version 0.1-Layer: https://huggingface.co/spaces/Xiaolong-Wang/Ming-Image-0.1-Design-Layer
- Blog de la version 0.1: https://mp.weixin.qq.com/s/VGdtxfM8kbHIQJw50VD_Sw
