# Yanyun233/Qwen4-35B-A3B-Pi-Agent-v4-Standard-MLX-4bit

## Resumen

Qwen4-35B-A3B-Pi-Agent-v4-Standard-MLX-4bit es una exportación cuantizada en 4 bits con precisión mixta para MLX del modelo Qwen4-35B-A3B, un transformer de tipo Mixture of Experts (MoE) desarrollado por Qwen, al que se ha aplicado un LoRA de ajuste fino denominado Pi-Agent v3.0 (rev `08c9142`) orientado a function calling y uso como agente. El resultado lo publica el usuario Yanyun233 en Hugging Face, con fecha de creación en diciembre de 2026, y está pensado específicamente para ejecutarse en Apple Silicon mediante el runtime OXIL, `mlx-lm` y `oMLX`.

La relevancia de esta ficha radica en que no es un modelo nuevo, sino una receta de cuantización mixta cuidadosamente diseñada: mantiene en 8 bits todas las proyecciones densas afectadas por el LoRA de Pi-Agent (GDN, QSA, `shared_expert`), así como `embed_tokens`, Hyper-Connections, `ple.{key,value}_proj` y la parte densa del cabezal MTP, mientras que los expertos enrutados y la tabla PLE de n-gramas se comprimen a 4 bits. El `lm_head` se conserva en 6 bits y los routers, normas, sesgos, `conv1d`, `A_log`, `dt_bias` y el vision tower de 27 bloques ViT permanecen en BF16 sin cuantizar.

El modelo conserva el cabezal especulativo MTP (76 tensores `mtp.*`), la tabla PLE de n-gramas fragmentada en 128 shards con mmap nativo sobre NVMe en OXIL, y el vision tower completo (333 tensores). El repositorio ocupa 35,2 GB y la licencia es Apache-2.0, lo que permite uso comercial con atribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4, tag `qwen4_moe`) con GDN, QSA, Hyper-Connections, PLE n-gram table, cabezal MTP especulativo y vision tower ViT de 27 bloques |
| Parametros totales | 35B segun el identificador del modelo (no verificado en la model card) |
| Parametros activos | 3B segun el identificador del modelo (no verificado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX affine 4-bit (expertos enrutados, group size 64; PLE n-gram shards, group size 32), 6-bit (`lm_head`, group size 64), 8-bit (capas densas LoRA, `embed_tokens`, Hyper-Connections, `ple.{key,value}_proj`, MTP denso; group size 64, 128 para `shared_expert`), BF16 (routers, normas, sesgos, `conv1d`, `A_log`, `dt_bias`, vision tower) |
| Idiomas soportados | zh, en |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX, pesos empaquetados U32, escalas y sesgos en BF16) |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer MoE de Qwen con 40 capas de expertos enrutados (`switch_mlp.{gate,up,down}_proj`), atención con mecanismos GDN y QSA, Hyper-Connections, una tabla PLE (probablemente "Per-Layer Embedding" o similar, con embeddings de n-gramas fragmentados en 128 shards) y un cabezal MTP (Multi-Token Prediction) de decodificación especulativa. Sobre esa base se aplicó el LoRA Pi-Agent v3.0 de jamesarslan, fusionado en FP32 y convertido a BF16 con α = 1.0 antes de la cuantización. No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base o en el LoRA.

La innovación técnica de esta ficha concreta es la receta de cuantización mixta: se preservan en 8 bits todas las proyecciones densas tocadas por el LoRA para no degradar las ganancias de Pi-Agent, se mantiene el `lm_head` en 6 bits para conservar la fidelidad de los logits de salida, y se comprimen a 4 bits los expertos enrutados y la tabla PLE, que son los componentes de mayor huella de memoria. Los routers permanecen en BF16 para no alterar el enrutamiento de expertos. El layout se adapta a MLX: `conv1d` transpuesto a `[C, K, 1]`, `vision_tower.patch_embed.proj.weight` transpuesto a `[1152, 2, 16, 16, 3]`, expertos separados en `switch_mlp.{gate_proj, up_proj, down_proj}` y PLE fragmentado en `shards.0..127`.

