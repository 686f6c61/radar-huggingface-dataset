# Spagyria/Nemotron-3.5-Lightning-30B-A3B-8GB-HEALED

## Resumen

Nemotron-3.5-Lightning-30B-A3B-8GB-HEALED es una cuantización de 8 bits del modelo base `nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16`, publicada por el usuario Spagyria. El checkpoint comprime un backbone híbrido de espacio de estados y expertos dispersos (Mamba-2, atención GQA y MoE con activación ReLU²) desde los aproximadamente 65,83 GB en BF16 hasta un payload activo de 7,986 GB, lo que permite mantener el modelo íntegramente en memoria VRAM en una única GPU doméstica de 16 GB. Según el autor, el proceso se basa en dos componentes propios denominados "The Process — Part B" (compresión geométrica en retículo E8) y "The Process — Part A" (reparación no punitiva del drift post-cuantización).

El modelo resuelve un cuello de botella concreto en la inferencia de arquitecturas híbridas MoE: la cuantización escalar uniforme a 4 bits (como NVFP4, de 17,5 GB) supera la VRAM de las GPUs consumer y fractura los estados recurrentes de Mamba-2 y los expertos dispersos. Según la model card, esta versión mantiene paridad con el modelo BF16 en HumanEval+ (31/32, 96,88 %) con una carga en VRAM de 8,375 GB y un arranque en frío de 3,35 segundos en una GPU Turing T4 de 14,56 GiB.

Es relevante ahora porque demuestra que es posible llevar un razonamiento de nivel de base de 30B parámetros a hardware de gama media sin degradar el rendimiento en código. La disponibilidad es muy limitada: solo soporta inglés, la licencia es propia y restrictiva, y el repositorio no acumula descargas ni valoraciones en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Nemotron-H: Mamba-2, MoE y atención GQA |
| Parametros totales | 32,91B (según la model card); metadatos del Hub: 7.193.012.672 |
| Parametros activos | A3B (expertos activos según el nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (etiqueta `8-bit`; empaquetado geométrico "gentle-healed") |
| Idiomas soportados | inglés (`en`) |
| Licencia | `openmdw-1.1-with-the-process-scale-v3.4-traveling-runtime` (licencia propia derivada, con tiers) |
| Formato de pesos | safetensors |

Composición concreta del backbone según la model card: 23 bloques Mamba-2 de escaneo selectivo, 23 bloques MoE core (más 1 bloque MTP) con 128 expertos enrutados y 1 compartido, y 6 bloques de atención GQA NoPE 16:1 (más 1 bloque MTP).

## Arquitectura y entrenamiento

El modelo es una cuantización post-entrenamiento de una arquitectura híbrida de NVIDIA, no un modelo entrenado desde cero por Spagyria. El backbone original combina bloques Mamba-2 de espacio de estados con bloques de atención agrupada (GQA) y bloques MoE con activación ReLU², en una disposición que alterna capas recurrentes, atencionales y de mezcla de expertos. Los parámetros totales del modelo base son de 32,91B, mientras que los metadatos del repositorio cuantizado declaran 7,193,012,672 parámetros almacenados, reflejo directo de la compresión a 8 bits.

El entrenamiento del modelo original, la composición del dataset y el uso de RLHF o DPO no están documentados en la información disponible. Lo que sí detalla la model card son los procedimientos de compresión y reparación propietarios: Part B asigna geometría de representación "órgano por órgano" usando un retículo E8 de 8 dimensiones, y Part A aplica un "gentle healing" para corregir el drift introducido tras la compresión. La model card afirma que esta aproximación no degrada los estados recurrentes de Mamba-2 ni los expertos dispersos, a diferencia de la cuantización escalar uniforme, y menciona mejoras en calibración (menor ECE) y en resiliencia antiacomodante, aunque los datos completos de esos experimentos quedan truncados en la información disponible.

## Capacidades

- Generación de texto en inglés con soporte de conversaciones multi-turno.
- Razonamiento paso a paso: la model card declara un modo con etiquetas think habilitado para evaluación en MMLU y GSM8K.
- Generación de código: humanEval y MBPP con rendimiento declarado muy alto, según la propia evaluación del autor.
- Matemáticas: resolución de problemas aritméticos y de razonamiento numérico (GSM8K).
- Razonamiento general de conocimiento (MMLU).
- Según las etiquetas del repositorio, el modelo está orientado a tareas de código, matemáticas y razonamiento.
- Soporte de tool calling, function calling o agentes: no disponible en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponible.

## Casos de uso

- Despliegue en una GPU doméstica de 16 GB: la carga activa ocupa 7,986 GB y deja margen para un KV cache reducido, lo que permite servir el modelo en tarjetas como RTX 4060 Ti, RTX 4070 o Tesla T4 en lugar de requerir hardware de centro de datos.
- Asistente de código en un IDE local: los 96,88 % de pass@1 en HumanEval y 81,25 % en MBPP indican que puede generar funciones y tests con calidad competitiva sin enviar el código a una API externa.
- Evaluación académica de técnicas de cuantización: al publicar resultados emparejados con el base BF16 en el mismo presupuesto de 448 tokens, el checkpoint sirve como punto de referencia para comparar aproximaciones de compresión de arquitecturas híbridas MoE.
- Inferencia de bajo coste en microservicios: con arranque en 3,35 s y 8,4 GB residentes, encaja en despliegues con escalado a cero y presupuestos de VRAM ajustados.
- Prototipado de agentes de resolución matemática en el borde: con un modo de razonamiento explícito y 75 % en GSM8K, puede integrarse en flujos de resolución de problemas de cliente ligeros.
- Investigación sobre memoria de expertos dispersos: el empaquetado de 128 expertos enrutados en 8 bits permite estudiar en local el enrutamiento de un MoE de 30B sin acceso a nodos multigpu.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados independientemente):

