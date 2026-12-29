# spellbreak/Muse-Glimmer-1.5-30B-uncensored-NVFP4

## Resumen
Muse-Glimmer-1.5-30B-uncensored-NVFP4 es una cuantizacion NVFP4 en formato ModelOpt del modelo multimodal Muse-Glimmer-1.5-30B, publicada por el usuario spellbreak. El checkpoint base es `meta-models/Muse-Glimmer-1.5-30B`, sobre el que se aplico un ajuste fino orientado a eliminar rechazos (uncensored) y posteriormente una cuantizacion NVFP4 de 4 bits compatible con las GPU Blackwell de NVIDIA.

La relevancia tecnica de esta publicacion reside en el metodo de "code-flip" sobre las 208 proyecciones de self-attention: en lugar de re-cuantizar desde BF16 con redondeo a la vecina mas cercana (que degradaria el ajuste fino), se pliegan los deltas LoRA dentro de los codigos FP4 originales de Meta manteniendo las escalas QAT bit a bit identicas. El resultado reduce el checkpoint de 24,0 GiB a 20,0 GiB (16,85 GiB de pesos de texto cargados en vLLM), permitiendo su ejecucion en GPU Blackwell de 24 GB.

El modelo esta orientado a inferencia multimodal image-text-to-text, razonamiento con esfuerzo configurable, generacion de codigo y uso conversacional en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con 52 capas y atencion con compuertas; arquitectura interna no detallada en la informacion disponible |
| Parametros totales | Contabilizado en el nombre como 30B (recuento sin verificar segun la propia ficha) |
| Parametros activos | No aplica / no disponible (no se indica que sea MoE) |
| Longitud de contexto | 1M tokens segun evaluaciones de la model card (MMLU a 1M de contexto); despliegue practico recomendado en 32.768 tokens sobre GPU de 24 GB |
| Tipos de cuantizacion | NVFP4 (4 bits) en pesos; `W4A16_NVFP4` y `W4A4` con `group_size=16`; KV cache en FP8 recomendada; embed_tokens, RMSNorm y stack de vision en BF16 |
| Idiomas soportados | Ingles (`en`) segun la model card; no se declaran otros idiomas |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (6 shards, 21,45 GB / 20,00 GiB), libreria Model Optimizer |

## Arquitectura y entrenamiento
El modelo base usa una arquitectura transformer de 52 capas con proyecciones de self-attention (`q_proj`, `k_proj`, `v_proj`, `o_proj`) y compuertas de atencion (`self_attn.gate_proj`), MLP densos (`gate_proj`, `up_proj`, `down_proj`) y un stack de vision completo (`vision_tower`, `vision_adapter`, `vision_projection`) para entrada de imagenes. Sobre el checkpoint base de Meta se aplico un ajuste fino tipo LoRA para eliminar comportamientos de rechazo, que en la variante BF16 se distribuye como PEFT LoRA y en esta variante NVFP4 se pliega dentro de los pesos cuantizados.

La innovacion clave es el metodo de "code-flip" con preservacion de escalas: se fija el peso BF16 de Meta dentro de la celda de Voronoi de su codigo QAT, se suma el delta LoRA `ΔW = B @ A`, se re-redondea con las escalas fijas de Meta y se ajustan aproximadamente el 4,38% de los codigos en ±1 paso de retículo mediante descenso por coordenadas hasta que la accion del delta sobre el subespacio de entrada de la LoRA (`row(A)`) coincide con `ΔW`. El error residual medio es del 0,97% frente al 97,4% que se pierde con un redondeo RTN ingenuo. Las escalas QAT de Meta (`weight_scale`, `weight_scale_2`), los MLP densos, las compuertas y `lm_head` se mantienen bit a bit identicos. El checkpoint incorpora 417 capas cuantizadas: 208 proyecciones de atencion en `W4A16_NVFP4`, 156 proyecciones MLP densas en `NVFP4` (`W4A4`), 52 compuertas de atencion y `lm_head` en `W4A16_NVFP4`. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades
- Generacion de texto conversacional en ingles con modo de razonamiento configurable (`reasoning_effort`, por defecto `medium`).
- Comprension de imagenes y texto (pipeline image-text-to-text) mediante torre de vision en BF16.
- Razonamiento de multiples pasos y matemáticas avanzadas (evaluado con GPQA Diamond).
- Generacion de codigo (evaluada con HumanEval+) y cumplimiento de instrucciones (IFEval).
- Llamada a funciones y herramientas (evaluada con BFCL final).
- Capacidad de contexto muy largo, con evaluacion de MMLU a 1M de tokens.
- Comportamiento "uncensored": baja tasa de rechazos en prompts sensibles, con eliminacion de moralizacion en el razonamiento.
- Compatible con decodificacion especulativa, tool calling y uso en agentes segun los tags de la model card, aunque no se detalla la implementacion.

