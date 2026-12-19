# tenet-lab/Tenet-Inkling-2-Mini-14B-A3B-Compact-Terse-Unslop-v4-GGUF

## Resumen

Tenet-Inkling-2-Mini-14B-A3B-Compact-Terse-Unslop-v4-GGUF es una cuantizacion GGUF de un modelo MoE compactado por el proyecto tenet-lab, derivado mediante finetune y poda de expertos del modelo base thinkingmachines/Inkling-2-Mini (26,4B totales con 3,4B activos, licencia Apache-2.0). El proceso de compactacion reduce la topologia a 14,17B parametros totales con 3,4B activos, manteniendo 64 de los 128 expertos enrutados originales en formato NVFP4 y aplicando 3 pasadas de bucle (loop ticks) en las capas 6 a 18.

La relevancia del modelo radica en su huella reducida: la variante Q4_K_M ocupa 7,84 GiB y la Q8_0 9,05 GiB, lo que permite ejecutarlo en portatiles con GPU de 12-16 GB y en equipos Mac. El autor reporta resultados de 98,33% en GSM8K (0-shot), 70,00% en HumanEval (Pass@1) y 25,00% en SecGym v0.4 con LoRA, medidos sobre una H200.

El modelo esta orientado a despliegue en llama.cpp, LM Studio y entornos edge, con enfasis en DevSecOps, baja tasa de rechazo excesivo (low-overrefusal) y calibracion de falsos rechazos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE compactado con pasadas de bucle (looped MoE) en capas 6-18 |
| Parametros totales | 14,17B (13.836.256.768 segun metadatos del Hub) |
| Parametros activos | 3,4B |
| Longitud de contexto | no disponible (el ejemplo de llama-server usa `-c 16384`) |
| Tipos de cuantizacion | Q4_K_M (7,84 GiB), Q8_0 (9,05 GiB); expertos NVFP4 fijados |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de thinkingmachines/Inkling-2-Mini, un MoE de 26,4B parametros totales y 3,4B activos. Sobre esa base se aplica un proceso denominado Activation-Calibrated True-REAP (sigmoid + e_score_correction_bias, Top-8 por norma de salida de experto) con router congelado y compactacion en streaming, que reduce los expertos enrutados de 128 a 64 en NVFP4 y deja la topologia en 14,17B totales con 3,4B activos. Se aplican 3 pasadas de bucle sobre las capas 6 a 18.

El autor describe el metodo como `static_calibrated_reap` con "Zero Dense/Lancet Subspace Drift". No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. El finetune incluye ajustes de estilo (Terse, Unslop) y de calibracion de rechazos (low-overrefusal, false-refusal-calibration).

## Capacidades

- Generacion de texto conversacional (pipeline text-generation, tag conversational).
- Razonamiento matematico: 98,33% en GSM8K 0-shot segun el autor.
- Generacion de codigo: 70,00% Pass@1 en HumanEval con ejecucion en subproceso.
- Tareas de seguridad y DevSecOps: 25,00% en SecGym v0.4 (Py + TS MCP Pass@4) con LoRA y 100% de abstencion Paired-SAFE.
- Modo de razonamiento configurable: el ejemplo de llama-server usa `--reasoning-format none`, lo que indica soporte de etiquetas think del modelo base.
- Calibracion de rechazos: orientado a reducir falsos rechazos (low-overrefusal).
- Capacidades multilingues: no disponible.
- Soporte de tool calling y function calling: no disponible de forma explicita en la informacion proporcionada.

## Casos de uso

- Asistente de codigo en portatil: con 7,84 GiB en Q4_K_M cabe en GPU consumer de 12-16 GB; puede usarse en llama.cpp o LM Studio para autocompletado y generacion de funciones con 70% Pass@1 en HumanEval.
- Revision de seguridad en pipelines CI/CD: el modelo esta orientado a DevSecOps y reporta 25% en SecGym v0.4 con LoRA; puede integrarse en analisis estatico asistido y generacion de parches en entornos air-gapped.
- Razonamiento matematico y calculo: con 98,33% en GSM8K 0-shot es adecuado para resolver problemas aritmeticos y explicar pasos en tutoria o validacion de calculos.
- Despliegue edge en Mac y equipos sin GPU dedicada: la huella de 7,84-9,05 GiB permite ejecucion local con llama.cpp en Apple Silicon y portatiles de 16 GB.
- Chat conversacional con contexto de 16K: el ejemplo de servidor usa `-c 16384`, suficiente para conversaciones multi-turno y analisis de documentos moderados.
- Agentes de automatizacion en entornos aislados: el tag air-gapped y la licencia Apache-2.0 permiten uso comercial en infraestructura sin acceso a internet, siempre que se valide el soporte de tool calling.
- Evaluacion de falsos rechazos: util para calibrar sistemas donde el modelo base rechaza peticiones legitimas, gracias a los ajustes low-overrefusal y false-refusal-calibration.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| GSM8K (0-shot exact numeric) | 98,33% | Medido por el autor sobre 1x H200 |
| HumanEval (Pass@1) | 70,00% | Ejecucion en subproceso |
| SecGym v0.4 (Py + TS MCP Pass@4) | 25,00% | Con `--lora`; 100% abstencion Paired-SAFE |

