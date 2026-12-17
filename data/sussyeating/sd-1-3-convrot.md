# SUSSYEATING/SD-1.3-ConvRot

## Resumen

SD-1.3-ConvRot es una coleccion de checkpoints cuantizados en un solo archivo de Stable Diffusion 1.3 (CompVis/stable-diffusion-v1-3), publicada por el usuario SUSSYEATING. El modelo aplica una tecnica de cuantizacion denominada ConvRot en tres niveles de precision: INT8, INT6 (esquema w6a8_int8) e INT4 (esquema asimétrico asym_w4a8_int8), manteniendo las capas Conv2d, el codificador de texto CLIP y el VAE en FP16.

El objetivo es reducir el peso de los checkpoints (de 2,13 GB en FP16 a entre 1,75 y 1,87 GB) sin degradar en exceso la calidad de generacion, permitiendo su carga directa en ComfyUI mediante el nodo nativo `Load Checkpoint` (ComfyUI >= v0.45.0) con kernels `comfy-kitchen`. Es relevante para flujos de generacion de imagen texto-a-imagen en entornos con VRAM limitada, como GPUs de consumo, donde cada centenar de megabytes importa.

El modelo hereda la arquitectura UNet + CLIP + VAE de SD 1.3, con resolucion nativa de 512x512 y una ventana de contexto textual de 77 tokens. No es un modelo de lenguaje, sino un modelo de difusion para generacion de imagen a partir de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UNet (difusion latente) + codificador de texto CLIP + VAE, base Stable Diffusion 1.3 |
| Parametros totales | no disponible (checkpoint FP16 de referencia: 2,13 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 77 tokens de prompt (ventana nativa de CLIP en SD 1.x) |
| Tipos de cuantizacion | INT8 tensorwise, INT6 (w6a8_int8), INT4 asimetrico (asym_w4a8_int8); Conv2d, CLIP y VAE en FP16 |
| Idiomas soportados | no disponible (prompts en ingles recomendado por el modelo base) |
| Licencia | CreativeML Open RAIL-M |
| Formato de pesos | safetensors (single-file para ComfyUI) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Stable Diffusion 1.3: un UNet de difusion latente que opera sobre representaciones comprimidas por un VAE, condicionado por embeddings de texto generados por un codificador CLIP. La innovacion de esta publicacion no esta en el entrenamiento (no se ha reentrenado el modelo base), sino en la cuantizacion post-entrenamiento mediante la tecnica ConvRot, que produce pesos empaquetados de un unico ancho de bits por tier, sin capas de respaldo en INT8 mezcladas.

Los tres tiers disponibles son: INT8 tensorwise (1,87 GB), INT6 con esquema w6a8_int8 (1,82 GB) e INT4 asimetrico asym_w4a8_int8 (1,75 GB). El autor indica que las capas Conv2d, el codificador CLIP y el VAE se mantienen en FP16 para preservar la fidelidad de la salida. No se dispone de informacion sobre el dataset de entrenamiento original de SD 1.3 en esta ficha, ni sobre procesos de RLHF o ajuste fino adicionales (los modelos de difusion no emplean RLHF en el sentido habitual de los LLM).

## Capacidades

- Generacion de imagen a partir de texto (text-to-image) con resolucion nativa de 512x512, incluyendo variantes no cuadradas como 768x512 y 512x768.
- Generacion imagen-a-imagen (I2I), segun se refleja en la evaluacion del autor con casos de foto I2I.
- Integracion nativa en ComfyUI mediante el nodo `Load Checkpoint` (ComfyUI >= v0.45.0) con kernels `comfy-kitchen`.
- Carga en un unico archivo safetensors, sin necesidad de nodos adicionales ni de configuraciones externas.
- Compatibilidad con el ecosistema de Stable Diffusion 1.x: samplers como `euler`, schedulers como `normal`, y el resto de nodos estandar de ComfyUI.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues verificadas; es un modelo puramente de difusion.

## Casos de uso

- Generacion de imagenes en GPUs de consumo: el tier INT4 (1,75 GB) permite cargar el checkpoint en tarjetas con 8 GB o menos de VRAM, donde el FP16 de 2,13 GB puede resultar ajustado al sumar el overhead de ComfyUI y los latentes.
- Prototipado rapido en ComfyUI: al cargarse con el nodo nativo `Load Checkpoint`, se integra en flujos existentes de SD 1.x sin reescribir grafos ni instalar extensiones.
- Evaluacion comparativa de cuantizacion: los tres tiers (INT8, INT6, INT4) permiten medir el compromiso entre tamano, latencia y fidelidad perceptiva (SSIM, PSNR, LPIPS) en un mismo pipeline.
- Generacion de imagenes para documentacion tecnica o mockups: con resolucion 512x512 o 768x512, adecuada para ilustraciones de blog, iconos o placeholders en entornos de desarrollo.
- Flujos de imagen-a-imagen para retoque o variaciones: el modelo soporta I2I, util para generar variantes de una imagen de referencia en tareas de diseno exploratorio.
- Despliegue en entornos con almacenamiento o ancho de banda limitados: el ahorro de hasta el 18 % frente a FP16 (y hasta el 59 % frente a FP32) reduce el coste de distribucion de checkpoints en infraestructura propia.
- Experimentacion academica con tecnicas de cuantizacion post-entrenamiento: los informes de metricas incluidos (`metrics/sd_v1_3_int8.json`, etc.) sirven como referencia reproducible en RTX 5070 de 12 GB.

## Benchmarks y rendimiento

El autor publica metricas comparativas frente a FP16 sin cuantizar en una RTX 5070 de 12 GB, sobre 10 casos (6 T2I cuadrados, 2 T2I no cuadrados, 2 I2I fotograficos), con 30 pasos, sampler `euler` y scheduler `normal`:

| Tier | Cosine mean / min | SSIM mean / min | PSNR mean / min | LPIPS mean | Tiempo caliente/img |
|---|---|---|---|---|---|
| FP16 baseline | referencia | referencia | referencia | referencia | 1,68 s |
| BF16 referencia | 0,99270 / 0,97241 | 0,89129 / 0,62018 | 28,55 / 16,01 dB | 0,0719 | 1,68 s |
| INT8 ConvRot | 0,99752 / 0,99479 | 0,94517 / 0,87631 | 29,54 / 21,00 dB | 0,0281 | 1,70 s |
| INT6 ConvRot | 0,99396 / 0,97953 | 0,87635 / 0,72448 | 25,01 / 16,87 dB | 0,0678 | 2,76 s |
| INT4 ConvRot | 0,98472 / 0,96177 | 0,74584 / 0,55696 | 19,67 / 14,48 dB | 0,1509 | 2,80 s |

Observaciones: el tier INT8 obtiene metricas de similitud superiores incluso al BF16 de referencia en cosine, SSIM y PSNR, con un coste de latencia practicamente nulo (1,70 s frente a 1,68 s). Los tiers INT6 e INT4 degradan progresivamente la fidelidad (LPIPS 0,0678 y 0,1509 respectivamente) y duplican el tiempo por imagen (2,76 s y 2,80 s), lo que sugiere que el beneficio principal de INT8 es la reduccion de tamano sin penalizacion perceptiva apreciable.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el checkpoint ocupa 1,75-1,87 GB en disco, a lo que hay que sumar el overhead de ComfyUI, latentes y buffers de atencion. En la practica, cabe en GPUs de 8 GB o superiores en los tres tiers.
- GPU recomendadas: el autor evalua en una RTX 5070 de 12 GB. Por tamano, deberia funcionar en RTX 3060 12 GB, RTX 4070, RTX 4090, A100 y H100; en GPUs de 8 GB (RTX 3060 8 GB, RTX 4060) el tier INT4 es la opcion mas segura.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas de 8 GB o mas con el tier INT4; el tier INT8 requiere algo mas de margen.
- Opciones de despliegue: ComfyUI >= v0.45.0 con kernels `comfy-kitchen` y GPU CUDA (requisito explicito del autor). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de difusion.
- Latencia y throughput estimados: 1,70 s/imagen (INT8), 2,76 s/imagen (INT6) y 2,80 s/imagen (INT4) en RTX 5070 de 12 GB, a 30 pasos, `euler`/`normal`, segun las metricas del autor.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SD-1.3-ConvRot INT8 | 1,87 GB (checkpoint) | 77 tokens | Cosine 0,99752, SSIM 0,94517, LPIPS 0,0281 | CreativeML Open RAIL-M | Hugging Face, single-file ComfyUI |
| SD-1.3-ConvRot INT6 | 1,82 GB | 77 tokens | Cosine 0,99396, SSIM 0,87635, LPIPS 0,0678 | CreativeML Open RAIL-M | Hugging Face, single-file ComfyUI |
| SD-1.3-ConvRot INT4 | 1,75 GB | 77 tokens | Cosine 0,98472, SSIM 0,74584, LPIPS 0,1509 | CreativeML Open RAIL-M | Hugging Face, single-file ComfyUI |
| CompVis/stable-diffusion-v1-3 (FP16) | 2,13 GB | 77 tokens | Referencia | CreativeML Open RAIL-M | Hugging Face |
| SUSSYEATING/SD-1.5-ConvRot | no disponible | 77 tokens | no disponible | CreativeML Open RAIL-M | Hugging Face |
| SUSSYEATING/SD-1.4-ConvRot | no disponible | 77 tokens | no disponible | CreativeML Open RAIL-M | Hugging Face |

La comparativa directa mas relevante es frente al checkpoint FP16 original de SD 1.3: los tres tiers reducen el tamano entre un 12,5 % y un 18,0 % manteniendo (INT8) o degradando moderadamente (INT6, INT4) la fidelidad. Los repositorios hermanos SD-1.1, SD-1.2, SD-1.4 y SD-1.5 ConvRot del mismo autor ofrecen la misma tecnica sobre otras versiones del modelo base, aunque no se dispone de sus metricas en esta ficha.

## Limitaciones y advertencias

- Sesgos conocidos: hereda los sesgos del dataset de entrenamiento de Stable Diffusion 1.3 (LAION), no documentados en la model card. Puede reproducir estereotipos de genero, raza o profesion presentes en el corpus original.
- Riesgo de alucinacion: no aplica en el sentido de los LLM, pero el modelo puede generar contenido visual incoherente, artefactos o composiciones incorrectas, especialmente en los tiers INT6 e INT4, donde la fidelidad perceptiva (LPIPS 0,0678 y 0,1509) se degrada de forma apreciable.
- Limitaciones de contexto e idioma: la ventana de 77 tokens de CLIP limita prompts largos; el modelo base esta entrenado principalmente en ingles, y no se declaran idiomas soportados.
- Restricciones de licencia: CreativeML Open RAIL-M impone restricciones de uso basadas en el anexo A (uso comercial permitido con condiciones, prohibicion de usos daninos). Cualquier redistribucion debe acompanar `LICENSE.md` y `NOTICE`, tal como exige la seccion III, parrafo 5.
- Caveat de produccion: requiere ComfyUI >= v0.45.0 y GPU CUDA con kernels `comfy-kitchen`; no funciona en CPU ni en versiones antiguas de ComfyUI. El tier INT4 duplica el tiempo por imagen respecto a FP16 en las pruebas del autor, por lo que el ahorro de memoria tiene un coste de latencia.
- El modelo tiene un uso muy bajo en la comunidad (76 descargas, 0 likes en el momento de la consulta) y no cuenta con validacion independiente fuera de las metricas del propio autor.
- No se ha publicado informacion sobre el proceso de cuantizacion ConvRot en esta ficha (paper, codigo de referencia), lo que dificulta auditar la reproducibilidad de los resultados.

## Enlaces

- Hugging Face: https://huggingface.co/SUSSYEATING/SD-1.3-ConvRot
- Modelo base: https://huggingface.co/CompVis/stable-diffusion-v1-3
- Repositorio hermano SD 1.5: https://huggingface.co/SUSSYEATING/SD-1.5-ConvRot
- Repositorio hermano SD 1.4: https://huggingface.co/SUSSYEATING/SD-1.4-ConvRot
- Repositorio hermano SD 1.2: https://huggingface.co/SUSSYEATING/SD-1.2-ConvRot
- Repositorio hermano SD 1.1: https://huggingface.co/SUSSYEATING/SD-1.1-ConvRot
- Licencia (CreativeML Open RAIL-M): https://huggingface.co/SUSSYEATING/SD-1.3-ConvRot/blob/main/LICENSE.md
- Aviso de atribucion: https://huggingface.co/SUSSYEATING/SD-1.3-ConvRot/blob/main/NOTICE
