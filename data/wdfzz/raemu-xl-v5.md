# wdfzz/Raemu-XL-V5

## Resumen

Raemu XL V5 es un modelo de difusion texto-a-imagen derivado de Stable Diffusion XL (SDXL), afinado por el autor Raelina (publicado en Hugging Face bajo el usuario wdfzz) a partir de Animagine XL 4.0 de Cagliostro Lab. Su objetivo es la generacion de ilustraciones anime con un acabado 2.5D, es decir, estetica anime pero con texturas semi-realistas, iluminacion y sombreado mas elaborados que los modelos anime planos habituales.

El modelo se distribuye en formato safetensors para la libreria diffusers y se usa mediante la clase StableDiffusionXLPipeline. Emplea prompts con estilo de etiquetas booru (tags) y esta pensado para resoluciones propias de SDXL (1024x1024 y variantes panoramicas o verticales). La licencia es OpenRAIL++ (CreativeML Open RAIL++-M), que permite uso comercial con restricciones de uso responsable.

Su relevancia es limitada: se trata de un finetune comunitario con solo 1 descarga y 0 likes en el momento de la consulta, sin benchmarks publicados ni documentacion tecnica detallada del proceso de entrenamiento. Es util como referencia de la familia de finetunes de anime sobre SDXL, pero no cuenta con evidencia publica de rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion latente (SDXL, texto-a-imagen) |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado; no se infiere del tamano) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos safetensors en el repo, 13.9 GB) |
| Idiomas soportados | en (prompts en ingles, etiquetas booru) |
| Licencia | openrail++ (CreativeML Open RAIL++-M) |
| Formato de pesos | safetensors |
| Modelo base | cagliostrolab/animagine-xl-4.0 |
| Libreria | diffusers (StableDiffusionXLPipeline) |
| Resoluciones soportadas | 1024x1024, 1152x896, 896x1152, 1216x832, 832x1216, 1344x768, 768x1344, 1536x640, 640x1536 |

## Arquitectura y entrenamiento

Raemu XL V5 es un finetune de un modelo SDXL, que a su vez es una arquitectura de difusion latente con doble codificador de texto (CLIP y OpenCLIP) y un UNet que opera sobre el espacio latente de un autoencoder variacional. No hay informacion publicada sobre el numero de parametros exactos, la composicion del dataset de entrenamiento, el numero de pasos, el uso de tecnicas como LoRA fusionados, DreamBooth, o metodos de alineacion como RLHF/DPO. La model card solo indica que parte de Animagine 4.0 y que busca mejorar texturas 2.5D, iluminacion y profundidad.

La model card recomienda ajustes de inferencia concretos: CFG entre 5 y 6, 28 pasos de muestreo, sampler Euler a, prompts positivos con "masterpiece, high score, great score" y negativos con etiquetas de baja calidad. Para Hires.fix sugiere el upscaler 4x_NMKD-YandereNeoXL, 10-15 pasos y denoising entre 0.1 y 0.3. No se documenta ninguna innovacion tecnica adicional (decodificacion especulativa, atencion lineal, etc.), lo que es coherente con un finetune comunitario de SDXL.

## Capacidades

- Generacion de imagenes texto-a-imagen en estilo anime 2.5D con texturas semi-realistas.
- Control fino mediante prompts con etiquetas booru (tags) y prompts negativos.
- Resoluciones SDXL nativas y variantes panoramicas y verticales (hasta 1536x640 y 640x1536).
- Compatible con pipelines de diffusers (StableDiffusionXLPipeline) y con endpoints compatibles.
- Soporte de Hires.fix mediante upscalers externos (4x_NMKD-YandereNeoXL).
- No se documenta soporte de tool calling, agentes, vision, audio ni modo de razonamiento; no aplica a un modelo de difusion texto-a-imagen.
- Capacidad multilingue limitada al ingles en los prompts (idioma declarado: en).

## Casos de uso

