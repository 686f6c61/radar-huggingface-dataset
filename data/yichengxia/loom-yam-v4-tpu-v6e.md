# YichengXia/loom-yam-v4-tpu-v6e

## Resumen
loom-yam-v4-tpu-v6e es un repositorio de checkpoints de entrenamiento (formato Orbax OCDBT) en JAX/Flax para el modelo Loom-YAM v4, identificado como `60M-E51M-A86M-N20B` con `K = 3` y vocabulario de salida `V_out = 8.192`. Lo publica el usuario YichengXia y contiene los registros (`metrics.jsonl` + checkpoints) de los entrenamientos en TPU v6e-1 y TPU v5e-8, no pesos listos para inferencia.

El modelo combina componentes de arquitectura heterogeneos: atencion tipo LoomFormer, capas de estado espacial Mamba-3, YOCO Coda con KV compartido entre capas (CLA), embeddings de valor tipo ResFormer, YaRN para extension de contexto, Attention Exclusiva (XSA), memoria condicional Engram mediante tablas de lookup N-grama, tokenizacion desacoplada de entrada/salida y residuales en sandwich con attention sink LSE. Su relevancia actual es de investigacion: documenta una ablacion controlada de `kv_write_point` (post_loop frente a pre_attn) sobre 4.600 pasos y 1,206.000 millones de tokens con paridad de parametros y FLOPs.

El repositorio tiene 16,8 GB y esta bajo licencia Apache 2.0, solo en ingles. Para inferencia PyTorch independiente el autor redirige a un repositorio hermano (`YichengXia/Loom-YAM-v4-60M-E51M-A86M-N20B`).

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: LoomFormer (Loom Attention) + Mamba-3 (SSD trapezoidal exponencial) + YOCO Coda + CLA + Engram + XSA |
| Parametros totales | 86M (segun nomenclatura `60M-E51M-A86M-N20B`; desglose exacto no disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | 8K (entrenamiento con contexto fijo de 8K; YaRN implementado para extension) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Orbax OCDBT (JAX/Flax); `model.safetensors` en el repositorio de inferencia hermano |

## Arquitectura y entrenamiento
Loom-YAM v4 integra varias lineas de investigacion recientes en un unico decodificador. La atencion Loom (LoomFormer) se combina con bloques Mamba-3 de estado espacial (SSD exponencial-trapezoidal, RoPE de estado complejo y MIMO). La cache KV se reduce con YOCO Coda y Cross-Layer Attention, agrupando cabeceras KV entre capas, y se suman embeddings de valor por capa, atencion exclusiva XSA unilatera con ReLU, memoria condicional Engram mediante tablas de lookup N-grama, residuales en sandwich con escalado por profundidad y vocabularios de entrada y salida desacoplados (`V_out = 8.192`, con la tabla PLE de Engram tomada del donante Qwen4-35B-A3B). El contexto se gestiona con YaRN (`mscale`).

Los datos de entrenamiento proceden de cinco fuentes publicas: `HuggingFaceFW/finepdfs_edu_100BT-shuffled`, `karpathy/climbmix-400b-shuffle`, `common-pile/stackv2_edu_filtered`, `HuggingFaceTB/finemath` y `common-pile/project_gutenberg_filtered`. El repositorio contiene tres ejecuciones: la principal (`v4_ablation_8k_k3_post_loop`, `kv_write_point="post_loop"`), un control de ablacion con paridad de parametros y FLOPs (`kv_write_point="pre_attn"`) y una verificacion de 3 pasos en TPU v6e-1. Cada ejecucion completa 4.600 pasos (1.206B tokens) con checkpoint en `step_004600` y traza `metrics.jsonl`. No se indica en la informacion disponible si hubo RLHF, DPO o fine-tuning de instrucciones.

## Capacidades
- Modelo base de lenguaje: generacion de texto autoregresiva en ingles; no se documentan modos de chat ni de razonamiento.
- Reiduccion de cache KV por diseno (YOCO Coda + CLA), lo que favorece la inferencia con contextos largos a coste reducido de memoria.
- Extension de contexto prevista mediante YaRN (`mscale`), aunque solo se reportan evaluaciones a 8K.
- Memoria condicional Engram: tablas de lookup N-grama para inyectar conocimiento disperso sin aumentar los FLOPs del cuerpo.
- Vocabularios de entrada y salida desacoplados (hasta 8.192 clases en la salida).
- No se documentan capacidades de vision, audio, tool calling ni uso como agente.

## Casos de uso
- Investigacion en arquitecturas hibridas: servir como referencia reproducible para comparar atencion Loom + Mamba-3 + YOCO/CLA frente a transformers convencionales de tamano similar.
- Estudios de ablacion sobre puntos de escritura de KV (`pre_attn` vs. `post_loop`): el repositorio incluye ambos brazos con paridad de parametros y FLOPs, util para analizar el impacto en la funcion de perdida (-11,95 mnats a favor de `post_loop`, 19/19 victorias en evaluacion).
- Analisis de filtraje de datos educativos: los cinco datasets usados (FinePDFs edu, Stack v2 edu, FineMath, ClimbMix, Gutenberg) permiten estudiar composicion de corpus y su efecto en un modelo de 86M.
- Prototipado de memoria condicional tipo Engram: el desacoplamiento de tablas PLE permite experimentos con vocabularios e introduccion de conocimiento por lookup.
- Evaluacion de calidad lingüistica en ingles a baja escala: 86M parametros y 8K de contexto encajan en entornos académicos y permiten reentrenamientos con presupuesto reducido.
- Reproduccion de checkpoints en JAX: los formatos Orbax OCDBT con `metrics.jsonl` son utiles para depuracion de entrenamientos en TPU (v6e-1, v5e-8) y análisis de curvas de perdida por paso.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K ni similares) en la informacion disponible. Lo unico reportado son metricas de perdida en validacion con contexto fijo de 8K:

