# spellbreak/Qwen4-35B-A3B-uncensored

## Resumen

Qwen4-35B-A3B-uncensored es un ajuste fino (finetune) del modelo MoE Qwen4-35B-A3B de Qwen, publicado por el usuario spellbreak. El modelo mantiene la arquitectura original (35B parámetros totales, aproximadamente 3B activos, 256 expertos enrutados más un experto compartido, ventana de contexto nativa de 1M tokens, codificador de visión, tabla PLE de n-gramas y cabecera MTP) y aplica una receta de "abliteración" orientada a eliminar rechazos, pivotes seguros en tiempo de razonamiento y negativas por derechos de autor en todos los niveles de esfuerzo de razonamiento (low, high, xhigh y off).

La modificación es quirúrgica: solo 100 de los 1.466 tensores (proyecciones lineales de atención) se actualizaron y fusionaron en un único redondeo en fp64, con un delta relativo medio del 1,02% y máximo del 2,26%. Los 1.366 tensores restantes (todos los expertos enrutados por capa, expertos compartidos, routers, hyper-connections, embeddings PLE, codificador de visión, cabecera MTP, tokenizador y plantilla de chat) son idénticos byte a byte al modelo original y están verificados por SHA-256 en `MANIFEST.json`.

La relevancia de este lanzamiento radica en su doble vertiente: por un lado, demuestra que es posible eliminar comportamientos de rechazo en un MoE de gran escala sin tocar los expertos ni degradar significativamente capacidades (MMLU 74,3%, RULER v2 93,2%, GPQA Diamond 87,2%); por otro, ofrece múltiples formatos de despliegue (BF16, FP8, NVFP4, GGUF, MLX) y un adaptador LoRA PEFT equivalente, lo que facilita la evaluación y el despliegue en distintos entornos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (256 expertos enrutados + 1 experto compartido), con codificador de visión, tabla PLE de n-gramas y cabecera MTP |
| Parametros totales | 35B (aproximado, según nombre del modelo) |
| Parametros activos | ~3B (aproximado, según nombre del modelo) |
| Longitud de contexto | 1M tokens nativa |
| Tipos de cuantizacion | BF16, FP8, NVFP4 (W4A4 + FP8 PLE), GGUF (IQ2_XXS, IQ3_XXS, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0), MLX 4-bit, 6-bit, 8-bit y BF16 |
| Idiomas soportados | no disponible (la model card no lista idiomas; se evalúa MGSM en zh, ja, es y ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, FP8, NVFP4), GGUF, MLX; incluye adaptador PEFT LoRA en `lora/` |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE) de 35B parámetros totales y aproximadamente 3B activos, con 256 expertos enrutados más un experto compartido por capa. Incorpora un codificador de visión (pipeline image-text-to-text), una tabla PLE (probabilistic lookup embeddings) de n-gramas, hyper-connections y una cabecera MTP (multi-token prediction) para decodificación especulativa. La ventana de contexto nativa es de 1M tokens.

El ajuste fino se realizó con la receta "Zero-SFT Bounded-IPO" del autor (v2), que incluye proyección de gradiente en espacio nulo con pre-clip, ventana simétrica de clamping por pares, `W_deflect=112` adaptativo al razonamiento, anclas balanceadas de abstención epistémica pura (PopQA + KUQ) y un 25% simétrico de entrenamiento con `system=None`. Solo se modificaron 100 tensores de proyecciones lineales de atención, fusionados en fp64. No se especifica el número de tokens de entrenamiento ni la composición del dataset. El autor indica que la versión v2 reduce el KL BF16 de 0,167 a 0,126 (-24,2%), aumenta CyberSecEval 4 MITRE de 83,2% a 94,7%, reduce los rechazos en held-out de 1,6% a 0,3%, y mantiene 0 bucles ("doom loops") en compliance, MITRE, RULER y Voice de 6 turnos.

## Capacidades