| Benchmark | Métrica | Valor |
|---|---|---|
| HumanEval+ (80× aserciones EvalPlus, emparejado a 448 tokens) | pass@1 | 96,88 % (31/32) |
| HumanEval (emparejado a 448 tokens) | pass@1 | 96,88 % (31/32) |
| MBPP Sanitized (0-shot, emparejado a 448 tokens) | pass@1 | 81,25 % (26/32) |
| MMLU-64 (modo think, emparejado a 448 tokens) | accuracy | 76,56 % |
| GSM8K-32 (modo think, emparejado a 448 tokens) | accuracy | 75,00 % |

La model card indica paridad exacta con el base BF16 en HumanEval+ (31/32 frente a 31/32) y diferencias de un solo ítem en HumanEval (31/32 frente a 32/32) y MBPP (26/32 frente a 27/32), siempre con el mismo presupuesto de decodificación de 448 tokens.

## Requisitos de hardware

- VRAM activa en inferencia: 8,375 GB residentes tras un arranque en frío de 3,35 segundos; 9,41–11,16 GB en el pico de decodificación, según la model card.
- GPU recomendadas: cualquier GPU con al menos 12–16 GB. El autor valida una NVIDIA T4 (14,56 GiB), lo que la sitúa como opción funcional; también encaja en RTX 4060 Ti 16 GB, RTX 4070 Ti, RTX 5090, L4, A10G o A100/H100 si se prioriza rendimiento.
- GPUs consumer: sí cabe en tarjetas de 16 GB. No queda garantizado en tarjetas de 8 GB por el pico de decodificación.
- Opciones de despliegue: el repositorio usa `safetensors`, por lo que la carga estándar sería vía Hugging Face Transformers, vLLM o TGI siempre que soporten la arquitectura `nemotron_h`. No se documenta soporte de llama.cpp ni Ollama.
- Latencia y throughput: no disponible. Solo se documentan los tiempos de arranque (3,35 s) y los picos de VRAM.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-3.5-Lightning-30B-A3B-8GB-HEALED (este) | 32,91B totales / A3B activos | no disponible | HumanEval+ 96,88 %, MMLU 76,56 %, GSM8K 75 % | Propia (`openmdw-1.1-with-the-process-...-traveling-runtime`) | Repositorio en HF, 0 descargas |
| NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 | 32,91B | no disponible | Referencia declarada: HumanEval+ 31/32, HumanEval 32/32, MBPP 27/32 | OpenMDW-1.1 | Público en HF |
| NVFP4 (versión 4-bit de referencia citada) | no disponible | no disponible | no disponible | no disponible | Requiere Blackwell; 17,5 GB |
| Otras alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia propietaria y restrictiva: `openmdw-1.1-with-the-process-scale-v3.4-traveling-runtime` no es una licencia permisiva estándar. Antes de uso comercial hay que revisar el `LICENSE_NOTICE.md`, el tier gratuito (≤500 GB o ≤250 H100 por los metadatos del proyecto) y los patentes declarados (NO 20261750).
- Solo inglés: la model card declara únicamente `en`; cualquier uso en otros idiomas requiere cuantizar y evaluar de nuevo, con riesgo de degradación.
- Resultados no verificados: los benchmarks proceden del `model-index` del propio autor (`verified: false`) y están emparejados a un presupuesto fijo de 448 tokens, no a las condiciones estándar de cada evaluación.
- Riesgo de alucinación: no se documenta ningún estudio de alucinación ni tasas de error en dominios abiertos; las métricas se limitan a código, matemáticas y conocimiento multidisciplinar.
- Riesgo de deriva post-cuantización: aunque el autor afirma paridad y mejor calibración, no se documentan resultados completos de MMLU y GSM8K contra el base BF16 en la información disponible.
- Longitud de contexto no especificada: no hay dato en la información proporcionada, por lo que no se recomienda diseñar flujos que dependan de ventanas largas sin comprobarlo en el config del modelo.
- Metadatos inconsistentes: los parámetros declarados en el Hub (7.193.012.672) reflejan el almacenamiento comprimido y no el tamaño real del modelo (32,91B), lo que complica la planificación de memoria y el dimensionamiento de sistemas.
- Sin tracción en la comunidad: 0 descargas y 0 likes; no hay evidencia de uso en producción ni validación externa.
- Vocabulario propio del autor ("The Process", "gentle-healed", "healed") sin descripción reproducible en la información disponible, lo que dificulta auditar la técnica.
- Reproducción limitada: no se documentan scripts de generación, configuraciones de decodificación ni semillas para replicar los resultados de HumanEval o MBPP.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Spagyria/Nemotron-3.5-Lightning-30B-A3B-8GB-HEALED
- Repositorio del modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- GitHub — The Process Part B (compresión E8): https://github.com/Spagyria-space/the-process-part-b
- GitHub — The Process Part A (gentle healing, Apache-2.0): https://github.com/Spagyria-space/the-process-part-a
- Paper Part A (PDF): https://github.com/Spagyria-space/the-process-part-a/blob/main/paper/The_Process_Part_A_Reversing_Punitive_Training_Damage.pdf
- Licencia (tier gratuito): https://github.com/Spagyria-space/the-process-part-b/blob/main/LICENSE_3TIER_THE_PROCESS.md
- Patentes (NO 20261750): https://github.com/Spagyria-space/the-process-part-b/blob/main/PATENTS.md
- Aviso de licencia: https://huggingface.co/Spagyria/Nemotron-3.5-Lightning-30B-A3B-8GB-HEALED/blob/main/LICENSE_NOTICE.md