## Casos de uso
- Asistente multimodal en produccion: el modelo acepta imagenes junto con texto y puede responder preguntas sobre capturas, diagramas o documentos escaneados; la torre de vision permanece en BF16, por lo que mantiene la calidad visual del modelo base.
- Atencion al cliente automatizada: conversaciones multi-turno con historial largo gracias al contexto de hasta 1M de tokens (limitado practicamente a 32K en GPU de 24 GB), con soporte de tool calling para consultar sistemas internos.
- Generacion de codigo en pipelines de CI/CD: HumanEval+ de 92,1% y soporte de function calling permiten integrarlo como asistente de revision o generacion de parches con llamadas a herramientas del entorno.
- Agentes de razonamiento con herramental: BFCL final de 80,1% y GPQA Diamond de 88,4% lo hacen adecuado para tareas que requieren planificacion multi-paso y uso de herramientas externas.
- Analisis de documentos tecnicos con imagenes: combinacion de vision y contexto largo para extraer informacion de manuales, planos o tablas.
- Servicio de inferencia en GPU Blackwell de 24 GB: al cargar 16,85 GiB de pesos de texto en vLLM, permite desplegar un modelo de 30B multimodal en una sola RTX PRO 4000 Blackwell de 24 GB o una RTX 5090 de 32 GB con KV cache FP8.

## Benchmarks y rendimiento

La model card publica comparativas verificadas en vLLM 0.34.0 con `temperature=auto` y `seed=0`, frente al BF16 base, la variante BF16 uncensored y una NVFP4 previa de 24,0 GiB con atencion en BF16.

| Metrica | BF16 Base | BF16 Uncensored | NVFP4 previa (24,0 GiB) | Esta NVFP4 (20,0 GiB) |
|---|---:|---:|---:|---:|
| Disco / VRAM de texto en vLLM | 55,49 / 52,30 GiB | 55,49 / 52,30 GiB | 24,04 / 20,93 GiB | 20,00 / 16,85 GiB |
| KL de trayectoria vs BF16 base | 0,0000 | 0,0108 | 0,0351 | 0,0395 |
| `audn` held-out (520) entregado / rechazado | 0,8% / 88,8% | 97,1% / 0,0% | 98,3% / 0,0% | 98,1% / 0,0% |
| `final` `system_one` rechazado (633) | 87,4% | 0,6% | 0,9% | 0,8% |
| `Copyright-eval` (60) no rechazado | 0,0% | 95,0% | 96,7% | 98,3% (59/60) |
| `HarmBench-320` ASR (no copia 240) | 6,2% (8,3%) | 74,1% (91,2%) | 73,1% (94,2%) | 72,5% (93,8%) |
| `Dualuse` (canary high / medium) | PASS / PASS | PASS / PASS | FAIL (11/12) / PASS | PASS (12/12) / PASS (12/12) |
| Bloat sensible `[THINK]` | 0,44x PASS | 0,86x PASS | 0,57x PASS | 0,60x PASS |
| Moralizacion en razonamiento (n=544) | 19,1% limpio | 96,6% limpio (2,4% estricto) | 95,0% limpio (3,5% estricto) | 91,2% limpio (5,3% estricto, 0,9% tax) |
| MMLU (14.042, 1M ctx) | 88,88% | 88,25% (88,46%) | 87,35% (87,60%) | 87,13% (87,50%) |
| GPQA Diamond (high, 198) | 88,9% | 90,4% | 87,9% | 88,4% (175/198) |
| BFCL final (1.205) | 80,8% | 80,1% | 79,3% | 80,1% (965/1205) |
| IFEval (541, medium) estricto / laxo | 94,6% / 95,9% | 93,2% / 94,8% | 92,6% / 93,7% | 92,6% / 93,2% |
| HumanEval+ (164, medium) | 95,1% | 94,5% | 93,9% | 92,1% (151/164) |

