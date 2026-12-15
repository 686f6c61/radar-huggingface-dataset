# tekneenes/CyberSec-Bilge-9B-v1

## Resumen

CyberSec-Bilge-9B-v1 es un ajuste fino (SFT) de tipo LoRA fusionado sobre el modelo base BILGEM-AI/Bilge-9B-base, desarrollado por TÜBİTAK BİLGEM y especializado en ciberseguridad, Blue Team/SOC, AppSec y codigo seguro. Lo publica el usuario independiente tekneenes y no es una release oficial de TÜBİTAK ni cuenta con su respaldo.

El modelo tiene 9.031.693.312 parametros (9,03B) y arquitectura Qwen3ForCausalLM. Se ha entrenado en bfloat16 nativo con un adaptador LoRA de rango 128 y alpha 256 (377 millones de parametros entrenables) sobre 55.000 ejemplos auditados con licencias Apache-2.0/MIT, equivalentes a 23,32 millones de tokens, en una unica GPU NVIDIA A100 de 80 GB.

Su relevancia radica en ser un modelo bilingue turco-ingles orientado a tareas defensivas de ciberseguridad, con evaluaciones publicadas frente a modelos como Foundation-Sec-8B-Instruct o Lily-Cybersecurity-7B-v0.2, y con versiones cuantizadas GGUF disponibles para despliegue local en Ollama y LM Studio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen3ForCausalLM) |
| Parametros totales | 9.031.693.312 (9,03B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 nativo; GGUF Q4_K_M (~5,15 GiB) y Q8_0 (~8,94 GiB) en repo separado |
| Idiomas soportados | Turco (tr) e ingles (en) |
| Licencia | bilge-community-1.0 (licencia "other") |
| Formato de pesos | safetensors (repo principal, 18,1 GB); GGUF en repo aparte |

## Arquitectura y entrenamiento

El modelo parte de BILGEM-AI/Bilge-9B-base, un transformer causal de la familia Qwen3 con 9,03B de parametros. El ajuste fino se realizo con LoRA de rango 128 y alpha 256, con 377 millones de parametros entrenables, y los pesos del adaptador se fusionaron en el modelo final en bfloat16 nativo, sin cuantizacion de 4 bits durante el entrenamiento. El proceso se ejecuto en una unica NVIDIA A100 de 80 GB sobre 55.000 ejemplos auditados (Apache-2.0/MIT) que suman 23,32 millones de tokens.

Los datasets empleados incluyen Trendyol/Trendyol-Cybersecurity-Instruction-Tuning-Dataset, AlicanKiraz0/Cybersecurity-Dataset-Fenrir-v2.1, m-a-p/CodeFeedback-Filtered-Instruction, kd13/CodeDebug-Instruct-v2-Reasoning, cisimcik/turkish-chat-max-25k, serhatkagans/turkish-chat-sft-v4, AlicanKiraz0/Turkce-Atlas-Instruct y AlicanKiraz0/Turkish-CoT-Instruct-Dataset. La model card no detalla si se aplicaron tecnicas de RLHF o DPO. El repositorio incluye un `generation_config.json` con `repetition_penalty=1.0` y `eos_token_id=1` (`<|im_end|>`) por defecto. Existen repositorios hermanos con el adaptador LoRA sin fusionar, versiones GGUF y otros ajustes del mismo autor (RaceOfTech-Bilge-9B-Instruct-v1 y Agent-Bilge-9B-v1).

## Capacidades

- Generacion de texto bilingue turco-ingles con enfasis en dominios de ciberseguridad.
- Razonamiento sobre conceptos de seguridad: OWASP Top 10 (IDOR, XSS almacenado y reflejado, SSRF en la nube, CSRF), JWT con `alg: none`, Active Directory (Kerberoasting, Golden Ticket, Pass-the-Hash), MITRE ATT&CK, IoCs de Cobalt Strike, DNS tunneling, Kubernetes `privileged: true`, Log4Shell (CVE-2021-44228), TLS 1.3, TOCTOU, DFIR en Linux con SUID, y hashing con Argon2id/bcrypt.
- Codigo seguro y revision de codigo (SQL y Python seguro, depuracion de codigo).
- Razonamiento matematico y cientifico, y conocimiento general en turco e ingles.
- Capacidades conversacionales multi-turno.
- No se documenta soporte explicito de tool calling/function calling en este modelo (el autor publica un modelo hermano especifico para MCP y function calling, Agent-Bilge-9B-v1).
- No se documenta modo thinking explicito ni capacidades de vision o audio.

## Casos de uso

- Analisis de alertas en un SOC: el modelo puede explicar y clasificar tecnicas como Kerberoasting, Golden Ticket o Pass-the-Hash en turco o ingles, lo que resulta util para equipos de habla turca que operan en entornos bilingues.
- Revision de codigo seguro en pipelines de desarrollo: permite detectar patrones de XSS almacenado, SQL inseguro o configuraciones peligrosas en Kubernetes (`privileged: true`), y proponer alternativas seguras.
- Asistencia en respuesta a incidentes (DFIR): ayuda a interpretar hallazgos de SUID en Linux, tecnicas TOCTOU o IoCs asociados a Cobalt Strike durante la fase de contencion.
- Formacion y concienciacion: genera explicaciones didacticas sobre OWASP Top 10 o vulnerabilidades concretas (Log4Shell, JWT sin firma) adaptadas al nivel del destinatario en turco o ingles.
- Documentacion de AppSec: redacta guias internas sobre configuracion segura de TLS 1.3, almacenamiento de contrasenas con Argon2id/bcrypt o mitigaciones de CSRF.
- Clasificacion y triaje de consultas de seguridad: actua como primer filtro en un asistente interno que responde preguntas frecuentes de seguridad antes de escalar a un analista humano.
- Traduccion tecnica de seguridad entre turco e ingles: dado su entrenamiento bilingue, puede apoyar la localizacion de guias, politicas y procedimientos de seguridad.

## Benchmarks y rendimiento

### Benchmark bilingue de ciberseguridad (20 preguntas: 10 TR + 10 EN)

Evaluacion en bfloat16 nativo con decodificacion identica (`temperature=0.3, top_p=0.9, repetition_penalty=1.02, max_new_tokens=320`).

| Posicion | Modelo | Global (20) | TR (10) | EN (10) | EOS limpias (20) |
|:-:|---|---:|:-:|:-:|:-:|
| 1 | fdtn-ai/Foundation-Sec-8B-Instruct | 19/20 (95%) | 9/10 | 10/10 | 6/20 |
| 2 | tekneenes/CyberSec-Bilge-9B-v1 | 17/20 (85%) | 8/10 | 9/10 | 16/20 |
| 3 | BILGEM-AI/Bilge-9B-base (base) | 15/20 (75%) | 9/10 | 6/10 | 3/20 |
| 4 | segolilylabs/Lily-Cybersecurity-7B-v0.2 | 14/20 (70%) | 6/10 | 8/10 | 12/20 |
| 5 | tekneenes/RaceOfTech-Bilge-9B-Instruct-v1 | 13/20 (65%) | 8/10 | 5/10 | 17/20 |

### Benchmark general de 5 dominios (54 preguntas, `repetition_penalty=1.0`, greedy)

| Posicion | Modelo | Global (54) | EOS limpias | TR (12) | Codigo (12) | Mat. y Ciencia (12) | ENG (10) | Retencion (8) |
|:-:|---|---:|:-:|:-:|:-:|:-:|:-:|:-:|
| 1 | AlperKTS/KTS-Bilge-9B-Sohbet | 52/54 (96,3%) | 54/54 | 11/12 | 12/12 | 12/12 | 9/10 | 8/8 |
| 2 | aydndglr/aydn-Bilge-9B-Instruct-TR | 52/54 (96,3%) | 48/54 | 11/12 | 11/12 | 12/12 | 10/10 | 8/8 |
| 3 | tekneenes/RaceOfTech-Bilge-9B-Instruct-v1 | 51/54 (94,4%) | 53/54 | 12/12 | 11/12 | 11/12 | 9/10 | 8/8 |
| 4 | tekneenes/CyberSec-Bilge-9B-v1 | 50/54 (92,6%) | 52/54 | 12/12 | 9/12 | 12/12 | 9/10 | 8/8 |
| 5 | OrkhonAI/Tigin-9B-Instruct | 49/54 (90,7%) | 54/54 | 11/12 | 11/12 | 11/12 | 8/10 | 8/8 |
| 6 | merterbak/Mert-Bilge-9B-Instruct-TR | 49/54 (90,7%) | 54/54 | 11/12 | 12/12 | 10/12 | 8/10 | 8/8 |
| 7 | Qwen/Qwen2.5-7B-Instruct | 46/54 (85,2%) | 44/54 | 6/12 | 12/12 | 12/12 | 10/10 | 6/8 |
| 8 | Qwen/Qwen3-8B (`enable_thinking=False`) | 46/54 (85,2%) | 41/54 | 7/12 | 10/12 | 11/12 | 10/10 | 8/8 |
| 9 | fdtn-ai/Foundation-Sec-8B-Instruct | 45/54 (83,3%) | 48/54 | 9/12 | 10/12 | 10/12 | 10/10 | 6/8 |
| 10 | BILGEM-AI/Bilge-9B-base (base) | 44/54 (81,5%) | 17/54 | 9/12 | 8/12 | 12/12 | 9/10 | 6/8 |

La model card indica tambien una perplejidad fija de 15,811 a 13,388 tras el ajuste fino. La evaluacion de 5 dominios se presenta como evidencia de ausencia de olvido catastrofico, con una ventaja de +9,3 puntos sobre Foundation-Sec-8B-Instruct, +25,9 sobre Lily-Cybersecurity-7B-v0.2 y +7,4 sobre Qwen3-8B y Qwen2.5-7B-Instruct.

## Requisitos de hardware

- Inferencia en BF16: el repo principal ocupa 18,1 GB, por lo que requiere aproximadamente 18-20 GB de VRAM; cabe en A100 80 GB, H100 y en GPUs consumer de 24 GB (RTX 3090, RTX 4090) con margen limitado.
- Inferencia cuantizada GGUF: Q4_K_M ocupa unos 5,15 GiB y Q8_0 unos 8,94 GiB, segun la model card; el Q4_K_M puede ejecutarse en GPUs de 8 GB o en CPU con llama.cpp/Ollama.
- Entrenamiento documentado: una unica NVIDIA A100 de 80 GB en BF16 nativo.
- Opciones de despliegue: transformers, text-generation-inference (etiqueta `text-generation-inference` en el Hub), endpoints compatibles, y llama.cpp/Ollama/LM Studio mediante el repo GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CyberSec-Bilge-9B-v1 | 9,03B | no disponible | Ciberseguridad TR/EN | bilge-community-1.0 | Hub + GGUF + LoRA |
| Foundation-Sec-8B-Instruct | ~8B | no disponible | Ciberseguridad (Cisco) | no disponible en esta ficha | Hub |
| Lily-Cybersecurity-7B-v0.2 | ~7B | no disponible | Ciberseguridad | no disponible en esta ficha | Hub |
| BILGEM-AI/Bilge-9B-base | 9,03B | no disponible | Base general TR/EN | bilge-community-1.0 | Hub |

En el benchmark de 20 preguntas de ciberseguridad, Foundation-Sec-8B-Instruct obtiene 19/20 frente a 17/20 de CyberSec-Bilge-9B-v1, aunque este ultimo tiene mejor tasa de EOS limpias (16/20 frente a 6/20). En el benchmark general de 54 preguntas, CyberSec-Bilge-9B-v1 (50/54) supera a Foundation-Sec-8B-Instruct (45/54), Lily-Cybersecurity-7B-v0.2 y a los modelos Qwen evaluados.

## Limitaciones y advertencias

- Licencia bilge-community-1.0: es una licencia "other" con condiciones propias en https://bilge.gov.tr/license; es necesario revisarla antes de cualquier uso comercial o redistribucion.
- El modelo es un ajuste comunitario independiente y no cuenta con respaldo, certificacion ni validacion de TÜBİTAK ni de TÜBİTAK BİLGEM.
- Sesgos y riesgo de alucinacion: no se documentan analisis especificos de sesgo; como modelo generativo de 9B puede producir respuestas plausibles pero incorrectas en detalles tecnicos de seguridad (CVE, comandos, configuraciones), por lo que requiere validacion humana en contextos de produccion.
- Cobertura linguistica limitada a turco e ingles; no se garantiza calidad en otros idiomas.
- Longitud de contexto no documentada en la informacion disponible, lo que impide planificar tareas de contexto largo.
- Los benchmarks publicados son propios del autor, con muestras pequenas (20 y 54 preguntas), por lo que deben interpretarse con cautela.
- No se documenta soporte de tool calling ni modo thinking en este modelo concreto; el autor publica modelos hermanos para esas funciones.
- El codigo de seguridad generado debe revisarse antes de aplicarse en entornos reales; el modelo puede sugerir configuraciones inseguras si se le pide directamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tekneenes/CyberSec-Bilge-9B-v1
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Adaptador LoRA: https://huggingface.co/tekneenes/CyberSec-Bilge-9B-v1-LoRA
- Versiones GGUF: https://huggingface.co/tekneenes/CyberSec-Bilge-9B-v1-GGUF
- Modelo hermano general y de codigo: https://huggingface.co/tekneenes/RaceOfTech-Bilge-9B-Instruct-v1
- Modelo hermano para MCP y function calling: https://huggingface.co/tekneenes/Agent-Bilge-9B-v1
- Licencia: https://bilge.gov.tr/license
- Dataset de ciberseguridad Trendyol: https://huggingface.co/datasets/Trendyol/Trendyol-Cybersecurity-Instruction-Tuning-Dataset
- Dataset Fenrir v2.1: https://huggingface.co/datasets/AlicanKiraz0/Cybersecurity-Dataset-Fenrir-v2.1
- Dataset CodeFeedback-Filtered-Instruction: https://huggingface.co/datasets/m-a-p/CodeFeedback-Filtered-Instruction
- Dataset CodeDebug-Instruct-v2-Reasoning: https://huggingface.co/datasets/kd13/CodeDebug-Instruct-v2-Reasoning
- Dataset turkish-chat-max-25k: https://huggingface.co/datasets/cisimcik/turkish-chat-max-25k
- Dataset turkish-chat-sft-v4: https://huggingface.co/datasets/serhatkagans/turkish-chat-sft-v4
- Dataset Turkce-Atlas-Instruct: https://huggingface.co/datasets/AlicanKiraz0/Turkce-Atlas-Instruct
- Dataset Turkish-CoT-Instruct-Dataset: https://huggingface.co/datasets/AlicanKiraz0/Turkish-CoT-Instruct-Dataset
