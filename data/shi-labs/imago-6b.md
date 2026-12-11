# shi-labs/Imago-6B

## Resumen

Imago-6B es un modelo de generación de imágenes texto-a-imagen desarrollado por SHI-Labs, presentado en el artículo *Unlocking Compositional Visual Generation via Reinforcement Learning* (arXiv:2612.16496). Se trata de un transformer DiT (Diffusion Transformer) de 6.154.908.736 parámetros, afinado a parámetros completos mediante aprendizaje por refuerzo a partir del modelo base Tongyi-MAI/Z-Image. Su objetivo es mejorar la generación visual composicional: la capacidad de respetar relaciones espaciales, atributos y múltiples objetos en escenas complejas, un punto históricamente débil en los modelos de difusión.

El modelo no introduce una arquitectura nueva, sino que aplica un post-entrenamiento con RL sobre el DiT de Z-Image, manteniendo el pipeline de inferencia original (`ZImagePipeline` de diffusers). La innovación reside en la receta de entrenamiento: un reward zero-shot basado en Qwen3.5-9B ProbScore, un currículo secuencial de dos etapas (Imago-Short → Imago-Long) y el algoritmo DiffusionNFT con Tree Sampling, DAVE y NormReg, sin CFG ni penalización KL.

Es relevante ahora porque demuestra que el RL post-entrenamiento, ya consolidado en modelos de lenguaje, traslada ganancias medibles a la generación de imágenes: el modelo reporta una media de 85,3 frente a 81,2 del base en un conjunto de ocho benchmarks evaluados con juez Kimi-K2.6. El repositorio, publicado en septiembre de 2026 y actualizado en diciembre del mismo año, acumula 151 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT), derivada de Z-Image |
| Parametros totales | 6.154.908.736 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo texto-a-imagen; resolución de salida hasta 1024x1024 en el ejemplo, ratios de 21:9 a 9:21) |
| Tipos de cuantizacion | No disponible (pesos publicados en bfloat16) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (`diffusion_pytorch_model.safetensors` + `config.json`) |
| Libreria | diffusers |
| Tamano del repo | 25,9 GB |
| Modelo base | Tongyi-MAI/Z-Image |

## Arquitectura y entrenamiento

Imago-6B es un transformer de difusión (DiT) con 6.154 millones de parámetros, inicializado desde Tongyi-MAI/Z-Image y afinado a parámetros completos. No se modifican los componentes del pipeline (VAE, text encoder); únicamente se sustituyen los pesos del transformer dentro de `ZImagePipeline`. La inferencia se realiza con 50 pasos y `guidance_scale=4.0` en el ejemplo oficial.

El entrenamiento emplea aprendizaje por refuerzo con un reward zero-shot calculado por Qwen3.5-9B ProbScore. El currículo es secuencial en dos etapas: 500 pasos sobre `shi-labs/Imago-Short` seguidos de 500 pasos sobre `shi-labs/Imago-Long`, con tasa de aprendizaje 8e-6. El algoritmo es DiffusionNFT con Tree Sampling (t en [0.5, 1.0]), DAVE en el bloque 24/30 y NormReg con beta=0.10, sin classifier-free guidance ni penalización KL. No se especifican en la información disponible el volumen de tokens de entrenamiento ni la composición del dataset.

## Capacidades

- Generación de imágenes texto-a-imagen de alta fidelidad a partir de prompts descriptivos.
- Generación composicional: respeto de relaciones espaciales, atributos por objeto y escenas con múltiples elementos.
- Soporte de múltiples estilos artísticos y ratios de aspecto desde 21:9 hasta 9:21.
- Generación con semilla reproducible mediante `torch.Generator`.
- Integración nativa con la librería diffusers y el pipeline `ZImagePipeline`.
- No se documentan capacidades de tool calling, agentes, visión de entrada, audio ni modo de razonamiento explícito.

## Casos de uso

- Ilustración editorial y conceptual: el modelo genera escenas complejas con varios objetos y relaciones espaciales definidas en el prompt, adecuado para bocetos de portadas y artículos gracias a su mejora en composición frente al base.
- Generación de assets para videojuegos: creación de ilustraciones de entornos y objetos con ratios panorámicos (21:9) para fondos y arte conceptual.
- Prototipado de diseño de producto: renderizado de descripciones detalladas de objetos (por ejemplo, un telescopio sobre un trípode) con control de estilo y formato.
- Creación de contenido para marketing: generación por lotes con semilla fija para mantener consistencia entre variaciones de un mismo prompt.
- Investigación en generación composicional: el modelo sirve como referencia y punto de partida para experimentos de RL post-entrenamiento sobre DiT, con código de entrenamiento y evaluación publicados.
- Evaluación comparativa de modelos T2I: integrable en la infraestructura ImgEval de SHI-Labs para medir rendimiento en benchmarks como T2I-CompBench o TIIF-Bench.
- Generación de material educativo y divulgativo: ilustraciones de conceptos científicos o históricos descritos textualmente con múltiples elementos.

