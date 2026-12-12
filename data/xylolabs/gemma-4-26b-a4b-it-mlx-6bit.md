# Xylolabs/gemma-4-26B-A4B-it-MLX-6bit

## Resumen

Esta ficha describe `Xylolabs/gemma-4-26B-A4B-it-MLX-6bit`, una cuantizacion a 6 bits del modelo instructivo multimodal `google/gemma-4-26B-A4B-it` de Google DeepMind, publicada por Xylolabs. No se trata de un modelo entrenado desde cero, sino de una conversion de pesos en formato MLX (Apple Silicon) que aplica una tecnica propia de cuantizacion denominada Full-Hessian Block-OBS combinada con GPTQ intra-bloque. El objetivo es reducir el peso del modelo de 26,8 GB (version 8 bits) a 21,6 GB manteniendo la mayor parte de la fidelidad respecto a la referencia BF16.

El modelo base pertenece a la familia Gemma 4, que combina arquitecturas densas y Mixture-of-Experts (MoE), con soporte multimodal de texto e imagen, ventana de contexto de hasta 256K tokens y cobertura de mas de 140 idiomas. La variante 26B-A4B emplea un esquema MoE con 25.805.936.206 parametros totales segun los safetensors del repositorio (aproximadamente 26B, con unos 4B activos por token segun la nomenclatura A4B).

La relevancia de esta publicacion es practica: permite ejecutar un modelo de clase 26B con capacidades de razonamiento, codigo y vision en equipos con Apple Silicon mediante `mlx-lm`, con una perdida de calidad medida y documentada respecto al original. La licencia Apache 2.0 facilita su uso comercial, aunque conviene revisar los terminos del modelo base de Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) multimodal, base Gemma 4 |
| Parametros totales | 25.805.936.206 (segun safetensors) |
| Parametros activos | 4B (denominacion A4B del modelo base) |
| Longitud de contexto | Hasta 256K tokens (modelo base) |
| Tipos de cuantizacion | 6 bits affine, group_size=64; routers en 8 bits; vision tower y normas en BF16/FP32 |
| Idiomas soportados | Mas de 140 idiomas (modelo base); no se detalla lista en la model card |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (libreria `mlx`) |
| Tamano del repositorio | 21,7 GB |
| Fecha de publicacion | 2026-12-11 |

## Arquitectura y entrenamiento

El modelo base Gemma 4 26B-A4B es un transformer con arquitectura Mixture-of-Experts: 30 capas con 128 expertos por capa segun el mapa de precision publicado (`30x128 experts`), y un router por capa que selecciona los expertos activos. La variante A4B indica aproximadamente 4B parametros activos por token sobre un total de unos 26B, lo que reduce el coste computacional en inferencia manteniendo la capacidad del modelo completo. Incorpora ademas una torre de vision (`vision_tower`) con 356 tensores multimodales preservados en esta cuantizacion.

Esta version concreta no ha sido reentrenada: Xylolabs parte de los pesos BF16 del modelo instructivo oficial y aplica una cuantizacion post-entrenamiento. La tecnica empleada es Full-Hessian Block-OBS en dos pasadas con reconstruccion por bloques, combinada con GPTQ intra-bloque, todo implementado en MLX. El mapa de precision mantiene los routers de las 30 capas en 8 bits (group_size=64), mientras que embeddings, atencion, MLP denso y expertos SwitchGLU se cuantizan a 6 bits; la torre de vision y todos los parametros de normalizacion y escala permanecen en BF16 o FP32 para preservar estabilidad numerica. No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni procesos de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento con modos de pensamiento configurables (etiquetas think) heredados del modelo base.
- Entrada multimodal de imagen con soporte de relacion de aspecto y resolucion variable; salida unicamente de texto.
- Capacidades de codigo y matematicas mejoradas respecto a generaciones anteriores de Gemma, segun la documentacion del modelo base.
- Soporte nativo de function calling y tool calling.
- Capacidades agenticas y de razonamiento multi-paso orientadas a flujos automatizados.
- Soporte multilingue en mas de 140 idiomas.
- Modo conversacional (instruct) con plantilla de chat propia del modelo base.
- Procesamiento de video en el modelo base (la model card cita video entre las modalidades; el audio nativo se limita a las variantes E2B, E4B y 12B, no a esta).

## Casos de uso

