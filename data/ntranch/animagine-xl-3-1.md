# NTRanch/animagine-xl-3.1

## Resumen

Animagine XL 3.1 es un modelo de difusion texto-a-imagen basado en la arquitectura Stable Diffusion XL (SDXL), desarrollado originalmente por Cagliostro Lab (Linaqruf) y especializado en la generacion de ilustraciones de estilo anime. Este repositorio concreto, publicado por NTRanch, es un espejo de archivo sin modificaciones de los pesos en formato diffusers del modelo original, verificado byte a byte mediante hashes sha256 contra los hashes LFS publicados por el repositorio de origen. No introduce ningun cambio ni ajuste sobre el modelo de referencia.

El modelo resuelve la necesidad de generar imagenes ilustradas de alta calidad con estilos propios del anime, incluyendo personajes conocidos y estilos de franquicias populares, gracias a un entrenamiento afinado sobre SDXL con un dataset curado de ilustraciones. Con aproximadamente 2.567 millones de parametros y un repositorio de 6,9 GB en precision de pesos completa, se distribuye bajo la licencia CreativeML Open RAIL++-M, que impone restricciones de uso que se heredan a cualquier destinatario.

Su relevancia actual es fundamentalmente de preservacion: al tratarse de un espejo de archivo, garantiza la disponibilidad de los pesos originales ante posibles retiradas del repositorio upstream. Para cualquier uso en produccion se recomienda acudir al repositorio original de Cagliostro Lab y consultar su model card, que contiene la documentacion completa de prompts, parametros de muestreo y limitaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Stable Diffusion XL (SDXL), difusion latente texto-a-imagen |
| Parametros totales | 2.567.463.684 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo texto-a-imagen; el texto se procesa con tokenizador CLIP con limite de 77 tokens por encoder) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en precision completa, safetensors) |
| Idiomas soportados | no disponible |
| Licencia | CreativeML Open RAIL++-M (openrail++) |
| Formato de pesos | safetensors (layout diffusers) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura SDXL, un modelo de difusion latente que combina un autoencoder variational (VAE) para comprimir imagenes al espacio latente, dos text encoders (CLIP ViT-L y OpenCLIP ViT-bigG) para la codificacion del prompt y una U-Net como red de denoising. SDXL incorpora ademas un modulo de condicionamiento por tamano y recorte que mejora la composicion a distintas resoluciones. El modelo original fue afinado por Cagliostro Lab sobre SDXL base con un dataset de ilustraciones de anime y un esquema de etiquetado estructurado que permite controlar personaje, franquicia, estilo y calidad mediante tags.

La informacion proporcionada no incluye detalles sobre el numero de tokens o imagenes de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF, DPO o ajuste por preferencias. Tampoco se documentan innovaciones tecnicas adicionales mas alla de las propias de SDXL. Este repositorio en particular no anade entrenamiento ni modificacion alguna: es un espejo byte-identico del modelo upstream.

## Capacidades

- Generacion de imagenes texto-a-imagen en resoluciones propias de SDXL (1024x1024 y variantes de aspecto).
- Especializacion en ilustracion de estilo anime: personajes, retratos, escenas y composiciones propias del genero.
- Control mediante prompts con etiquetado estructurado (tags de personaje, franquicia, estilo y calidad) heredado del modelo original.
- Condicionamiento por resolucion y recorte gracias al modulo de SDXL.
- Compatibilidad con la pipeline `StableDiffusionXLPipeline` de diffusers.
- Compatibilidad con endpoints de inferencia (tag `endpoints_compatible`).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo generativo de imagenes, no un modelo de lenguaje.
- Capacidades multilingues: no documentadas en la informacion disponible.

## Casos de uso