No se han publicado en la informacion disponible resultados comparativos con otros modelos ni mediciones de MMLU u otros benchmarks adicionales.

## Requisitos de hardware

- VRAM estimada: 7,84 GiB para Q4_K_M y 9,05 GiB para Q8_0, con expertos NVFP4 fijados.
- GPU recomendadas: el autor indica compatibilidad con portatiles y Mac de 12-16 GB; los benchmarks se midieron en una H200.
- Cabe en GPU consumer: si, en tarjetas de 12 GB o superiores (por ejemplo RTX 3060 12 GB, RTX 4070, RTX 4090) y en Apple Silicon con memoria unificada de 16 GB o mas.
- Opciones de despliegue: llama.cpp (llama-server con `-ngl 99`), LM Studio; el autor menciona CLI tenet-lab para dimensionar VRAM (`tenet fit`, `tenet inspect`).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tenet-Inkling-2-Mini-14B-A3B v4 GGUF | 14,17B totales / 3,4B activos | no disponible | GSM8K 98,33%, HumanEval 70,00% | Apache-2.0 | Hugging Face (GGUF) |
| Inkling-2-Mini (base) | 26,4B totales / 3,4B activos | no disponible | no disponible | Apache-2.0 | Hugging Face |
| Tenet-Qwen4-16B-A3B Compact v4 GGUF | no disponible (huella 10,1 GiB) | no disponible | no disponible | no disponible | Hugging Face (coleccion tenet-lab) |
| Tenet-Gemma-4-14B-A4B Compact v4 GGUF | no disponible (huella 9,7 GiB) | no disponible | no disponible | no disponible | Hugging Face (coleccion tenet-lab) |

La comparativa se limita a modelos de la misma familia y coleccion del autor; no se dispone de datos de rendimiento de los alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- La compactacion de expertos (128 a 64) puede degradar capacidades no medidas en los benchmarks reportados; solo se publican GSM8K, HumanEval y SecGym.
- Los resultados de benchmarks los reporta el propio autor y no se han verificado de forma independiente.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad ni de tasas de alucinacion.
- Idiomas soportados no disponibles; no se garantiza un rendimiento multilingue mas alla del modelo base.
- Longitud de contexto oficial no disponible; el ejemplo usa 16384 tokens, pero no se confirma el maximo real.
- Soporte de tool calling y function calling no confirmado explicitamente en la informacion disponible, lo que limita su uso en agentes sin validacion previa.
- Los tags y la model card incluyen enlaces promocionales y de venta (AppSec Pro Pack, creditos Foundry); deben tratarse como material comercial y no como especificaciones tecnicas.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base y los componentes derivados deben cumplir sus propias condiciones.
- La fecha de creacion (2026-12-13) y la actualizacion (2026-12-18) indican un modelo muy reciente con poca validacion comunitaria (0 likes, 1035 descargas).

## Enlaces

- Hugging Face: https://huggingface.co/tenet-lab/Tenet-Inkling-2-Mini-14B-A3B-Compact-Terse-Unslop-v4-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio GitHub tenet-lab: https://github.com/mrAndreyIsachenko/tenet-lab
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- Paquete PyPI: https://pypi.org/project/tenet-lab/
- Paper v4 (DOI): https://doi.org/10.5281/zenodo.24945467
- Systems Report (DOI): https://doi.org/10.5281/zenodo.24845085
- Web del proyecto: https://tenet-lab.org
- Coleccion HF Tenet v4: https://huggingface.co/collections/tenet-lab/tenet-v4-compact-moe-edge-cka-gguf-and-air-gapped-appsec-6b19215fdd229aa9a132f55c
- Foundry: https://foundry.tenet-lab.org
