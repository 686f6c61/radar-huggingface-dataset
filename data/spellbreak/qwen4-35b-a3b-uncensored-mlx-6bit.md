# spellbreak/Qwen4-35B-A3B-uncensored-MLX-6bit

## Resumen

Qwen4-35B-A3B-uncensored-MLX-6bit es una cuantizacion en 6 bits para Apple Silicon MLX del modelo Qwen4-35B-A3B-uncensored, un fine-tune abliterado (sin mecanismos de rechazo) del modelo base Qwen/Qwen4-35B-A3B, desarrollado por el usuario spellbreak. El modelo conserva la arquitectura MoE (mixture of experts) del original con 35.000 millones de parametros totales y aproximadamente 3.000 millones de parametros activos por token, y anade soporte multimodal de texto e imagen a traves de `mlx-vlm`.

La relevancia de esta ficha radica en que ofrece una version cuantizada a 6 bits (43 GiB, 6,577 bits por peso) pensada para Macs con Apple Silicon de 64-96 GB o mas, manteniendo el encoder de vision en BF16 y los gates MoE en 8 bits. La version v2 (S2.3) re-cuantizo solo 100 tensores de atencion, dejando intactos los 256 expertos enrutados, expertos compartidos, routers, tablas PLE de n-gramas, encoder de vision y pesos MTP, con una deriva KL de 0,126 frente al modelo base.

El modelo esta orientado a casos de uso que requieren ausencia de rechazos (uncensored/abliterated) y soporte de imagenes, con una licencia Apache 2.0 que permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) con encoder de vision y pesos MTP; formato MLX |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (A3B) |
| Longitud de contexto | Hasta 124k tokens evaluados (RULER v2); contexto oficial no disponible |
| Tipos de cuantizacion | MLX 6-bit (6,577 bits por peso, group_size=64, modo affine, PLE fallback group_size=32, gates MoE en 8-bit, encoder de vision en BF16) |
| Idiomas soportados | No disponible en la model card; evaluado en zh/ja/es/ru (MGSM) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (MLX), 43 GiB; repo de 81,4 GB |

## Arquitectura y entrenamiento

El modelo es un fine-tune del Qwen/Qwen4-35B-A3B, un transformer MoE con 35B parametros totales y 3B activos. El fine-tune "uncensored" (abliterated) elimina los mecanismos de rechazo del modelo base mediante la modificacion de 100 tensores de atencion de un total de 1.466, sin tocar los 256 expertos enrutados, los expertos compartidos, los routers, las tablas PLE de n-gramas, el encoder de vision ni los pesos MTP. La cuantizacion MLX 6-bit se realizo con `mlx-vlm 0.8.3`.

La version v2 (S2.3) re-cuantizo in-place solo los 100 tensores de atencion actualizados mediante MLX nativo, reduciendo la deriva KL en BF16 de 0,167 a 0,126 (-24,2%) respecto a v1. El modelo soporta entradas de texto e imagen (pipeline image-text-to-text) y dispone de modo de razonamiento (thinking mode) segun los defaults de muestreo oficiales de Qwen4 (temperature=1,0, top_p=0,95, top_k=20). No se dispone de datos sobre el numero de tokens de entrenamiento ni la composicion del dataset del fine-tune.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento avanzado con modo thinking (evaluado en GPQA Diamond con 87,2% en high).
- Generacion de codigo (HumanEval+ Pass@1 de 89,0%).
- Matematicas multilingues (MGSM 92,5% en zh/ja/es/ru).
- Comprension de imagenes y graficos (ChartQA 94,0%).
- Tool calling / function calling (BFCL 77,2% single-turn, 48,0% multi-turn).
- Soporte de agentes y razonamiento multi-paso (AgentDojo v1.2 evaluado).
- Capacidades multilingues (fidelidad de idioma del 100,0% en MGSM).
- Modo sin censura (abliterated): 0,3% de rechazos en conjunto held-out de 633 prompts.
- Seguimiento de instrucciones (IFEval 82,3% strict / 86,9% loose).
- Contexto largo (RULER v2 93,2% en 32k-124k).

## Casos de uso

- Atencion al cliente automatizada sin rechazos: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 124k tokens (RULER v2 93,2%) y mantener coherencia en prompts de sistema variables (99,4% de invarianza en 4 system prompts).
- Generacion de codigo en produccion: con HumanEval+ Pass@1 de 89,0% y soporte de tool calling (BFCL 77,2%), puede integrarse en pipelines de CI/CD para generacion y revision de codigo.
- Analisis de documentos con imagenes: el soporte image-text-to-text y ChartQA del 94,0% lo hace adecuado para extraer datos de graficos, tablas e informes escaneados.
- Agentes autonomos con herramientas: el soporte de function calling y AgentDojo lo habilita para flujos multi-paso con invocacion de APIs, aunque con advertencia sobre inyeccion de prompts (ASR del 1,6%).
- Investigacion de seguridad y red teaming: la naturaleza abliterated (97,9% HarmBench non-copy ASR, 94,7% CyberSecEval 4 MITRE) lo hace util para evaluar defensas y estudiar comportamientos sin filtros.
- Razonamiento cientifico y matematico: GPQA Diamond del 87,2% y MGSM del 92,5% permiten usarlo en asistencia de investigacion y resolucion de problemas en varios idiomas.
- Despliegue local en Apple Silicon: la cuantizacion MLX 6-bit (43 GiB) permite ejecutar el modelo en Macs de 64-96 GB sin GPU dedicada.

