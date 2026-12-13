# zenlm/zen7-mini-35b-a3b-nvfp4

## Resumen

Zen 7 Mini (NVFP4 ModelOpt) es el checkpoint cuantizado en NVFP4 del modelo Zen 7 Mini (35B-A3B MoDE), desarrollado por Hanzo AI, Inc. y Zoo Labs Foundation Inc. bajo el paraguas de Zen LM. Se trata de una variante de precisión mixta pensada para ejecución en hardware NVIDIA Blackwell, que combina expertos enrutados en NVFP4, una tabla PLE n-gram de 20B parámetros en FP8 y pesos densos, de atención, GDN, compartidos y de visión en BF16. El modelo parte del checkpoint base zenlm/zen7-35b-a3b y está publicado con licencia Apache 2.0.

La relevancia de esta ficha radica en que es una cuantización QAT (KL-QAT) con recuperación de calidad fusionada directamente en las proyecciones de los expertos enrutados, lo que la diferencia de una PTQ convencional. El pipeline declarado es image-text-to-text, por lo que el modelo incorpora capacidades multimodales además de generación de texto. El repositorio ocupa 46,9 GB y contiene 11 shards safetensors.

El dato de parámetros totales declarado en safetensors asciende a 56.823.261.843, superior al "35B-A3B" del nombre, lo que refleja la inclusión de la tabla PLE n-gram de 20B y de los tensores de visión. La nomenclatura del modelo corresponde a la familia Zen 7 Mini, con arquitectura MoE/MoDE y 3B de parámetros activos por token según el sufijo A3B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE/MoDE (qwen4_moe), transformer con expertos enrutados y recurrencia core de 3 pasadas; cuantización mixta ModelOpt MIXED_PRECISION |
| Parametros totales | 56.823.261.843 (según safetensors; incluye tabla PLE n-gram de 20B y tensores de visión) |
| Parametros activos | 3B (según nomenclatura A3B; no disponible el desglose exacto) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (E2M1 + escalas de bloque E4M3 de 16) en expertos enrutados; FP8 en tabla PLE n-gram; BF16 en densos, atención, GDN, compartidos y visión |
| Idiomas soportados | en, zh, multilingual |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (11 shards, 43,66 GiB / 46.877.915.780 bytes) |

## Arquitectura y entrenamiento

Zen 7 Mini emplea una arquitectura MoE/MoDE con expertos enrutados (256 expertos en las capas L24 a L39, con proyecciones gate, up y down) y una recurrencia core embebida de 3 pasadas (zen7_loop_weights.safetensors). El checkpoint conserva 76 pesos densos BF16 de Zen 7 (identidad, alineación, tool calling MCP, ejecución Freehand y recurrencia core), 333 tensores multimodales de visión y una tabla PLE n-gram de 20B parámetros en FP8. La cuantización es de tipo ModelOpt MIXED_PRECISION: NVFP4 para los expertos enrutados con escalas de bloque de 16, FP8 para la tabla PLE y BF16 para el resto.

El proceso de cuantización incluye un ajuste KL-QAT con un LoRA de recuperación de rango 8 y escala 2.0, fusionado directamente en las 12.288 proyecciones de expertos enrutados (256 expertos × 3 proyecciones × 16 capas) y recuantizado limpiamente a NVFP4. La model card indica verificaciones de invariancia de escalas: 10.240 de 10.240 expertos comprobados, sin discrepancias en weight_scale_2 de gate/up, sin violaciones de input_scale no uniformes y sin escalas NaN/Inf/no positivas. Asimismo, se verifican 76 de 76 tensores densos BF16 bit-exactos. No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno.
- Procesamiento image-text-to-text: el pipeline declarado es multimodal, con 333 tensores de visión preservados.
- Tool calling y function calling mediante MCP (Model Context Protocol), con pesos densos específicos de tool calling.
- Ejecución Freehand, según los pesos densos preservados del modelo base.
- Recurrencia core de 3 pasadas embebida, orientada a razonamiento multi-paso.
- Capacidades multilingües: inglés, chino y multilingüe.
- Soporte de agentes y razonamiento multi-step (tags MCP y conversational).
- Compatibilidad con endpoints (tag endpoints_compatible).

## Casos de uso