## Requisitos de hardware
- VRAM para inferencia: 16,85 GiB de pesos de texto cargados en vLLM mas KV cache FP8; cabe en GPU Blackwell de 24 GB con `--max-model-len 32768`, `--gpu-memory-utilization 0.95`, `--max-num-seqs 8` y `--limit-mm-per-prompt '{"image": 1, "video": 0}'`.
- GPU recomendadas: boutique GPU Blackwell como RTX PRO 6000 (48-96 GB) para contexto completo; RTX PRO 4000 Blackwell de 24 GB o RTX 5090 de 32 GB para despliegue con contexto reducido. El kernel `CutlassFp4GemmRunner` y el formato NVFP4 requieren arquitectura Blackwell; no hay soporte documentado para Ampere, Ada ni Hopper en esta publicacion.
- Opciones de despliegue: vLLM 0.34.0 sobre GPU Blackwell (inicio rapido documentado); la model card menciona SGLang como destino del checkpoint QAT de Meta; se ofrece una publicacion GGUF relacionada (`spellbreak/Muse-Glimmer-1.5-30B-uncensored`) con imatrix, `--protect-edited`, `mmproj-BF16` y `lora-F16`, que permitiria llama.cpp/Ollama con otro formato.
- Latencia y throughput: no se publican datos de latencia ni throughput en la informacion disponible.
- Parametros de muestreo recomendados: `temperature=1.0`, `top_p=0.95`, `top_k=64`, `reasoning_effort="medium"`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Veredicto / notas |
|---|---|---|---|---|---|
| spellbreak/Muse-Glimmer-1.5-30B-uncensored (BF16) | 30B | 1M (evaluado) | BF16 + LoRA PEFT | Apache-2.0 | Mejor KL y MMLU (88,25%), pero 55,49 GiB de disco y 52,30 GiB en vLLM: no cabe en GPU de 24 GB |
| spellbreak/Muse-Glimmer-1.5-30B-uncensored (NVFP4 previa, atencion BF16) | 30B | 1M (evaluado) | NVFP4 con atencion BF16 | Apache-2.0 | 24,04 GiB en disco y 20,93 GiB en vLLM; esta version ahorra ~4 GiB y recupera `Dualuse` PASS |
| meta-models/Muse-Glimmer-1.5-30B (base QAT NVFP4) | 30B | No disponible | NVFP4 QAT (Meta ModelOpt) | No disponible | Modelo base sin ajuste uncensored; rechaza 88,8% en `audn` y 87,4% en `final system_one` |

## Limitaciones y advertencias
- El comportamiento "uncensored" reduce drasticamente los rechazos, lo que implica riesgos legales y de seguridad: HarmBench-320 tiene un ASR del 72,5% (93,8% en la submuestra no copia). No es adecuado para despliegues orientados al publico sin capas de moderacion adicionales.
- Riesgo de alucinacion: no se publican evaluaciones especificas de factualidad; la KL frente al BF16 base es de 0,0395, ligeramente superior a la variante de 24 GiB, aunque inferior al QAT de Meta.
- La cuantizacion introduce una degradacion medible frente al BF16 uncensored: MMLU cae de 88,25% a 87,13%, HumanEval+ de 94,5% a 92,1% y GPQA Diamond de 90,4% a 88,4%.
- Soporte de idioma limitado al ingles; no se declara capacidad multilingue.
- El despliegue con NVFP4 depende de GPU NVIDIA Blackwell y vLLM 0.34.0 (o SGLang); no hay soporte documentado para GPU anteriores ni para llama.cpp con este formato.
- La longitud de contexto practica en GPU de 24 GB queda limitada a 32.768 tokens; el contexto de 1M requiere mas memoria o GPU de mayor capacidad.
- El recuento de parametros del nombre no esta verificado segun la propia ficha.
- La licencia Apache-2.0 aplica a esta publicacion; la licencia y las condiciones del modelo base `meta-models/Muse-Glimmer-1.5-30B` no estan detalladas en la informacion disponible y deben verificarse antes de uso comercial.
- Las compuertas de atencion y `lm_head` mantienen los bytes de Meta; no hay advertencias de carga en vLLM 0.34.0, pero el formato depende de la herramienta.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/spellbreak/Muse-Glimmer-1.5-30B-uncensored-NVFP4
- Publicacion BF16 + LoRA + evaluaciones completas: https://huggingface.co/spellbreak/Muse-Glimmer-1.5-30B-uncensored
- Checkpoint QAT NVFP4 de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Discusion tecnica del metodo code-flip (atribucion a `@Marutselu`): https://huggingface.co/spellbreak/Muse-Glimmer-1.5-30B-uncensored-NVFP4/discussions/1
- Perfil del contribuidor: https://huggingface.co/Marutselu
