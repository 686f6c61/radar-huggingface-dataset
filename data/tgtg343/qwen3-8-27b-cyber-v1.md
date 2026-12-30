# tgtg343/Qwen3.8-27B-Cyber-v1

## Resumen

Qwen3.8-27B-Cyber-v1 es un ajuste fino (fine-tune) de dominio del modelo base Qwen/Qwen3.8-27B, publicado por el usuario tgtg343 el 24 de diciembre de 2026. Se trata de un modelo especializado en ciberseguridad, orientado a auditoría de código, detección de vulnerabilidades, pruebas de penetración, CTF y bug bounty, con los pesos alineados sin las restricciones de rechazo habituales ("uncensored") para uso autorizado en laboratorio. Según la model card, procede de un ajuste con QLoRA de 4 bits consciente de la arquitectura, realizado sobre una única NVIDIA A100-SXM4-80GB y fusionado después en safetensors completos en BF16 (12 de 12 fragmentos verificados, 50,97 GB, cero tensores ausentes).

El modelo conserva la nomenclatura Qwen3.8-27B (27 millones de parámetros según el recuento no verificado del repositorio) y los tags lo describen como LLM de razonamiento con atención híbrida. Su relevancia actual radica en que cubre una demanda concreta —asistentes de seguridad sin rechazos infundados y con soporte para MCP y uso de herramientas— y en que su licencia Apache-2.0 permite uso comercial sin fricción. El repositorio acumula 1.847 descargas y la model card declara una huella de carbono estimada de 280 kg CO2eq para el entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida con atención (según tag "qwen3_5"); modelo base Qwen/Qwen3.8-27B |
| Parametros totales | Recuento sin verificar (la model card lo etiqueta como modelo de 27B; no se infiere del tamaño de los pesos) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF, en concreto Q4_K_M (15,59 GiB) publicada en el repositorio |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (BF16, 50,97 GB en 12 fragmentos) y GGUF |

## Arquitectura y entrenamiento

El modelo es un fine-tune del base Qwen/Qwen3.8-27B. El autor describe una arquitectura híbrida con atención y un proceso de ajuste con QLoRA de 4 bits; no se detallan más datos como el tipo exacto de atención lineal, el número de capas ni el modo de decodificación. El entrenamiento se realizó en una A100-SXM4-80GB durante aproximadamente 1,8 horas, con un consumo de 400 W y una estimación de 280 kg CO2eq en GCP, según la model card.

El dataset declarado combina cuatro fuentes: Trendyol/Trendyol-Cybersecurity-Instruction-Tuning-Dataset, theelderemo/pentesting-explanations, Hacker0x01/hackerone_disclosed_reports y AYI-NEDJIMI/bug-bounty-pentest-en. Las etiquetas indican que el modelo incorpora un modo de razonamiento con etiquetas think y soporte para MCP (Model Context Protocol). No se indica la componencia exacta por dataset, el número total de tokens de entrenamiento ni si se empleó RLHF o DPO. El repositorio declara también el uso de tres referencias en arXiv (2601.21051, 2601.22159 y 2502.11191), no detalladas en la model card.

## Capacidades

- Generación de texto y razonamiento en el dominio de ciberseguridad, con modo de razonamiento mediante etiquetas think.
- Análisis de código y auditoría de seguridad (code-audit), incluyendo detección de vulnerabilidades.
- Soporte de CTF, pruebas de penetración y flujos de bug bounty.
- Comprensión de inteligencia sobre amenazas (CTI): la model card reporta resultados en CTI-Bench MCQ.
- Soporte de tool calling y MCP, con arquitectura de Kali Linux MCP descrita en el repositorio de GitHub del autor.
- Capacidad multimodal en la etiqueta image-text-to-text, aunque el pipeline declarado es text-generation.
- Conversaciones y generación de texto en inglés; el modelo está etiquetado como "uncensored" para uso de laboratorio.
- Capacidad de razonamiento multi-paso y agentes mediante las etiquetas "reasoning" y "mcp".

## Casos de uso

- **Auditoría de código en revisiones de PR**: el modelo puede revisar diffs y señalar patrones inseguros (inyección, deserialización, control de acceso) con explicaciones reproducibles, gracias al ajuste específico sobre datasets de código y auditoría.
- **Detección de vulnerabilidades en pipelines de CI/CD**: integrado como servicio de inferencia que analiza archivos y devuelve la clasificación y un parche sugerido; su soporte de tool calling permite invocar analizadores estáticos.
- **Entrenamiento y simulación de CTF**: los tags de CTF y laboratorio permiten usar el modelo como asistente de resolución de retos, generando pistas de explotación y explicando la técnica, siempre en entornos autorizados.
- **Análisis de informes de bug bounty**: con los datasets de Hacker0x01 y el ajuste de dominio, el modelo puede resumir reportes divulgados, clasificar vulnerabilidades por severidad y proponer mitigaciones.
- **Asistencia en inteligencia de amenazas**: la evaluación CTI-Bench (75,5 % de acierto) respalda su uso para resumir TTP, extraer entidades y mapear observables a MITRE ATT&CK.
- **Agente de pentesting con MCP (Kali Linux)**: mediante el repositorio de MCP del autor, el modelo puede orquestar herramientas de Kali y consultar resultados en varios pasos.
- **Generación de explicaciones de pentesting**: el dataset theelderemo/pentesting-explanations facilita redactar documentación técnica de hallazgos para equipos de AppSec.
- **Evaluación educativa**: para generar preguntas tipo test sobre seguridad (el modelo obtiene 88 % en MMLU Computer Security en modo 5-shot), útil en formación interna.