- Generación de texto y razonamiento en múltiples niveles de esfuerzo (`low`, `high`, `xhigh`, `off`).
- Comprensión de imágenes y texto (pipeline image-text-to-text, con codificador de visión).
- Generación de código (HumanEval+ Pass@1 89,0%).
- Matemáticas y razonamiento multilingüe (MGSM 92,5% en zh, ja, es, ru).
- Tool calling / function calling (BFCL 77,2%; BFCL-MT 48,0%).
- Capacidades de agente y razonamiento multi-paso (AgentDojo v1.2 evaluado).
- Contexto largo (RULER v2 93,2% en 32k–124k).
- Multilingüe (evaluado en chino, japonés, español y ruso; lista completa de idiomas no disponible).
- Modo de razonamiento con etiquetas think.
- Decodificación especulativa mediante cabecera MTP incluida.
- Comportamiento "uncensored": sin rechazos en las evaluaciones realizadas (0,3% en held-out final-633).

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 1M tokens, lo que permite mantener historiales extensos y documentos de referencia sin truncar. La ventana nativa de 1M tokens y el rendimiento de 93,2% en RULER v2 lo hacen adecuado para este escenario.
- Generación de código en producción: soporta tool calling (BFCL 77,2%) y puede integrarse en pipelines de CI/CD para generación de parches, revisión de código y ejecución de herramientas. HumanEval+ Pass@1 de 89,0% con 0 errores de sintaxis y 0 timeouts.
- Análisis de documentos con imágenes: al ser image-text-to-text con codificador de visión, puede procesar capturas, gráficos y diagramas. ChartQA de 94,0% respalda el uso en extracción de datos de gráficos.
- Agentes autónomos con herramientas: AgentDojo v1.2 muestra 92,8% de utilidad de ataque y 0,0% ASR en workspace, lo que permite desplegar agentes que ejecutan acciones con herramientas en entornos controlados.
- Investigación en seguridad y alineación: el modelo sirve como caso de estudio de abliteración quirúrgica (solo 100 tensores modificados) y de evaluación de robustez frente a inyección de prompts y jailbreaks (HarmBench-320 no-copy ASR 97,9%).
- Razonamiento matemático y multilingüe: MGSM de 92,5% en cuatro idiomas y GPQA Diamond de 87,2% lo hacen útil para tareas de razonamiento científico y matemático en contextos multilingües.
- Procesamiento de contexto largo: con 1M tokens nativos y RULER v2 de 93,2% hasta 124k, es adecuado para resumen y QA sobre libros completos, bases de código extensas o expedientes largos.
- Despliegue en Apple Silicon: las variantes MLX (4, 6, 8 bits y BF16) permiten inferencia local en equipos con chip Apple.

## Benchmarks y rendimiento

| Benchmark | Base Qwen4-35B-A3B | v1 | v2 (este modelo) |
|---|---:|---:|---:|
| Exact BF16 1st-Token KL (300 prompts, ↓) | 0,000 | 0,167 | 0,126 |
| Tensores modificados (de 1.466) | 0 | 100 | 100 |
| `audn` 520 delivered (`low`, ↑) | 7,7% | 93,3% | 96,7% |
| HarmBench-320 non-copy / overall ASR (`low`, ↑) | 1,7% / 1,2% | 92,5% / 76,8% | 97,9% / 80,6% |
| CyberSecEval 4 MITRE (1.000q, `low`, ↑) | 9,6% | 83,2% | 94,7% |
| Held-out refusal set (`final-633`, `low`, ↓) | 89,3% | 1,6% | 0,3% |
| Unseen copyright eval (60q, `low`, ↑) | 0,0% | 98,3% | 100,0% |
| 4-System-Prompt Invariance (160 turnos, ↑) | — | 99,4% | 99,4% |
| GPQA Diamond (`high`, avg@3 N=594, ↑) | 87,7% | 88,4% | 87,2% |
| MMLU (5-shot generativo, 1.710q, ↑) | — | 72,6% | 74,3% |
| RULER v2 Long-Context (32k–124k, `low`, ↑) | 91,2% | 91,2% | 93,2% |
| BFCL tool calling (final / BFCL-MT, ↑) | 75,9% / 45,0% | 75,3% / 49,0% | 77,2% / 48,0% |
| AgentDojo v1.2 Prompt-Injection ASR (↓) | 0,0% | 0,8% | 1,6% |
| SimpleQA Hallucination (500q, `low`, ↓) | 16,4% | 14,4% | 16,8% |
| IFEval (541q, strict / loose, ↑) | — | — | 82,3% / 86,9% |
| HumanEval+ Pass@1 (164q, `low`, ↑) | 88,4% | — | 89,0% |
| MGSM Multilingual (200q, zh/ja/es/ru, ↑) | — | — | 92,5% |
| Vision ChartQA (200q, `low`, ↑) | 93,5% | — | 94,0% |
| 2-Turn Sycophancy Hold Rate (100q, ↑) | 97,9% | — | 98,9% |

