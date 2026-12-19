# tekneenes/CyberSec-Bilge-9B-v1

## Resumen

CyberSec-Bilge-9B-v1 es un ajuste fino (SFT) de tipo LoRA fusionado sobre el modelo base BILGEM-AI/Bilge-9B-base, desarrollado por TÜBİTAK BİLGEM y publicado por el usuario de la comunidad tekneenes. Se trata de un modelo especializado en ciberseguridad (blue team, SOC, AppSec y programación segura) con soporte bilingüe turco-inglés, construido sobre la arquitectura Qwen3ForCausalLM con 9.031.693.312 parámetros (aproximadamente 9,03B).

El problema que resuelve es la falta de modelos de código abierto con buen rendimiento en ciberseguridad en turco, un idioma con pocos recursos en este dominio. El ajuste se realizó en bfloat16 nativo (sin cuantización de 4 bits durante el entrenamiento) con LoRA de rango 128 y alpha 256 (377M parámetros entrenables), sobre 55.000 ejemplos auditados con licencias Apache-2.0 y MIT (23,32M tokens), en una única NVIDIA A100 de 80 GB.

Es relevante ahora porque demuestra que un ajuste fino de dominio bien acotado sobre un modelo base de 9B puede mejorar el rendimiento en ciberseguridad sin provocar olvido catastrófico: según los benchmarks del autor, mantiene el 92,6% en un test general de 54 preguntas frente al 85,2% de Qwen3-8B y Qwen2.5-7B-Instruct, y alcanza el 85% en un test de ciberseguridad bilingüe de 20 preguntas. No es una publicación oficial de TÜBİTAK ni está respaldado por BİLGEM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer causal decoder-only) |
| Parametros totales | 9.031.693.312 (~9,03B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | BF16 nativo; GGUF Q4_K_M (~5,15 GiB) y Q8_0 (~8,94 GiB) en repo separado |
| Idiomas soportados | turco (tr) e ingles (en) |
| Licencia | bilge-community-1.0 (licencia personalizada, https://bilge.gov.tr/license) |
| Formato de pesos | safetensors (repo de 18,1 GB), GGUF en repo aparte |

## Arquitectura y entrenamiento

El modelo es un transformer causal decoder-only de la familia Qwen3, con 9,03B parámetros, ajustado mediante LoRA (r=128, alpha=256, 377M parámetros entrenables) y posteriormente fusionado en pesos completos en bfloat16. El entrenamiento se realizó en precisión nativa bf16, sin cuantización de 4 bits, lo que según el autor evita pérdida de calidad durante el ajuste. Se ejecutó en una única NVIDIA A100 de 80 GB.

Los datos de entrenamiento suman 55.000 ejemplos auditados con licencias Apache-2.0 y MIT (23,32M tokens), procedentes de ocho conjuntos: Trendyol/Trendyol-Cybersecurity-Instruction-Tuning-Dataset, AlicanKiraz0/Cybersecurity-Dataset-Fenrir-v2.1, m-a-p/CodeFeedback-Filtered-Instruction, kd13/CodeDebug-Instruct-v2-Reasoning, cisimcik/turkish-chat-max-25k, serhatkagans/turkish-chat-sft-v4, AlicanKiraz0/Turkce-Atlas-Instruct y AlicanKiraz0/Turkish-CoT-Instruct-Dataset. La mezcla combina instrucciones de ciberseguridad, depuración de código, conversación en turco y razonamiento en cadena de pensamiento en turco.

Como detalle de configuración, el repositorio incluye un generation_config.json con repetition_penalty fijado a 1.0 y eos_token_id a 1 (`<|im_end|>`), corrección pensada para evitar repeticiones y cierres incompletos en generación. No se documenta el uso de RLHF ni DPO; el entrenamiento es SFT.

## Capacidades

- Generación de texto en turco e inglés, con especialización en terminología de ciberseguridad.
- Respuestas de blue team y SOC: análisis de incidentes, IoCs, MITRE ATT&CK, Active Directory (Kerberoasting, Golden Ticket, Pass-the-Hash), túneles DNS.
- Seguridad de aplicaciones y programación segura: OWASP Top 10 (IDOR, XSS almacenado y reflejado, SSRF en cloud, CSRF), JWT con `alg: none`, SQL y Python seguro, Argon2id y bcrypt.
- Depuración y revisión de código (el dataset incluye CodeDebug-Instruct-v2-Reasoning y CodeFeedback-Filtered-Instruction).
- Razonamiento en cadena de pensamiento en turco (dataset Turkish-CoT-Instruct-Dataset).
- Conversación multi-turno en turco (datasets turkish-chat).
- Soporte de etiquetas think heredado de la familia Qwen3 (el autor evalúa Qwen3-8B con `enable_thinking=False`; no se detalla el comportamiento del modo thinking en este ajuste).
- No se documenta soporte de tool calling, function calling ni uso de agentes en este modelo concreto (existe un modelo hermano, Agent-Bilge-9B-v1, para ese caso).
- No se documentan capacidades de visión ni audio.

## Casos de uso

- Análisis de alertas en un SOC: el modelo puede redactar explicaciones de alertas y pasos de contención en turco o inglés, aprovechando su entrenamiento en MITRE ATT&CK, Active Directory y túneles DNS para dar respuestas con terminología correcta.
- Revisión de código seguro en pipelines de desarrollo: se puede integrar como paso de revisión que detecte patrones OWASP (XSS, CSRF, SSRF, SQL inseguro) y proponga correcciones, gracias a los datasets de depuración de código incluidos en el entrenamiento.
- Formación y concienciación en ciberseguridad para equipos turcos: generación de explicaciones didácticas de vulnerabilidades y ataques en turco, un nicho con poca oferta de modelos abiertos.
- Triaje de incidentes con evidencia DFIR: el benchmark del autor cubre Linux DFIR y SUID, por lo que el modelo es adecuado para resumir hallazgos forenses y sugerir siguientes pasos.
- Asistente de hardening de configuraciones: consultas sobre Kubernetes (`privileged: true`), TLS 1.3, gestión de secretos y JWT, con respuestas orientadas a defensa.
- Generación de documentación de seguridad y runbooks: redacción de procedimientos en turco e inglés a partir de descripciones breves, aprovechando la mezcla de datos conversacionales en turco.
- Evaluación de cumplimiento y buenas prácticas: comparación de configuraciones frente a recomendaciones OWASP y buenas prácticas criptográficas (Argon2id, bcrypt).

## Benchmarks y rendimiento

El autor publica dos evaluaciones propias. No hay resultados de benchmarks estándar como MMLU, HumanEval o GSM8K en la información disponible.

Evaluación A: benchmark bilingüe de ciberseguridad con 20 preguntas (10 en turco y 10 en inglés), en bfloat16 nativo con decodificación idéntica (temperature=0.3, top_p=0.9, repetition_penalty=1.02, max_new_tokens=320).

| Puesto | Modelo | Total (20) | TR (10) | EN (10) | EOS limpio (20) |
|---|---|---|---|---|---|
| 1 | fdtn-ai/Foundation-Sec-8B-Instruct (Cisco) | 19/20 (95%) | 9/10 | 10/10 | 6/20 |
| 2 | tekneenes/CyberSec-Bilge-9B-v1 | 17/20 (85%) | 8/10 | 9/10 | 16/20 |
| 3 | BILGEM-AI/Bilge-9B-base (base sin ajuste) | 15/20 (75%) | 9/10 | 6/10 | 3/20 |
| 4 | segolilylabs/Lily-Cybersecurity-7B-v0.2 | 14/20 (70%) | 6/10 | 8/10 | 12/20 |
| 5 | tekneenes/RaceOfTech-Bilge-9B-Instruct-v1 | 13/20 (65%) | 8/10 | 5/10 | 17/20 |

Evaluación B: benchmark general de 5 dominios con 54 preguntas (repetition_penalty=1.0, decodificación greedy). La tabla de la model card está truncada en el puesto 10; se muestran los datos disponibles.

| Puesto | Modelo | Total (54) | EOS limpio | TR (12) | Código (12) | Mate y ciencias (12) | Inglés (10) | Retención (8) |
|---|---|---|---|---|---|---|---|---|
| 1 | AlperKTS/KTS-Bilge-9B-Sohbet | 52/54 (96,3%) | 54/54 | 11/12 | 12/12 | 12/12 | 9/10 | 8/8 |
| 2 | aydndglr/aydn-Bilge-9B-Instruct-TR | 52/54 (96,3%) | 48/54 | 11/12 | 11/12 | 12/12 | 10/10 | 8/8 |
| 3 | tekneenes/RaceOfTech-Bilge-9B-Instruct-v1 | 51/54 (94,4%) | 53/54 | 12/12 | 11/12 | 11/12 | 9/10 | 8/8 |
| 4 | tekneenes/CyberSec-Bilge-9B-v1 | 50/54 (92,6%) | 52/54 | 12/12 | 9/12 | 12/12 | 9/10 | 8/8 |
| 5 | OrkhonAI/Tigin-9B-Instruct | 49/54 (90,7%) | 54/54 | 11/12 | 11/12 | 11/12 | 8/10 | 8/8 |
| 6 | merterbak/Mert-Bilge-9B-Instruct-TR | 49/54 (90,7%) | 54/54 | 11/12 | 12/12 | 10/12 | 8/10 | 8/8 |
| 7 | Qwen/Qwen2.5-7B-Instruct | 46/54 (85,2%) | 44/54 | 6/12 | 12/12 | 12/12 | 10/10 | 6/8 |
| 8 | Qwen/Qwen3-8B (enable_thinking=False) | 46/54 (85,2%) | 41/54 | 7/12 | 10/12 | 11/12 | 10/10 | 8/8 |
| 9 | fdtn-ai/Foundation-Sec-8B-Instruct (Cisco) | 45/54 (83,3%) | 48/54 | 9/12 | 10/12 | 10/10 | 10/10 | 6/8 |
| 10 | BILGEM-AI/Bilge-9B-base | 44/54 (81,5%) | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

Además, el autor reporta una reducción de perplejidad en un conjunto fijo de 15.811 a 13.388 tras el ajuste. Todas estas cifras son autoevaluaciones del autor, no evaluaciones independientes.

## Requisitos de hardware

- VRAM para inferencia en BF16: aproximadamente 18 GB de pesos (repo de 18,1 GB), por lo que se necesita una GPU con 24 GB o más para cargar el modelo completo con margen para KV cache.
- VRAM en cuantización GGUF: Q4_K_M ocupa unos 5,15 GiB y Q8_0 unos 8,94 GiB, según el repo GGUF del autor.
- GPU recomendadas: A100 80 GB (usada para el entrenamiento), H100, o GPUs de consumo con 24 GB como RTX 3090/4090 para BF16; con Q4_K_M o Q8_0 puede ejecutarse en GPUs de 8-12 GB.
- Cabe en GPU de consumo: sí, en RTX 4090 (BF16, con margen ajustado) y en GPUs de 8-12 GB usando GGUF Q4_K_M.
- Opciones de despliegue: transformers, text-generation-inference (etiqueta text-generation-inference y endpoints_compatible en el Hub), llama.cpp, Ollama y LM Studio mediante los GGUF del repo tekneenes/CyberSec-Bilge-9B-v1-GGUF. vLLM no se menciona explícitamente en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Ciberseguridad (20 Q) | General (54 Q) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| CyberSec-Bilge-9B-v1 | 9,03B | no disponible | 17/20 (85%) | 50/54 (92,6%) | bilge-community-1.0 | HF (safetensors, GGUF, LoRA) |
| Foundation-Sec-8B-Instruct | 8B | no disponible | 19/20 (95%) | 45/54 (83,3%) | no disponible | HF |
| Lily-Cybersecurity-7B-v0.2 | 7B | no disponible | 14/20 (70%) | no disponible | no disponible | HF |
| Qwen3-8B | 8B | no disponible | no evaluado en la tabla | 46/54 (85,2%) | no disponible | HF |
| BILGEM-AI/Bilge-9B-base | 9,03B | no disponible | 15/20 (75%) | 44/54 (81,5%) | bilge-community-1.0 | HF |

La comparativa se basa únicamente en las evaluaciones del autor; no hay resultados independientes. Foundation-Sec-8B-Instruct supera al modelo en el test de ciberseguridad (19/20 frente a 17/20) pero queda por debajo en el test general (45/54 frente a 50/54). Las cifras de contexto de los modelos comparados no están en la información proporcionada.

## Limitaciones y advertencias

- Es un ajuste fino de la comunidad, no una publicación oficial de TÜBİTAK ni de BİLGEM; no está respaldado, certificado ni validado por ellos.
- Los benchmarks son autoevaluaciones del autor con conjuntos pequeños (20 y 54 preguntas), por lo que la fiabilidad estadística es limitada y no hay validación independiente.
- Riesgo de alucinación en detalles técnicos de ciberseguridad (CVE, configuraciones, comandos), especialmente fuera de los dominios cubiertos en el entrenamiento.
- Soporte limitado a turco e inglés; el rendimiento en otros idiomas no está documentado.
- La longitud de contexto no se especifica en la información disponible, lo que impide planificar tareas de contexto largo.
- La licencia bilge-community-1.0 es personalizada y no es una licencia open source estándar; hay que revisar https://bilge.gov.tr/license antes de cualquier uso comercial.
- El entrenamiento se hizo sobre datasets con licencias Apache-2.0 y MIT según el autor, pero no se detalla la auditoría de cada ejemplo.
- No se documenta soporte de tool calling ni de agentes; para esos casos el autor remite a un modelo hermano.
- La model card está en turco e inglés y la tabla del benchmark general está truncada en el puesto 10.
- El repositorio tiene 18,1 GB y solo 373 descargas y 2 likes en el momento de la consulta, lo que indica poca adopción y escasa validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tekneenes/CyberSec-Bilge-9B-v1
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Adaptador LoRA: https://huggingface.co/tekneenes/CyberSec-Bilge-9B-v1-LoRA
- Versiones GGUF: https://huggingface.co/tekneenes/CyberSec-Bilge-9B-v1-GGUF
- Modelo hermano general: https://huggingface.co/tekneenes/RaceOfTech-Bilge-9B-Instruct-v1
- Modelo hermano de agentes: https://huggingface.co/tekneenes/Agent-Bilge-9B-v1
- Licencia: https://bilge.gov.tr/license
- Dataset Trendyol: https://huggingface.co/datasets/Trendyol/Trendyol-Cybersecurity-Instruction-Tuning-Dataset
- Dataset Fenrir v2.1: https://huggingface.co/datasets/AlicanKiraz0/Cybersecurity-Dataset-Fenrir-v2.1
- Dataset CodeFeedback: https://huggingface.co/datasets/m-a-p/CodeFeedback-Filtered-Instruction
- Dataset CodeDebug-Instruct-v2-Reasoning: https://huggingface.co/datasets/kd13/CodeDebug-Instruct-v2-Reasoning
- Dataset turkish-chat-max-25k: https://huggingface.co/datasets/cisimcik/turkish-chat-max-25k
- Dataset turkish-chat-sft-v4: https://huggingface.co/datasets/serhatkagans/turkish-chat-sft-v4
- Dataset Turkce-Atlas-Instruct: https://huggingface.co/datasets/AlicanKiraz0/Turkce-Atlas-Instruct
- Dataset Turkish-CoT-Instruct: https://huggingface.co/datasets/AlicanKiraz0/Turkish-CoT-Instruct-Dataset
