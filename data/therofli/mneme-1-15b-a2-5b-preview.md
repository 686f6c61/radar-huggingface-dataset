# TheRofli/mneme-1-15B-A2.5B-preview

## Resumen

mneme-1 Preview es un ajuste fino (finetune) del modelo MiniCPM5-15B-A2.5B desarrollado por el usuario TheRofli. Se trata de un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE) con 15.000 millones de parametros totales y aproximadamente 2.500 millones de parametros activos por token, disenado con un enfoque "local-first" para ejecucion en hardware de consumo. El modelo esta especializado en generacion de codigo, tool calling, salida estructurada y razonamiento, y deriva del modelo base openbmb/MiniCPM5-15B-A2.5B.

El modelo se presenta como una version "preview" (preliminar) y esta entrenado exclusivamente en ingles. Su propuesta de valor principal es ofrecer capacidades de agente y function calling en un tamano que cabe en GPU de consumo, con la particularidad de que puede preparar un "handoff" (transferencia de contexto) para un modelo mayor cuando la tarea lo requiera, mediante un sistema denominado mneme-relay.

La relevancia actual del modelo radica en su combinacion de eficiencia (solo 2,5B parametros activos) con capacidades de agente y codigo, respaldadas por un conjunto de benchmarks publicados que incluyen LiveCodeBench, AIME, BFCL v3 e IFBench. La licencia Apache 2.0 facilita su adopcion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) basada en MiniCPM5 (transformers) |
| Parametros totales | 15.002.556.640 (~15B) |
| Parametros activos | ~2,5B (segun denominacion del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, presumiblemente BF16) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

mneme-1 Preview es un finetune del modelo openbmb/MiniCPM5-15B-A2.5B, que emplea una arquitectura Mixture-of-Experts con 15B parametros totales y aproximadamente 2,5B activos por token. Esta configuracion permite un equilibrio entre capacidad y coste computacional, ya que solo se activa una fraccion de los parametros en cada paso de inferencia.

El entrenamiento combina ajuste supervisado (SFT) sobre multiples datasets orientados a agentes, codigo, matematicas e instrucciones, junto con aprendizaje por refuerzo. Entre los datasets citados figuran Agent-Ark/Toucan-1.5M, nvidia/Nemotron-SFT-Agentic-v2, nvidia/Nemotron-SFT-SWE-v2, open-r1/codeforces, newfacade/LeetCodeDataset, allenai/IF_multi_constraints_upto5, nvidia/Nemotron-Instruction-Following-Chat-v1, open-r1/OpenR1-Math-220k y nvidia/Nemotron-Science-v1. El modelo emplea una tecnica de RL denominada GSPO (Group Sequence Policy Optimization), segun las etiquetas de la model card. No se especifican en la informacion disponible el numero total de tokens de entrenamiento ni la composicion exacta del dataset.

Una innovacion destacable es el sistema mneme-relay, que permite al modelo preparar un traspaso de contexto (handoff) hacia un modelo de mayor tamano cuando la tarea excede sus capacidades, lo que facilita arquitecturas de enrutamiento entre modelos locales y remotos.

## Capacidades

- Generacion de texto y conversacion multi-turno.
- Generacion de codigo, con buen rendimiento en tareas de programacion competitiva y generacion de codigo (LiveCodeBench, Codeforces, LeetCode).
- Razonamiento matematico (AIME 2025 y 2026).
- Tool calling y function calling, con soporte para las categorias de BFCL v3.
- Salida estructurada (structured output), util para integracion en pipelines que requieren JSON u otros formatos validables.
- Capacidades de agente y razonamiento multi-paso.
- Seguimiento de instrucciones, incluidas restricciones multiples (IFBench, Multi-IF).
- Preparacion de handoff a un modelo mayor mediante mneme-relay.
- Capacidades multilingues limitadas al ingles.

## Casos de uso

