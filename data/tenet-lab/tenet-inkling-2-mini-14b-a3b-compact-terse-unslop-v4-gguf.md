# tenet-lab/Tenet-Inkling-2-Mini-14B-A3B-Compact-Terse-Unslop-v4-GGUF

## Resumen

Tenet-Inkling-2-Mini-14B-A3B-Compact-Terse-Unslop-v4-GGUF es una version compactada y cuantizada en formato GGUF del modelo base thinkingmachines/Inkling-2-Mini, un transformer de tipo Mixture-of-Experts (MoE) con 26.400 millones de parametros totales y 3.400 millones activos. El autor, tenet-lab, aplica una tecnica propia de poda de expertos enrutados denominada Activation-Calibrated True-REAP, que reduce el numero de expertos NVFP4 de 128 a 64 y anade tres pasadas de bucle (loop) en las capas 6 a 18, dejando el modelo en 14.170 millones de parametros totales con 3.400 millones activos.

El resultado es un modelo orientado a despliegue en hardware de consumo (portatiles de 12-16 GB y Macs), con pesos GGUF que ocupan 7,84 GiB en Q4_K_M y 9,05 GiB en Q8_0. La ficha del autor destaca un ajuste fino orientado a reducir rechazos falsos ("Unslop", "low-overrefusal") y a un dominio DevSecOps, con resultados reportados de 98,33% en GSM8K y 70,00% en HumanEval Pass@1.

Es relevante ahora porque combina tres tendencias: modelos MoE eficientes en parametros activos, tecnicas de compactacion agresiva para edge AI y cuantizacion NVFP4 con kernels propios para CUDA y Metal. La licencia Apache-2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con 3 pasadas de loop en capas 6-18 |
| Parametros totales | 13.836.256.768 (13,84B; el autor reporta 14,17B tras compactacion) |
| Parametros activos | 3.400 millones (3,4B) |
| Longitud de contexto | no disponible (el ejemplo de llama-server usa `-c 16384`) |
| Tipos de cuantizacion | GGUF Q4_K_M (7,84 GiB) y Q8_0 (9,05 GiB), con expertos NVFP4 fijados |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de thinkingmachines/Inkling-2-Mini, un MoE de 26,4B parametros totales y 3,4B activos. La compactacion aplicada por tenet-lab, denominada static_calibrated_reap, combina una poda de expertos enrutados (de 128 a 64 expertos NVFP4) con una calibracion basada en activaciones que usa sigmoid + e_score_correction_bias con Top-8 y normalizacion de salida de experto, manteniendo el router congelado durante el proceso. Ademas, se anaden tres pasadas de loop sobre las capas 6 a 18, lo que incrementa la profundidad efectiva sin aumentar el numero de parametros.

El autor indica que la compactacion no introduce deriva en el subespacio denso ni en el de Lancet ("Zero Dense/Lancet Subspace Drift"). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base. El ajuste fino "Terse-Unslop-v4" se orienta a calibracion de rechazos falsos y a un estilo de respuesta conciso, segun las etiquetas de la model card (low-overrefusal, false-refusal-calibration).

## Capacidades

- Generacion de texto conversacional en un solo turno y multi-turno.
- Razonamiento numerico y matematico (98,33% en GSM8K segun el autor).
- Generacion de codigo (70,00% Pass@1 en HumanEval segun el autor).
- Capacidades de agente y razonamiento multi-paso, con soporte de MCP (Model Context Protocol) en el benchmark SecGym v0.4.
- Tool calling y function calling, con compatibilidad con endpoints.
- Capacidades DevSecOps y AppSec, con un benchmark propio (SecGym-Eval) y abstencion calibrada ("Paired-SAFE abstention").
- Modo de razonamiento configurable mediante `--reasoning-format none` en llama.cpp (etiquetas think).
- Capacidades multilingues: no disponible.
- Vision o audio: no disponible.

## Casos de uso

