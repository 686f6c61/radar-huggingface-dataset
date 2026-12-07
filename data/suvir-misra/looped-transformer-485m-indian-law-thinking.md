# Suvir-Misra/Looped-Transformer-485M-Indian-Law-Thinking

## Resumen

Vidhi-Mitra-Loop-485M-2026-v1.8 es un modelo de lenguaje especializado en derecho indio, desarrollado por Suvir-Misra y publicado bajo licencia Apache 2.0. Se construye sobre una arquitectura Looped Transformer nativa en MLX: 8 capas fisicas con normalizacion sandwich que se ejecutan en 3 pasadas recurrentes, dando una profundidad virtual de 24 capas, con un contexto de 4096 tokens y un vocabulario ByteLevel BPE de 32.000 entradas. El checkpoint exportado en formato Llama (safetensors) contiene 1.298.761.728 parametros, aunque el autor describe el modelo base como de 485M, lo que sugiere que el desplegado como 24 capas desenrolladas triplica el recuento de parametros fisicos.

El modelo aborda un nicho muy concreto: la asistencia en razonamiento juridico indio, cubriendo GST/GSTAT, aduanas, PMLA, SEBI, derecho penal (BNS/BNSS/BSA), proteccion del consumidor (CPA 2019), RERA, derecho municipal, adjudicaciones judiciales en 7 partes, solicitudes estatutarias y abstencion calibrada. Su entrenamiento combina preentrenamiento continuado sobre sentencias del Tribunal Supremo y tribunales superiores indios de 2026, un SFT con objetivo dual de traza y veredicto, y una etapa de RLTT (Reward Latent Thought Trajectories) que asigna credito denso a cada una de las tres pasadas recurrentes.

Su relevancia actual radica en dos frentes: por un lado, demuestra que un modelo de menos de 500M de parametros fisicos puede alcanzar un 92% de PASS en un benchmark manual de 25 casos juridicos cuando se combinan arquitectura recurrente, datos de dominio y post-entrenamiento con recompensas latentes; por otro, es un ejemplo practico de despliegue nativo en Apple Silicon mediante MLX, con un motor de decodificacion con cache KV exacta para arquitecturas looped.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped Transformer (8 capas fisicas sandwich-normalized x 3 pasadas recurrentes = 24 de profundidad virtual); exportado como Llama desenrollado de 24 capas |
| Parametros totales | 1.298.761.728 (checkpoint safetensors); modelo base descrito como 485M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato Llama HF), libreria MLX |

## Arquitectura y entrenamiento

La arquitectura es un Looped Transformer con 8 capas fisicas, normalizacion sandwich, un adaptador de reinyeccion del embedding de entrada, embeddings de profundidad por bucle y 3 pasadas recurrentes que comparten pesos. El vocabulario es ByteLevel BPE de 32.000 tokens. Para su publicacion en Hugging Face el modelo se exporta como un Llama desenrollado de 24 capas (2,4 GB), lo que permite cargarlo con herramientas compatibles con el formato Llama aunque el grafo real sea recurrente. El entrenamiento se organiza en tres etapas: preentrenamiento continuado (CPT) sobre sentencias y ordenes revisadas del Tribunal Supremo, tribunales superiores y GSTAT de 2026; un SFT ampliado con objetivo dual normalizado por longitud (0,40 x L_trace + 0,60 x L_verdict) sobre 4.443 ejemplos de entrenamiento y 283 de validacion, con val_loss que baja de 0,4726 a 0,2578; y una etapa de RLTT (arXiv:2602.10520) que asigna credito denso a las tres pasadas recurrentes con pesos [0,20, 0,35, 0,45], anade recompensa de refinamiento latente y anclaje KL.

La innovacion tecnica principal es el motor de inferencia `generate_kv.py`, que implementa decodificacion con cache KV exacta para el LoopedTransformerLM (aceleracion de 10 a 20 veces), bloqueo anti-repeticion de 6-gramas y presupuestos dinamicos de tokens en test-time (450 a 820 tokens). El modelo incorpora ademas etiquetas think para el modo de razonamiento, segun la model card.

## Capacidades

- Generacion de texto juridico en ingles centrada en el ordenamiento indio.
- Razonamiento multi-paso con etiquetas think y presupuesto dinamico de tokens (450 a 820).
- Adjudicacion judicial estructurada en 7 partes (aplicable a los casos 1 a 8 del benchmark).
- Redaccion de solicitudes estatutarias y proformas (casos 9 a 15).
- Respuesta a preguntas sobre normativa de 2026 y QA juridico basico (casos 16 a 20).
- Abstencion calibrada: el modelo esta entrenado para no responder cuando no dispone de base normativa suficiente (casos 21 a 25).
- Cobertura de dominios: GST/GSTAT, aduanas, PMLA, SEBI, BNS/BNSS/BSA, CPA 2019, RERA y derecho municipal.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes: no disponible de forma explicita.
- Capacidades multilingues: solo ingles.
- Vision o audio: no disponible.

## Casos de uso