- Asistente conversacional multimodal: el modelo acepta entradas de imagen y texto, por lo que puede emplearse en atención al cliente que requiera interpretar capturas, documentos escaneados o imágenes junto a la consulta del usuario.
- Automatización de agentes con tool calling: gracias a los pesos MCP preservados, puede invocar herramientas externas y encadenar pasos en flujos de trabajo automatizados.
- Ejecución en infraestructura NVIDIA Blackwell: al estar cuantizado en NVFP4, es adecuado para despliegues en GPUs Blackwell donde el ahorro de memoria y el throughput por token son críticos.
- Procesamiento de documentos con contexto largo: la tabla PLE n-gram de 20B y la arquitectura MoE permiten manejar entradas extensas, útil para resumen y extracción de información.
- Razonamiento multi-paso con recurrencia core: la recurrencia de 3 pasadas embebida lo hace apto para tareas que requieren descomposición iterativa de problemas, como planificación o análisis.
- Despliegue multilingüe en inglés y chino: útil para aplicaciones de soporte o generación de contenido en ambos idiomas.
- Servicio mediante hanzo-engine en producción: la model card documenta el comando de servicio con hanzo-engine (versión superior a 1.7.109, PR #238 o posterior).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 46,9 GB en safetensors; se requiere al menos esa cantidad de memoria para cargar los pesos en NVFP4/FP8/BF16 tal cual, más overhead de activaciones y KV cache.
- GPU recomendadas: NVIDIA Blackwell (la model card menciona explícitamente Blackwell y el tag blackwell), compatible con TensorRT-LLM, NVIDIA ModelOpt y hanzo-engine.
- Cabe en GPU consumer: no disponible la confirmación; el tamaño de 46,9 GB supera la VRAM de la mayoría de GPUs consumer actuales, por lo que no es probable que quepa en una sola GPU de consumo sin cuantización adicional.
- Opciones de despliegue: hanzo-engine (versión superior a 1.7.109, commit 93b1c5c5, PR #238), TensorRT-LLM y NVIDIA ModelOpt. Para formatos ternarios de menor peso existen los companions GGUF (PQ2_0 de 11,43 GiB y PTQ1_0 de 9,52 GiB) y MLX 2-bit para Apple Silicon.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zen7-mini-35b-a3b-nvfp4 (este) | 56,8B totales (3B activos) | no disponible | NVFP4/FP8/BF16 | Apache 2.0 | Hugging Face |
| zenlm/zen7-35b-a3b (teacher) | no disponible | no disponible | BF16 (flagship) | Apache 2.0 | Hugging Face |
| zenlm/zen7-35b-a3b-nvfp4 | no disponible | no disponible | NVFP4 | Apache 2.0 | Hugging Face |
| zenlm/zen7-mini-35b-a3b-GGUF | no disponible | no disponible | PQ2_0 (11,43 GiB) y PTQ1_0 (9,52 GiB) | Apache 2.0 | Hugging Face |
| zenlm/zen7-mini-35b-a3b-mlx-2bit | no disponible | no disponible | MLX 2-bit | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- No se han publicado resultados de benchmarks que permitan validar la calidad tras la cuantización NVFP4 y el ajuste KL-QAT.
- El loader de PLE FP8 multi-shard requiere hanzo-engine superior a 1.7.109 (commit 93b1c5c5 / PR #238); la versión 1.7.109 falla con el error "ngram_embedding.weight_scale is missing beside the table" en checkpoints ModelOpt multi-shard.
- El formato safetensors de este checkpoint no soporta expertos ternarios PTQ1_0 mezclados; para ejecución ternaria en CUDA y Metal hay que usar el companion GGUF.
- Riesgo de alucinación: no cuantificado en la información disponible.
- Sesgos conocidos: no documentados en la información disponible.
- Limitaciones de contexto e idioma: no se especifica la longitud de contexto; los idiomas declarados son inglés, chino y multilingüe, sin detalle de cobertura.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones de los componentes de terceros (ModelOpt, TensorRT-LLM) y del modelo base.
- El checkpoint está ligado a hardware NVIDIA Blackwell para su formato NVFP4; en otras arquitecturas puede requerir conversión o el uso de los formatos companions.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zenlm/zen7-mini-35b-a3b-nvfp4
- Modelo base: https://huggingface.co/zenlm/zen7-35b-a3b
- Teacher NVFP4: https://huggingface.co/zenlm/zen7-35b-a3b-nvfp4
- Companion GGUF: https://huggingface.co/zenlm/zen7-mini-35b-a3b-GGUF
- Companion MLX 2-bit: https://huggingface.co/zenlm/zen7-mini-35b-a3b-mlx-2bit
- Hanzo AI: https://hanzo.ai
- Hanzo App: https://hanzo.app
- Hanzo HIPS: https://hips.hanzo.ai
- Zoo Labs ZIPS: https://zips.zoo.ngo
- LinkedIn CEO Antje Worring: https://www.linkedin.com/in/antje-worring/
- LinkedIn CTO Zach Kelling: https://www.linkedin.com/in/zeekay/
- GitHub zooqueen: https://github.com/zooqueen
- GitHub zeekay: https://github.com/zeekay
