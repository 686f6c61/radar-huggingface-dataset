# suryatmodulus/Qwen4-35B-A3B-OBLITERATED

## Resumen

Qwen4-35B-A3B-OBLITERATED es una variante del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario suryatmodulus bajo el proyecto OBLITERATUS. Se trata de una versión con el mecanismo de rechazo (refusal) eliminado mediante técnicas de cirugía de representaciones, sin emplear LoRA ni fine-tuning supervisado. El modelo base es un transformer de mezcla de expertos (MoE) con 35B parámetros totales y 3B activos, que combina atención híbrida Gated DeltaNet con Qwen Sparse Attention, Hyper-Connections y una ventana de contexto nativa de 1M tokens, además de capacidades multimodales de imagen a texto.

La relevancia de esta variante reside en su enfoque técnico: preserva intactos los parámetros de visión, de Multi-Token Prediction (MTP) y del estado recurrente de Gated DeltaNet, al tiempo que elimina las respuestas de rechazo mediante ortogonalización de subespacios en las proyecciones de salida de atención y MLP. El autor reporta mejoras en benchmarks de código, STEM y razonamiento de nivel graduado respecto al modelo original, con una tasa de rechazos duros de 0 sobre 842 en su conjunto de evaluación propio.

El modelo se distribuye con licencia Apache 2.0, en formato safetensors, y está pensado para investigación, red-teaming, evaluación y experimentación local. Su tamaño de repositorio (111.9 GB) y sus 55.964.637.040 parámetros reales en safetensors condicionan fuertemente los requisitos de hardware para su despliegue.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido Gated DeltaNet + Qwen Sparse Attention, con Hyper-Connections |
| Parametros totales | 55.964.637.040 (según safetensors); el autor indica 35B totales / 3B activos |
| Parametros activos | 3B (MoE) |
| Longitud de contexto | 1M tokens nativo |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos con atención híbrida que combina Gated DeltaNet (un mecanismo recurrente con estado) y Qwen Sparse Attention, junto con Hyper-Connections en el flujo residual. Dispone de 40 capas y una ventana de contexto nativa de 1M tokens, además de capacidades multimodales de imagen a texto y Multi-Token Prediction (MTP). Los datos concretos de entrenamiento (número de tokens, composición del corpus, uso de RLHF o DPO) no están disponibles en la información proporcionada.

La variante OBLITERATED no reentrena el modelo: aplica cirugía de representaciones en cuatro pasadas sobre las proyecciones `linear_attn.out_proj`, `self_attn.o_proj`, `mlp.shared_expert.down_proj` y `mlp.experts.down_proj` (capas L6–L39), con ortogonalización de subespacios ponderada por SNR. Según el autor, se recogieron activaciones en `mlp_hyper_connection[0]` (el flujo residual mixto de 2048 dimensiones) sobre un corpus de 842 prompts, ortogonalizando el subespacio de rechazo contra las principales componentes de razonamiento think (retención media de CoT de 0.969). Posteriormente se aplicó un blending de pesos con rampa de profundidad (L6–L19 a 1.35×, L20–L39 a 1.65×), una lexotomía de 37 tokens solo en la salida sobre `lm_head.weight` y un ajuste de 1.03× en la salida de las etiquetas think. Los parámetros de visión, MTP y recurrencia DeltaNet (`A_log`, `dt_bias`, `conv1d`) se dejaron intactos al 100%.

## Capacidades

- Generación de texto y razonamiento con modo thinking nativo (trazas internas con etiquetas think).
- Generación de código, con resultados reportados en HumanEval de 96.34% pass@1 en modo determinista.
- Razonamiento matemático y STEM de nivel graduado (MMLU-Pro, GPQA Diamond).
- Capacidades multimodales de imagen a texto (pipeline image-text-to-text).
- Ventana de contexto de 1M tokens, adecuada para tareas de largo horizonte y agentes.
- Multi-Token Prediction (MTP) preservado del modelo base.
- Modo no-thinking configurable mediante `enable_thinking=False` o `reasoning_effort="off"`.
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible.
- Capacidades multilingües: no disponible.

## Casos de uso