## Benchmarks y rendimiento

Resultados publicados en la model card, evaluados con juez Kimi-K2.6:

| Modelo | Media | T2I-CompBench | TIIF-Bench | SpatialGenEval | T2I-CoReBench | LPD-Bench | Arena-T2I-Hard | LongBench-T2I | DrawBench PickScore |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Imago-6B | 85,3 | 4,14 | 88,8 | 83,0 | 94,5 | 93,6 | 82,4 | 3,61 | 23,0 |
| Z-Image (Base) | 81,2 | 3,98 | 85,7 | 77,9 | 90,8 | 91,1 | 78,0 | 3,26 | 22,4 |

La mayor ganancia relativa se observa en SpatialGenEval (+5,1 puntos) y T2I-CoReBench (+3,7), coherente con el objetivo declarado de mejorar la generación composicional.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 12-13 GB solo para los pesos del transformer, más el VAE y el text encoder del pipeline Z-Image; en la práctica se recomienda un mínimo de 16-24 GB de VRAM.
- GPU recomendadas: A100 40/80 GB, H100, L40S para producción; RTX 4090 (24 GB) para uso individual.
- Cabe en GPU de consumo de gama alta: RTX 4090 y RTX 3090 (24 GB) son suficientes para 1024x1024 en bfloat16; en GPUs de 16 GB puede requerir offloading o cuantización, aunque no se documentan pesos cuantizados oficiales.
- Opciones de despliegue: diffusers con `ZImagePipeline` (soporte oficial); no se confirma soporte de vLLM, llama.cpp, Ollama ni TGI, que no están orientados a modelos de difusión.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Contexto/resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Imago-6B | 6,15 B | DiT + RL | 1024x1024, ratios 21:9 a 9:21 | Media 85,3 (juez Kimi-K2.6) | No disponible | Hugging Face, diffusers |
| Z-Image (Base) | No disponible | DiT | 1024x1024 | Media 81,2 (mismo juez) | No disponible | Hugging Face, diffusers |
| Alternativas de la misma categoría (p. ej. SD3, FLUX) | No disponible | DiT / flow matching | No disponible | No disponible | No disponible | No disponible |

La única comparación directa documentada es con su modelo base Z-Image, sobre el que mejora en los ocho benchmarks reportados. No se han publicado en la información disponible comparaciones con otros modelos T2I de tamaño similar.

## Limitaciones y advertencias

- La licencia no está especificada en la información disponible; es imprescindible verificar los términos del modelo base Tongyi-MAI/Z-Image antes de cualquier uso comercial, ya que Imago-6B es un fine-tune del mismo.
- No se documentan sesgos conocidos, pero al ser un modelo de difusión entrenado con datos no descritos, puede reproducir sesgos demográficos y culturales presentes en dichos datos.
- Riesgo de alucinación visual: puede generar elementos inexistentes o mal ubicados en escenas complejas, especialmente con prompts ambiguos o muy largos.
- El rendimiento composicional se evaluó con un juez automático (Kimi-K2.6); los resultados pueden no correlacionar perfectamente con la preferencia humana.
- No se especifican los idiomas soportados por el text encoder; el ejemplo oficial está en inglés y no hay garantías documentadas para prompts en castellano.
- Requiere cargar el pipeline completo de Z-Image (VAE y text encoder incluidos), lo que incrementa los requisitos de memoria respecto a los 6,15 B del transformer.
- No se publican pesos cuantizados ni versiones GGUF; el despliegue en hardware limitado depende de conversiones no oficiales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shi-labs/Imago-6B
- Artículo (arXiv): https://arxiv.org/abs/2612.16496
- Página del proyecto: https://jialuo-li.github.io/Imago-Web/
- Código de entrenamiento: https://github.com/SHI-Labs/Imago
- Infraestructura de evaluación (ImgEval): https://github.com/SHI-Labs/ImgEval
- Colección en Hugging Face: https://huggingface.co/collections/shi-labs/imago
- Modelo base: https://huggingface.co/Tongyi-MAI/Z-Image
