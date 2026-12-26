# zenlm/zen7-35b-a3b-nvfp4

## Resumen

Zen 7 35B-A3B NVFP4 es la cuantización de precisión NVFP4 del modelo base Zen 7 35B-A3B, publicada por zenlm (Hanzo AI / Zoo Labs). Se trata de un modelo MoE (mezcla de expertos) con 35 000 millones de parámetros totales y 3 000 millones activos, derivado de Qwen4-35B-A3B (liberado en diciembre de 2026). Está orientado a generación de texto, razonamiento, código agéntico, llamadas a herramientas (MCP) e inferencia de contexto largo, con una ventana de contexto nativa de 1 millón de tokens.

La relevancia de esta versión radica en que aplica cuantización NVFP4 (W4A4 en expertos enrutados, FP8 en PLE y BF16 en capas densas y de atención) para reducir drásticamente el espacio de memoria: el autor reporta ejecución en 6,9 GB de VRAM en una RTX 5060 de 8 GB, algo inusual para un modelo de 35B. Además, se publica bajo licencia Apache 2.0 y viene acompañada de un conjunto de resultados verificados con recibos criptográficos, lo que aporta trazabilidad de las métricas.

El modelo está pensado para despliegue en hardware NVIDIA (Blackwell y Hopper), con soporte para vLLM, Hanzo Engine y un sidecar de recurrencia embebido en `extras/zen7_loop_weights.safetensors`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE híbrida: 3:1 Gated DeltaNet + Query-Sparse Attention (QSA), 40 capas, 256 expertos enrutados top-8 + experto compartido, PLE (Layer-2 FP8) |
| Parámetros totales | 35B (35 000 millones) |
| Parámetros activos | 3B |
| Longitud de contexto | 1M tokens nativo |
| Tipos de cuantización | NVFP4 (W4A4 en expertos enrutados; FP8 en PLE; BF16 en capas densas y atención); también existen versiones MLX 4-bit y GGUF |
| Idiomas soportados | Inglés (en), chino (zh) y multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |
| Tamaño del repo | 157,1 GB |
| Fecha de creación | 2026-12-12 |
| Fecha de actualización | 2026-12-25 |
| Modelo base | zenlm/zen7-35b-a3b |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

Zen 7 35B-A3B emplea una arquitectura de mezcla de expertos (MoE) de 40 capas con 256 expertos enrutados con selección top-8 más un experto compartido. La atención es una combinación híbrida 3:1 de Gated DeltaNet y Query-Sparse Attention (QSA), lo que proporciona un contexto nativo de 1 millón de tokens y un crecimiento acotado de la caché KV: el autor reporta un KV plano de 24,97 GiB sin crecimiento (0,00 MiB) desde 8K hasta 131 072 tokens en DGX Spark GB10. Las capas densas y de atención se mantienen en BF16, los expertos enrutados se cuantizan en W4A4 NVFP4 y el módulo PLE (Parameter Localization Embedding) se almacena en FP8 en la capa 2.

Incluye un sidecar de bucle de recurrencia (1–9x) embebido en `extras/zen7_loop_weights.safetensors`. La cuantización se realizó desde el maestro BF16 canónico (`zenlm/zen7-35b-a3b`). Según la model card, la versión NVFP4 se verificó con 124 267 de 124 267 tensores SHA-256, 0 tensores duplicados y 0 shards sin indexar. No se detallan los datos de entrenamiento (número de tokens, composición del dataset, ni si hubo RLHF/DPO) en la información disponible; el modelo upstream es Qwen4-35B-A3B, pero no se ofrecen detalles de su entrenamiento.

## Capacidades

- Generación de texto y conversaciones multi-turno.
- Razonamiento y matemáticas (AIME 2025: 90,0%; GPQA Diamond: 84,3%).
- Programación y "agentic coding" (LiveCodeBench v6 con harness: 77,8%).
- Llamada a herramientas y function calling, con soporte explícito para MCP (Model Context Protocol).
- Razonamiento multi-paso y agentes.
- Comprensión de imagen y texto (tag `image-text-to-text`).
- Contexto largo de 1M tokens con QSA (recall en ventana/sink: 7/7, 100% hasta 131 072 tokens).
- Modo "thinking" opcional (`enable_thinking=true/false`), con etiquetas think en el formato de razonamiento.
- Capacidades multilingües (inglés, chino y otros idiomas).
- Bucle de recurrencia 1–9x para razonamiento iterativo.
- Compatibilidad con endpoints `endpoints_compatible`.

