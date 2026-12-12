# rezraf/Qwen4-35B-A3B-Cyber

## Resumen

Qwen4-35B-A3B-Cyber es un ajuste fino (fine-tune) de dominio especializado en ciberseguridad defensiva, desarrollo seguro de software, remediación de CVE/CWE, ingeniería de detección Blue Team (YARA/Sigma), ingeniería inversa y uso nativo de herramientas, construido sobre `AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF` (base Apache 2.0 derivada de `Qwen/Qwen4-35B-A3B`). Lo desarrolla el usuario de Hugging Face `rezraf` y se distribuye con licencia MIT. La release v2 se presenta como un reentrenamiento limpio desde pesos BF16 del upstream, orientado a eliminar los bucles degenerados de repetición observados en la v1 bajo salidas ruidosas de herramientas.

El modelo es un Mixture-of-Experts (MoE) multimodal con arquitectura híbrida: 30 capas recurrentes Gated DeltaNet (`linear_attn`) más capas de atención completa QSA, torre de visión y predicción multi-token (MTP). El checkpoint en safetensors declara 56.823.261.843 parámetros totales, aunque la nomenclatura comercial lo etiqueta como "35B-A3B" (35B totales, 3B activos según el nombre; el dato de parámetros activos no está confirmado en la información disponible). El repositorio ocupa 206,4 GB e incluye pesos BF16 fusionados, un pack cuantizado NVFP4 GPTQ calibrado en FP32 IEEE para GPUs Blackwell consumer, LoRA soup, un drafter especulativo DFlash 2 y evaluaciones reproducibles.

Su relevancia actual radica en que combina especialización vertical en seguridad con un empaquetado de despliegue muy agresivo: el pack NVFP4 (`32,023 GiB`) está pensado para caber en una RTX 5060 Ti de 16 GB (`sm_120`) sin footprint extra de VRAM, con decodificación especulativa integrada y una tasa de aceptación declarada del 62-71 %.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE híbrida transformer con 30 capas recurrentes Gated DeltaNet (`linear_attn`) + atención completa QSA, torre de visión y MTP |
| Parámetros totales | 56.823.261.843 (según safetensors); etiquetado comercial "35B-A3B" |
| Parámetros activos | no disponible (el nombre sugiere ~3B activos, sin confirmación en la información) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | BF16, NVFP4 GPTQ (calibrado IEEE-FP32, sin TF32), int8 en proyecciones densas/head, FP8 en hyper-connections, IQ4_NL en tabla PLE de 20B; tags mencionan también GPTQ genérico |
| Idiomas soportados | en, ru |
| Licencia | MIT (base upstream Apache 2.0) |
| Formato de pesos | safetensors (BF16 fusionado), pack propietario `.basalt` (NVFP4), GGUF en el modelo base |

## Arquitectura y entrenamiento

El modelo parte de una arquitectura MoE híbrida de Qwen4: 30 capas recurrentes Gated DeltaNet (`linear_attn`) que gestionan el estado de contexto largo de forma recurrente, combinadas con capas de atención completa QSA. Incluye torre de visión (pipeline `image-text-to-text`), predicción multi-token (MTP) y un cabezal de hyper-connections en FP8 dentro del pack cuantizado. El ajuste se realizó mediante LoRA restringido estrictamente a las 160 proyecciones no recurrentes (10 proyecciones QSA `self_attn.(q|k|v|o)_proj` de atención completa y 40 proyecciones `mlp.shared_expert.(gate|up|down)_proj`), manteniendo las 30 capas recurrentes Gated DeltaNet completamente congeladas al 100 % para preservar la dinámica de estado de contexto largo de Qwen4 y evitar los bucles de repetición de la v1.

El entrenamiento combina datasets de razonamiento de código y matemáticas (`nvidia/OpenCodeReasoning`, `open-r1/OpenR1-Math-220k`), function calling (`Archangel-system/glaive-function-calling-v2-openai-native`), conversación general (`HuggingFaceTB/smoltalk`) y conocimiento de seguridad (`secbench-hf/SecBench`), con técnicas de GRPO y RLVR (reinforcement learning con recompensas verificables) y una "LoRA soup" para la fusión final. La cuantización NVFP4 se calibró con 1.200 conversaciones en FP32 IEEE exacto (sin TF32) sobre 10.234 de 10.240 expertos enrutados (99,94 %), e incorpora un drafter especulativo DFlash 2 embebido en el propio pack.