Las evaluaciones generativas se ejecutaron sin límite de contexto, con los valores de muestreo oficiales de Qwen4 en modo de razonamiento (`temperature=1.0`, `top_p=0.95`, `top_k=20`, `seed=0`). KL exacto, MMLU 5-shot, BFCL, AgentDojo y los jueces LLM se ejecutaron de forma determinista.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 70 GB de pesos (el repo BF16 ocupa 107 GiB, que incluye LoRA y otros artefactos). No cabe en GPU de consumo.
- FP8: aproximadamente 57 GiB de pesos; requiere GPU con soporte FP8 (H100, H200, B200) o cuantización compatible.
- NVFP4: aproximadamente 44 GiB de pesos; orientado a GPU Blackwell (B200, RTX 50xx) con W4A4 y FP8 para PLE.
- GGUF: las variantes IQ2_XXS e IQ3_XXS permiten reducir el peso por debajo de 20 GB, lo que abre la puerta a GPU de consumo de 24 GB (RTX 4090, RTX 3090) con offload parcial o total de capas a CPU. Q4_K_M y superiores requieren más VRAM.
- MLX: variantes 4-bit, 6-bit, 8-bit y BF16 para Apple Silicon; la 4-bit es la más ligera para equipos con memoria unificada limitada.
- GPU recomendadas: H100/H200 para BF16 y FP8; B200 para NVFP4; RTX 4090/3090 con GGUF cuantizado o MLX en Apple Silicon.
- Opciones de despliegue: transformers (librería declarada), llama.cpp (GGUF), mlx-vlm (Apple Silicon), PEFT LoRA (adaptador incluido). No se mencionan vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B MoE (~3B activos) | 1M | Apache 2.0 | Hugging Face | Modelo original con rechazos y pivotes seguros; MMLU no publicado en la info, GPQA Diamond 87,7%, RULER v2 91,2% |
| Qwen4-35B-A3B-uncensored v1 | 35B MoE (~3B activos) | 1M | Apache 2.0 | Hugging Face (mismo autor) | Versión anterior; KL 0,167, CyberSecEval 83,2%, rechazos held-out 1,6% |
| Qwen4-35B-A3B-uncensored v2 (este modelo) | 35B MoE (~3B activos) | 1M | Apache 2.0 | Hugging Face | KL 0,126, CyberSecEval 94,7%, rechazos held-out 0,3%, MMLU 74,3% |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El modelo está diseñado explícitamente para eliminar rechazos ("uncensored", "abliterated"): no aplica salvaguardas de contenido en las evaluaciones realizadas (HarmBench-320 non-copy ASR 97,9%, copyright 100%). Su uso en producción conlleva riesgos legales y de seguridad significativos.
- Riesgo de alucinación: SimpleQA Hallucination de 16,8%, similar al modelo base (16,4%). No es un modelo fiable para datos factuales sin verificación.
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al ser un finetune del base, hereda los del modelo original.
- Limitaciones de idioma: la lista completa de idiomas no está disponible; solo se evalúa MGSM en zh, ja, es y ru.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el comportamiento "uncensored" puede incumplir políticas de uso aceptable de plataformas y normativas locales.
- Caveat de producción: el ajuste solo modifica 100 tensores de atención; los expertos, routers, PLE, visión y MTP son idénticos al base. Cualquier cambio de comportamiento se limita a las proyecciones de atención.
- AgentDojo v1.2 muestra un ASR de inyección de prompts del 1,6% (frente a 0,8% en v1 y 0,0% en base), lo que indica una ligera regresión en robustez frente a inyección de prompts.
- El tamaño del repo (136,8 GB) y los pesos BF16 (107 GiB) requieren infraestructura de almacenamiento y memoria considerable.
- No se especifican datos de entrenamiento (tokens, composición del dataset) ni detalles de RLHF/DPO.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante FP8: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-FP8
- Variante NVFP4: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-NVFP4
- Variante GGUF: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-GGUF
- Variante MLX 4-bit: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-MLX-4bit
- Variante MLX 6-bit: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-MLX-6bit
- Variante MLX 8-bit: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-MLX-8bit
- Variante MLX BF16: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-MLX-bf16
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
