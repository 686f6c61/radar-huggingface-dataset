# PresenceAI/Halcyon-35B-A3B-LoRA

## Resumen

Halcyon-35B-A3B-LoRA es un adaptador LoRA de tipo PEFT publicado por PresenceAI sobre el modelo base Gryphe/Qwen4-35B-A3B-StyleTune, que a su vez deriva de Qwen/Qwen4-35B-A3B. Se trata de un adaptador ligero de 55 MB (r=16, lora_alpha=32) entrenado con DPO on-policy con los expertos congelados, orientado a conversacion, compania y roleplay, con soporte de tool calling.

El modelo subyacente es un transformer MoE de 35B parametros totales con 3B activos, lo que lo hace adecuado para despliegues con requisitos de VRAM moderados respecto a un modelo denso de su tamano. El adaptador se distribuye como safetensors compatible con la libreria peft y no incluye los pesos base.

Su relevancia radica en que permite servir el modelo con multiples adaptadores en vLLM (hot-swappable) y ofrece mejoras medibles en IFEval respecto al base (+2,22 pp en prompt-level strict), manteniendo un rendimiento cercano en EQ-Bench v2.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (base Qwen4-35B-A3B con capas Gated DeltaNet) con adaptador LoRA PEFT |
| Parametros totales | 35B en el modelo base; adaptador de 14,25M parametros (0,0402%) |
| Parametros activos | 3B (estimado por el nombre A3B del base; no confirmado en la ficha) |
| Longitud de contexto | 32768 tokens segun la configuracion de ejemplo de vLLM (no confirmado como maximo) |
| Tipos de cuantizacion | El adaptador en safetensors; el base admite GGUF, FP8 y AWQ segun la model card del modelo fusionado |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT LoRA, 55 MB) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura MoE con 256 expertos enrutados, 40 expertos compartidos, router, embeddings, lm_head, codificador de vision y MTP (multi-token prediction). El adaptador LoRA se aplica sobre 130 modulos (260 tensores) repartidos en 10 capas de atencion (q_proj, k_proj, v_proj, o_proj) y 30 capas de Gated DeltaNet (in_proj_qkv, in_proj_z, out_proj). Todos los expertos MoE, routers, embeddings, lm_head, el codificador de vision y el MTP permanecen congelados durante el entrenamiento.

El entrenamiento se realizo en una fase de DPO on-policy con expertos congelados (beta=0,10, rpo_alpha=0,08), durante 320 pasos o 1,28 epocas. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni detalles del preentrenamiento del modelo base.

## Capacidades

- Generacion de texto conversacional y de roleplay con estilo ajustado mediante DPO.
- Soporte de tool calling / function calling (parser qwen4 en vLLM).
- Modo de razonamiento configurable mediante parser qwen4 (etiquetas think).
- Capacidades multilingues en ingles y chino.
- Capacidades de vision heredadas del modelo base (codificador de vision congelado, no ajustado por el adaptador).
- Integracion con vLLM para servir LoRA dinamico junto al modelo base.
- Compatible con PEFT y Transformers para carga directa sobre el base.

## Casos de uso

- Atencion al cliente conversacional multi-turno: el adaptador mejora el cumplimiento de instrucciones (IFEval) mientras el base mantiene contexto largo, adecuado para dialogos con historial extenso.
- Servicio multi-adaptador en vLLM: permitir desplegar el adaptador Halcyon junto con otros LoRA sobre el mismo base Qwen4-35B-A3B-StyleTune, conmutando por peticion con 55 MB de sobrecoste.
- Asistentes de compania y roleplay: el entrenamiento DPO sobre el StyleTune orienta el tono y la consistencia conversacional hacia este caso de uso.
- Agentes con tool calling: el soporte de parser qwen4 en vLLM habilita flujos de agente multi-paso con llamadas a herramientas.
- Prototipado rapido de personalizacion: al ser un adaptador ligero, permite fusion offline con merge_lora.py en CPU para obtener un modelo BF16 listo para cuantizar.
- Generacion de codigo asistida en pipelines: el base Qwen4-35B-A3B dispone de capacidades de codigo; el adaptador no las degrada significativamente segun se desprende de las evaluaciones disponibles.