- Asistente de codigo en portatil: con 7,84 GiB en Q4_K_M cabe en un portatil de 12-16 GB y permite autocompletado, explicacion y refactorizacion de codigo en local sin conexion.
- Revision de seguridad en pipelines CI/CD: el ajuste DevSecOps y el benchmark SecGym-Eval lo orientan a analisis de codigo y deteccion de vulnerabilidades en entornos air-gapped.
- Atencion al cliente automatizada: el ajuste "low-overrefusal" reduce rechazos innecesarios en conversaciones multi-turno, aunque la longitud de contexto no esta publicada.
- Agentes con tool calling: la compatibilidad con endpoints y MCP permite integrarlo en flujos de agente que invocan herramientas externas.
- Prototipado en Mac con Metal: los kernels Metal propios del autor permiten ejecutar el modelo en Apple Silicon con llama.cpp.
- Evaluacion de tecnicas de compactacion: util como caso de estudio de poda de expertos MoE y cuantizacion NVFP4 para investigadores.
- Inferencia en edge AI: el tamano reducido y la licencia Apache-2.0 lo hacen apto para despliegue en dispositivos con recursos limitados.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| GSM8K (0-shot exact numeric) | 98,33% | Reportado por el autor |
| HumanEval (Pass@1 subprocess exec) | 70,00% | Reportado por el autor |
| SecGym v0.4 (Py + TS MCP Pass@4, con --lora) | 25,00% | Con 100,00% de abstencion Paired-SAFE |

No se han publicado resultados de benchmarks comparativos con modelos similares en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 7,84 GiB en Q4_K_M y 9,05 GiB en Q8_0, segun el autor.
- GPU recomendadas: el autor cita 1x H200 para la validacion empirica; el modelo cabe en portatiles de 12-16 GB y Macs.
- Cabe en GPU de consumo: si, en GPUs con 12 GB o mas de VRAM (por ejemplo RTX 3060 12GB, RTX 4070, RTX 4090) y en Apple Silicon.
- Opciones de despliegue: llama.cpp (llama-server), LM Studio; el autor menciona kernels CUDA y Metal propios.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Tenet-Inkling-2-Mini-14B-A3B (este) | 13,84B totales / 3,4B activos | no disponible | Apache-2.0 | GGUF en Hugging Face |
| thinkingmachines/Inkling-2-Mini (base) | 26,4B totales / 3,4B activos | no disponible | Apache-2.0 | Hugging Face |
| Tenet-Qwen4-16B-A3B-Compact | no disponible | no disponible | no disponible | GGUF (10,1 GiB) |
| Tenet-Gemma-4-14B-A4B-Compact | no disponible | no disponible | no disponible | GGUF (9,7 GiB) |

No se dispone de datos de rendimiento comparativos entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Los benchmarks reportados (GSM8K, HumanEval, SecGym) son autoinformados por el autor y no se han verificado de forma independiente.
- La poda de expertos de 128 a 64 puede degradar capacidades en dominios no cubiertos por la calibracion; no hay evaluacion exhaustiva publicada.
- La longitud de contexto no esta documentada; el ejemplo usa 16384 tokens, pero no se confirma el maximo real.
- Los idiomas soportados no estan disponibles; no se garantiza un rendimiento multilingue.
- El ajuste "Unslop" reduce rechazos, lo que puede aumentar el riesgo de respuestas inapropiadas o alucinaciones en contextos sensibles.
- Riesgo de alucinacion estandar en modelos de este tamano; no hay datos de calibracion de confianza.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base y los kernels propios deben verificarse por separado.
- El modelo esta en formato GGUF unicamente; no hay pesos safetensors publicados en esta ficha.

## Enlaces

- Hugging Face: https://huggingface.co/tenet-lab/Tenet-Inkling-2-Mini-14B-A3B-Compact-Terse-Unslop-v4-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- PyPI: https://pypi.org/project/tenet-lab/
- Paper v4 (DOI): https://doi.org/10.5281/zenodo.24945467
- Systems Report (DOI): https://doi.org/10.5281/zenodo.24845085
- Web: https://tenet-lab.org
- Foundry: https://foundry.tenet-lab.org
- Coleccion HF Tenet v4: https://huggingface.co/collections/tenet-lab/tenet-v4-compact-moe-edge-cka-gguf-and-air-gapped-appsec-6b19215fdd229aa9a132f55c
- Benchmark SecGym-Eval: https://huggingface.co/datasets/tenet-lab/SecGym-Eval
- SecGym-Eval en GitHub: https://github.com/tenet-lab/SecGym-Eval
- Edere PR Gate: https://tenet-lab.org/edere.html
