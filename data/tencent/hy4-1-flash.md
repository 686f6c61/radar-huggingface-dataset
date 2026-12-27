# tencent/Hy4.1-flash

## Resumen

Hy4.1-flash es un modelo multimodal de tipo mixtura de expertos (MoE) desarrollado por Tencent Hunyuan, presentado como su modelo Hy mas rentable hasta la fecha. Acepta de forma nativa entradas de texto e imagen y genera texto, con una ventana de contexto de hasta 1M de tokens (1.048.576). Combina un tronco linguistico de 42 capas (una densa y 41 MoE) con un codificador visual derivado de SigLIP2-So400m-Patch16-Res512 conectado mediante un proyector MLP.

El modelo declara 220.257.630.765 parametros totales en los metadatos del Hub. La model card desglosa 155,5B en el tronco (excluyendo Engram, ViT y DFly2.1), 63,5B en parametros Engram (embeddings de n-gramas), 0,43B en el ViT y 0,85B en el drafter DFly2.1. Por token se activan 11,3B de parametros de texto mas 0,43B de vision.

Su relevancia actual reside en la combinacion de contexto de 1M tokens, activacion dispersa de bajo coste computacional (16 de 512 expertos enrutados por token en espacio latente) y decodificacion especulativa integrada mediante un drafter de 5 capas que reutiliza la cache KV y los indices dispersos del modelo objetivo. Se publica bajo licencia Tencent Hy License, con soporte para transformers, vLLM, SGLang, cuantizacion y GGUF de terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con atencion hibrida: atencion dispersa (IndexPool) + sliding-window attention (SWA) en proporcion 1:3, formulacion MLA, MRoPE intercalado, iHC (identity Hyper-Connections) con 4 flujos residuales |
| Parametros totales | 220.257.630.765 (~220B). Desglose: 155,5B tronco (excluyendo Engram, ViT y DFly2.1) + 63,5B Engram + 0,43B ViT + 0,85B DFly2.1 |
| Parametros activos | Texto 11,3B + vision 0,43B por token (16 de 512 expertos enrutados + 1 experto compartido por capa MoE) |
| Longitud de contexto | 1M (1.048.576 tokens) |
| Tipos de cuantizacion | No disponible en la model card; existe repositorio GGUF de terceros (AngelSlim/Hy4.1-flash-GGUF) |
| Idiomas soportados | No disponible |
| Licencia | Tencent Hy License (license:other) |
| Formato de pesos | safetensors (tamano del repo: 440,5 GB) |

Especificaciones adicionales del tronco: capas 42 (1 densa + 41 MoE), hidden size 3.072, vocabulario 120.832. Atencion: 12 capas dispersas (32 cabezas de atencion, RoPE base 10.000.000) y 30 capas SWA (64 cabezas, RoPE base 10.000); q_lora_rank 1.024, kv_lora_rank 512, dimension QK 192+64, dimension V 256; seleccion dispersa de hasta 2.048 tokens mediante seleccion a nivel de grupo; ventana SWA causal de 512 tokens (511 precedentes + actual). Patron de capas: 2 × dispersa → 10 × (3 × SWA → dispersa). FFN: intermedia densa 13.824, 512 expertos enrutados y 1 compartido por capa MoE, dimension latente MoE 1.536, intermedia de experto 1.536. Engram: bigramas y trigramas, aplicados en las capas 1, 11, 21 y 31 (indices desde 0), 8 cabezas hash por orden, vocabulario hash de 10,3M por cabeza, dimension 768 por orden (8 × 96), tabla de embeddings de 63,4B parametros. Codificador visual: 27 capas, hidden size 1.152, intermedia 4.304, 16 cabezas, patch 16 × 16, embedding posicional 128 × 128, fusion de caracteristicas visuales 2 × 2.

## Arquitectura y entrenamiento

Hy4.1-flash es un transformer multimodal MoE con tres cambios arquitectonicos destacados respecto a Hy4. En primer lugar, atencion hibrida: se intercalan atencion dispersa con IndexPool (seleccion de hasta 2.048 tokens a nivel de grupo) y sliding-window attention de 512 tokens en una proporcion 1:3, lo que reduce el coste de atencion en secuencias largas de hasta 1M de tokens. En segundo lugar, LatentMoE: los expertos enrutados operan en un espacio latente de dimension 1.536, con 16 de 512 expertos enrutados activados por token mas un experto compartido. En tercer lugar, N-gram embedding (Engram): el tronco se aumenta con representaciones aprendidas de bigramas y trigramas recuperadas mediante busquedas hash multicabezal, con 63,4B parametros en tablas de embeddings distribuidas en cuatro capas concretas.

El codificador visual deriva de SigLIP2-So400m-Patch16-Res512 (0,43B parametros) y se conecta al tronco via proyector MLP, con MRoPE intercalado para la codificacion posicional multimodal. Adicionalmente, el modelo integra un drafter DFly2.1 de 5 capas y 0,85B parametros que reutiliza la cache KV y los indices dispersos del modelo objetivo para decodificacion especulativa de contexto largo a coste constante y bajo.

Los datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada. La model card menciona una grafica interna de bits-per-byte sobre validacion de codigo y agentes, pero no se recogen valores numericos.

## Capacidades

