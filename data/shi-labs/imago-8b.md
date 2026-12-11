# shi-labs/Imago-8B

## Resumen

Imago-8B es un modelo de generacion de imagen a partir de texto (text-to-image) desarrollado por SHI-Labs. Se trata de un post-entrenamiento mediante aprendizaje por refuerzo (RL) de parametros completos sobre el transformer DiT `baidu/ERNIE-Image`, presentado en el articulo "Unlocking Compositional Visual Generation via Reinforcement Learning". El modelo no introduce una arquitectura nueva, sino que afina el denoiser DiT de ERNIE-Image para mejorar la fidelidad compositiva de las imagenes generadas.

La propuesta central es el uso de RL con una recompensa zero-shot basada en el modelo Qwen3.5-9B (ProbScore), junto con un curriculum de dos etapas (Imago-Short e Imago-Long) y el algoritmo DiffusionNFT con Tree Sampling, DAVE y NormReg, sin CFG ni penalizacion KL. El objetivo es resolver el problema clasico de la generacion compositiva: prompts con multiples objetos, relaciones espaciales y atributos que los modelos de difusion tienden a mezclar o ignorar.

Con 8.033 millones de parametros en el transformer DiT y pesos en safetensors (repo de 32,1 GB), Imago-8B se posiciona como un modelo de imagen de gran tamano para pipelines de difusion de alta calidad. Su relevancia actual radica en demostrar que el RL post-entrenamiento, habitual en LLM, puede aplicarse con exito a modelos de difusion para mejorar el razonamiento compositivo sin reentrenar desde cero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer DiT (Diffusion Transformer) sobre ERNIE-Image |
| Parametros totales | 8.033.490.048 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen; no aplica contexto de texto) |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (diffusion_pytorch_model.safetensors + config.json) |

## Arquitectura y entrenamiento

Imago-8B es un Diffusion Transformer (DiT) que actua como denoiser dentro del pipeline `ErnieImagePipeline` de diffusers (version >= 0.41.0). El repositorio contiene unicamente los pesos del transformer afinado; el resto del pipeline (VAE, text encoder y scheduler) se carga desde el modelo base `baidu/ERNIE-Image`. El prompt enhancer del pipeline base no se utiliza (`pe=None`, `use_pe=False`).

El entrenamiento consistio en un RL de parametros completos con una recompensa zero-shot basada en Qwen3.5-9B (ProbScore). Se aplico un curriculum secuencial de dos etapas: 800 pasos sobre `shi-labs/Imago-Short` seguidos de 800 pasos sobre `shi-labs/Imago-Long`, con learning rate de 8e-6. El algoritmo es DiffusionNFT combinado con Tree Sampling (rango de timesteps 0.5 a 1.0), DAVE en el bloque 20/36 y NormReg con beta=0.30. Destaca la ausencia de classifier-free guidance y de penalizacion KL durante el RL, lo que simplifica el proceso de optimizacion.

## Capacidades

- Generacion de imagenes a partir de prompts de texto en multiples estilos artisticos y relaciones de aspecto (desde 21:9 hasta 9:21).
- Mejora de la fidelidad compositiva: manejo de multiples objetos, relaciones espaciales y atributos en un mismo prompt.
- Generacion de alta resolucion (ejemplos con 1024x1024) con 50 pasos de inferencia y guidance_scale de 4.0.
- Control de semilla para reproducibilidad mediante `torch.Generator`.
- Integracion con la libreria diffusers mediante `ErnieImageTransformer2DModel` y `ErnieImagePipeline`.
- Soporte de distintos ratios de aspecto configurables por parametro (`height`, `width`).
- No dispone de tool calling, capacidades de agente ni modo de razonamiento textual; es exclusivamente un modelo de generacion de imagen.

## Casos de uso

- Generacion de ilustraciones editoriales: el modelo produce imagenes coherentes a partir de descripciones detalladas con multiples elementos, adecuado para portadas y material grafico con requisitos compositivos estrictos.
- Creacion de assets para videojuegos: generacion de concept art de escenarios y objetos con relaciones espaciales definidas, gracias a la mejora en SpatialGenEval (84,9 frente a 80,4 del base).
- Prototipado de diseno de producto: generacion de imagenes de producto sobre fondos y contextos especificos descritos en el prompt, con control de relacion de aspecto para formatos de catalogo.
- Marketing y publicidad: creacion de imagenes promocionales con varios sujetos y atributos controlados, donde la fidelidad al prompt es critica para evitar reescrituras manuales.
- Ilustracion de articulos tecnicos o cientificos: generacion de diagramas conceptuales y escenas descriptivas complejas que requieren colocar varios objetos en una disposicion concreta.
- Investigacion en generacion visual: servir como punto de partida para estudiar RL post-entrenamiento en modelos de difusion, con codigo de entrenamiento y evaluacion publicados (ImgEval).
- Generacion de contenido para redes sociales en formatos panoramicos o verticales: el soporte de ratios de 21:9 a 9:21 permite adaptar la salida a distintos canales sin recortes.