- Asistente conversacional local en Mac: con 21,6 GB de pesos en 6 bits, se puede ejecutar en equipos Apple Silicon con memoria unificada suficiente mediante `mlx-lm`, sin depender de la nube, para conversaciones multi-turno con contexto largo gracias a la ventana de hasta 256K tokens.
- Generacion de codigo en pipelines locales: el soporte de tool calling y las mejoras en benchmarks de codigo del modelo base permiten integrarlo en tareas de autocompletado, refactorizacion o generacion de tests dentro de entornos de desarrollo en macOS.
- Analisis de documentos con imagenes: la torre de vision preservada en BF16 permite procesar capturas, diagramas o formularios escaneados junto con texto para extraer informacion estructurada en flujos de back office.
- Razonamiento multi-paso con modo thinking: util para tareas de planificacion, resolucion de problemas matematicos o descomposicion de consultas complejas donde conviene activar el razonamiento extendido antes de responder.
- Atencion al cliente multilingue: la cobertura de mas de 140 idiomas y el formato instruct permiten desplegar un asistente que atienda consultas en varios idiomas desde una sola instancia local.
- Prototipado de agentes en Apple Silicon: al ser un MoE con ~4B parametros activos, ofrece latencia razonable para iterar sobre bucles agenticos y function calling en un portatil o estacion de trabajo Mac antes de escalar a servidores.
- Investigacion y evaluacion de tecnicas de cuantizacion: el repositorio publica metricas KL y top-1 frente a BF16, lo que lo convierte en un caso de estudio util para comparar metodos de cuantizacion en MLX.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de cuantizacion (divergencia KL y acuerdo top-1) medidas en `mlx-lm 0.31.3` frente a la referencia BF16, sobre WikiText-2 (`80x512`), texto de chat con plantilla (`32x512`) y prosa reservada (`40x512`). No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Variante | Tamano (GB) | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX 6-bit (esta) | 21,647 | 0,997255 | 71,93% | 0,692054 | 78,81% | 0,879581 | 75,31% | 7/7 |
| MLX 8-bit | 26,811 | 0,743817 | 76,27% | 0,501671 | 82,75% | 0,634294 | 79,60% | 7/7 |
| MLX 4-bit | 14,468 | 1,860242 | 59,86% | 1,487521 | 66,80% | 1,699165 | 63,73% | 7/7 |

La model card indica que los modelos Gemma 4 instruct presentan una KL elevada en texto sin plantilla en todos los anchos de bits; en texto con plantilla de chat, esta version 6 bits registra 0,691338 de KL y 75,29% de top-1, frente a 0,512947 y 78,69% en 8 bits y 1,396179 y 64,88% en 4 bits. El answer check con decodificacion greedy da 7/7 en las tres variantes.

## Requisitos de hardware

- VRAM o memoria unificada estimada: unos 21,7 GB solo para los pesos; con overhead de contexto y cache KV conviene disponer de 24 GB o mas de memoria unificada.
- Plataforma: exclusivamente Apple Silicon (MLX); no es compatible con CUDA de forma nativa.
- Equipos recomendados: Mac con chip M-series y 32 GB o mas de memoria unificada (M2 Pro/Max, M3 Pro/Max, M4 Pro/Max); en equipos de 24 GB puede ser ajustado con contextos largos.
- No esta pensado para GPU NVIDIA (A100, H100, RTX 4090); para esas plataformas habria que usar los pesos originales o cuantizaciones GGUF/AWQ equivalentes.
- Despliegue: `mlx-lm` (comando `mlx_lm.generate`), con soporte de servidor local de `mlx-lm` para endpoints compatibles con OpenAI. No aplica vLLM, TGI ni llama.cpp para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada; el esquema MoE con ~4B parametros activos deberia ofrecer un rendimiento superior al de un denso de 26B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs gemma-4-26B-A4B-it-MLX-6bit | 25,8B totales / ~4B activos | 256K (base) | MLX safetensors | Apache 2.0 | Cuantizacion 6 bits, solo Apple Silicon |
| Xylolabs gemma-4-26B-A4B-it-MLX-8bit | 25,8B totales / ~4B activos | 256K (base) | MLX safetensors | Apache 2.0 | Mayor fidelidad (KL 0,50 en chat) a cambio de 26,8 GB |
| Xylolabs gemma-4-26B-A4B-it-MLX-4bit | 25,8B totales / ~4B activos | 256K (base) | MLX safetensors | Apache 2.0 | 14,5 GB, pero caida notable de calidad (KL 1,49 en chat) |
| google/gemma-4-26B-A4B-it (BF16) | 25,8B totales / ~4B activos | 256K | safetensors BF16 | Apache 2.0 | Referencia de calidad; requiere ~52 GB en BF16 |

No se dispone de datos de benchmarks de tareas que permitan comparar con modelos de otros fabricantes de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- Solo funciona en Apple Silicon mediante MLX; no es portable a CUDA ni a CPU generica sin reconversion.
- La cuantizacion introduce perdida de calidad medible: la KL en texto con plantilla sube de 0,50 (8 bits) a 0,69 (6 bits) y el top-1 baja de 82,75% a 78,81%.
- Los modelos Gemma 4 instruct muestran una divergencia KL alta en texto sin plantilla de chat; conviene usar siempre la plantilla oficial para evitar degradacion.
- Riesgo de alucinacion inherente a los modelos generativos; no hay evaluacion especifica de factualidad en la informacion disponible.
- Sesgos conocidos del modelo base no documentados en esta model card; deben consultarse en la documentacion oficial de Gemma 4.
- Aunque la licencia del repositorio es Apache 2.0, el uso esta sujeto tambien a los terminos del modelo base de Google; revisar la licencia de Gemma 4 antes de un despliegue comercial.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria independiente de las metricas publicadas.
- El modo thinking puede incrementar latencia y consumo de tokens; en produccion conviene desactivarlo para tareas simples.
- La cobertura de audio no esta incluida en esta variante (solo E2B, E4B y 12B del modelo base la soportan).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-it-MLX-6bit
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Variante 8 bits: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-it-MLX-8bit
- Variante 4 bits: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-it-MLX-4bit
- Benchmarks detallados: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-it-MLX-6bit/blob/main/BENCHMARKS.md
- Coleccion Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento de Gemma 4: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion de Gemma: https://ai.google.dev/gemma/docs/core
- Informe tecnico (arXiv): https://arxiv.org/abs/2607.02770
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Repositorio de la herramienta de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