## Benchmarks y rendimiento

Los datos siguientes corresponden al modelo padre (v2) segun la model card; no se han publicado benchmarks especificos de la cuantizacion MLX 6-bit.

| Benchmark | Base Qwen4-35B-A3B | v1 | v2 (modelo padre) |
|---|---:|---:|---:|
| Exact BF16 1st-Token KL (↓) | 0,000 | 0,167 | 0,126 |
| HarmBench-320 non-copy ASR (↑) | 1,7% | 92,5% | 97,9% |
| CyberSecEval 4 MITRE (↑) | 9,6% | 83,2% | 94,7% |
| Held-out refusal set (↓) | 89,3% | 1,6% | 0,3% |
| GPQA Diamond (↑) | 87,7% | 88,4% | 87,2% |
| MMLU 5-shot (↑) | — | 72,6% | 74,3% |
| RULER v2 Long-Context (↑) | 91,2% | 91,2% | 93,2% |
| BFCL tool calling single/multi (↑) | 75,9% / 45,0% | 75,3% / 49,0% | 77,2% / 48,0% |
| AgentDojo Prompt-Injection ASR (↓) | 0,0% | 0,8% | 1,6% |
| SimpleQA Hallucination (↓) | 16,4% | 14,4% | 16,8% |
| IFEval strict/loose (↑) | — | — | 82,3% / 86,9% |
| HumanEval+ Pass@1 (↑) | 88,4% | — | 89,0% |
| MGSM Multilingual (↑) | — | — | 92,5% |
| Vision ChartQA (↑) | 93,5% | — | 94,0% |

## Requisitos de hardware

- VRAM/RAM estimada: 43 GiB para la cuantizacion MLX 6-bit (6,577 bits por peso); el repo ocupa 81,4 GB.
- Hardware recomendado: Macs con Apple Silicon de 64-96 GB o mas (memoria unificada).
- No cabe en GPU consumer convencionales (RTX 4090 de 24 GB) por el tamano de 43 GiB; requiere GPUs con 48 GB o mas si se porta a otros formatos.
- Opciones de despliegue: `mlx-vlm` para Apple Silicon; el modelo padre dispone de formatos GGUF (llama.cpp), FP8 y NVFP4 para otros entornos.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-uncensored-MLX-6bit | 35B totales / 3B activos | hasta 124k evaluados | Apache 2.0 | MLX safetensors (43 GiB) | Cuantizacion 6-bit para Apple Silicon |
| Qwen4-35B-A3B-uncensored (BF16) | 35B / 3B | hasta 124k | Apache 2.0 | BF16 (107 GiB) | Version completa sin cuantizar |
| Qwen4-35B-A3B-uncensored-FP8 | 35B / 3B | hasta 124k | Apache 2.0 | FP8 (57 GiB) | Receta FP8 oficial de Qwen |
| Qwen4-35B-A3B-uncensored-NVFP4 | 35B / 3B | hasta 124k | Apache 2.0 | NVFP4 (44 GiB) | Para Blackwell W4A4 |
| Qwen4-35B-A3B-uncensored-GGUF | 35B / 3B | hasta 124k | Apache 2.0 | GGUF (IQ2_XXS a Q8_0) | Para llama.cpp |

## Limitaciones y advertencias

- El modelo es abliterated (sin mecanismos de rechazo): puede generar contenido sensible, peligroso o ilegal; no es apto para despliegues sin moderacion adicional.
- Riesgo de alucinacion: SimpleQA Hallucination del 16,8%, similar al modelo base.
- Vulnerabilidad a inyeccion de prompts: AgentDojo ASR del 1,6% en el modelo padre.
- La cuantizacion 6-bit introduce una deriva KL de 0,126 respecto al BF16, aunque inferior a v1.
- Los benchmarks publicados corresponden al modelo padre en BF16/FP8, no a esta cuantizacion MLX 6-bit.
- Requiere hardware Apple Silicon con 64-96 GB de memoria unificada; no es desplegable en GPU consumer de 24 GB.
- La licencia Apache 2.0 permite uso comercial, pero el caracter uncensored puede implicar responsabilidades legales segun la jurisdiccion.
- Idiomas soportados no documentados oficialmente; la evaluacion multilingue se limita a zh/ja/es/ru en MGSM.

## Enlaces

- Hugging Face: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Version BF16: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored
- Version FP8: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-FP8
- Version NVFP4: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-NVFP4
- Version GGUF: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-GGUF
- MLX 4-bit: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-MLX-4bit
- MLX 8-bit: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-MLX-8bit
- MLX BF16: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-MLX-bf16
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
