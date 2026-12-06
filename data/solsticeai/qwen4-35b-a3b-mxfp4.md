# SolsticeAI/Qwen4-35B-A3B-MXFP4

## Resumen

Qwen4-35B-A3B-MXFP4 es una cuantizacion de precision mixta FP4 del modelo Qwen4-35B-A3B, desarrollado originalmente por el equipo de Qwen y cuantizado por SolsticeAI. Se trata de un transformer de tipo mezcla de expertos (MoE) con capacidades multimodales (image-text-to-text), orientado a despliegues de inferencia eficientes en VRAM mediante el formato MXFP4 (FP4 E2M1 con escalas E8M0 por grupo de 32). El checkpoint resultante ocupa 45,90 GB, frente a los aproximadamente 113 GB que ocuparia el modelo en BF16.

La relevancia de esta ficha radica en que permite ejecutar un modelo MoE de gran tamano en una sola GPU profesional: la model card documenta la ejecucion completa en una RTX PRO 6000 Blackwell de 96 GB, con la tabla n-gram (engram/PLE) descargada a RAM de host. La cuantizacion afecta unicamente a los expertos enrutados (40 capas x 256 expertos), manteniendo en BF16 el resto de componentes: atencion (Gated DeltaNet + QSA), expertos compartidos, routers, hyper-connections, embeddings, `lm_head`, el codificador de vision y la capa MTP/NextN.

El modelo base pertenece a la familia Qwen4 y combina arquitectura MoE con atencion hibrida y una tabla n-gram/engram, lo que lo situa en la categoria de modelos multimodales de razonamiento con soporte de tool calling y modo thinking. La licencia es Apache 2.0, igual que el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida (Gated DeltaNet + QSA), hyper-connections y capa MTP/NextN; codificador de vision |
| Parametros totales | 56.823.261.843 (segun safetensors); el nombre comercial indica 35B |
| Parametros activos | A3B (aproximadamente 3 mil millones, segun nomenclatura del modelo base) |
| Longitud de contexto | no disponible (la configuracion de ejemplo usa `max_model_len=4096`) |
| Tipos de cuantizacion | MXFP4 (W4A4 declarado; en la practica verificado como weight-only FP4 via Marlin), tabla n-gram en FP8 E4M3FN, resto BF16 |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors con compressed-tensors (`mxfp4-pack-quantized`), 28 archivos (23 shards de modelo + 5 shards de tabla n-gram FP8) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 40 capas y 256 expertos enrutados por capa, complementados por expertos compartidos. La atencion combina Gated DeltaNet con QSA (atención lineal/estado), e incorpora hyper-connections entre bloques y una capa MTP (multi-token prediction, tambien llamada NextN) que se mantiene fusionada en el checkpoint. Dispone ademas de un codificador de vision para entrada image-text-to-text y de una tabla n-gram/engram (PLE) que actua como memoria de patrones de tokens.

Esta version concreta no ha sido reentrenada: es una cuantizacion post-entrenamiento sin datos (data-free PTQ) realizada con llm-compressor 0.15.0 (`model_free_ptq`, preset MXFP4, compressed-tensors 0.20.1) aplicada exclusivamente a los expertos enrutados. Los 30.720 proyecciones de expertos (gate, up, down) se empaquetan en FP4 E2M1 con una escala E8M0 por grupo de 32. La tabla n-gram se sustituye por la version FP8 oficial de Qwen/Qwen4-35B-A3B-FP8, copiada byte a byte. Los 1.258 tensores no-expertos son byte-identicos al modelo BF16 original. No se documenta en la informacion disponible el proceso de RLHF/DPO ni la composicion del dataset de entrenamiento del modelo base.

## Capacidades

- Generacion de texto y razonamiento multi-turno, con modo thinking activable mediante `enable_thinking` en el chat template.
- Comprension de imagenes (pipeline image-text-to-text) gracias al codificador de vision incluido en BF16.
- Generacion de codigo: la model card verifica una funcion de Fibonacci iterativa funcional en salida greedy.
- Razonamiento cientifico y factual: se documenta una respuesta correcta sobre dispersion de Rayleigh y sobre la capital de Francia.
- Soporte de tool calling / function calling, heredado del modelo base (no verificado de forma independiente en esta cuantizacion).
- Capacidades de agente y razonamiento multi-paso, derivadas de la arquitectura del modelo base.
- Multilinguee limitado a ingles y chino.
- Modo thinking con etiquetas think gestionadas por el chat template.

## Casos de uso

- Despliegue en una sola GPU profesional: con 45,90 GB de checkpoint y la tabla n-gram descargada a RAM de host, cabe en una RTX PRO 6000 Blackwell (96 GB) o una H100 de 80 GB, lo que permite servir el modelo sin infraestructura multi-GPU.
- Atencion al cliente automatizada en ingles o chino: conversaciones multi-turno con modo thinking desactivado para reducir latencia, usando el chat template nativo de Qwen.
- Generacion de codigo en pipelines de CI/CD: el modelo produce funciones correctas en pruebas greedy y puede integrarse via la API OpenAI-compatible de vLLM para tareas de autocompletado o revision.
- Procesamiento de documentos con imagenes: al conservar el codificador de vision en BF16, puede extraer informacion de capturas, diagramas o formularios junto con texto.
- Razonamiento cientifico asistido: respuestas tecnicas verificadas en dominios como fisica, util para herramientas de divulgacion o soporte a investigacion.
- Evaluacion de cuantizaciones: el repositorio incluye scripts de reproduccion, verificacion de completitud e informes de PPL/KLD, lo que lo convierte en una referencia practica para estudiar el impacto de MXFP4 en modelos MoE.
- Prototipado de agentes con tool calling: la ventana de contexto configurable y el soporte de function calling permiten construir flujos de agente en entornos de desarrollo con una sola GPU.

