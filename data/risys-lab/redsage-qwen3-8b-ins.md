# RISys-Lab/RedSage-Qwen3-8B-Ins

## Resumen

RedSage-Qwen3-8B-Ins es la variante instruction-tuned de la serie RedSage de RISys-Lab, una familia de modelos de lenguaje especializados en ciberseguridad construida sobre Qwen3-8B. El modelo resuelve el problema de la asistencia interactiva en dominios de seguridad: responde preguntas sobre marcos como MITRE y OWASP, explica tecnicas ofensivas y defensivas, y genera comandos para herramientas como `nmap`, `sqlmap` o `metasploit`.

Con 8.190.735.360 parametros y una licencia Apache 2.0, representa la etapa 3 (SFT) de un pipeline de cuatro fases que culmina en una version DPO. Su relevancia actual radica en que combina datos de dominio generados mediante un pipeline de aumentacion agentica con datos generales de instruccion, logrando mejoras sustanciales frente a Qwen3-8B en benchmarks de ciberseguridad sin sacrificar capacidades generales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-8B) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer de Qwen3-8B y se entrena en un pipeline multi-etapa. Esta version corresponde a la etapa 3 (Supervised Fine-Tuning) sobre el modelo base RedSage-Qwen3-8B-Base, que a su vez procede de dos fases previas: pre-entrenamiento continuo (CPT) con CyberFineWeb y pre-entrenamiento dirigido con RedSage-Seed.

Los datos de SFT combinan dos fuentes: RedSage-Conv (~266.000 muestras), un conjunto de dialogos multi-turno de ciberseguridad generado mediante un pipeline de aumentacion agentica con un Planner Agent y un Augmenter Agent que transforman conocimiento estatico (MITRE, write-ups, manuales) en escenarios de roleplay realistas; y un subconjunto no razonador de SmolTalk2 para preservar capacidades generales de seguimiento de instrucciones. No se ha aplicado DPO en esta version; existe una variante posterior RedSage-Qwen3-8B-DPO.

## Capacidades

- Generacion de texto y respuesta a preguntas sobre ciberseguridad: marcos MITRE y OWASP, tecnicas ofensivas y estrategias de defensa.
- Generacion y explicacion de comandos para herramientas CLI y de Kali Linux (`nmap`, `sqlmap`, `metasploit`).
- Soporte de tool calling y uso de herramientas, segun la model card.
- Conversacion multi-turno en formato ChatML.
- Explicacion detallada de vulnerabilidades y pasos de remediacion.
- Capacidades generales de instruccion (resumen, escritura creativa) preservadas mediante SmolTalk2.
- Soporte de etiquetas think, aunque el modelo se entrena con datos no razonadores.

## Casos de uso

- Asistencia interactiva en ciberseguridad: el modelo gestiona conversaciones multi-turno para responder dudas sobre marcos MITRE y OWASP, explicar tecnicas ofensivas y proponer estrategias de defensa, aprovechando el formato ChatML y los datos de roleplay de RedSage-Conv.
- Generacion de comandos de herramientas: puede producir y explicar comandos de `nmap`, `sqlmap` y `metasploit`, util en entornos de formacion y laboratorios de pentesting donde se requiere justificar cada opcion.
- Soporte educativo en vulnerabilidades: explicar vulnerabilidades concretas y sus pasos de remediacion, adecuado para materiales de formacion y documentacion interna de equipos de seguridad.
- Analisis de inteligencia de amenazas: con resultados de 70,56 en CTI-Bench (MCQ) y 76,70 en CTI-Bench (RCM), es util para clasificar y razonar sobre informes de amenazas.
- Asistente de analista junior: los escenarios de roleplay (Junior Analyst vs. Senior Mentor) del dataset de entrenamiento lo hacen adecuado para simulaciones de mentorizacion y entrenamiento de personal.
- Integracion en pipelines de triaje de seguridad: como modelo de 8B con licencia Apache 2.0, puede desplegarse en infraestructura propia para preclasificar alertas y generar resumenes de incidentes.
- Evaluacion de configuraciones y cumplimiento: responde preguntas sobre controles y marcos de seguridad, util en revisiones internas.

## Benchmarks y rendimiento

Resultados declarados por el autor (0-shot):

