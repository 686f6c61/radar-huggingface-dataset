# RISys-Lab/RedSage-Qwen3-8B-DPO

## Resumen

RedSage-Qwen3-8B-DPO es la version final alineada de la serie RedSage de modelos de lenguaje especializados en ciberseguridad, desarrollada por RISysLab. Parte de Qwen3-8B y representa la cuarta y ultima etapa de un pipeline de entrenamiento en cuatro fases: preentrenamiento continuo, preentrenamiento dirigido, ajuste supervisado (SFT) y, finalmente, optimizacion directa de preferencias (DPO).

El modelo resuelve el problema de combinar conocimiento profundo de dominio en ciberseguridad con capacidades generales de razonamiento e instrucciones. La etapa DPO, aplicada sobre el conjunto de preferencias Tulu 3 de AllenAI, mejora el seguimiento de instrucciones, la factualidad y los comportamientos de seguridad sin degradar la especializacion adquirida en las fases anteriores.

Con 8.190.735.360 parametros y pesos en formato safetensors, es relevante ahora porque demuestra que un modelo de 8B puede superar a su base Qwen3-8B en benchmarks de ciberseguridad (RedSage-Bench: 84,83 frente a 81,85 de media macro) y tambien en benchmarks generales (OpenLLM Leaderboard: 74,33 frente a 65,92), manteniendo una licencia Apache 2.0 permisiva para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-8B) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; compatible con cuantizacion estandar via transformers) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura transformer de Qwen3-8B y se entrena mediante un pipeline de cuatro etapas documentado por RISysLab: (1) preentrenamiento continuo (CPT) que produce RedSage-Qwen3-8B-CFW; (2) preentrenamiento dirigido que produce RedSage-Qwen3-8B-Base; (3) ajuste supervisado (SFT) que produce RedSage-Qwen3-8B-Ins; y (4) la etapa actual de DPO que produce este modelo. El numero de tokens de entrenamiento y la composicion detallada del dataset no estan disponibles en la informacion proporcionada.

La innovacion principal de esta version es la alineacion mediante DPO sobre el dataset `allenai/llama-3.1-tulu-3-8b-preference-mixture`, un conjunto de datos de preferencias disenado para alinear los modelos Tulu 3 en helpfulness, factualidad y seguridad. Segun el autor, esta etapa mejora significativamente el razonamiento general y los comportamientos de seguridad manteniendo la experiencia en ciberseguridad de las etapas previas. No se mencionan tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional con plantilla de chat estandar (chat template).
- Asistencia especializada en ciberseguridad: analisis de logs, resumen de inteligencia de amenazas y consultas educativas.
- Razonamiento general y matematicas (mejorados por la etapa DPO: GSM8K 82,71 frente a 75,66 en Qwen3-8B).
- Conocimiento de frameworks y herramientas de ciberseguridad (RedSage-Bench: Knowledge Frameworks 83,80; Tools CLI 86,30; Tools Kali 79,30).
- Capacidades ofensivas evaluadas en RedSage-Bench (Skill Offensive 88,54).
- Seguimiento de instrucciones (IFEval 83,44, ligeramente inferior al base).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de logs de seguridad: el modelo puede recibir entradas de log (por ejemplo, peticiones HTTP sospechosas) y generar analisis de indicadores de compromiso, como se muestra en el ejemplo oficial de la model card.
- Resumen de inteligencia de amenazas (CTI): con resultados destacados en CTI-Bench (70,84 en MCQ y 70,60 en RCM), es adecuado para resumir y clasificar informes de amenazas.
- Asistencia educativa en ciberseguridad: responde consultas formativas sobre conceptos, frameworks y herramientas, aprovechando su conocimiento de dominio (Knowledge Frameworks 83,80).
- Soporte a analistas SOC: ayuda a interpretar alertas y priorizar incidentes en flujos de triaje, con verificacion humana obligatoria dada la posibilidad de errores.
- Evaluacion de configuraciones y cumplimiento: responde preguntas tipo test sobre seguridad (MMLU Security 79,00; SecBench En 80,06) para apoyar revisiones y formacion interna.
- Generacion de documentacion tecnica de seguridad: redacta guias, procedimientos y explicaciones de vulnerabilidades con mejor adherencia a instrucciones que la version SFT.
- Apoyo en pruebas de penetracion autorizadas: su rendimiento en Skills Offensive (88,54) y herramientas Kali (79,30) lo hace util como asistente en entornos controlados y con supervision.

## Benchmarks y rendimiento

Los datos siguientes son los declarados por el autor en la model card. No se han publicado otros resultados en la informacion disponible. Todos los benchmarks son 0-shot.

RedSage-Bench:

| Categoria | Qwen3-8B (non-reasoning) | RedSage-8B-DPO |
|---|---|---|
| Macro Average | 81,85 | 84,83 |
| Knowledge (General) | 80,46 | 82,48 |
| Knowledge (Frameworks) | 78,82 | 83,80 |
| Skill (Offensive) | 86,16 | 88,54 |
| Tools (CLI) | 83,92 | 86,30 |
| Tools (Kali) | 75,56 | 79,30 |