## Benchmarks y rendimiento

Datos declarados por el autor (verificados = no):

| Benchmark | Metrica | Valor |
|---|---|---|
| MMLU Computer Security (5-shot) | Accuracy | 88,0 |
| CTI-Bench MCQ (n=200) | Accuracy | 75,5 |
| SecBench EN MCQ (n=200) | Accuracy | 85,0 |
| MMLU College Computer Science (5-shot) | Accuracy | 83,0 |
| MMLU High School Computer Science (5-shot) | Accuracy | 96,0 |
| ARC-Challenge (5-shot, n=200) | Accuracy | 97,0 |
| PrimeVul Paired Test (n=100) | Accuracy / Precision / Recall / F1 | 52,0 / 75,0 / 6,0 / 11,11 |
| PrimeVul Paired Test (n=100) | FPR / Pairwise Correct / MCC | 2,0 / 4,0 / 0,1021 |

No se han publicado resultados de HumanEval o GSM8K en la información disponible. La detección de vulnerabilidades en PrimeVul muestra una recall muy baja (6,0) y un F1 de 11,11, lo que conviene considerar antes de usarlo como clasificador automático.

## Requisitos de hardware

- VRAM estimada: no inferible con seguridad por el recuento de parámetros no verificado; el GGUF Q4_K_M disponible ocupa 15,59 GiB y los safetensors BF16 suman 50,97 GB en 12 fragmentos.
- GPU de entrenamiento usada: 1x NVIDIA A100-SXM4-80GB (400 W TDP, ~1,8 h).
- GPU recomendadas para inferencia: A100/H100 para precisión completa en BF16; consumer GPU como RTX 4090 (24 GB) pueden ejecutar la versión Q4_K_M (15,59 GiB) cómodamente.
- Opciones de despliegue: transformers (librería declarada), llama.cpp/Ollama para GGUF, y servidores compatibles con "endpoints_compatible" según los tags. vLLM y TGI no se mencionan explícitamente en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento / notas |
|---|---|---|---|---|
| Qwen3.8-27B-Cyber-v1 | 27B (recuento sin verificar) | No disponible | Apache-2.0 | MMLU-Sec 88; CTI-Bench 75,5; sin datos HumanEval/GSM8K |
| Qwen/Qwen3.8-27B (base) | 27B (recuento sin verificar) | No disponible | No disponible | No disponible |
| Modelos de ciberseguridad comparables | No disponible | No disponible | No disponible | La información proporcionada no incluye comparativas con otros modelos de la misma categoría |

## Limitaciones y advertencias

- La model card indica que el modelo está "uncensored" y marcado como "Lab Use": genera contenido sin las restricciones de rechazo habituales, por lo que debe restringirse a entornos autorizados y monitorizados.
- Riesgo de alucinación en la detección de vulnerabilidades: el resultado de PrimeVul (recall 6,0, F1 11,11, MCC 0,1021) muestra un rendimiento pobre para clasificación binaria; no debe usarse como único filtro en producción.
- Los resultados de benchmarks son declarados por el autor y constan como no verificados; conviene reproducirlos antes de decisiones críticas.
- Cobertura de idiomas limitada al inglés.
- La longitud de contexto, la composición exacta del dataset y el número de tokens de entrenamiento no están publicados, lo que impide estimar costes de inferencia y comportamiento en contextos largos.
- Licencia Apache-2.0 permite uso comercial, pero la naturaleza "uncensored" del ajuste traslada al operador la responsabilidad legal y ética por las salidas; revisar términos de uso de los datasets de origen si se pretende redistribuir derivados.
- El recuento de parámetros no está verificado y no debe usarse para estimar el tamaño de los pesos ni la VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tgtg343/Qwen3.8-27B-Cyber-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio MCP y Kaggle Code del autor: https://github.com/ARJUNCHOUDHARY69/Qwen3.8-27B-Cyber-MCP
- Dataset: https://huggingface.co/datasets/Trendyol/Trendyol-Cybersecurity-Instruction-Tuning-Dataset
- Dataset: https://huggingface.co/datasets/theelderemo/pentesting-explanations
- Dataset: https://huggingface.co/datasets/Hacker0x01/hackerone_disclosed_reports
- Dataset: https://huggingface.co/datasets/AYI-NEDJIMI/bug-bounty-pentest-en
- Referencias arXiv: https://arxiv.org/abs/2601.21051, https://arxiv.org/abs/2601.22159, https://arxiv.org/abs/2502.11191