## Capacidades

- Generación de texto en chino e inglés.
- Razonamiento de múltiples pasos y modo de pensamiento extendido (la evaluación de GPQA-Diamond se realizó en modo `xhigh`).
- Generación de código, con HumanEval+ reportado al 89,63 %.
- Function calling y tool calling, con BFCL v3 reportado al 90,75 % en las categorías `parallel` y `parallel_multiple`.
- Uso como agente con adaptador de harness (`harness-adapter`), orientado a flujos de agente multi-paso.
- Capacidad de visión mediante el vision tower ViT de 27 bloques (333 tensores, preservados en BF16).
- Decodificación especulativa mediante el cabezal MTP incluido (76 tensores `mtp.*`).
- Capacidad multilingüe limitada a chino e inglés según los metadatos del modelo.

## Casos de uso

- Agente de function calling en producción: el ajuste Pi-Agent v3.0 y el resultado de 90,75 % en BFCL v3 lo hacen adecuado para orquestar llamadas a herramientas en asistentes de desarrollo o automatización de tareas, siempre que el despliegue sea en Apple Silicon con OXIL o MLX.
- Asistente de programación local en Mac: con 35B totales y 3B activos, el modelo cabe en equipos Apple Silicon de gama alta y puede usarse para autocompletado, revisión de código y generación de tests sin depender de la nube, aprovechando el cabezal MTP para reducir latencia.
- Razonamiento científico y resolución de problemas: el 88,38 % en GPQA-Diamond en modo `xhigh` lo sitúa como candidato para asistentes de investigación que requieran razonamiento profundo en dominios técnicos, con la salvedad de que la evaluación se hizo sobre los pesos BF16 fusionados, no sobre esta cuantización.
- Atención al cliente multilingüe zh/en: el soporte de chino e inglés y el ajuste para tool calling permiten construir bots que consulten sistemas internos mediante llamadas a funciones, aunque el contexto máximo no está documentado y debe verificarse antes de diseñar conversaciones largas.
- Procesamiento de documentos con visión: el vision tower ViT preservado en BF16 permite extraer información de imágenes o capturas y combinarla con razonamiento textual, útil en flujos de digitalización de documentos en escritorio.
- Evaluación de agentes en local: investigadores que necesiten reproducir benchmarks de agentes (BFCL, GPQA) en hardware Apple pueden usar esta exportación como aproximación práctica a los pesos originales, teniendo en cuenta la degradación introducida por la cuantización de 4 bits en expertos.
- Despliegue en portátiles con memoria unificada: al ocupar 35,2 GB el repositorio y usar mmap NVMe para los shards PLE en OXIL, es viable ejecutarlo en Mac con 64 GB o más de memoria unificada, con offload de la tabla PLE a disco.

## Benchmarks y rendimiento

Los resultados publicados corresponden a los pesos BF16 fusionados de `v4-Standard` (no a esta exportación MLX 4-bit), según la model card:

| Benchmark | Resultado | Notas |
|---|---|---|
| GPQA-Diamond | 175/198 (88,38 %) | Modo `xhigh`, ajustado tras recheck; 171/198 estricto en 64K |
| HumanEval+ | 147/164 (89,63 %) | — |
| BFCL v3 | 363/400 (90,75 %) | Categorías `parallel` y `parallel_multiple` |

