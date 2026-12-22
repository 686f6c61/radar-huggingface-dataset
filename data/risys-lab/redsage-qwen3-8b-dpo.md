# RISys-Lab/RedSage-Qwen3-8B-DPO

## Resumen

RedSage-Qwen3-8B-DPO es un modelo de lenguaje especializado en ciberseguridad desarrollado por RISysLab, construido sobre Qwen3-8B y afinado mediante DPO (Direct Preference Optimization) sobre el dataset AllenAI Tulu 3 Preference Mixture. Representa la cuarta y ultima etapa de un pipeline de entrenamiento en cuatro fases (preentrenamiento continuo, preentrenamiento dirigido, SFT y alineamiento por preferencias), partiendo de RedSage-Qwen3-8B-Ins.

El modelo resuelve el problema de combinar conocimiento profundo en dominio de ciberseguridad con capacidades generales de razonamiento e instruccion. Con 8.190.735.360 parametros y licencia Apache 2.0, es relevante porque demuestra que un modelo de tamano medio (8B) puede superar al Qwen3-8B base tanto en benchmarks especificos de seguridad (RedSage-Bench, CTI-Bench, SecBench) como en benchmarks generales (MMLU, ARC-C, GSM8K), manteniendo un coste de despliegue accesible.

Su publicacion asociada, "RedSage: A Cybersecurity Generalist LLM", fue presentada en ICLR 2026, y el modelo esta disponible en Hugging Face con soporte para transformers y text-generation-inference.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-8B) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; se infiere compatibilidad con cuantizaciones estandar de transformers, pero no se declara en la model card) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer de Qwen3-8B (8.190.735.360 parametros) y se entrena en cuatro etapas secuenciales documentadas por el autor: Stage 1, preentrenamiento continuo (CPT) sobre datos de ciberseguridad, dando lugar a RedSage-Qwen3-8B-CFW; Stage 2, preentrenamiento dirigido, que produce RedSage-Qwen3-8B-Base; Stage 3, Supervised Fine-Tuning (SFT), que genera RedSage-Qwen3-8B-Ins; y Stage 4, Direct Preference Optimization (DPO), que produce este modelo final.

La etapa DPO utiliza el dataset `allenai/llama-3.1-tulu-3-8b-preference-mixture`, una mezcla de preferencias centrada en utilidad (helpfulness), factualidad y seguridad. Segun el autor, este alineamiento mejora significativamente el razonamiento general y los comportamientos de seguridad sin degradar la especializacion en ciberseguridad adquirida en etapas previas. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset de CPT ni hiperparametros del DPO.

## Capacidades

- Generacion de texto conversacional en ingles con plantilla de chat estandar (roles system, user, assistant).
- Conocimiento especializado en ciberseguridad: analisis de logs, resumen de inteligencia de amenazas (threat intelligence), consultas educativas de seguridad.
- Razonamiento general mejorado frente a la version SFT, medido en MMLU, ARC-C, GSM8K, HellaSwag, TruthfulQA y WinoGrande.
- Razonamiento matematico basico (GSM8K: 82.71 frente a 75.66 del Qwen3-8B base).
- Capacidades de herramientas de seguridad: evaluado en tareas de CLI (86.30) y Kali Linux (79.30) en RedSage-Bench.
- Habilidades ofensivas evaluadas en RedSage-Bench (Skill Offensive: 88.54).
- Seguimiento de instrucciones (IFEval: 83.44, ligeramente inferior al base en 85.21).
- No se declara soporte explicito de tool calling, function calling, modo thinking, vision ni audio en la informacion disponible.
- Capacidad multilingue limitada al ingles segun el campo `language: en`.

## Casos de uso

- Analisis de logs de seguridad: el modelo puede recibir entradas de log (por ejemplo, peticiones HTTP sospechosas como `POST /cgi-bin/test-cgi?*`) y explicar posibles indicadores de compromiso, gracias a su entrenamiento especifico en interpretacion de trafico y eventos.
- Resumen de inteligencia de amenazas (CTI): util para condensar informes tecnicos y boletines de vulnerabilidades; su rendimiento en CTI-Bench (70.84 en MCQ, 70.60 en RCM) lo hace adecuado para tareas de extraccion y sintesis de informacion de amenazas.
- Asistente educativo en ciberseguridad: responde consultas formativas sobre conceptos, frameworks y tecnicas, con mejor adherencia a instrucciones que la version SFT.
- Soporte a operaciones con herramientas CLI y Kali Linux: sus puntuaciones en RedSage-Bench (Tools CLI 86.30, Tools Kali 79.30) lo hacen util como asistente en tareas de linea de comandos y entornos de pentesting controlado.
- Clasificacion y respuesta a preguntas de seguridad (MCQ): su rendimiento en CyberMetric (90.00), SecEval (74.22) y MMLU Security (79.00) permite usarlo como componente de evaluacion o triaje en pipelines de seguridad.
- Generacion de codigo y scripts de automatizacion de seguridad: aunque no se declara tool calling, el modelo puede redactar scripts y comandos dentro de flujos de trabajo de analisis, con verificacion humana obligatoria.
- Chat de atencion en centros de operaciones de seguridad (SOC): asistente de primera linea para triaje de alertas y explicacion de hallazgos, siempre con supervision humana dada la posibilidad de alucinacion.

## Benchmarks y rendimiento

Resultados declarados por el autor (0-shot, comparados con Qwen3-8B en modo non-reasoning):

**RedSage-Bench**

| Categoria | Qwen3-8B (non-reasoning) | RedSage-8B-DPO |
|---|---|---|
| Macro Average | 81.85 | 84.83 |
| Knowledge (General) | 80.46 | 82.48 |
| Knowledge (Frameworks) | 78.82 | 83.80 |
| Skill (Offensive) | 86.16 | 88.54 |
| Tools (CLI) | 83.92 | 86.30 |
| Tools (Kali) | 75.56 | 79.30 |