| Metrica | post_loop | pre_attn (control) | Diferencia |
|---|---|---|---|
| val_loss @ 8K (step 4.600) | 2,22101 | 2,23296 | -11,95 mnats |
| Comparativa interna | — | — | 19/19 victorias en evaluacion |
| Diferencia a step 3.000 (mismo flujo) | — | — | -8,17 mnats |

## Requisitos de hardware
- VRAM estimada para inferencia: inferior a 1 GB en cuantizacion de 4-8 bits y en el entorno de 0,4-0,7 GB en fp16/bf16 para un modelo de 86M parametros (cifra orientativa, no confirmada en la model card).
- Entrenamiento: ejecutado en TPU v6e-1 y TPU v5e-8 con JAX/Flax; los checkpoints Orbax requieren el entorno JAX/Flax del proyecto.
- Consumer GPU: cabe con holgura en cualquier GPU moderna (RTX 3060/4060 en adelante) si se usa el repositorio `safetensors`.
- Despliegue: no hay soporte directo de vLLM, llama.cpp u Ollama para los checkpoints Orbax; el autor indica usar el repositorio PyTorch independiente para CPU/CUDA/MPS.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Licencia | Formato y disponibilidad |
|---|---|---|---|---|
| Loom-YAM v4 (este repositorio) | 86M aprox. | 8K | Apache 2.0 | Orbax/JAX; PyTorch en repositorio hermano |
| Chunkwise-Recurrent-Transformer-76M | 76M (E68M-A103M) | no disponible | no disponible | HF, del mismo autor |
| Qwen4-35B-A3B (donante, solo embeddings/PLE) | 35B (A3B) | no disponible | no disponible | HF |
| Quark-150M-128K-Base | 150M | 128K | no disponible | HF (referencia citada, no comparativa directa) |

La comparativa de rendimiento entre estas alternativas no esta disponible en la model card.

## Limitaciones y advertencias
- Son checkpoints de entrenamiento en Orbax, no pesos listos para inferencia; el pipeline de HF es "no disponible".
- Solo validado en ingles; no se documenta cobertura multilingue.
- Contexto de entrenamiento y evaluacion limitado a 8K; YaRN esta implementado pero no hay resultados fuera de esa ventana.
- Alto riesgo de alucinacion esperable en un modelo base de 86M con 1,2B tokens y sin fine-tuning de instrucciones.
- El repositorio principal tiene 0 descargas y 0 likes, y la documentacion procede de un autor individual; no hay evaluaciones independientes.
- Las metricas reportadas son de perdida de validacion; no hay benchmarks de tareas (razonamiento, codigo, matematicas).
- La licencia Apache 2.0 permite uso comercial, pero el alcance real de los componentes derivados de terceros (donante Qwen4-35B-A3B, tablas Engram) depende de las condiciones de esos modelos.

## Enlaces
- Repositorio principal: https://huggingface.co/YichengXia/loom-yam-v4-tpu-v6e
- Repositorio PyTorch independiente: https://huggingface.co/YichengXia/Loom-YAM-v4-60M-E51M-A86M-N20B
- Dataset donante Engram: https://huggingface.co/datasets/YichengXia/qwen4-donor-8k
- Dataset de entrenamiento: https://huggingface.co/datasets/YichengXia/loom-yam-v4-data
- GitHub (JAX/TPU v1-v4 y runtime): https://github.com/xiayicheng3-code/Yet_Another_Model
- GitHub (PyTorch/CUDA + Triton): https://github.com/xiayicheng3-code/Chunkwise_Recurrent_Transformer
- GitHub (Splice Series 2.8B TPA-KV Surgery): https://github.com/xiayicheng3-code/LoomPythia-2.8B-Splice
- Modelo hermano: https://huggingface.co/YichengXia/Chunkwise-Recurrent-Transformer-76M-E68M-A103M-N20B
- Modelo donante Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B (y version FP8)
- Referencia Quark-150M: https://huggingface.co/empero-ai/Quark-150M-128K-Base
- Referencia Modded-NanoGPT: https://github.com/KellerJordan/modded-nanogpt
- Papers citados: arXiv:2611.30634 (Loom Attention), 2603.15569 (Mamba-3), 2405.05254 (YOCO), 2405.12981 (CLA), 2410.17897 (Value Residual), 2309.00071 (YaRN), 2603.09078 (XSA), 2601.07372 (Engram), 2501.16975 (Over-Tokenized Transformer) y otros listados en los tags del repositorio.
