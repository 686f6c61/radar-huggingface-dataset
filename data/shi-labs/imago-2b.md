# shi-labs/Imago-2B

## Resumen

Imago-2B es un transformer de difusión (DiT) para generación de imágenes texto-a-imagen, desarrollado por SHI-Labs (Humphrey Shi y colaboradores) y presentado en el artículo *Unlocking Compositional Visual Generation via Reinforcement Learning* (arXiv:2612.16496). El modelo parte de SANA-1.5-1.6B, un DiT eficiente de 1.600 millones de parámetros con resolución nativa de 1024 px, y se somete a un post-entrenamiento completo con refuerzo (full-parameter RL) para mejorar la composición visual: relaciones espaciales, atributos múltiples, coherencia de escena y seguimiento complejo de instrucciones.

El problema que aborda es la debilidad típica de los modelos texto-a-imagen en prompts composicionales: cuando se piden varias entidades, atributos y relaciones a la vez, los modelos base tienden a mezclar objetos, perder alguno o ignorar restricciones espaciales. Imago-2B aplica RL sobre la salida visual usando una recompensa zero-shot basada en un modelo de lenguaje (Qwen3.5-9B ProbScore), sin necesidad de datos de preferencia humanos etiquetados.

La relevancia actual reside en que demuestra que el RL sobre un DiT pequeño y eficiente puede elevar de forma sustancial métricas de composición (media de 63,5 a 72,1 en el conjunto de benchmarks reportado) manteniendo el coste de inferencia de un modelo de 1,6B. Se distribuye en formato diffusers y se carga sobre el pipeline `SanaPipeline`, lo que facilita su integración en flujos existentes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) de SANA-1.5, post-entrenado con RL |
| Parámetros totales | 1.604.641.952 (≈1,6B) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo texto-a-imagen; resolución nativa 1024 px) |
| Tipos de cuantización | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | no disponible (el prompt se procesa con el text encoder del pipeline SANA) |
| Licencia | no disponible |
| Formato de pesos | safetensors (`diffusion_pytorch_model.safetensors`) + `config.json` |

## Arquitectura y entrenamiento

Imago-2B es un Diffusion Transformer heredado de SANA-1.5-1.6B, un modelo de difusión con atención lineal y entrenamiento a 1024 px, conocido por su eficiencia computacional frente a DiT de mayor tamaño. Imago-2B no cambia la arquitectura: sustituye los pesos del transformer del pipeline SANA por los suyos, manteniéndose el resto de componentes (VAE, text encoder, scheduler) del modelo base.

El entrenamiento consiste en un post-entrenamiento RL de parámetros completos con una recompensa zero-shot calculada por Qwen3.5-9B ProbScore, sin CFG ni penalización KL. Se usa un currículo de dos etapas secuenciales (primero `Imago-Short`, después `Imago-Long`), 500 pasos por etapa, learning rate 1e-5, algoritmo DiffusionNFT con Tree Sampling (t en [0,5; 1,0]), DAVE (bloques 16/20) y NormReg (beta = 0,05). La innovación principal es aplicar RL directo sobre la salida visual con una recompensa basada en modelo de lenguaje, evitando datasets de preferencia humanos y manteniendo el coste de entrenamiento acotado.

## Capacidades

- Generación de imágenes texto-a-imagen a 1024 px en múltiples relaciones de aspecto (de 21:9 a 9:21).
- Composición visual mejorada: relaciones espaciales, múltiples objetos, atributos combinados y restricciones de escena.
- Seguimiento de prompts largos y descriptivos (evaluado en LongBench-T2I).
- Estilos artísticos diversos con la misma semilla y prompt que el modelo base.
- Integración con `diffusers` mediante `SanaPipeline` y `SanaTransformer2DModel`.
- No soporta tool calling, agentes ni razonamiento multi-paso: es un modelo generativo de imagen, no un LLM.
- No se documentan capacidades de visión, audio ni modo thinking.

## Casos de uso

- Generación de ilustraciones editoriales con composiciones complejas: el modelo mantiene la relación espacial entre objetos y el estilo solicitado, útil para portadas y piezas de revista donde el prompt describe varias entidades y su disposición.
- Creación de assets para videojuegos y concept art: la ventana de relaciones de aspecto (21:9 a 9:21) permite generar fondos panorámicos y verticales para móvil con el mismo modelo.
- Prototipado rápido de escenas para storyboards: con 20 pasos de inferencia y guidance 4,5 se obtienen imágenes coherentes en un DiT de 1,6B, lo que reduce el coste por iteración frente a modelos de mayor tamaño.
- Generación de imágenes publicitarias con restricciones de producto: la mejora en T2I-CompBench y T2I-CoReBench indica mejor adherencia a atributos y recuentos, adecuada para banners con varios elementos especificados.
- Evaluación comparativa de modelos de difusión: al publicarse junto a ImgEval, sirve como referencia para medir composición visual en pipelines de investigación.
- Despliegue en entornos con VRAM limitada: al ser un DiT de 1,6B en bfloat16, cabe en GPUs de consumo alto y permite generar a 1024 px sin infraestructura de centro de datos.

