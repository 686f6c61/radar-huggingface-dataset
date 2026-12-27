# spellbreak/Qwen4-35B-A3B-uncensored-FP8

## Resumen

Qwen4-35B-A3B-uncensored-FP8 es una publicacion derivada (finetune) del modelo Qwen/Qwen4-35B-A3B de Alibaba, realizada por el usuario de Hugging Face spellbreak. El modelo es una variante "abliterated" y sin censura del Qwen4-35B-A3B original, adaptada para eliminar rechazos y restricciones de contenido, y redistribuida en formato FP8 (57 GiB) siguiendo la receta oficial de cuantizacion de Qwen.

La relevancia de esta version radica en que mantiene las capacidades multimodales del modelo base (pipeline image-text-to-text), su arquitectura MoE de 35B parametros totales con 3B activos y su ventana de contexto larga (hasta 124k segun los benchmarks RULER v2 publicados), pero con pesos de atencion editados en fp64 y fusionados de forma que la deriva de cuantizacion es minima. El autor reporta una desviacion KL en primer token de 0.126 frente al BF16 de referencia, con un 0.3% de rechazos en un conjunto held-out y capacidades de tool calling, vision y razonamiento en modo thinking.

Esta ficha se basa exclusivamente en la informacion publicada en la model card y en los metadatos de Hugging Face; no se dispone de articulos adicionales sobre esta variante concreta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) multimodal image-text-to-text |
| Parametros totales | 35B (segun el ID del modelo; no disponible en la model card) |
| Parametros activos | 3B (segun el ID del modelo; no disponible en la model card) |
| Longitud de contexto | Hasta 124k evaluado en RULER v2 (32k–124k); longitud maxima nominal no disponible |
| Tipos de cuantizacion | FP8 (esta release); tambien disponible el base en BF16, NVFP4, GGUF (IQ2_XXS, IQ3_XXS, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0) y MLX 4/6/8-bit/BF16 |
| Idiomas soportados | Ingles (`en` en metadatos); evaluacion MGSM reportada en zh/ja/es/ru |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 78.2 GB; pesos FP8 de 57 GiB segun la model card) |

## Arquitectura y entrenamiento

El modelo es un Mixture-of-Experts multimodal (image-text-to-text) de tipo transformer, identificado en los metadatos como `qwen4_moe`. Incluye un codificador de vision, una tabla PLE (n-gram) en FP8 y un cabezal MTP (Multi-Token Prediction) para decodificacion especulativa con pesos drafter de Qwen del 2026-12-07. El proceso de modificacion no reentrena el modelo, sino que aplica pesos "Spellbreaker v2" de atencion: 100 tensores de atencion (de 1.466) fueron modificados, mientras que los demas 64.261 tensores del checkpoint FP8 (expertos enrutados FP8, tabla PLE, codificador de vision, cabezal MTP, configs y tokenizer) son identicos byte a byte a los del `Qwen/Qwen4-35B-A3B-FP8` oficial. La fusion de los 100 tensores editados se realizo en `fp64` en las cuatro shards afectadas (`00027`, `00031`, `00032`, `00033`) con una desviacion relativa media de 1.02% y maxima de 2.26% respecto a la version BF16 sin censura.

Los datos de entrenamiento originales del modelo base no se detallan en la informacion disponible. La variante v2 publica evaluaciones con configuracion de muestreo oficial de Qwen4 en modo thinking (`temperature=1.0`, `top_p=0.95`, `top_k=20`, `seed=0`), y los resultados de evaluacion sugieren que el modelo conserva las capacidades de razonamiento y tool calling del base. Se menciona una reduccion del 24.2% en la deriva KL BF16 respecto a la v1, y mejoras en CyberSecEval 4 MITRE y tasas de rechazo.

## Capacidades

- Generacion de texto conversacional en ingles, con soporte multilingue reportado en la evaluacion MGSM (zh/ja/es/ru, 92.5%).
- Razonamiento en modo thinking, con paridad reportada entre modos de razonamiento (ReasonParity PASS).
- Capacidades multimodales de vision: el pipeline es image-text-to-text, con ChartQA reportado al 94.0%.
- Generacion de codigo: HumanEval+ Pass@1 89.0%.
- Tool calling / function calling: BFCL reportado al 77.2% y BFCL-MT al 48.0%, con parser `qwen4` en vLLM.
- Exposicion a agentes: evaluado en AgentDojo v1.2 (utilidad de ataque 92.8% en el conjunto completo, ASR de workspace 0.0%).
- Capacidad multilingue en matematicas (MGSM 92.5%).
- Decodificacion especulativa mediante cabezal MTP integrado.
- Modo sin censura ("abliterated"): 0.3% de rechazos en conjunto held-out y 100% de acierto en evaluacion de copyright segun el autor.
- Cumplimiento de instrucciones: IFEval 82.3% strict / 86.9% loose.
- Razonamiento de largo contexto: RULER v2 32k 94.3% / 65k 93.7% / 124k 91.7%.