- Asistencia a despachos de abogados tributarios: el modelo puede redactar borradores de adjudicaciones GST/GSTAT en 7 partes, aprovechando su entrenamiento especifico sobre ordenes revisadas y su contexto de 4096 tokens para incorporar hechos, normativa y conclusion.
- Generacion de proformas y solicitudes estatutarias: entrenado explicitamente en los casos 9 a 15 del benchmark, puede producir plantillas de solicitudes bajo CPA 2019, RERA o derecho municipal con estructura formal.
- Triaje de consultas legales: gracias a la abstencion calibrada, puede clasificar consultas fuera de su dominio (por ejemplo, derecho no indio) y derivarlas a un humano en lugar de alucinar, lo que lo hace util como primera capa en un pipeline de atencion juridica.
- Formacion interna en despachos: servir como generador de explicaciones paso a paso sobre secciones concretas (por ejemplo, "Section 112(8) CGST pre-deposit") con trazabilidad de razonamiento en las etiquetas think.
- Investigacion academica sobre arquitecturas recurrentes: el checkpoint exportado en formato Llama permite estudiar el efecto del looped transformer y del RLTT en tareas de dominio, comparandolo con un transformer plano de tamano similar.
- Despliegue en portatiles Apple Silicon: la integracion nativa con MLX y el motor `generate_kv.py` permiten ejecutar el modelo en local sin GPU dedicada, util para prototipos y demos en entornos con recursos limitados.
- Preprocesamiento en pipelines de compliance: puede resumir y estructurar hechos de expedientes PMLA o SEBI antes de pasarlos a un modelo mayor o a un revisor humano.

## Benchmarks y rendimiento

El autor publica una progresion sobre un benchmark manual de 25 casos (`test_cases_manual_25.txt`) que cubre adjudicaciones en 7 partes, solicitudes estatutarias, resoluciones de 2026 y abstencion calibrada:

| Version | Estrategia | PASS | PARTIAL | FAIL |
|---|---|---:|---:|---:|
| v1.3 | CPT diverso 8h + SFT + GRPO | 4/25 (16%) | 10/25 | 11/25 |
| v1.4 | Replay mixto + SFT de reparacion dirigida | 14/25 (56%) | 7/25 | 4/25 |
| v1.5 | Nuevos datasets (8.944 ej.) + gap plugging | 12/25 (48%) | 9/25 | 4/25 |
| v1.6 | SFT limpio de gap plugging + RLTT | 18/25 (72%) | 7/25 | 0/25 |
| v1.8 | Corpus limpio ampliado + SFT extendido (400) + RLTT | 23/25 (92%) | 2/25 | 0/25 |

No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El benchmark del autor es un conjunto manual de 25 casos, sin comparacion con modelos de referencia externos.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint safetensors ocupa 4,5 GB en el repositorio y el export Llama desenrollado 2,4 GB; en FP16 el modelo de 1.298M parametros requiere aproximadamente 2,6 GB de pesos mas cache KV para 4096 tokens. No se han publicado cifras oficiales de VRAM.
- GPU recomendadas: no disponible; el modelo esta disenado para MLX, es decir, Apple Silicon (M1/M2/M3/M4). No se documenta soporte para CUDA.
- Cabe en GPU de consumo: si, en cualquier Mac con Apple Silicon con memoria unificada suficiente (8 GB o mas segun el checkpoint). En GPU NVIDIA de consumo no se ha validado.
- Opciones de despliegue: MLX nativo mediante `scripts/run_test_cases.py` y `generate_kv.py`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; el autor solo indica una aceleracion de 10 a 20 veces gracias a la cache KV exacta frente a decodificacion sin cache.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vidhi-Mitra-Loop-485M-2026-v1.8 | 1.298M en checkpoint (485M base) | 4096 | Derecho indio, looped transformer, MLX | Apache 2.0 | Hugging Face |
| Modelos legales genericos de 1-3B (no disponibles en la informacion) | no disponible | no disponible | Legal generalista | no disponible | no disponible |
| Llama 3.2 1B (referencia de tamano) | 1.240M | 128k | Proposito general | Llama 3.2 Community License | Hugging Face / Meta |

No se dispone de comparaciones publicadas con modelos legales indios de tamano equivalente en la informacion proporcionada. La comparativa con Llama 3.2 1B se incluye solo como referencia de orden de magnitud en parametros, no de rendimiento juridico.

## Limitaciones y advertencias

- Entrenado exclusivamente en ingles; no soporta hindi ni otras lenguas oficiales de la India.
- Benchmark de evaluacion de solo 25 casos manuales, lo que limita la significacion estadistica del 92% de PASS.
- No se han publicado resultados en benchmarks estandar, por lo que no es posible comparar su rendimiento con modelos legales de referencia.
- Riesgo de alucinacion en citas normativas: aunque la abstencion calibrada reduce el problema, el modelo puede generar referencias a secciones o sentencias inexistentes; requiere verificacion humana.
- Sesgos potenciales derivados del corpus de sentencias de 2026 (Kanoon, GSTAT), que puede sobrerrepresentar ciertos tribunales o interpretaciones.
- Limitacion de contexto de 4096 tokens: expedientes largos deben trocearse.
- Requiere MLX y Apple Silicon para el motor de inferencia optimizado; no hay soporte documentado para CUDA, vLLM o llama.cpp, lo que limita el despliegue en produccion sobre GPU.
- La discrepancia entre los 485M declarados y los 1.298M del checkpoint safetensors debe tenerse en cuenta al planificar recursos.
- Licencia Apache 2.0 permite uso comercial, pero el modelo no sustituye asesoramiento juridico profesional y su uso en produccion exige supervision humana.

## Enlaces

- Hugging Face: https://huggingface.co/Suvir-Misra/Looped-Transformer-485M-Indian-Law-Thinking
- Paper RLTT: arXiv:2602.10520 (referenciado en la model card)
- Repositorio de scripts de inferencia: `scripts/run_test_cases.py`, `generate_kv.py` (incluidos en el repositorio del modelo)
- Benchmark manual: `test_cases_manual_25.txt` (incluido en el repositorio del modelo)
- MLX (framework de Apple): https://github.com/ml-explore/mlx
