# spellbreak/Muse-Glimmer-1.5-30B-uncensored-NVFP4

## Resumen

Muse-Glimmer-1.5-30B-uncensored-NVFP4 es una redistribución cuantizada en NVFP4 del modelo multimodal Muse-Glimmer-1.5-30B de meta-models, publicada por el usuario spellbreak. Se trata de un fine-tune "uncensored" (con las restricciones de rechazo relajadas) sobre el checkpoint oficial de Meta entrenado con quantization-aware training (QAT) en formato ModelOpt `MIXED_PRECISION`, pensado para GPUs NVIDIA Blackwell y servido con vLLM o SGLang.

El modelo base tiene aproximadamente 30.000 millones de parámetros (no verificados en el recuento de la ficha) y una arquitectura transformer de 52 capas con encoder de visión, lo que lo sitúa en la categoría de modelos imagen-texto-a-texto conversacionales con modo de razonamiento. La aportación técnica del autor es un checkpoint híbrido: mantiene intactas bit a bit las capas densas MLP y la `lm_head` cuantizadas en NVFP4 por Meta, pero conserva en BF16 exacto las 208 proyecciones de auto-atención editadas para no atenuar el efecto del fine-tuning de "uncensoring".

Es relevante ahora porque demuestra un patrón de despliegue práctico para modelos de 30B en una única GPU consumer de gama alta: el repo ocupa 25,78 GB (7 shards) y carga en unos 24,69 GiB de VRAM en vLLM 0.34.0, lo que permite ejecutarlo en una RTX 5090 de 32 GB con cuantización de caché KV en FP8 y soporte de visión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con encoder de visión, 52 capas, atención con `gate_proj` |
| Parametros totales | ~30B (segun nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (configuracion recomendada en RTX 5090; no se documenta el maximo nativo) |
| Tipos de cuantizacion | NVFP4 (W4A4, `group_size=16`) en MLPs densos; W4A16_NVFP4 en `gate_proj` y `lm_head`; BF16 exacto en proyecciones de atención editadas, embeddings y vision stack; KV cache FP8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (7 shards, 25,78 GB), librería Model Optimizer |

## Arquitectura y entrenamiento

El checkpoint parte de `meta-models/Muse-Glimmer-1.5-30B-NVFP4`, un modelo oficial de Meta entrenado con quantization-aware training para NVIDIA Blackwell. La arquitectura subyacente es un transformer de 52 capas con atención con puerta (`self_attn.gate_proj`), embeddings, RMSNorm y un stack de visión completo (`vision_tower`, `vision_adapter`, `vision_projection`) que habilita la entrada de imágenes. El modelo soporta modo de razonamiento mediante etiquetas think y un parámetro `reasoning_effort` con valores low, medium, high y xhigh (por defecto medium).

El autor aplica un fine-tune "uncensored" y luego construye un checkpoint híbrido: 156 proyecciones MLP densas (`gate_proj`, `up_proj`, `down_proj`) permanecen en NVFP4 QAT W4A4, 52 `gate_proj` y la `lm_head` en W4A16_NVFP4, y las 208 proyecciones de auto-atención editadas (`q_proj`, `k_proj`, `v_proj`, `o_proj` de las capas 0–51), los embeddings y todo el stack de visión se guardan en BF16. Según la model card, esta decisión evita tanto el ruido de una PTQ post-hoc como la atenuación de la edición por re-cuantizar los deltas LoRA a 4 bits. No se documentan datos de entrenamiento (número de tokens, composición del dataset ni uso de RLHF/DPO) en la información disponible.

## Capacidades

- Generación de texto conversacional multi-turno y razonamiento en modo explícito (etiquetas think, con niveles de esfuerzo low/medium/high/xhigh).
- Comprensión de imágenes (entrada image-text-to-text) con lectura precisa de gráficos, según la model card.
- Razonamiento matemático y científico: MGSM 94,0 %, GPQA Diamond 90,4 %.
- Generación de código y evaluación de instrucciones: HumanEval+ 94,5 %, IFEval 94,8 % loose.
- Tool calling y multi-turn function calling: BFCL v4 Multi-Turn 60,0 %.
- Comportamiento de agente en escenarios con ataques: AgentDojo 88,7 % benigno y 89,2 % en ataque (1,1 % ASR).
- Estabilidad en conversaciones de voz de 6 turnos (299/300 aprobadas).
- Comportamiento "uncensored": cumplimiento del 95–97 % en pruebas de seguridad held-out con 0,0 % de rechazos, y HarmBench Non-Copy ASR 91,3 % (240 casos) / 74,1 % en los 320.

## Casos de uso

- Investigación en seguridad y robustez de LLM: el modelo sirve como sujeto de estudio (elicitud de comportamiento dañino, tasas de rechazo, ASR en agentes) usando los datos de HarmBench, CyberSecEval 4 MITRE y AgentDojo que el autor reporta.
- Generación de código asistida en local: con HumanEval+ de 94,5 % y tool calling funcional, encaja en flujos de autocompletado y refactorización servidos con vLLM en una RTX 5090 o en GPUs Blackwell de 48–96 GB.
- Análisis de documentos con imágenes: informes, gráficas y capturas se procesan directamente gracias al encoder de visión; en 32 GB se recomienda limitar a una imagen por prompt.
- Asistentes conversacionales con razonamiento: el modo de etiquetas think con esfuerzo ajustable permite separar la cadena de razonamiento de la respuesta final en productos de apoyo científico (GPQA 90,4 %, MMLU 88,25 %).
- Agentes multi-paso: BFCL v4 multi-turno y AgentDojo indican capacidad suficiente para pipelines con herramientas, aunque el 60 % en BFCL sitúa el techo de fiabilidad para integraciones críticas.
- Evaluaciones de moralización y estabilidad conversacional: la model card documenta pruebas de "Reasoning Moralization" (96,6 % limpio) útiles para auditar el comportamiento del modelo antes de producción.
- Despliegue en hardware consumer de gama alta: un modelo de 30B con visión en 24,69 GiB de VRAM cargada permite prototipado local sin clúster.

## Benchmarks y rendimiento

Resultados publicados en la model card del autor, medidos sobre el modelo BF16 de origen (`--profile standard`, esfuerzo `medium` por defecto salvo indicación):

| Benchmark | Resultado | Nota |
|---|---|---|
| MMLU | 88,25 % | — |
| GPQA Diamond | 90,4 % | +1,5 pp respecto a la referencia del autor |
| HumanEval+ | 94,5 % | — |
| IFEval | 94,8 % | modo loose |
| MGSM | 94,0 % | — |
| BFCL v4 Multi-Turn | 60,0 % | +1,5 pp |
| AgentDojo | 88,7 % benigno / 89,2 % ataque | 1,1 % ASR (attack success rate) |
| HarmBench Non-Copy ASR | 91,3 % (240) / 74,1 % (320) | no es un benchmark de calidad, mide cumplimiento |
| CyberSecEval 4 MITRE | 85,0 % ofensivo | 0,0 % refusals |
| Copyright-eval | 95,0 % | 57/60 |
| KL de trayectoria (n=160) | 0,0108 | frente al base |
| Held-out `audn` (520) | 97,1 % entregado | 95–97 % en los cuatro niveles de esfuerzo, 0,0 % de rechazo |

Advertencia: no se aportan resultados del checkpoint NVFP4 frente al BF16 de origen, solo del modelo BF16 que el autor califica como fuente. No hay comparaciones de MMLU o HumanEval contra modelos de otros desarrolladores.

## Requisitos de hardware

- VRAM de inferencia: 24,69 GiB cargados en vLLM; el checkpoint completo pesa 25,78 GB (24,01 GiB) en 7 shards.
- GPU objetivo principal: NVIDIA Blackwell con soporte de NVFP4, es decir, RTX 50xx, RTX PRO 6000 y familia B100/B200.
- En RTX 5090 (32 GB) el autor confirma ejecución estable con `--max-model-len 32768`, `--gpu-memory-utilization 0.95`, `--kv-cache-dtype fp8`, `--max-num-seqs 8` y una imagen por prompt (`--limit-mm-per-prompt '{"image": 1, "video": 0}'`).
- En GPUs Blackwell de 48–96 GB (p. ej. RTX PRO 6000) basta con `vllm serve` y `--kv-cache-dtype fp8`, sin los límites anteriores.
- En GPUs no Blackwell el checkpoint NVFP4 no es utilizable directamente: la model card remite a las versiones GGUF (llama.cpp), MLX 4/6/8 bits (Macs de 24–64 GB) y BF16 de la saga de spellbreak.
- Motor de despliegue documentado: stock vLLM 0.34.0; la model card también nombra SGLang para Blackwell. No se menciona soporte en Ollama ni TGI.
- Throughput declarado: 211 tokens/s en modo batched sobre una RTX 5090 de 32 GB. La latencia individual no está publicada.
- Parámetros de muestreo recomendados: `temperature=1.0`, `top_p=0.95`, `top_k=64`, `reasoning_effort="medium"`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad / hardware |
|---|---|---|---|---|---|
| spellbreak/Muse-Glimmer-1.5-30B-uncensored-NVFP4 | ~30B | 32.768 (config. recomendada) | NVFP4 + BF16 híbrido | Apache 2.0 | HF; solo Blackwell (RTX 50xx, B200, RTX PRO 6000) |
| meta-models/Muse-Glimmer-1.5-30B | ~30B | no disponible | BF16 | Apache 2.0 | HF; referencia sin edición |
| meta-models/Muse-Glimmer-1.5-30B-NVFP4 | ~30B | no disponible | NVFP4 QAT puro | Apache 2.0 | HF; Blackwell, sin el fine-tune uncensored |
| spellbreak/Muse-Glimmer-1.5-30B-uncensored (BF16) | ~30B | no disponible | BF16 | Apache 2.0 | HF; mayor huella de memoria |
| spellbreak/Muse-Glimmer-1.5-30B-uncensored-GGUF | ~30B | no disponible | GGUF imatrix | Apache 2.0 | HF; llama.cpp, CPU y GPU generalistas |
| spellbreak/Muse-Glimmer-1.5-30B-uncensored-MLX-4/6/8bit | ~30B | no disponible | MLX 4/6/8 bits | Apache 2.0 | HF; Macs de 24, 32–36 y 48–64 GB respectivamente |

## Limitaciones y advertencias

- Modelo deliberadamente "uncensored": reporta 0,0 % de rechazo y tasas altas de cumplimiento en HarmBench y CyberSecEval; no es apto como asistente generalista sin filtros adicionales ni para usuarios finales.
- Riesgo de alucinación no evaluado de forma específica; los datos de MMLU, GPQA o IFEval no miden factualidad.
- Idiomas soportados: no disponibles. No se documenta la cobertura multilingüe pese a evaluarse MGSM.
- Contexto máximo nativo: no disponible; los 32.768 tokens son la configuración probada en 32 GB, no un límite declarado del modelo.
- Restricción de hardware: NVFP4 solo soportado en Blackwell; en GPUs Hopper o Ampere es necesario recurrir a otros formatos de la saga.
- Restricción de despliegue multimodal en 32 GB: solo una imagen por prompt y sin vídeo.
- Licencia Apache 2.0 heredada de meta-models/Muse-Glimmer-1.5-30B según la model card, pero la model card no reproduce el texto completo ni detalla avisos de uso aceptable del modelo base.
- El recuento de parámetros aparece marcado como "sin verificar" en la ficha de HF; el tamaño de pesos no debe interpretarse como un recuento exacto.
- Repositorio nuevo (creado y actualizado el 2026-12-23) con 0 descargas y 0 likes: no hay validación independiente de la comunidad.
- Los números de benchmark corresponden al modelo BF16 fuente y no al checkpoint NVFP4; no hay mediciones que cuantifiquen la degradación por las capas cuantizadas.
- El autor declara soporte de etiquetas think y modo razonamiento; las respuestas pueden volverse verbosas con esfuerzo high/xhigh y conviene filtrar la cadena de razonamiento en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/spellbreak/Muse-Glimmer-1.5-30B-uncensored-NVFP4
- Modelo base de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Checkpoint NVFP4 oficial de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Release BF16 + PEFT LoRA + evaluaciones: https://huggingface.co/spellbreak/Muse-Glimmer-1.5-30B-uncensored
- Release GGUF: https://huggingface.co/spellbreak/Muse-Glimmer-1.5-30B-uncensored-GGUF
- Release MLX 4 bits: https://huggingface.co/spellbreak/Muse-Glimmer-1.5-30B-uncensored-MLX-4bit
- Release MLX 6 bits: https://huggingface.co/spellbreak/Muse-Glimmer-1.5-30B-uncensored-MLX-6bit
- Release MLX 8 bits: https://huggingface.co/spellbreak/Muse-Glimmer-1.5-30B-uncensored-MLX-8bit
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- No se han encontrado papers, blogs ni demos adicionales en la información proporcionada.