- Generacion de texto con razonamiento y trabajo de conocimiento cotidiano (la model card destaca la mejora en "everyday knowledge work").
- Comprension nativa de imagenes y generacion de texto a partir de texto e imagen (pipeline image-text-to-text).
- Desarrollo frontend, segun las mejoras destacadas por el autor.
- Computer use (uso de ordenador/agentes de interaccion con interfaz).
- Soporte de contexto extremadamente largo: hasta 1M tokens.
- Decodificacion especulativa integrada de bajo coste mediante DFly2.1, que reutiliza la cache KV y los indices dispersos del modelo objetivo.
- Capacidades multilingues: no disponibles (no se especifican idiomas soportados).
- Tool calling / function calling: no se menciona explicitamente en la informacion disponible.
- Modo thinking: no disponible.

## Casos de uso

- Atencion al cliente automatizada con historial extenso: la ventana de 1M tokens permite mantener conversaciones multi-turno con documentos y tickets completos en contexto sin troceado agresivo ni recuperacion externa constante.
- Desarrollo frontend asistido: el modelo esta orientado explicitamente a tareas de frontend, por lo que puede generar y depurar componentes de interfaz a partir de descripciones en texto y capturas de pantalla.
- Automatizacion de tareas con ordenador (computer use): el soporte multimodal texto-imagen lo hace apto para agentes que interpretan capturas de pantalla y emiten acciones sobre interfaces.
- Analisis de documentos tecnicos largos con imagenes: combinacion de contexto de 1M tokens y entrada visual para revisar manuales, diagramas y tablas en un unico pase.
- Asistente de investigacion y trabajo de conocimiento cotidiano: el autor lo posiciona como su modelo Hy mas rentable para tareas de conocimiento general.
- Integracion como API compatible con OpenAI: la model card documenta un "OpenAI-compatible API" en el quickstart, lo que permite sustituir un endpoint existente sin reescribir clientes.
- Servicio en produccion autoalojado con vLLM o SGLang: la documentacion incluye despliegue en ambos frameworks, ademas de cuantizacion y GGUF comunitario para equipos con menos VRAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos en la informacion disponible. La model card menciona una grafica interna de bits-per-byte sobre validacion de codigo y agentes, pero no se proporcionan valores comparativos con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. A partir del tamaño del repo (440,5 GB en safetensors, aproximadamente FP8/16-bit dados los 220B parametros), la inferencia en precision completa precisa del orden de cientos de GB de memoria; la model card referencia opciones de cuantizacion y un repo GGUF de terceros para reducir la huella.
- GPU recomendadas: no disponibles de forma explicita. Por el tamaño del tronco y la activacion de 11,3B parametros por token, el despliegue requiere multiples GPU de centro de datos (por ejemplo A100/H100/H200), aunque no se confirma en la informacion disponible.
- Consumer GPU: no cabe en GPUs de consumo individuales por el tamano total de 220B parametros, presentacion de pesos y el requisito de contexto de 1M tokens; son necesarias cuantizaciones GGUF agresivas y sharding o un despliegue multi-GPU.
- Opciones de despliegue: transformers, vLLM, SGLang, API compatible con OpenAI, cuantizacion documentada, y GGUF comunitario (AngelSlim/Hy4.1-flash-GGUF). La documentacion tambien describe DFly2.1 para decodificacion especulativa.
- Latencia y throughput: no disponibles. La decodificacion especulativa DFly2.1 se describe como de coste constante y bajo en contexto largo.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de benchmarks ni de rendimiento de modelos comparables que permitan una comparativa fiable.

## Limitaciones y advertencias

- Licencia: Tencent Hy License (license:other). Se recomienda leer el texto completo del LICENSE antes del uso comercial, ya que las condiciones pueden incluir restricciones especificas.
- Sesgos: no se documenta informacion sobre sesgos conocidos en la model card disponible.
- Alucinacion: como modelo generativo de texto, presenta riesgo de alucinacion. El autor no publica tasas ni evaluaciones de fidelidad.
- Contexto e idioma: no se detalla que idiomas estan soportados, por lo que el comportamiento en castellano no esta garantizado ni documentado.
- Multimodalidad: la vision esta limitada a entrenamiento y patch 16×16 con embedding posicional 128×128; no se describen capacidades de audio, video ni salida multimodal.
- Derecho de uso en agentes: aunque la model card cita "computer use" como mejora, no se detalla el conjunto de herramientas, el nivel de autonomia permitido ni las salvaguardas de seguridad.
- Coste de despliegue: con 220B parametros totales y 440,5 GB de repositorio, la inferencia en precision completa exige infraestructura de centro de datos; el uso en entornos limitados depende de cuantizaciones, que pueden degradar la calidad.
- Faltan datos detallados de entrenamiento (tokens, composicion del dataset, uso de RLHF/DPO), lo que limita la evaluacion de riesgos de contaminacion y sesgo.
- El nombre de los parametros "Engram" (63,5B) conviene tenerlo presente al calcular el tamano y el coste de memoria: representa casi el 29% de los parametros totales pero no se activa igual que el tronco.

## Enlaces

- Hugging Face: https://huggingface.co/tencent/Hy4.1-flash
- ModelScope: https://modelscope.cn/models/Tencent-Hunyuan/Hy4.1-flash
- Repositorio GitHub: https://github.com/Tencent-Hunyuan/Hy4.1-flash
- Sitio oficial del modelo: https://hy.tencent.ai/research/hy4-flash
- GGUF comunitario: https://huggingface.co/AngelSlim/Hy4.1-flash-GGUF
- AtomGit: https://ai.gitcode.com/tencent_hunyuan/Hy4.1-flash
- Licencia: https://huggingface.co/tencent/Hy4.1-flash/blob/main/LICENSE
- README en chino: https://huggingface.co/tencent/Hy4.1-flash/blob/main/README_CN.md
