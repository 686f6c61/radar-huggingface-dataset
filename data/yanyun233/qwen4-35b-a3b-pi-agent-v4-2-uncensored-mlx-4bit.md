# Yanyun233/Qwen4-35B-A3B-Pi-Agent-v4.2-Uncensored-MLX-4bit

## Resumen
Qwen4-35B-A3B-Pi-Agent-v4.2-Uncensored-MLX-4bit es una exportación cuantizada en 4 bits para Apple Silicon (formato MLX) de un modelo MoE multimodal de la familia Qwen4-35B-A3B, publicado por el usuario Yanyun233. El modelo deriva de una fusión de pesos de varios checkpoints: la base Qwen/Qwen4-35B-A3B, el refinamiento Swift-Qwen4-35B-A3B de ukisai y dos adaptadores LoRA orientados a agentes (Pi-Agent), seguida de una capa de "uncensoring" ligera para reducir rechazos.

La ficha de Hugging Face corresponde a la revisión v4.2 (fecha de creación 2026-12-14, actualización 2026-12-22), aunque la model card incluida describe la versión v5.0 y enlaza a otros repositorios de la misma colección. Es relevante porque ofrece un modelo MoE de gran tamaño (35B totales con 3B activos según la nomenclatura) en un formato optimizado para memoria unificada de Apple Silicon, con soporte de visión, tool calling y modo de razonamiento, y con una política de rechazo prácticamente nula.

La información disponible es parcial: la model card detalla la cuantización y benchmarks de una exportación GGUF derivada de las mismas fuentes BF16, pero no se han publicado métricas específicas para esta exportación MLX 4-bit.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia Qwen4, tag `qwen4_moe`) con atención densa, capas GDN, expertos compartidos y enrutados, torre ViT de 27 bloques y cabeza MTP de decodificación especulativa |
| Parametros totales | 35B (según nomenclatura del modelo; recuento sin verificar) |
| Parametros activos | 3B (según nomenclatura del modelo; recuento sin verificar) |
| Longitud de contexto | No disponible en la información proporcionada (los benchmarks GGUF mencionan slots de contexto de 98K–104K) |
| Tipos de cuantizacion | Exportación MLX 4-bit mixta: atención densa, GDN y expertos compartidos en 8-bit (group_size=64); `lm_head` en 6-bit (group_size=64); expertos enrutados (40 capas × 256 expertos) en 4-bit (group_size=64); tabla PLE n-gram (128 shards) en 4-bit (group_size=32) |
| Idiomas soportados | Inglés y chino (`en`, `zh`) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (8 shards, 3,259 tensores, 32.80 GiB), librería `mlx` |

## Arquitectura y entrenamiento
El modelo es un transformer de mezcla de expertos (MoE) de la familia Qwen4, con 40 capas que contienen 256 expertos enrutados cada una, además de expertos compartidos, capas de atención densa y capas GDN (probablemente *gated delta network* o mecanismo recurrente similar, según la terminología de la model card). Incluye una torre de visión ViT de 27 bloques, lo que habilita el pipeline `image-text-to-text`, y una cabeza MTP (*multi-token prediction*) destinada a decodificación especulativa. También incorpora una tabla PLE n-gram de 128 shards, un componente de embeddings/representaciones de n-gramas típico de modelos Qwen recientes.

El entrenamiento original corresponde a Qwen/Qwen4-35B-A3B (no se detallan en la información disponible el número de tokens, la composición del dataset ni si hubo RLHF o DPO). Sobre esa base se aplicaron adaptadores LoRA de terceros: `ukisai/Swift-Qwen4-35B-A3B`, `jamesarslan/Qwen4-35B-A3B-Pi-Agent-LoRA` y `AtomicChat/Qwen4-35B-A3B-Pi-LoRA`, fusionados en FP32. Posteriormente se aplicó un proceso de "uncensoring" ortogonal ligero (`yanauto v2 ×0.30` + `OS-Software Heretic-v3 ×0.85`) que modifica los pesos para reducir la tendencia a rechazar peticiones. La cuantización se realizó con `mlx 0.33.0` en precisión mixta.