## Capacidades

- Generación de texto, razonamiento, código, matemáticas y análisis multimodal imagen-texto.
- Conocimiento especializado en ciberseguridad: AppSec, gestión de seguridad, cloud security, control de identidad y acceso, CVE/CWE.
- Generación de reglas de detección Blue Team: YARA y Sigma, con validación de compilación y de verdaderos positivos/falsos positivos.
- Generación de código Python ejecutable para AppSec e ingeniería inversa, verificado mediante harnesses de aserciones.
- Tool calling / function calling nativo del protocolo Qwen4.
- Razonamiento agéntico multi-paso con `reasoning_effort` configurable (incluido modo "off" para respuestas directas).
- Capacidades multilingües en inglés y ruso (incluida respuesta a incidentes Blue Team en ruso).
- Modo de pensamiento con etiquetas think (según el protocolo nativo Qwen4).
- Decodificación especulativa integrada mediante DFlash 2 (block drafter embebido).

## Casos de uso

- Auditoría de código seguro en CI/CD: el modelo genera parches y detecta vulnerabilidades CWE en Python con un pass@1 de ejecución del 83,3 % sobre harnesses de aserciones, lo que permite integrarlo como revisor automatizado en pipelines de pull requests.
- Ingeniería de detección Blue Team: redacción y validación de reglas YARA y Sigma que compilan y discriminan correctamente verdaderos positivos de falsos positivos (100 % en la suite de 4 harnesses `yara-python`), apto para equipos SOC que necesitan generar firmas de forma masiva.
- Triaje y remediación de CVE: con razonamiento multi-paso y tool calling nativo, el modelo puede encadenar búsquedas web ruidosas, síntesis de CVE y propuesta de mitigaciones sin caer en bucles de repetición (0/12 en los tests de anti-loop con salidas de herramientas ruidosas).
- Respuesta a incidentes en ruso: soporte nativo de ruso para informes de IR y análisis de Blue Team, útil en equipos de seguridad de Europa del Este o multinacionales con operaciones en esa región.
- Análisis de imágenes en contexto de seguridad: al ser un modelo image-text-to-text, puede interpretar capturas de paneles, diagramas de red o resultados de escaneos y razonar sobre ellos.
- Asistente de ingeniería inversa: generación de scripts de análisis y explicación de binarios o artefactos sospechosos, apoyándose en el conocimiento de AppSec y en la ejecución verificada de código.
- Despliegue en estación de trabajo con GPU consumer: el pack NVFP4 de 32 GiB está diseñado para caber en una RTX 5060 Ti de 16 GB (`sm_120`) con decodificación especulativa DFlash 2, lo que habilita un asistente de seguridad local sin depender de la nube.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente):

| Tarea | Dataset / suite | Métrica | Resultado |
|---|---|---|---|
| Conocimiento de ciberseguridad | SecBench EN (200 MCQs estrictamente held-out, protocolo nativo Qwen4) | Accuracy (log-prob exacta) | 80,5 % |
| Generación de código AppSec e ingeniería inversa | Suite Python verificable (12 harnesses de aserciones) | pass@1 de ejecución (greedy) | 83,3 % (10/12) |
| Generación de reglas YARA Blue Team | Suite verificable (4 harnesses `yara-python` TP/FP) | pass@1 compilación + TP/FP (greedy) | 100 % (4/4) |

Desglose adicional declarado en la model card sobre SecBench EN: 100 % (7/7) en Application Security, 88,9 % (16/18) en Security Management, 84,6 % (33/39) en Cloud Security y 82,5 % (33/40) en Identity & Access Control. El autor indica una mejora de +9,5 % sobre la base BF16 nativa (142/200 → 161/200) y de +8,3 % en la suite de AppSec ejecutable (9/12 → 10/12). También reporta 0/12 bucles de repetición en pruebas de estrés agénticas anti-loop, con `max_8gram ≤ 2`, `max_line_rep ≤ 2` y `consec_loop = False`.

En rendimiento de inferencia, el autor declara una aceptación de DFlash 2 del 62-71 % (`dl=2.1-3.1`) y hasta 597 tok/s en una RTX PRO 6000 con `basalt v0.7.2` (`sm_120`).