## Benchmarks y rendimiento

Resultados en modo non-thinking con decodificacion greedy (temp=0.0):

| Benchmark | Metrica | StyleTune (base) | Halcyon-35B-A3B | Delta |
|---|---|---|---|---|
| IFEval (n=541) | Prompt-level Strict | 76,89% | 79,11% | +2,22 pp |
| IFEval (n=541) | Instruction-level Strict | 84,05% | 85,49% | +1,44 pp |
| IFEval (n=541) | Prompt-level Loose | 80,78% | 82,26% | +1,48 pp |
| IFEval (n=541) | Instruction-level Loose | 86,93% | 87,77% | +0,84 pp |
| EQ-Bench v2.1 (n=171) | Final Score (0-100) | 82,47 | 81,46 | -1,01 |

Los datos completos de evaluacion se remiten al repositorio del modelo fusionado PresenceAI/Halcyon-35B-A3B.

## Requisitos de hardware

- El adaptador por si solo ocupa 55 MB; requiere cargar el modelo base Qwen4-35B-A3B-StyleTune en BF16 (aproximadamente 70 GB de pesos), por lo que la VRAM necesaria vendra dominada por el base.
- GPU recomendadas para BF16: configuraciones multi-GPU de 80 GB (A100/H100) o GPUs de 24-48 GB con cuantizacion del base (GGUF, FP8 o AWQ).
- En consumer GPU: cabe con cuantizacion del base en GPUs de 24 GB (por ejemplo RTX 4090) usando GGUF/AWQ, aunque la latencia depende del motor.
- Despliegue: vLLM >= 0.36 con `--enable-lora --max-lora-rank 16` para LoRA dinamico; PEFT + Transformers para carga directa; SGLang, llama.cpp u Ollama solo con el modelo fusionado PresenceAI/Halcyon-35B-A3B.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Halcyon-35B-A3B-LoRA | 35B base / 3B activos (est.) + 14,25M LoRA | 32768 (segun ejemplo) | IFEval strict 79,11%; EQ-Bench 81,46 | Apache-2.0 | Hugging Face (adaptador) |
| Qwen4-35B-A3B-StyleTune (base) | 35B | no disponible | IFEval strict 76,89%; EQ-Bench 82,47 | Apache-2.0 | Hugging Face |
| PresenceAI/Halcyon-35B-A3B | 35B (fusionado BF16) | 32768 (segun ejemplo) | Mismos resultados que el adaptador | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; se heredan los sesgos del modelo base y del dataset de DPO.
- Riesgo de alulicinacion: el adaptador no anade datos de entrenamiento factuales; persiste el riesgo del base.
- Idiomas: solo en y zh; no se garantiza calidad en castellano.
- Licencia Apache-2.0, pero los pesos base no se incluyen y deben obtenerse por separado cumpliendo la licencia upstream.
- Compatibilidad limitada: los motores SGLang y llama.cpp no soportan aun LoRA dinamico sobre proyecciones Gated DeltaNet; usar el modelo fusionado o merge offline.
- La ejecucion con LoRA dinamico exige vLLM >= 0.36 y `--max-lora-rank 16`.
- EQ-Bench v2.1 empeora ligeramente respecto al base (-1,01), por lo que el ajuste prioriza instrucciones sobre calidad conversacional general.

## Enlaces

- Adaptador: https://huggingface.co/PresenceAI/Halcyon-35B-A3B-LoRA
- Modelo fusionado: https://huggingface.co/PresenceAI/Halcyon-35B-A3B
- Modelo base StyleTune: https://huggingface.co/Gryphe/Qwen4-35B-A3B-StyleTune
- Modelo upstream Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Script merge_lora.py: incluido en el repositorio del adaptador