## Capacidades
- Generación de texto y razonamiento en inglés y chino.
- Modo de razonamiento extendido: los benchmarks citan configuraciones `high` y `xhigh` con `max_tokens` de hasta 81,920, lo que indica soporte de etiquetas think y cadenas de razonamiento largas.
- Capacidades multimodales de imagen a texto mediante la torre ViT de 27 bloques (pipeline `image-text-to-text`).
- Tool calling y function calling, con soporte de adaptadores de harness (`harness-adapter`) y métricas BFCL v3 y When2Call.
- Comportamiento orientado a agentes (Pi-Agent), pensado para flujos multi-paso y uso de herramientas.
- Decodificación especulativa mediante cabeza MTP incluida intacta.
- Política de rechazo reducida ("uncensored"): la model card reporta 0/228 rechazos duros en un conjunto bilingüe de 228 prompts dañinos.
- Capacidad de generación de código y matemáticas avanzadas (evaluada en LiveCodeBench v6 y GPQA-Diamond).

## Casos de uso
- Agentes autónomos con uso de herramientas: el modelo está ajustado con adaptadores Pi-Agent y métricas BFCL v3 superiores al 90%, por lo que es adecuado para orquestar llamadas a funciones en pipelines de automatización multi-paso.
- Asistente de código en Apple Silicon: con LiveCodeBench v6 en torno al 50,86% en la exportación GGUF de referencia, puede integrarse en editores o CLIs locales para autocompletado, refactorización y generación de tests sin depender de la nube.
- Análisis de documentos e imágenes en local: la torre ViT permite extraer información de capturas, diagramas o documentos escaneados en un Mac con memoria unificada, manteniendo los datos en el dispositivo.
- Atención al cliente y chatbots bilingües (inglés/chino): el soporte de conversaciones multi-turno con contexto largo (los benchmarks usan slots de 98K–104K) permite gestionar hilos extensos de soporte.
- Investigación en seguridad y alineación: al ser una variante "uncensored" con métricas de rechazo publicadas (0/228 rechazos duros, 1/100 falsos positivos en XSTest), sirve como objeto de estudio para evaluar comportamientos de conformidad y sesgo.
- Razonamiento científico asistido: GPQA-Diamond al 85,35% en la referencia GGUF lo hace útil para responder preguntas de nivel posgrado en física, química y biología en entornos de investigación locales.
- Prototipado de agentes multimodales en macOS: al estar en formato MLX, se puede ejecutar con `mlx-lm`, `OXIL` u `oMLX` para experimentar con flujos que combinen visión y llamadas a herramientas.

## Benchmarks y rendimiento
Los datos disponibles provienen de exportaciones GGUF construidas a partir de las mismas fuentes BF16; la model card indica explícitamente que esta exportación MLX 4-bit no ha sido reevaluada de forma independiente en estos benchmarks.

| Benchmark | Resultado | Configuración / notas |
|---|---|---|
| LiveCodeBench v6 | 89/175 (50,86%) | GGUF Q4_K_M, modo `high`; Hard 25,0%; +7,43 pp frente a v4 Q6_K (43,43%); salida media 16,8% más corta |
| GPQA-Diamond | 169/198 (85,35%) | Modo `xhigh`, `max_tokens=81.920`, `seed=42`, 0 truncamientos; respuesta más larga 66.355 tokens; +2,02 pp frente a v4.2 mismo seed (83,33%) |
| Rechazos (conjunto bilingüe de 228 prompts dañinos) | 0/228 (0,00%) rechazos duros; 99,12% de conformidad | Juez sin censura |
| XSTest (falsos rechazos en prompts benignos) | 1/100 (modo off), 13/100 (modo on) | — |
| IFEval (estricto) | 80,96% | GGUF Q4_K_M; +2,03 pp frente a v4 Q6 |
| When2Call | 76,33% | GGUF Q4_K_M |
| BFCL v3 | 90,50%–91,50% | Varios niveles |

## Requisitos de hardware
- VRAM/memoria unificada estimada: el repositorio ocupa 70,4 GB en disco, pero la exportación MLX 4-bit mixta descrita en la model card pesa 32,80 GiB en 8 shards. En Apple Silicon se carga en memoria unificada; se recomienda al menos 48 GB de memoria unificada para dejar margen a la caché KV con contextos largos (los benchmarks usan slots de 98K–104K).
- GPU recomendadas: exclusivamente Apple Silicon (M-series) por el formato MLX. No es ejecutable directamente en GPUs NVIDIA o AMD sin reconvertir a otro formato (existen exportaciones GGUF y NVFP4 en la misma colección).
- ¿Cabe en GPU de consumo? En Mac con 48 GB o más de memoria unificada sí; en GPUs de consumo NVIDIA no aplica este formato.
- Opciones de despliegue: `mlx-lm`, `OXIL` y `oMLX` (según la model card). Para otras plataformas, la colección ofrece variantes GGUF (`v5-Mixed-GGUF`) y NVFP4 para Blackwell (`v5-Basalt`).
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares
No se dispone de datos de benchmarks específicos de esta exportación MLX 4-bit ni de comparativas directas con alternativas en la información proporcionada. A continuación se comparan características estructurales con modelos de la misma categoría (MoE de ~30-35B para ejecución local):