| Benchmark | Qwen3-8B (Non-reasoning) | RedSage-8B-Ins |
|---|---|---|
| RedSage-MCQ Macro Average | 81,85 | 85,73 |
| Knowledge (Gen) | 80,46 | 84,20 |
| Knowledge (Frameworks) | 78,82 | 84,98 |
| Skill (Offensive) | 86,16 | 89,06 |
| Tools (CLI) | 83,92 | 86,80 |
| Tools (Kali) | 75,56 | 80,30 |
| External Cybersecurity Mean | 75,71 | 81,30 |
| CTI-Bench (MCQ) | 62,76 | 70,56 |
| CTI-Bench (RCM) | 54,00 | 76,70 |
| CyberMetric (500) | 88,60 | 89,80 |
| MMLU (Security) | 76,00 | 78,00 |
| SecBench (En) | 73,26 | 79,91 |
| SecEval (MCQ) | 65,46 | 72,48 |
| SECURE (CWET) | 88,11 | 91,45 |
| SECURE (KCV) | 87,42 | 81,34 |
| SECURE (MEAT) | 85,75 | 91,47 |
| OpenLLM Mean | 65,92 | 73,34 |
| MMLU | 73,59 | 77,38 |
| ARC-C | 62,54 | 69,62 |
| GSM8K | 75,66 | 86,05 |
| HellaSwag | 56,70 | 79,00 |
| TruthfulQA | 45,23 | 47,75 |
| WinoGrande | 62,51 | 73,64 |
| IFEval | 85,21 | 79,97 |

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada; con 8.190.735.360 parametros, en fp16 rondaria los 16,4 GB de pesos (el repo ocupa 16,4 GB), por lo que se requiere una GPU con al menos ~18-20 GB para inferencia en precision completa.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, encaja en A100, H100 o GPUs consumer de gama alta con cuantizacion (por ejemplo RTX 4090 de 24 GB en fp16).
- Cabe en consumer GPU: previsiblemente si en GPUs de 24 GB o superiores; no hay datos oficiales.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`); no se mencionan vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | RedSage-MCQ Macro | External Mean | Licencia |
|---|---|---|---|---|---|
| RedSage-Qwen3-8B-Ins | 8,19B | no disponible | 85,73 | 81,30 | Apache 2.0 |
| Qwen3-8B (Non-reasoning) | ~8B | no disponible | 81,85 | 75,71 | Apache 2.0 |
| RedSage-Qwen3-8B-Base | ~8B | no disponible | no disponible | no disponible | Apache 2.0 |
| RedSage-Qwen3-8B-DPO | ~8B | no disponible | no disponible | no disponible | Apache 2.0 |

## Limitaciones y advertencias

- Entrenado exclusivamente en ingles; no se declara soporte multilingue.
- No ha pasado DPO, por lo que su alineacion es inferior a la de RedSage-Qwen3-8B-DPO; para uso en produccion se recomienda evaluar la variante DPO.
- Riesgo de alucinacion en comandos y procedimientos tecnicos: los comandos generados deben validarse antes de ejecutarse en entornos reales.
- Contenido de doble uso: el modelo cubre tecnicas ofensivas, lo que exige controles de acceso y politicas de uso en despliegues.
- La puntuacion de SECURE (KCV) empeora respecto a Qwen3-8B (81,34 frente a 87,42) e IFEval tambien baja (79,97 frente a 85,21), indicando posibles regresiones en tareas especificas.
- Longitud de contexto y opciones de cuantizacion no documentadas en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero el contenido de ciberseguridad ofensiva puede estar sujeto a regulacion segun jurisdiccion.

## Enlaces

- Hugging Face: https://huggingface.co/RISys-Lab/RedSage-Qwen3-8B-Ins
- Modelo base: https://huggingface.co/RISys-Lab/RedSage-Qwen3-8B-Base
- Variante CPT: https://huggingface.co/RISys-Lab/RedSage-Qwen3-8B-CFW
- Variante DPO: https://huggingface.co/RISys-Lab/RedSage-Qwen3-8B-DPO
- Paper (OpenReview): https://openreview.net/forum?id=W4FAenIrQ2
- Paper (arXiv): https://arxiv.org/abs/2601.22159
- Repositorio GitHub: https://github.com/RISys-Lab/RedSage
- Dataset SmolTalk2: https://huggingface.co/datasets/HuggingFaceTB/smoltalk