- Generacion de codigo en produccion: el modelo puede integrarse en pipelines de CI/CD o asistentes de IDE para autocompletar y generar funciones, gracias a su rendimiento en LiveCodeBench (56,6% pass@1) y su soporte de salida estructurada.
- Agentes de automatizacion con tool calling: su puntuacion de 85,8% de precision macro en BFCL v3 lo hace adecuado para construir agentes que invocan APIs y funciones externas de forma fiable.
- Asistente local de programacion: al tener solo 2,5B parametros activos, puede desplegarse en estaciones de trabajo con GPU de consumo, ofreciendo asistencia de codigo sin depender de la nube.
- Razonamiento matematico asistido: con un 67,1% Avg@8 en AIME 2025+2026, sirve para tutoria o resolucion de problemas matematicos paso a paso.
- Enrutamiento hibrido local-remoto: mediante mneme-relay, el modelo puede atender consultas sencillas localmente y preparar un handoff a un modelo mayor para tareas complejas, optimizando costes.
- Extraccion de datos estructurados: su capacidad de salida estructurada permite convertir texto libre en JSON validado para procesos ETL o integracion en bases de datos.
- Seguimiento de instrucciones con restricciones: util en generacion de informes o respuestas que deben cumplir multiples condiciones de formato y contenido.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (BF16), no verificados de forma independiente:

| Benchmark | Metrica | Valor |
|---|---|---|
| LiveCodeBench v6 (test6, 16K) | Pass@1 (%) | 56,6 |
| AIME 2025 + 2026 (16K) | Avg@8 (%) | 67,1 |
| BFCL v3 core (11 categorias single-turn, 4K) | Precision macro (%) | 85,8 |
| IFBench (16K) | Prompt strict (%) | 56,3 |
| MMLU-Pro (1.008 preguntas, 16K) | Exact match (%) | 78,5 |
| Multi-IF (300 dialogos en ingles, 8K por turno) | Mean prompt strict (%) | 78,9 |

## Requisitos de hardware

- VRAM estimada para inferencia: con 15B parametros totales, en BF16 se requieren aproximadamente 30 GB de VRAM; en cuantizacion de 8 bits, unos 15-16 GB; en 4 bits, unos 8-9 GB (estimaciones orientativas, no confirmadas por el autor).
- Dado que solo se activan ~2,5B parametros por token, el coste computacional por token es inferior al de un modelo denso de 15B, lo que reduce la latencia.
- GPU recomendadas: A100 o H100 para BF16 sin cuantizar; RTX 4090 (24 GB) para BF16 ajustado o cuantizacion de 8 bits; GPUs de consumo con 8-12 GB para cuantizacion de 4 bits.
- Cabe en GPU de consumo (RTX 3090, RTX 4090, series 40/50) si se cuantiza adecuadamente.
- Opciones de despliegue: transformers (libreria declarada); otras opciones como vLLM, llama.cpp, Ollama o TGI no se confirman en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| mneme-1 Preview | ~15B | ~2,5B | no disponible | Apache 2.0 | Finetune de MiniCPM5, enfocado a agentes y codigo |
| MiniCPM5-15B-A2.5B (base) | ~15B | ~2,5B | no disponible | no disponible | Modelo base sin el ajuste de mneme |
| Alternativas MoE de tamano similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados en la informacion proporcionada |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparacion cuantitativa fiable.

## Limitaciones y advertencias

- Version "preview": se trata de una version preliminar, sujeta a cambios y sin garantias de estabilidad para produccion.
- Solo soporta ingles; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- Los resultados de benchmarks son declarados por el autor y no han sido verificados de forma independiente.
- Riesgo de alucinacion inherente a los modelos de lenguaje, especialmente en tareas de razonamiento abierto.
- No se especifican sesgos conocidos ni la composicion detallada del dataset de entrenamiento, lo que dificulta evaluar sesgos.
- La longitud de contexto no esta documentada, lo que limita la planificacion de casos de uso con ventanas largas.
- Aunque la licencia es Apache 2.0 (permite uso comercial), conviene revisar las condiciones del modelo base MiniCPM5.
- El sistema mneme-relay requiere un modelo mayor disponible para el handoff, lo que anade dependencia externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TheRofli/mneme-1-15B-A2.5B-preview
- Modelo base MiniCPM5-15B-A2.5B: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Informe tecnico: https://huggingface.co/TheRofli/mneme-1-15B-A2.5B-preview/blob/main/docs/TECHNICAL_REPORT.md
- Benchmarks: https://huggingface.co/TheRofli/mneme-1-15B-A2.5B-preview/blob/main/docs/BENCHMARK.md
- Limitaciones: https://huggingface.co/TheRofli/mneme-1-15B-A2.5B-preview/blob/main/docs/LIMITATIONS.md
- System prompt de mneme-relay: https://huggingface.co/TheRofli/mneme-1-15B-A2.5B-preview/blob/main/mneme_relay_system_prompt.txt