## Benchmarks y rendimiento

Resultados publicados en la model card, evaluados con juez Kimi-K2.6:

| Modelo | Mean | T2I-CompBench | TIIF-Bench | SpatialGenEval | T2I-CoReBench | LPD-Bench | Arena-T2I-Hard | LongBench-T2I | DrawBench PickScore |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Imago-8B | 87,7 | 4,14 | 88,4 | 84,9 | 92,1 | 95,2 | 88,6 | 4,10 | 23,4 |
| ERNIE-Image (base) | 84,2 | 4,11 | 86,3 | 80,4 | 92,2 | 92,8 | 84,2 | 3,58 | 23,0 |

Imago-8B supera al modelo base en la media global y en la mayoria de benchmarks, con mejoras destacadas en LongBench-T2I (4,10 frente a 3,58), LPD-Bench (95,2 frente a 92,8) y Arena-T2I-Hard (88,6 frente a 84,2). En T2I-CoReBench el modelo base obtiene una decima mas (92,2 frente a 92,1).

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos del transformer ocupan aproximadamente 16 GB en bfloat16 (8.033 millones de parametros); sumando VAE, text encoder y activaciones, se recomienda un minimo de 24 GB de VRAM para resoluciones de 1024x1024.
- GPU recomendadas: A100 (40/80 GB), H100, L40S o RTX 4090 (24 GB) para resoluciones estandar. Para lotes grandes o resoluciones superiores, se recomienda A100 80 GB o H100.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) con bfloat16 y resolucion 1024x1024; en GPUs de 16 GB podria requerir offloading o cuantizacion, no documentada oficialmente.
- Opciones de despliegue: diffusers (recomendado, con `ErnieImagePipeline`), y potencialmente otros runners compatibles con pipelines de diffusers. No se documenta soporte nativo en vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a LLM).
- Latencia y throughput: no disponibles en la informacion proporcionada. Los ejemplos usan 50 pasos de inferencia con guidance_scale de 4.0.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Imago-8B | 8.033 M | DiT (post-entrenamiento RL) | Text-to-image compositivo | no disponible | Hugging Face (shi-labs/Imago-8B) |
| ERNIE-Image (base) | no disponible | DiT | Text-to-image | no disponible | Hugging Face (baidu/ERNIE-Image) |
| Imago-Short / Imago-Long | no disponible | DiT (etapas del curriculum) | Text-to-image | no disponible | Hugging Face (shi-labs) |

La comparativa mas directa es con el modelo base ERNIE-Image, del que Imago-8B hereda la arquitectura y sobre el que mejora en la mayoria de benchmarks (media 87,7 frente a 84,2). No se dispone de datos de otros modelos de imagen comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia no especificada: al no indicarse licencia en la model card ni en los metadatos, no se puede garantizar el uso comercial; es necesario contactar con el autor o revisar la licencia del modelo base `baidu/ERNIE-Image`.
- Dependencia del modelo base: requiere descargar `baidu/ERNIE-Image` (VAE, text encoder, scheduler) ademas de los pesos del transformer, lo que incrementa los requisitos de almacenamiento y la complejidad del despliegue.
- Solo se publican los pesos del transformer: no es un pipeline autonomo; hay que construirlo manualmente con diffusers >= 0.41.0.
- Riesgo de sesgos y alucinacion visual: como modelo de difusion, puede generar contenido estereotipado o inexacto respecto al prompt, especialmente en escenas muy complejas o con texto dentro de la imagen.
- Idiomas soportados no documentados: el comportamiento multilingue del text encoder no esta especificado; se desconoce el rendimiento en prompts en castellano.
- Sin cuantizaciones oficiales: no se documentan versiones GGUF, FP8 ni int8, lo que limita el despliegue en hardware con poca VRAM.
- Modelo reciente y con pocas descargas (26) y cero likes en el momento de la consulta: ecosistema y validacion por la comunidad aun limitados.
- No apto para tareas de texto, codigo o agentes: es exclusivamente un generador de imagen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shi-labs/Imago-8B
- Modelo base: https://huggingface.co/baidu/ERNIE-Image
- Paper (arXiv:2612.16496): https://arxiv.org/abs/2612.16496
- Pagina del proyecto: https://jialuo-li.github.io/Imago-Web/
- Codigo de entrenamiento: https://github.com/SHI-Labs/Imago
- Infraestructura de evaluacion (ImgEval): https://github.com/SHI-Labs/ImgEval
- Coleccion en Hugging Face: https://huggingface.co/collections/shi-labs/imago