## Benchmarks y rendimiento

La model card publica una evaluacion de calidad frente al modelo BF16, medida el 2026-12-06 con vLLM (`vllm/vllm-openai:qwen4`, `0.1.dev26393+gf247de72b`) en una RTX PRO 6000 Blackwell, sobre WikiText-2 raw test (40 chunks de 1024 tokens):

| Metrica | BF16 | MXFP4 (este repo) |
|---|---|---|
| Perplexity | 7,895 | 8,014 |
| KLD media top-20 vs BF16 (nats) | 0 | 0,1652 |
| KLD mediana top-20 | — | 0,0645 |
| KLD P99 top-20 | — | 1,345 |
| Coincidencia top-1 con BF16 | 100% | 87,66% |
| Tiempo de carga | — | 98 s |

Nota de la model card: en esa GPU el runtime ejecuto los expertos con `MarlinExperts [w=mxfp4, a=none]`, es decir, FP4 solo en pesos con activaciones BF16; un runtime con soporte nativo W4A4 podria dar cifras ligeramente distintas. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 45,90 GB para los pesos en MXFP4; la tabla n-gram FP8 ocupa aproximadamente 20,5 GB y puede descargarse a RAM de host con `engram_config={"cpu_offload": True}`.
- GPU verificada: RTX PRO 6000 Blackwell (96 GB). Compatible previsiblemente con H100 (80 GB) y A100 (80 GB) si se mantiene la descarga de la tabla a host; no verificado en la model card.
- No cabe en GPUs de consumo de 24 GB (RTX 4090) ni de 32 GB; requeriria al menos una GPU de 48 GB con la tabla n-gram en host, extremo no documentado.
- Despliegue: vLLM con la imagen `vllm/vllm-openai:qwen4` y `trust_remote_code=True`; se recomienda `enforce_eager=True` segun la configuracion probada. Formatos alternativos del mismo autor: GGUF (llama.cpp), MLX (Apple) y NVFP4 (NVFP4A16).
- Latencia y throughput: no disponibles; solo se documenta un tiempo de carga de 98 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SolsticeAI/Qwen4-35B-A3B-MXFP4 | 56,8B totales (A3B activos) | no disponible | MXFP4 + FP8 n-gram + BF16 | apache-2.0 | Hugging Face (vLLM) |
| Qwen/Qwen4-35B-A3B (BF16) | 56,8B totales (A3B activos) | no disponible | BF16 | apache-2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B-FP8 | 56,8B totales (A3B activos) | no disponible | FP8 | apache-2.0 | Hugging Face |
| SolsticeAI/Qwen4-35B-A3B-NVFP4 | 56,8B totales (A3B activos) | no disponible | NVFP4A16 | apache-2.0 | Hugging Face |

La comparativa se limita a variantes del mismo modelo base, ya que no se dispone de datos de benchmarks frente a modelos de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles y chino; el rendimiento en castellano no esta evaluado y puede degradarse.
- Perdida de calidad medible frente a BF16: perplexity de 8,014 frente a 7,895 y coincidencia top-1 del 87,66%, con una KLD P99 de 1,345 que indica colas de divergencia en algunos tokens.
- La cuantizacion W4A4 declarada en la configuracion no se ejecuto de forma nativa en la prueba documentada (se uso Marlin weight-only), por lo que el comportamiento real depende del runtime.
- La tabla n-gram FP8 de 20,5 GB exige descarga a RAM de host en GPUs de 96 GB o menos, lo que anade requisitos de memoria del sistema.
- Riesgo de alucinacion inherente al modelo base; no se han publicado evaluaciones de sesgo en la informacion disponible.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que la validacion por parte de la comunidad es practicamente nula.
- Aunque la licencia es Apache 2.0 y permite uso comercial, conviene verificar los terminos del modelo base Qwen4-35B-A3B antes de desplegarlo en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SolsticeAI/Qwen4-35B-A3B-MXFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Version FP8 oficial del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Version GGUF del mismo autor: https://huggingface.co/SolsticeAI/Qwen4-35B-A3B-GGUF
- Version MLX del mismo autor: https://huggingface.co/SolsticeAI/Qwen4-35B-A3B-MLX
- Version NVFP4 del mismo autor: https://huggingface.co/SolsticeAI/Qwen4-35B-A3B-NVFP4
- Repositorio de scripts de reproduccion: https://huggingface.co/SolsticeAI/Qwen4-35B-A3B-MXFP4/tree/main/reproduce
- llm-compressor: https://github.com/vllm-project/llm-compressor
- X del autor: https://x.com/TheSolsticeAI
- Discord del autor: https://discord.gg/rhE9zdKyE4
- GitHub del autor: https://github.com/Solstice-Labs
- Sitio web del autor: https://solsticeai.ml