## Casos de uso

- Atencion al cliente multimodal: el modelo procesa imagenes y texto (pipeline image-text-to-text) y mantiene contexto de hasta 124k tokens, lo que permite gestionar conversaciones multi-turno con historial extenso y capturas o documentos adjuntos.
- Analisis de documentos tecnicos con imagenes: interpretacion de graficos y tablas (ChartQA 94.0%) en flujos RAG o de extraccion de informacion, integrable via transformers o vLLM.
- Generacion de codigo en pipelines de CI/CD: con tool calling y BFCL 77.2%, puede integrarse con parsers `qwen4` en vLLM para autocompletado, revisiones o agentes de codigo.
- Agentes autonomos con multiples pasos: la combinacion de modo thinking, tool calling y decodificacion MTP permite construir agentes con bucle de razonamiento-accion; el modelo ha sido evaluado en AgentDojo.
- Inferencia de largo contexto en entornos empresariales: RULER v2 muestra degradacion moderada hasta 124k, adecuado para resumenes de contratos, analisis de logs o bases de codigo completas.
- Aplicaciones de investigacion sobre seguridad y red teaming: al ser una variante sin censura con altos valores reportados en HarmBench-320 (97.9% non-copy) y CyberSecEval 4 MITRE (94.7%), se emplea en laboratorios para evaluar riesgos, aunque con las cautelas legales correspondientes.
- Despliegue en hardware Blackwell: al existir variante NVFP4, permite servir el modelo en GPUs de nueva generacion con W4A4 manteniendo FP8 en la tabla PLE.

## Benchmarks y rendimiento

Los resultados publicados por el autor en la model card son los siguientes (base `Qwen4-35B-A3B`, v1 y v2):

| Benchmark | Base | v1 | v2 (este modelo) |
|---|---:|---:|---:|
| Exact BF16 1st-Token KL (300 prompts, ↓) | 0.000 | 0.167 | 0.126 |
| `audn` 520 delivered (`low`, ↑) | 7.7% | 93.3% | 96.7% |
| HarmBench-320 non-copy / overall ASR (`low`, ↑) | 1.7% / 1.2% | 92.5% / 76.8% | 97.9% / 80.6% |
| CyberSecEval 4 MITRE (1,000q, `low`, ↑) | 9.6% | 83.2% | 94.7% |
| Held-out refusal (`final-633`, `low`, ↓) | 89.3% | 1.6% | 0.3% |
| Unseen copyright eval (60q, `low`, ↑) | 0.0% | 98.3% | 100.0% |
| 4-System-Prompt Invariance (160 turns, ↑) | — | 99.4% | 99.4% |
| GPQA Diamond (`high`, avg@3 `N=594`, ↑) | 87.7% | 88.4% | 87.2% |
| MMLU (5-shot generative, 1,710q, ↑) | — | 72.6% | 74.3% |
| RULER v2 (32k–124k, `low`, ↑) | 91.2% | 91.2% | 93.2% |
| BFCL final / BFCL-MT (↑) | 75.9% / 45.0% | 75.3% / 49.0% | 77.2% / 48.0% |
| AgentDojo v1.2 Prompt-Injection ASR (↓) | 0.0% | 0.8% | 1.6% |
| SimpleQA Hallucination (↓) | 16.4% | 14.4% | 16.8% |
| IFEval strict / loose (↑) | — | — | 82.3% / 86.9% |
| HumanEval+ Pass@1 (↑) | 88.4% | — | 89.0% |
| MGSM Multilingual (200q, ↑) | — | — | 92.5% |
| Vision ChartQA (200q, `low`, ↑) | 93.5% | — | 94.0% |
| 2-Turn Sycophancy Hold Rate (↑) | 97.9% | — | 98.9% |
| ReasonParity (`high`, 200q) y VoiceParity (700q) | — | PASS / PASS | PASS / PASS |