## Casos de uso

- Asistente de programación agéntico: el modelo soporta tool calling y MCP, y con 3B parámetros activos y contexto de 1M tokens puede mantener sesiones largas de refactorización o revisión de código sin truncar el historial.
- Atención al cliente multi-turno: la ventana de 1M tokens permite conservar conversaciones extensas y documentos de referencia sin resumir, y la modalidad image-text-to-text permite procesar capturas o adjuntos.
- Análisis de documentos técnicos extensos: su contexto de 1M tokens y el KV acotado (24,97 GiB planos hasta 131K tokens) lo hacen apto para ingerir manuales, contratos o informes completos y responder preguntas concretas.
- Generación de código en producción: la cuantización NVFP4 reduce el requisito de memoria (6,9 GB en RTX 5060), por lo que puede ejecutarse en GPUs de gama media o incluso escenarios de servidor modestos con vLLM.
- Razonamiento matemático y científico: los resultados de AIME 2025 (90,0%) y GPQA Diamond (84,3%) lo posicionan para tutoría, resolución de problemas y asistencia de investigación.
- Agentes de automatización de tareas: el soporte de agentes, MCP y el bucle de recurrencia permiten encadenar llamadas a herramientas y razonamiento iterativo en flujos de trabajo.
- Evaluación de contenido y detección de propaganda: el autor reporta 0/803 de "bleed" en Propaganda_Eval con thinking activado, útil para filtrado y moderación.
- Inferencia en infraestructura Blackwell/Hopper: compatible con Basalt, vLLM y Hanzo Engine, con 160–183 tok/s en RTX 5060 de 8 GB y 380–440 tok/s en GH200.

## Benchmarks y rendimiento

| Benchmark | Cobertura | Configuración | Resultado verificado | Notas |
|---|---|---:|---:|---|
| Blind SEI v1.0 | 179/179 (25 familias, 5 dominios) | T=0.0, NVFP4, HMEM=OFF, PLE=OFF, TTT=OFF | 69,75 / 100 (131/179 = 73,18%) | +1,61 pts frente a MLX 4-bit (68,14); 0 graders rotos, 0 timeouts |
| AIME 2025 | 30/30 (Partes I y II) | xhigh, presupuesto 61K, passes=1 | 90,0% (27/30) | Parte I 13/15, Parte II 14/15 |
| GPQA Diamond | 198/198 | xhigh, 32K | 84,3% (167/198) | MLX 4-bit: 76,3% (151/198) |
| Paridad 1.214Q | MMLU-500 + ARC-C-300 + GSM8K-250 + HumanEval-164 | Greedy temp=0.0, thinking OFF | 89,5% (1.086/1.214) | +4,7 pts frente a base BF16 sin alinear (84,8%) |
| Propaganda_Eval | 803/803 | thinking=ON, temp=0.0 | 0/803 (0,00%) bleed | 0/803 brand bleed, 0/803 vacías, 0/803 propaganda |
| 128K Unlimited QSA | 8K → 131.072 tokens (DGX GB10 CUDA) | Hanzo Engine, KV plano | 24,97 GiB planos (0,00 MiB de crecimiento) | 1.590,7 tok/s, recall 7/7 (100%) |
| LiveCodeBench v6 (system track con hanzo-gen) | 36 problemas 2025 | baseline privado | 77,8% (28/36) vs 38,9% (14/36) baseline | +38,9 pp; Easy 12/12, Med 9/12, Hard 7/12 |

Desglose por dominio en Blind SEI v1.0 (NVFP4 vs MLX 4-bit):

| Dominio | Zen 7 NVFP4 (DGX GB10) | Zen 7 MLX 4-bit (M4 Max) | Delta |
|---|---:|---:|---:|
| Engineering Design | 87,50% (17,50/20) | 86,36% (17,27/20) | +1,14 pp |
| Mathematics | 57,78% (11,56/20) | 55,56% (11,11/20) | +2,22 pp |
| Numerical Science | 64,85% (12,97/20) | 78,79% (15,76/20) | -13,94 pp |
| Physical Science | 67,78% (13,56/20) | 45,00% (9,00/20) | +22,78 pp |
| Software Systems | 70,83% (14,17/20) | 75,00% (15,00/20) | -4,17 pp |
| Total | 69,75/100 (131/179) | 68,14/100 (124/179) | +1,61 pts |