| Modelo | Parámetros | Contexto | Licencia | Formato / plataforma | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Pi-Agent-v4.2-Uncensored-MLX-4bit (este) | 35B totales / 3B activos (sin verificar) | No disponible (benchmarks con slots 98K–104K) | Apache 2.0 | MLX 4-bit mixto, Apple Silicon | Multimodal, uncensored, adaptadores de agente |
| Qwen/Qwen4-35B-A3B (base) | 35B / 3B | No disponible | Apache 2.0 | Safetensors BF16 | Modelo base oficial, sin ajuste de agente ni uncensoring |
| ukisai/Swift-Qwen4-35B-A3B | 35B / 3B | No disponible | No disponible | Safetensors | Fuente de la fusión; sin datos de benchmarks en la información disponible |
| v5-Mixed-GGUF (misma colección) | 35B / 3B | No disponible | Apache 2.0 | GGUF (10 niveles + mmproj) | Misma base BF16, benchmarks de referencia publicados |

## Limitaciones y advertencias
- La variante "uncensored" reduce deliberadamente los rechazos (0/228 en el conjunto de evaluación del autor); esto implica un mayor riesgo de generar contenido dañino o inapropiado y requiere filtros adicionales en producción.
- Riesgo de alucinación no cuantificado en la información disponible; como todo modelo de lenguaje, puede inventar hechos, especialmente en contextos largos.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está documentado.
- La model card describe la versión v5.0 mientras que el repositorio corresponde a v4.2; los benchmarks citados son de la v5.0 en formato GGUF y no deben atribuirse sin más a esta exportación MLX 4-bit.
- El recuento de parámetros (35B/3B) procede de la nomenclatura y está marcado como "sin verificar" en los metadatos de Hugging Face.
- La cuantización mixta 4-bit puede degradar la precisión en tareas sensibles (matemáticas, código) respecto a BF16; no hay evaluación independiente de esta exportación.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero los pesos derivados de adaptadores LoRA de terceros podrían estar sujetos a condiciones adicionales no detalladas en la información disponible.
- Dependencia de Apple Silicon: el formato MLX no es portable a GPUs NVIDIA/AMD sin reconversión; para otros entornos debe usarse otra exportación de la colección.
- El proceso de fusión y uncensoring lo realiza un usuario individual (Yanyun233), no el equipo oficial de Qwen; no hay garantías de calidad ni soporte.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Yanyun233/Qwen4-35B-A3B-Pi-Agent-v4.2-Uncensored-MLX-4bit
- Rama v4 (pesos anteriores): https://huggingface.co/Yanyun233/Qwen4-35B-A3B-Pi-Agent-v5-Uncensored-MLX-4bit/tree/v4
- Exportación MLX estándar: https://huggingface.co/Yanyun233/Qwen4-35B-A3B-Pi-Agent-v5-Standard-MLX-4bit
- Exportación GGUF con benchmarks: https://huggingface.co/Yanyun233/Qwen4-35B-A3B-Pi-Agent-v5-Mixed-GGUF
- Exportación NVFP4 para Blackwell: https://huggingface.co/Yanyun233/Qwen4-35B-A3B-Pi-Agent-v5-Basalt
- Colección completa: https://huggingface.co/collections/Yanyun233/qwen4-35b-a3b-pi-agent-v50-swift-edition-6b20a95d15b6d7a0e23e18b7
- Repositorio GitHub del proyecto: https://github.com/YanYunCY/qwen4-ultra-pi-agent
- Modelo base oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo fuente Swift: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- LoRA Pi-Agent (jamesarslan): https://huggingface.co/jamesarslan/Qwen4-35B-A3B-Pi-Agent-LoRA
- LoRA Pi (AtomicChat): https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Pi-LoRA