- Generacion de ilustraciones para proyectos personales de anime: el modelo produce imagenes de personajes y escenas con estilos reconocibles usando prompts con tags, adecuado para ilustradores que necesitan bocetos o referencias rapidas.
- Creacion de arte conceptual para videojuegos o narrativa visual: permite explorar variaciones de diseno de personajes mediante cambios en el prompt, acelerando la fase de ideacion.
- Prototipado de assets para fan art y comunidades: al estar especializado en estilos de anime, genera resultados coherentes con las convenciones visuales del genero sin necesidad de ajuste adicional.
- Archivado y re-descarga fiable de pesos: al ser un espejo verificado con sha256, sirve como fuente de respaldo para investigadores que necesitan reproducir experimentos con los pesos exactos del modelo original.
- Experimentacion con pipelines diffusers: integrable en flujos de trabajo que usan `StableDiffusionXLPipeline` para pruebas de generacion, comparacion de samplers o evaluacion de prompts.
- Generacion de material para investigacion sobre modelos de difusion: util como punto de partida para estudios sobre sesgos, estilos o calidad en modelos especializados en anime.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos completos en safetensors ocupan aproximadamente 6,9 GB; en fp16 se situan en torno a 5-6 GB, por lo que se recomienda un minimo de 8 GB de VRAM para inferencia basica y 12-16 GB para resoluciones de 1024x1024 con margen.
- GPU recomendadas: NVIDIA RTX 3060 12 GB, RTX 4070, RTX 4090 para uso en consumer; A100 o H100 para despliegue por lotes o servicios de alta concurrencia.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM, especialmente usando fp16 o tecnicas de offloading.
- Opciones de despliegue: diffusers (`StableDiffusionXLPipeline`), ComfyUI, Automatic1111, InvokeAI, y servidores de inferencia compatibles con endpoints. No se documenta soporte nativo de llama.cpp u Ollama, que estan orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|
| Animagine XL 3.1 (este espejo) | ~2.567 M | SDXL, 1024x1024 | CreativeML Open RAIL++-M | Hugging Face (espejo de archivo) |
| Animagine XL 3.1 (upstream, Cagliostro Lab) | ~2.567 M | SDXL, 1024x1024 | CreativeML Open RAIL++-M | Hugging Face (repositorio original) |
| Stable Diffusion XL base | ~2.600 M | SDXL, 1024x1024 | CreativeML Open RAIL++-M | Hugging Face (Stability AI) |
| Pony Diffusion V6 XL | ~2.600 M | SDXL, 1024x1024 | CreativeML Open RAIL++-M | Hugging Face |

La comparativa se limita a caracteristicas estructurales, ya que la informacion proporcionada no incluye resultados de benchmarks que permitan comparar rendimiento cualitativo entre estos modelos.

## Limitaciones y advertencias

- Sesgos conocidos: al ser un modelo afinado sobre ilustraciones de anime, puede reproducir estereotipos visuales y de representacion propios del genero y del dataset de entrenamiento; no se documentan evaluaciones de sesgo en la informacion disponible.
- Riesgo de alucinacion visual: como todo modelo de difusion, puede generar anatomia incorrecta, artefactos en manos y texto, o composiciones incoherentes con el prompt.
- Limitaciones de contexto e idioma: el prompt se procesa con text encoders CLIP con un limite de 77 tokens por encoder; no se documentan capacidades multilingues.
- Restricciones de licencia: la CreativeML Open RAIL++-M impone restricciones de uso que se heredan a los destinatarios; es responsabilidad del usuario revisar los terminos antes de un uso comercial.
- Repositorio espejo: este repositorio no es el original y no ofrece soporte, documentacion completa ni actualizaciones; para produccion debe acudirse al repositorio de Cagliostro Lab.
- Sin garantias del espejo: aunque se verifica la identidad byte a byte de los pesos, el mantenimiento y la vigencia del espejo dependen del autor del mismo.
- No apto para tareas de lenguaje: no realiza generacion de texto, razonamiento, codigo ni tool calling.

## Enlaces

- Repositorio de este espejo: https://huggingface.co/NTRanch/animagine-xl-3.1
- Repositorio original (Cagliostro Lab): https://huggingface.co/cagliostrolab/animagine-xl-3.1
- Documentacion de diffusers para SDXL: https://huggingface.co/docs/diffusers/using-diffusers/sdxl
- Licencia CreativeML Open RAIL++-M: https://huggingface.co/spaces/CompVis/stable-diffusion-license