## Benchmarks y rendimiento

Resultados reportados en la model card, con Kimi-K2.6 como juez:

| Modelo | Media | T2I-CompBench | TIIF-Bench | SpatialGenEval | T2I-CoReBench | LPD-Bench | Arena-T2I-Hard | LongBench-T2I | DrawBench PickScore |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Imago-2B | 72,1 | 3,93 | 75,1 | 73,5 | 63,7 | 91,4 | 61,9 | 3,03 | 22,7 |
| SANA-1.5 (base) | 63,5 | 3,71 | 69,2 | 63,2 | 53,3 | 83,1 | 51,5 | 2,49 | 22,7 |

La mejora es consistente en todos los benchmarks de composición, con un incremento de 8,6 puntos en la media y de hasta 10,4 puntos en Arena-T2I-Hard. En DrawBench PickScore ambos modelos empatan (22,7), lo que sugiere que la preferencia estética general no se degrada con el RL.

## Requisitos de hardware

- VRAM estimada: aproximadamente 3,2 GB solo para los pesos del transformer en bfloat16; el pipeline completo (VAE, text encoder y activaciones a 1024 px) requiere del orden de 8-12 GB según lote y resolución.
- GPU recomendadas: A100, H100 o L40S para producción con lotes; RTX 4090, RTX 4080 o RTX 3090 para uso individual.
- Cabe en GPU de consumo: sí, en RTX 3090/4080/4090 con bfloat16 y lote 1; en GPUs de 8 GB puede requerir offloading o cuantización del text encoder.
- Despliegue: `diffusers` con `SanaPipeline` (soporte nativo), así como integraciones compatibles con pipelines de difusión (por ejemplo, servidores de inferencia basados en diffusers). No se documenta soporte GGUF ni llama.cpp, al no ser un LLM.
- Latencia y throughput: no disponibles en la información proporcionada; SANA-1.5 está diseñado para inferencia eficiente y el ejemplo de la model card usa 20 pasos con guidance 4,5.

## Comparativa con modelos similares

| Modelo | Parámetros | Resolución | Contexto de prompt | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Imago-2B | 1,6B | 1024 px | no aplica | no disponible | Hugging Face (diffusers) |
| SANA-1.5-1.6B | 1,6B | 1024 px | no aplica | no disponible | Hugging Face (diffusers) |
| SDXL | ~2,6B (UNet) | 1024 px | no aplica | CreativeML Open RAIL++-M | Hugging Face, amplio ecosistema |
| FLUX.1-schnell | ~12B | hasta 2048 px | no aplica | Apache 2.0 | Hugging Face, ecosistema amplio |

Frente a SANA-1.5, Imago-2B mejora la composición sin cambiar el coste de inferencia. Frente a SDXL y FLUX, es considerablemente más pequeño que FLUX y similar a SDXL en orden de magnitud, aunque la comparación directa de calidad requiere benchmarks comunes que no se aportan en la información disponible.

## Limitaciones y advertencias

- La licencia no está indicada en la información disponible; no debe asumirse uso comercial libre hasta verificarla en el repositorio.
- El modelo es un fine-tune RL de SANA-1.5: hereda sus sesgos y limitaciones del dataset de entrenamiento original, no documentados aquí.
- Riesgo de alucinación visual: como todo modelo generativo, puede producir objetos inexistentes, texto ilegible o anatomías incorrectas, especialmente en prompts muy largos.
- Los benchmarks se evalúan con un juez automático (Kimi-K2.6), lo que introduce dependencia del juez y posible sesgo de medición.
- No hay información sobre idiomas soportados por el text encoder; el rendimiento en prompts en castellano no está verificado.
- El repositorio solo contiene los pesos del transformer; requiere descargar el pipeline base de SANA-1.5 para funcionar.
- Uso responsable: no se documentan filtros de seguridad ni mitigaciones de contenido; en producción conviene añadir moderación de prompts y salidas.

## Enlaces

- Hugging Face: https://huggingface.co/shi-labs/Imago-2B
- Artículo (arXiv): https://arxiv.org/abs/2612.16496
- Página del proyecto: https://jialuo-li.github.io/Imago-Web/
- Código de entrenamiento: https://github.com/SHI-Labs/Imago
- Infraestructura de evaluación (ImgEval): https://github.com/SHI-Labs/ImgEval
- Colección en Hugging Face: https://huggingface.co/collections/shi-labs/imago
- Modelo base: https://huggingface.co/Efficient-Large-Model/SANA1.5_1.6B_1024px_diffusers