Benchmarks externos de ciberseguridad:

| Benchmark | Qwen3-8B (non-reasoning) | RedSage-8B-DPO |
|---|---|---|
| Mean | 75,71 | 81,10 |
| CTI-Bench (MCQ) | 62,76 | 70,84 |
| CTI-Bench (RCM) | 54,00 | 70,60 |
| CyberMetric (500) | 88,60 | 90,00 |
| MMLU (Security) | 76,00 | 79,00 |
| SecBench (En) | 73,26 | 80,06 |
| SecEva (MCQ) | 65,46 | 74,22 |
| SECURE (CWET) | 88,11 | 91,35 |
| SECURE (KCV) | 87,42 | 82,86 |
| SECURE (MEAT) | 85,75 | 91,00 |

OpenLLM Leaderboard (benchmarks generales):

| Benchmark | Qwen3-8B (non-reasoning) | RedSage-8B-DPO |
|---|---|---|
| Mean | 65,92 | 74,33 |
| MMLU | 73,59 | 77,07 |
| ARC-C | 62,54 | 71,76 |
| GSM8K | 75,66 | 82,71 |
| HellaSwag | 56,70 | 79,87 |
| TruthfulQA | 45,23 | 52,47 |
| WinoGrande | 62,51 | 73,01 |
| IFEval | 85,21 | 83,44 |

Nota: en SECURE (KCV) y en IFEval el modelo DPO obtiene resultados inferiores a Qwen3-8B base.

## Requisitos de hardware

- VRAM estimada para inferencia: con 8.190.735.360 parametros, aproximadamente 16,4 GB en bfloat16 (el tamano del repo es de 16,4 GB). En cuantizacion de 8 bits se situaria en torno a 8-9 GB y en 4 bits en torno a 4-5 GB, aunque el autor no publica cifras oficiales de cuantizacion.
- GPU recomendadas: A100 40GB, H100 80GB o L40S para inferencia en bfloat16 sin cuantizar; el modelo cabe en una unica GPU de 24 GB con cuantizacion o con bfloat16 ajustado (16,4 GB de pesos mas overhead de activaciones).
- Cabe en GPU de consumo: si, en tarjetas de 24 GB como RTX 3090 o RTX 4090 en bfloat16 (con margen limitado) o en tarjetas de 12-16 GB con cuantizacion de 8 o 4 bits.
- Opciones de despliegue: transformers (ejemplo oficial con `AutoModelForCausalLM` y `device_map="auto"`), text-generation-inference (tag `text-generation-inference` en el Hub), endpoints compatibles; el resto de opciones (vLLM, llama.cpp, Ollama) no estan documentadas en la informacion proporcionada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RedSage-Qwen3-8B-DPO | 8,19B | no disponible | RedSage-Bench 84,83; OpenLLM 74,33 | Apache 2.0 | Hugging Face (687 descargas, 20 likes) |
| Qwen3-8B (non-reasoning) | 8B (aprox.) | no disponible | RedSage-Bench 81,85; OpenLLM 65,92 | no disponible en esta ficha | no disponible |
| RedSage-Qwen3-8B-Ins | 8B (aprox.) | no disponible | etapa SFT previa; rendimiento no detallado | no disponible | Hugging Face |

No se dispone de datos comparativos con otros modelos especializados en ciberseguridad en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinacion: el propio autor advierte de que el modelo puede producir informacion incorrecta y recomienda verificar siempre las salidas en entornos de seguridad criticos.
- Solo ingles: el modelo declara unicamente el idioma ingles; su uso en castellano no esta garantizado.
- Regresiones frente a la base: obtiene peores resultados que Qwen3-8B en SECURE (KCV) (82,86 frente a 87,42) y en IFEval (83,44 frente a 85,21).
- Uso dual: el modelo tiene capacidades ofensivas evaluadas (Skill Offensive 88,54) y conocimiento de herramientas Kali; su uso en actividades no autorizadas puede tener implicaciones legales y eticas.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Longitud de contexto: no disponible; no se puede asumir una ventana concreta para conversaciones largas.
- Licencia: Apache 2.0, permisiva para uso comercial, sin restricciones adicionales documentadas.
- No hay documentacion sobre soporte de tool calling, agentes o modo thinking, por lo que no deben asumirse en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RISys-Lab/RedSage-Qwen3-8B-DPO
- Repositorio GitHub: https://github.com/RISys-Lab/RedSage
- Modelo base (SFT): https://huggingface.co/RISys-Lab/RedSage-Qwen3-8B-Ins
- Etapa CPT: https://huggingface.co/RISys-Lab/RedSage-Qwen3-8B-CFW
- Etapa de preentrenamiento dirigido: https://huggingface.co/RISys-Lab/RedSage-Qwen3-8B-Base
- Paper (OpenReview): https://openreview.net/forum?id=W4FAenIrQ2
- Paper (arXiv): https://arxiv.org/abs/2601.22159
- Dataset de preferencias: https://huggingface.co/datasets/allenai/llama-3.1-tulu-3-8b-preference-mixture