No se han publicado resultados de benchmarks específicos para esta cuantización MLX 4-bit en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 35,2 GB, por lo que se necesita al menos esa cantidad de memoria unificada más overhead del runtime; en la práctica, se recomienda un Mac con 64 GB o más.
- GPU recomendadas: Apple Silicon exclusivamente (el formato MLX no es ejecutable en GPU NVIDIA o AMD sin conversión); el modelo está diseñado para OXIL, `mlx-lm` y `oMLX`.
- Cabe en GPU de consumo: sí, en Apple Silicon de gama alta (Mac Studio y MacBook Pro con memoria unificada de 64 GB o superior); no es ejecutable en GPUs de consumo NVIDIA en su formato actual.
- Opciones de despliegue: OXIL (`oxil serve Yanyun233/Qwen4-35B-A3B-Pi-Agent-v4-Standard-MLX-4bit`), `mlx-lm`, `oMLX`. Existe una versión GGUF alternativa en `Yanyun233/Qwen4-35B-A3B-Pi-Agent-v4-Mixed-GGUF` para otros runtimes.
- Latencia y throughput: no disponible. El cabezal MTP incluido está pensado para decodificación especulativa y debería reducir la latencia de generación frente a decodificación autoregresiva estándar, pero no se han publicado cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmarks | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Pi-Agent-v4-Standard-MLX-4bit (esta ficha) | 35B totales / 3B activos (no verificado) | no disponible | GPQA-Diamond 88,38 %, HumanEval+ 89,63 %, BFCL v3 90,75 % (sobre BF16) | Apache-2.0 | Hugging Face, formato MLX |
| Qwen/Qwen4-35B-A3B (base) | 35B / 3B | no disponible | no disponible en esta ficha | Apache-2.0 | Hugging Face |
| jamesarslan/Qwen4-35B-A3B-Pi-Agent-LoRA | LoRA sobre Qwen4-35B-A3B | no disponible | no disponible | Apache-2.0 | Hugging Face |
| Yanyun233/Qwen4-35B-A3B-Pi-Agent-v4-Mixed-GGUF | 35B / 3B | no disponible | mismos datos de referencia (BF16) | Apache-2.0 | Hugging Face, formato GGUF |

No se dispone de datos de benchmarks del modelo base ni del LoRA por separado en la información proporcionada, por lo que no es posible cuantificar la contribución del ajuste Pi-Agent ni la degradación de la cuantización MLX 4-bit frente a los pesos BF16.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card; al ser un modelo base entrenado principalmente en chino e inglés, es esperable un sesgo cultural y lingüístico hacia esos idiomas.
- Riesgo de alucinación: no cuantificado; como cualquier LLM, puede generar contenido plausible pero incorrecto, especialmente en dominios fuera de su distribución de entrenamiento.
- Limitaciones de contexto e idioma: el contexto máximo no está documentado y debe verificarse empíricamente; solo se declaran chino e inglés, sin garantía de calidad en castellano.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribución; deben respetarse las condiciones de la licencia del modelo base Qwen4-35B-A3B y del LoRA Pi-Agent, ambos también Apache-2.0.
- Caveats para producción: el formato MLX restringe el despliegue a Apple Silicon; la cuantización de 4 bits en expertos y PLE introduce degradación no medida frente a los pesos BF16 con los que se reportan los benchmarks; el tamaño del repositorio (35,2 GB) y el uso de mmap NVMe en OXIL implican requisitos de almacenamiento y memoria considerables; el recuento de parámetros no está verificado en la model card y no debe usarse para inferir VRAM.
- Dependencia de OXIL: la funcionalidad de offload NVMe de los shards PLE es específica de OXIL; en otros runtimes MLX el comportamiento puede diferir.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Yanyun233/Qwen4-35B-A3B-Pi-Agent-v4-Standard-MLX-4bit
- Versión GGUF: https://huggingface.co/Yanyun233/Qwen4-35B-A3B-Pi-Agent-v4-Mixed-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- LoRA Pi-Agent: https://huggingface.co/jamesarslan/Qwen4-35B-A3B-Pi-Agent-LoRA
- Repositorio de benchmarks, recetas y scripts: https://github.com/YanYunCY/qwen4-ultra-pi-agent
- Documentación de benchmarks v4: https://github.com/YanYunCY/qwen4-ultra-pi-agent/blob/main/docs/V4.md