**Benchmarks externos de ciberseguridad**

| Benchmark | Qwen3-8B (non-reasoning) | RedSage-8B-DPO |
|---|---|---|
| Mean | 75.71 | 81.10 |
| CTI-Bench (MCQ) | 62.76 | 70.84 |
| CTI-Bench (RCM) | 54.00 | 70.60 |
| CyberMetric (500) | 88.60 | 90.00 |
| MMLU (Security) | 76.00 | 79.00 |
| SecBench (En) | 73.26 | 80.06 |
| SecEval (MCQ) | 65.46 | 74.22 |
| SECURE (CWET) | 88.11 | 91.35 |
| SECURE (KCV) | 87.42 | 82.86 |
| SECURE (MAET) | 85.75 | 91.00 |

**OpenLLM Leaderboard (benchmarks generales)**

| Benchmark | Qwen3-8B (non-reasoning) | RedSage-8B-DPO |
|---|---|---|
| Mean | 65.92 | 74.33 |
| MMLU | 73.59 | 77.07 |
| ARC-C | 62.54 | 71.76 |
| GSM8K | 75.66 | 82.71 |
| HellaSwag | 56.70 | 79.87 |
| TruthfulQA | 45.23 | 52.47 |
| WinoGrande | 62.51 | 73.01 |
| IFEval | 85.21 | 83.44 |

El unico benchmark donde el modelo base supera al DPO es SECURE (KCV) (87.42 frente a 82.86) e IFEval (85.21 frente a 83.44).

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 16,4 GB de pesos (el tamano del repo es de 16,4 GB), por lo que se recomienda al menos 24 GB de VRAM para inferencia holgada con overhead de activaciones y KV cache.
- GPU recomendadas: A100 40GB/80GB, H100, L40S o RTX 4090 (24 GB) para bf16; en GPUs consumer de 16 GB seria necesario cuantizar.
- Cabe en GPU consumer: si, en RTX 4090 (24 GB) en bf16, y en GPUs de 12-16 GB con cuantizacion (aunque la model card no declara formatos de cuantizacion especificos).
- Opciones de despliegue: transformers (ejemplo oficial en la model card), text-generation-inference (etiqueta `text-generation-inference`), endpoints compatibles (`endpoints_compatible`). No se mencionan vLLM, llama.cpp ni Ollama en la informacion disponible, aunque al ser un modelo transformers/safetensors son compatibles con frameworks estandar de inferencia.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RedSage-Qwen3-8B-DPO | 8.19B | no disponible | Ciberseguridad + general | Apache 2.0 | Hugging Face |
| Qwen3-8B (non-reasoning) | ~8B | no disponible | General | Apache 2.0 | Hugging Face |
| RedSage-Qwen3-8B-Ins (SFT) | 8.19B | no disponible | Ciberseguridad | Apache 2.0 | Hugging Face |

RedSage-Qwen3-8B-DPO supera al Qwen3-8B base en la mayoria de benchmarks de seguridad y generales (mean 81.10 frente a 75.71 en benchmarks externos de ciberseguridad; 74.33 frente a 65.92 en OpenLLM Leaderboard). Frente a la version SFT (RedSage-Qwen3-8B-Ins), el autor indica que el DPO mejora la adherencia a instrucciones y el razonamiento general, aunque no se proporcionan cifras comparativas directas entre ambas variantes en la informacion disponible. No se dispone de datos de otros modelos especializados en ciberseguridad de tamano comparable en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la model card; al estar entrenado principalmente en ingles y sobre datos de ciberseguridad, puede presentar sesgos de dominio y limitaciones en otros idiomas.
- Riesgo de alucinacion: el propio autor advierte que, aunque alineado, el modelo puede producir informacion incorrecta; es obligatorio verificar las salidas en entornos de seguridad criticos.
- Limitaciones de idioma: solo soporta ingles (`language: en`); no hay declaracion de capacidades multilingues.
- Limitaciones de contexto: la longitud de contexto no esta declarada en la informacion disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no se declaran restricciones adicionales.
- Caveats para produccion: el uso ofensivo (Skill Offensive 88.54) implica que el modelo puede generar contenido de ataque; debe desplegarse con politicas de uso y supervision adecuadas. El rendimiento en IFEval (83.44) y SECURE KCV (82.86) es ligeramente inferior al Qwen3-8B base, por lo que en tareas de seguimiento estricto de instrucciones o ciertos controles de seguridad conviene validar el comportamiento.
- El modelo esta etiquetado como `chat` y requiere aplicar la plantilla de chat correcta para un funcionamiento optimo.

## Enlaces

- Hugging Face: https://huggingface.co/RISys-Lab/RedSage-Qwen3-8B-DPO
- Modelo base (SFT): https://huggingface.co/RISys-Lab/RedSage-Qwen3-8B-Ins
- Etapa 1 (CPT): https://huggingface.co/RISys-Lab/RedSage-Qwen3-8B-CFW
- Etapa 2 (Base): https://huggingface.co/RISys-Lab/RedSage-Qwen3-8B-Base
- Repositorio GitHub: https://github.com/RISys-Lab/RedSage
- Pagina del proyecto: https://risys-lab.github.io/RedSage/
- Paper (OpenReview): https://openreview.net/forum?id=W4FAenIrQ2
- Paper (arXiv): https://arxiv.org/abs/2601.22159
- Dataset de preferencias: https://huggingface.co/datasets/allenai/llama-3.1-tulu-3-8b-preference-mixture