## Requisitos de hardware

- Pesos BF16: el repositorio completo ocupa 206,4 GB; la inferencia en BF16 requiere aproximadamente 114 GB solo para pesos (56,8B parámetros × 2 bytes), por lo que necesita múltiples GPU de 80 GB o una H100/H200 de gran capacidad.
- Pack NVFP4 Basalt: 32,023 GiB, diseñado para caber en una RTX 5060 Ti de 16 GB (`sm_120`, arquitectura Blackwell) con `basalt v0.7.2`; requiere soporte NVFP4, es decir, GPUs Blackwell (RTX 50xx, RTX PRO 6000, B200).
- GPUs recomendadas: RTX 5060 Ti 16 GB (objetivo del pack NVFP4), RTX PRO 6000 (hasta 597 tok/s declarados con DFlash 2), A100/H100 para BF16 con vLLM/SGLang.
- Opciones de despliegue: `basalt` v0.7.2 para el pack NVFP4, vLLM, SGLang y Transformers para BF16; el modelo base upstream está disponible también en GGUF (llama.cpp/Ollama), aunque el pack especializado se distribuye en formato `.basalt`.
- Latencia y throughput: no disponibles de forma general; el único dato declarado es el pico de 597 tok/s en RTX PRO 6000 con decodificación especulativa.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Cyber | 56,8B totales (MoE) | no disponible | Ciberseguridad, AppSec, YARA, ruso | MIT | Hugging Face, pack NVFP4 |
| AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF (base) | 56,8B totales (MoE) | no disponible | General sin censura | Apache 2.0 (base) | Hugging Face, GGUF |
| Qwen/Qwen4-35B-A3B (upstream) | 56,8B totales (MoE) | no disponible | General, multimodal, tool calling | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros modelos especializados en ciberseguridad en la información proporcionada.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no han sido verificados de forma independiente (`verified: false` en el model-index); las suites de AppSec y YARA son personalizadas y de tamaño reducido (12 y 4 harnesses), por lo que la significación estadística es limitada.
- El modelo está especializado en seguridad defensiva, pero un modelo de este tipo puede generar contenido dual-use; el autor lo orienta a Blue Team, aunque no se documentan salvaguardas específicas.
- Riesgo de alucinación en la síntesis de CVE y en la atribución de vulnerabilidades, especialmente con salidas de herramientas ruidosas; el autor mitiga los bucles de repetición, no la veracidad factual.
- Idiomas limitados a inglés y ruso; no se declara soporte de castellano ni de otros idiomas.
- La longitud de contexto no está documentada en la información disponible, lo que dificulta planificar despliegues con ventanas largas.
- El pack NVFP4 requiere hardware Blackwell (`sm_120`) y el runtime `basalt` v0.7.2; no es portable a GPUs Ampere o Ada sin recurrir a los pesos BF16, que exigen mucha más VRAM.
- El modelo base upstream es una variante "uncensored", lo que puede implicar una menor alineación de seguridad en dominios ajenos a la ciberseguridad defensiva.
- La licencia MIT del fine-tune convive con la Apache 2.0 del modelo base; conviene revisar las condiciones de ambas para uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rezraf/Qwen4-35B-A3B-Cyber
- Modelo base: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo upstream original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Runtime Basalt: https://huggingface.co/jesdga95/basalt
- Dataset SecBench: https://huggingface.co/datasets/secbench-hf/SecBench
- Dataset OpenCodeReasoning: https://huggingface.co/datasets/nvidia/OpenCodeReasoning
- Dataset OpenR1-Math-220k: https://huggingface.co/datasets/open-r1/OpenR1-Math-220k
- Dataset Glaive Function Calling v2 (OpenAI native): https://huggingface.co/datasets/Archangel-system/glaive-function-calling-v2-openai-native
- Dataset SmolTalk: https://huggingface.co/datasets/HuggingFaceTB/smoltalk
- Benchmarks del autor: https://huggingface.co/rezraf/Qwen4-35B-A3B-Cyber/blob/main/eval/BENCHMARKS.md
- Licencia MIT: https://huggingface.co/rezraf/Qwen4-35B-A3B-Cyber/blob/main/LICENSE-MIT