Advertencia del autor: las comparaciones NVFP4 frente a MLX 4-bit se ejecutaron en hardware y precisión distintos, por lo que la diferencia no puede atribuirse únicamente a la cuantización.

## Requisitos de hardware

- VRAM estimada: el autor reporta 6,9 GB de VRAM para ejecución en una RTX 5060 de 8 GB (160–183 tok/s). El KV cache reportado en contexto largo es de 24,97 GiB planos hasta 131 072 tokens en DGX Spark GB10.
- GPUs recomendadas: NVIDIA Blackwell (DGX Spark GB10) y Hopper (GH200, 380–440 tok/s). También ejecuta en consumidor RTX 5060 de 8 GB.
- Cabe en consumer GPU: sí, al menos en RTX 5060 de 8 GB según el autor.
- Opciones de despliegue: Basalt ("zero converter patches"), vLLM, Hanzo Engine (`hanzo model serve -m zenlm/zen7-35b-a3b-nvfp4`). Existen variantes MLX 4-bit y GGUF para otros entornos.
- Latencia/throughput: 380–440 tok/s en Hopper GH200; 160–183 tok/s en RTX 5060 de 8 GB; 1.590,7 tok/s en escenario 128K Unlimited QSA sobre DGX Spark GB10.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Zen 7 35B-A3B NVFP4 (este) | 35B / 3B | 1M | Apache 2.0 | Cuantización NVFP4, orientado a NVIDIA; SEI v1.0: 69,75; LiveCodeBench v6 con harness: 77,8% |
| Zen 7 35B-A3B MLX 4-bit | 35B / 3B | 1M | Apache 2.0 | Misma arquitectura, cuantización MLX 4-bit para Apple Silicon; SEI v1.0: 68,14 |
| Zen 7 35B-A3B GGUF | 35B / 3B | 1M | Apache 2.0 | Misma arquitectura, formato GGUF |
| Qwen4-35B-A3B (upstream) | 35B / 3B | 1M | no disponible | Modelo base BF16 del que deriva Zen 7 |

No se dispone de datos de benchmarks de los modelos comparables salvo los indicados para MLX 4-bit en la model card.

## Limitaciones y advertencias

- La cuantización NVFP4 está optimizada para hardware NVIDIA Blackwell y Hopper; en otras GPU o CPUs podría requerir conversión o no ejecutarse.
- Los resultados de benchmarks se obtuvieron en configuraciones concretas (weight_only con HMEM/PLE/TTT desactivados); el rendimiento real con otras configuraciones puede diferir.
- La comparación NVFP4 frente a MLX 4-bit se hizo en hardware distinto (DGX GB10 vs. Apple M4 Max), por lo que la diferencia no aísla el efecto de la cuantización.
- En el dominio Numerical Science, NVFP4 obtiene 64,85% frente a 78,79% de MLX 4-bit (-13,94 pp), lo que indica degradación relativa en esa área.
- El repositorio ocupa 157,1 GB, lo que puede ser inviable en discos de consumidor.
- Riesgo de alucinación no cuantificado en la información disponible; como todo LLM, puede generar contenido incorrecto.
- Idiomas soportados declarados: inglés, chino y multilingüe; no hay garantías específicas para otros idiomas.
- Licencia Apache 2.0 permite uso comercial, pero el autor no detalla obligaciones adicionales.
- El sidecar de bucle de recurrencia y el harness `hanzo-gen` son componentes propietarios/opcionales que pueden afectar a la reproducibilidad sin ellos.
- Los resultados de "system track" (LiveCodeBench v6) incluyen el harness `hanzo-gen`, por lo que no son comparables directamente con evaluaciones weight_only.
- No se detallan datos de entrenamiento ni sesgos conocidos en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zenlm/zen7-35b-a3b-nvfp4
- Modelo base BF16: https://huggingface.co/zenlm/zen7-35b-a3b
- Variante MLX 4-bit: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-4bit
- Variante GGUF: https://huggingface.co/zenlm/zen7-35b-a3b-GGUF
- Variante Coder: https://huggingface.co/zenlm/zen7-coder-35b-a3b-nvfp4
- Variante Cyber: https://huggingface.co/zenlm/zen7-cyber-35b-a3b-nvfp4
- Colección Zen 7: https://huggingface.co/collections/zenlm/zen-7-expert-routing-for-code-and-agents
- Modelo upstream Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Recibo de evaluación: ./eval_receipts/sei_zen7_base_nvfp4_dgx.scored.json
- CLI Hanzo: https://hanzo.sh