- Generacion de ilustraciones para proyectos personales o portfolios: el modelo produce imagenes anime 2.5D a 1024x1024 con los ajustes recomendados (CFG 5-6, 28 pasos, Euler a), adecuado para creadores que buscan un acabado mas texturizado que el anime plano.
- Prototipado de concept art para videojuegos o animacion: las resoluciones panoramicas y verticales permiten generar fondos y personajes en formatos de escena o de ficha de personaje sin recortes agresivos.
- Creacion de avatares y retratos estilizados: el enfasis en iluminacion y sombreado semi-realista encaja con retratos de perfil o cabeceras para redes, siempre que se respete la licencia OpenRAIL++.
- Generacion de material para moodboards y referencias visuales: la combinacion de tags booru permite iterar rapidamente sobre estilos (iluminacion, textura, composicion) antes de pasar a produccion.
- Integracion en pipelines de diffusers para experimentacion: al cargarse con StableDiffusionXLPipeline y pesos safetensors, se puede insertar en scripts de generacion por lotes o en endpoints compatibles.
- Fine-tuning posterior o fusion de LoRA: al ser un finetune de SDXL, sirve como base para entrenar LoRA de estilos concretos o para fusiones con otros modelos anime de la misma familia.
- Uso educativo para estudiar el efecto de finetunes sobre Animagine 4.0: comparar salidas con el modelo base permite analizar como cambian textura e iluminacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas cuantitativas (FID, CLIP score, evaluaciones humanas) ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia general de la familia SDXL (no confirmada para este modelo concreto), la inferencia en fp16 suele requerir del orden de 8-12 GB de VRAM, y menos con cuantizacion o con optimizaciones de memoria de diffusers; el repo pesa 13.9 GB, lo que orienta sobre el tamano de los pesos en disco.
- GPU recomendadas: no disponible en la informacion proporcionada. Por familia SDXL, GPUs con 12 GB o mas (RTX 3060 12 GB, RTX 4070, RTX 4090, A100, H100) son las habituales para inferencia comoda.
- Cabe en GPU de consumo: no confirmado para este modelo; depende de la cuantizacion y de las optimizaciones de diffusers.
- Opciones de despliegue: diffusers (StableDiffusionXLPipeline), endpoints compatibles; no se documentan otras (vLLM, llama.cpp, Ollama, TGI no aplican a un modelo de difusion de imagen).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Licencia | Contexto / resolucion | Disponibilidad |
|---|---|---|---|---|---|
| Raemu XL V5 | Difusion texto-a-imagen (SDXL) | Animagine XL 4.0 | openrail++ | Resoluciones SDXL hasta 1536x640 | Hugging Face (wdfzz/Raemu-XL-V5), 1 descarga |
| Animagine XL 4.0 | Difusion texto-a-imagen (SDXL) | SDXL | openrail++ | Resoluciones SDXL | Hugging Face (cagliostrolab/animagine-xl-4.0) |
| Stable Diffusion XL base 1.0 | Difusion texto-a-imagen (SDXL) | — | CreativeML Open RAIL++-M | 1024x1024 y variantes | Hugging Face (stabilityai/stable-diffusion-xl-base-1.0) |

No se dispone de datos de rendimiento comparativo (benchmarks) para Raemu XL V5; la comparativa se limita a categoria, base y licencia.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; los modelos de difusion entrenados con datos web y etiquetas booru suelen heredar sesgos de representacion y estilisticos.
- Riesgo de alucinacion visual: como todo modelo generativo, puede producir anatomias incorrectas (manos, extremidades), artefactos y texto ilegible; la model card incluye "bad anatomy, bad hands, sketch, jpeg artifacts, text" en el prompt negativo como mitigacion.
- Limitaciones de contexto o idioma: prompts en ingles y estilo booru; no se documenta soporte multilingue.
- Restricciones de licencia: OpenRAIL++ permite uso comercial, modificaciones y distribucion, pero prohibe usos ilegales, generacion de contenido danino, discriminacion y explotacion; exige incluir copia de la licencia, indicar cambios y preservar avisos; se ofrece "AS IS" sin garantias.
- Caveats para produccion: el modelo tiene 1 descarga y 0 likes, sin benchmarks ni documentacion de entrenamiento; no hay evidencia publica de calidad ni de estabilidad. El recuento de parametros del repo no esta verificado y no debe usarse para inferir VRAM.
- La model card incluye HTML y CSS embebido (galeria de imagenes y estilos), lo que no aporta informacion tecnica y puede romper visores Markdown basicos.

## Enlaces

- Hugging Face: https://huggingface.co/wdfzz/Raemu-XL-V5
- Modelo base (Animagine XL 4.0): https://huggingface.co/cagliostrolab/animagine-xl-4.0
- Licencia original SDXL: https://huggingface.co/stabilityai/stable-diffusion-xl-base-1.0/blob/main/LICENSE.md
- Perfil del autor en Civitai: https://civitai.com/user/Raelina
- Upscaler recomendado (4x_NMKD-YandereNeoXL): https://nmkd.de/?esrgan
- Galeria de imagenes de la model card: https://cdn-uploads.huggingface.co/production/uploads/64b24543eec33e27dc9a6eca/YtchfTH-kofOnqd05WMo-.png , https://cdn-uploads.huggingface.co/production/uploads/64b24543eec33e27dc9a6eca/KAUAA8BndnWuxdSp4jFIp.png , https://cdn-uploads.huggingface.co/production/uploads/64b24543eec33e27dc9a6eca/WwZFud6lQKJbl4xxKBYIV.png , https://cdn-uploads.huggingface.co/production/uploads/64b24543eec33e27dc9a6eca/cmz_OD8WD8RhlGH-lEvNw.png