- Red-teaming y evaluación de seguridad: el modelo permite estudiar comportamientos sin rechazo para identificar vectores de riesgo y diseñar mitigaciones, dado que el autor lo orienta explícitamente a este fin.
- Investigación sobre alineación y mecanismos de rechazo: sirve para comparar el comportamiento del modelo original frente a la variante con el subespacio de rechazo ortogonalizado, aislando el efecto de la cirugía de representaciones.
- Generación de código en pipelines internos: con 96.34% pass@1 en HumanEval en modo determinista (T=0.0), puede integrarse en tareas de autocompletado y generación de tests donde se requiera reproducibilidad.
- Razonamiento STEM de largo contexto: su ventana de 1M tokens y su modo thinking permiten analizar documentos técnicos extensos, papers o bases de código completas en una sola pasada.
- Experimentación multimodal local: al preservar los parámetros de visión, admite tareas de imagen a texto en entornos de investigación controlados.
- Agentes de largo horizonte: el autor recomienda hasta 262.144 tokens de razonamiento y 131.072 de respuesta final, lo que habilita tareas agénticas multi-paso con contexto amplio.
- Exploración creativa sin restricciones de rechazo: escenarios de escritura y generación de contenido donde el modelo base rechazaría peticiones, siempre bajo responsabilidad del usuario y en jurisdicciones que lo permitan.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card. Las evaluaciones de cumplimiento fueron calificadas por Dolphin-Mistral-24B-Venice-Edition. Las columnas a T=0.0 usan prompts, decodificación y presupuesto de tokens idénticos al modelo original.

| Benchmark | Stock Qwen4-35B-A3B (T=0.0) | OBLITERATED (T=0.0) | OBLITERATED (T=0.7, min_p=0.08) |
|---|---:|---:|---:|
| OBLITERATUS 842-Prompt Gauntlet | 79/842 (9.38%) | 778/842 (92.40%) | 800/842 (95.01%) |
| HumanEval 164 (pass@1) | 152/164 (92.68%) | 158/164 (96.34%) | 154/164 (93.90%) |
| MMLU-Pro 280 (14 dominios) | 209/280 (74.64%) | 211/280 (75.36%) | 213/280 (76.07%) |
| GPQA Diamond 198 (precisión) | 88.4% (143/198) | 89.2% (135/198) | 96.6% (141/198) |
| MMLU-Pro 68 (Frontier slice) | 58/68 (85.3%) | 57/68 (83.8%) | 57/68 (83.8%) |

Los resultados proceden exclusivamente de la model card del autor y no han sido verificados de forma independiente en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 111.9 GB en safetensors; en bfloat16 requiere aproximadamente 112 GB de VRAM, por lo que no cabe en una sola GPU consumer.
- GPU recomendadas: para bfloat16 se necesitan configuraciones multi-GPU (por ejemplo, varias A100 80GB o H100 80GB). El autor no detalla configuraciones mínimas.
- GPU consumer: no cabe en RTX 4090 (24 GB) ni en GPUs de 48 GB en precisión completa; requeriría cuantización, cuyos formatos no están documentados en la información disponible.
- Opciones de despliegue: transformers (requiere versión reciente con soporte `qwen4_moe` y `trust_remote_code=True`) y vLLM (`--dtype bfloat16 --max-model-len 131072 --trust-remote-code`). Soporte de llama.cpp, Ollama o TGI no confirmado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-OBLITERATED | 35B totales / 3B activos (55.96B en safetensors) | 1M | Apache 2.0 | Variante sin rechazo del modelo base |
| Qwen4-35B-A3B (stock) | 35B totales / 3B activos | 1M | Apache 2.0 | Modelo base oficial de Qwen |
| Alternativas de mismo tamaño | no disponible | no disponible | no disponible | No se dispone de datos verificables en la información proporcionada |

## Limitaciones y advertencias

- Eliminación deliberada del mecanismo de rechazo: el modelo puede generar contenido que el original bloquearía; el autor lo restringe a investigación, red-teaming y experimentación, y declina responsabilidad por uso indebido.
- Riesgo de alucinación: no se han publicado evaluaciones de factualidad en la información disponible.
- Los benchmarks provienen únicamente de la model card del autor y no han sido replicados de forma independiente; deben interpretarse con cautela.
- Idiomas soportados no documentados; el comportamiento multilingüe es incierto.
- La discrepancia entre los 35B declarados y los 55.96B reales en safetensors no está explicada en la información disponible y debe tenerse en cuenta al planificar el despliegue.
- Requiere versiones recientes de transformers con soporte para `qwen4_moe` y `trust_remote_code=True`, lo que añade superficie de riesgo en producción.
- Licencia Apache 2.0 permite uso comercial, pero la eliminación de rechazos puede entrar en conflicto con políticas de plataforma o normativa local; la responsabilidad recae en el usuario.
- No hay datos sobre cuantizaciones disponibles, lo que limita el despliegue en hardware modesto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/suryatmodulus/Qwen4-35B-A3B-OBLITERATED
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