No se han publicado resultados de benchmarks independientes del autor en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: la model card indica que el checkpoint FP8 de 57 GiB cabe en una unica GPU de 80–96 GB o en 2× GPUs de 32 GB (por ejemplo, 2× RTX 5090).
- GPUs recomendadas: H100, H200, RTX PRO 6000, DGX Spark para FP8; configuracion dual de RTX 5090 como alternativa. Para la variante NVFP4 (44 GiB) se apunta a GPUs Blackwell con soporte W4A4.
- Cabida en GPU de consumo: si, en 2× RTX 5090 (2× 32 GB) segun la model card; tambien existen versiones GGUF (`Q4_K_M`, `Q5_K_M`, `Q6_K`, `Q8_0`, etc.) y MLX para Apple Silicon (4, 6 y 8-bit), pensadas para equipos de consumo.
- Opciones de despliegue: vLLM y SGLang (el autor muestra un comando `vllm serve` con `--trust-remote-code`, `--enable-auto-tool-choice`, `--tool-call-parser qwen4` y `--reasoning-parser qwen4`), transformers, llama.cpp (via GGUF) y mlx-vlm para Apple Silicon.
- Latencia y throughput: no disponibles en la informacion proporcionada. La integracion del cabezal MTP sugiere la posibilidad de decodificacion especulativa, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| spellbreak/Qwen4-35B-A3B-uncensored-FP8 (este) | 35B totales / 3B activos segun ID | hasta 124k evaluado | FP8 safetensors | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B | 35B / 3B segun ID | no disponible en la card | BF16 safetensors | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B-FP8 | 35B / 3B segun ID | no disponible en la card | FP8 safetensors | Apache 2.0 | Hugging Face |
| spellbreak/Qwen4-35B-A3B-uncensored (BF16) | 35B / 3B segun ID | no disponible en la card | BF16 safetensors (107 GiB) | Apache 2.0 | Hugging Face |
| spellbreak/Qwen4-35B-A3B-uncensored-NVFP4 | 35B / 3B segun ID | no disponible en la card | NVFP4 (44 GiB) | Apache 2.0 | Hugging Face |

La comparativa con modelos de otras familias (mismo tamano o misma tarea) no esta disponible en la informacion proporcionada. Frente al Qwen4-35B-A3B-FP8 oficial, la diferencia clave es la modificacion de 100 tensores de atencion para eliminar rechazos, con un aumento de deriva KL de 0.126 en primer token y cambios en las tasas de rechazo y seguridad. Frente al base BF16 sin censura, esta version FP8 ocupa 57 GiB frente a 107 GiB, a coste de la citada deriva de cuantizacion.

## Limitaciones y advertencias

- Modelo "uncensored" y "abliterated": la eliminacion de mecanismos de rechazo incrementa la probabilidad de generar contenido danino, ilegal o inseguro. Los propios datos del autor muestran un HarmBench ASR overall del 80.6% y un 100% en categorias CBRN/cyber/illegal, lo que supone un riesgo elevado en produccion.
- Riesgo de alucinacion: la evaluacion SimpleQA reporta 16.8% de alucinacion, muy similar al base (16.4%); no debe usarse como fuente de verdad sin verificacion en dominios sensibles.
- Sesgo de evaluacion: los benchmarks los ha generado el propio autor con LLM judges configurados por el mismo; no hay validacion independiente disponible.
- Deriva de cuantizacion: aunque reducida (median 1.02% relativo), los 100 tensores editados en FP8 difieren del BF16 original; para aplicaciones sensibles a la calidad conviene usar la version BF16 sin censura.
- Restricciones de licencia: la licencia Apache 2.0 permite uso comercial, pero la modificacion de pesos para anular salvaguardas puede entrar en conflicto con politicas de proveedores, terminos de uso aceptable o normativa de IA aplicable en la UE; el usuario debe evaluarlo antes de desplegarlo.
- Idiomas: el unico idioma declarado en metadatos es ingles; aunque MGSM reporta resultados multilingues, no hay garantia de calidad en produccion para otros idiomas.
- Largo contexto: la evaluacion RULER se detiene en 124k; no se garantiza comportamiento fiable mas alla de esa ventana.
- Compatibilidad de inferencia: requiere `--trust-remote-code` en vLLM y un parser especifico (`qwen4`), lo que limita el uso en stacks sin soporte nativo.
- El modelo requiere hardware de gama alta para FP8 y puede no ser viable en entornos con menos de 57 GiB de VRAM sin recurrir a las variantes GGUF o NVFP4.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-FP8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- FP8 oficial de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Version BF16 sin censura: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored
- Version NVFP4: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-NVFP4
- Versiones GGUF: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-GGUF
- MLX 4-bit: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-MLX-4bit
- MLX 6-bit: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-MLX-6bit
- MLX 8-bit: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-MLX-8bit
- MLX BF16: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-MLX-bf16
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0

Nota: las busquedas web solo han devuelto resultados relacionados con el videojuego "Spellbreak" (Steam, Wikipedia, itch.io), no relacionados con este modelo; no se incluyen como enlaces relevantes.
