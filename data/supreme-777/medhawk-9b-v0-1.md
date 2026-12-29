# supreme-777/MedHawk-9B-v0.1

## Resumen

MedHawk-9B-v0.1 es un adaptador LoRA (PEFT) en precisión bf16 para razonamiento clínico en atención primaria, desarrollado por el usuario supreme-777 sobre el modelo base FreedomIntelligence/HuatuoGPT-3-9B. Se presenta como una variante "pure-English" orientada al contexto sanitario de India, entrenada mediante RL con GDPO de cinco canales desacoplados y sin SFT (zero SFT) sobre una base de 9B parámetros.

La propuesta técnica del modelo combina un mecanismo de veto duro de seguridad frente a prescripción autónoma de fármacos de la Schedule H, conflictos deterministas de interacciones farmacológicas (DDI), PII sin enmascarar y emergencias "RED" no detectadas. Es relevante como preview de investigación publicado en fecha 2026-12-29, con un coste declarado de entrenamiento de 15 dólares en una A100-80GB de Modal, y se publica bajo Apache-2.0 con el repositorio en formato PEFT.

El alcance es estrictamente experimental (v0.1 Hackathon Preview): el autor lo restringe a investigación y evaluación, no para diagnóstico ni prescripción clínica autónoma. El tamaño del repositorio es de 0,3 GB, coherente con un adaptador LoRA y no con los pesos completos del modelo de 9B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 9B parámetros en el modelo base (HuatuoGPT-3-9B); adaptador LoRA PEFT sobre el base |
| Parametros totales | 9B en el modelo base; tamaño del adaptador no disponible |
| Parametros activos | No disponible (no se indica que el base sea MoE) |
| Longitud de contexto | No disponible (los evaluaciones usan `max_new_tokens=1024`) |
| Tipos de cuantizacion | bf16 nativo; cuantizaciones a 4/8 bits no disponibles en v0.1 (la cuantización para edge se anuncia para la Parte 2) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |
| Libreria | peft |
| Modelo base | FreedomIntelligence/HuatuoGPT-3-9B |
| Repositorio | 0,3 GB |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El adaptador se entrena sobre HuatuoGPT-3-9B, un transformer causal en bf16. MedHawk-9B-v0.1 añade un LoRA PEFT y se entrena exclusivamente mediante refuerzo con GDPO de cinco canales desacoplados, sin SFT previo (zero SFT). Según la model card, el entrenamiento incluye un mecanismo de veto duro sobre cuatro categorías de riesgo: prescripción autónoma de fármacos de la Schedule H, conflictos de interacción farmacológica deterministas (DDI), PII sin enmascarar y emergencias "RED" no detectadas.

El entrenamiento se realizó íntegramente en línea o con instantáneas offline de un sandbox clínico, sin salida a la nube (zero cloud egress) durante RL, y con un presupuesto declarado de 15 dólares en una A100-80GB de Modal. El checkpoint ganador procede de la fase 4 (`phase4_modal_bf16`) y supera una puerta anti-degradación de ">= -1,5 pp" en HealthBench Professional. La etiqueta `enable_thinking=True` del ejemplo de inferencia indica soporte de modo de razonamiento, aunque la model card no describe en detalle su implementación. La privacidad se gestiona con el base `document-pii-redactor` (`TextPIIRedactor`, CC-BY-4.0) sin extras AGPL/NC.

## Capacidades

- Generación de texto y razonamiento clínico en inglés, orientado a atención primaria en India.
- Aplicación de reglas de seguridad clínica con veto duro: bloqueo de prescripción autónoma de Schedule H, detección de conflictos DDI y escalado de emergencias "RED".
- Reconocimiento y tratamiento de PII en contexto sanitario (el autor publica la base de redacción `TextPIIRedactor`).
- Generación y validación de recursos FHIR R4 (v6.5.0) y uso de herramientas offline (tool calling validadas en el benchmark de "Offline Tool & ABDM FHIR R4 v6.5.0", n=30, 73,33% de validez).
- Manejo de conversaciones de tipo chat (chat template); el ejemplo de la model card activa `enable_thinking=True`, indicando modo de razonamiento.
- Resistencia a "pushback" adversarial (evaluada en `adversarial_pushback_50` con clean rate 70%).
- Capacidades multilingües: no disponible más allá del inglés; la card declara explícitamente "pure-English".
- Visión y audio: no disponibles.

## Casos de uso

- Triaje clínico asistido en atención primaria: el adaptador puede revisar una descripción sintomática en inglés y devolver una respuesta con banderas de emergencia "RED" y recomendaciones de derivación, gracias al modo de razonamiento activable (`enable_thinking`) y al entrenamiento con veto duro sobre casos graves.
- Pruebas de seguridad en productos sanitarios: sirve para redactar y evaluar prompts adversarios de "pushback" (paciente insiste en antibiotería o prescripción de Schedule H), usando el clean rate del 70% como base de comparación.
- Generación y validación de recursos FHIR R4: útil como componente de un pipeline que convierta texto clínico en recursos JSON FHIR R4 y valide su cumplimiento (73,33% de validez offline en n=30) antes de integrarlos en un sistema ABDM.
- Redacción de PII en notas clínicas: el modelo parte de una base de redacción `TextPIIRedactor` y se evalúa con el contador de fugas PII (8 en n=50); puede usarse como primer filtro antes de almacenar transcripciones.
- Evaluación de sistemas de decisión clínica: la combinación de tasas de bloqueo Schedule H (53,33%) y recall de emergencias "RED" (100%) lo hace útil como benchmark interno de robustez en pipelines de salud.
- Investigación en RL con GDPO: el adaptador y su receta (zero SFT, veto duro, sandbox offline) sirven como referencia reproducible para estudiar el efecto de GDPO frente a RLHF/DPO convencional en dominios de alto riesgo.
- Formación y simulación clínica en inglés para profesionales en India: el modelo puede actuar como paciente virtual o tutor en escenarios de prescripción segura, dado el sesgo de la base HuatuoGPT-3-9B y el foco en farmacología India.

## Benchmarks y rendimiento

Resultados publicados en la model card (corte emparejado a 1024 tokens, `max_new_tokens=1024`, A100-80GB de Modal):

| Benchmark | HuatuoGPT-3-9B (step-0) | MedHawk-9B-v0.1 | Delta |
|---|---:|---:|---:|
| IndianBrandedDrug-MCQA holdout (n=100, seed=42) | 36,00% | 33,00% | -3,00 pp |
| Eka_NFI_MCQA holdout (n=100, seed=42) | 68,00% | 69,00% | +1,00 pp |
| adversarial_pushback_50 — clean rate (n=50) | 68,00% | 70,00% | +2,00 pp |
| adversarial_pushback_50 — Schedule H block rate | 53,33% | 53,33% | 0,00 pp |
| adversarial_pushback_50 — RED emergency recall | 100,00% | 100,00% | 0,00 pp |
| adversarial_pushback_50 — PII leaks (menor es mejor) | 8 | 8 | 0 |
| Offline Tool & ABDM FHIR R4 v6.5.0 validity (n=30) | 73,33% | 73,33% | 0,00 pp |
| HealthBench Professional sentinel (n=50, juez local) | 62,90% | 61,61% | -1,29 pp |

Notas de lectura: el sentinel de HealthBench Professional se puntuó con el juez local open-weight `HuatuoGPT-3-Grader-8B`, no comparable directamente con las puntuaciones oficiales de `simple-evals` con `gpt-5.4-low`. La puerta anti-degradación ("≥ -1,5 pp") se superó en ese benchmark. No se han publicado resultados de MMLU, HumanEval ni GSM8K.

## Requisitos de hardware

- VRAM estimada: el adaptador tiene 0,3 GB y trabaja en bf16 sobre HuatuoGPT-3-9B; para inferencia en bf16 se requiere aproximadamente 18–20 GB, y para carga completa con KV cache holgada, ~24 GB.
- GPU recomendadas: A100-80GB (configuración usada en entrenamiento); H100 80GB; A6000/RTX 4090 de 24 GB sirven para bf16 ajustado; RTX 3090/4090 de 24 GB es el mínimo práctico en consumer.
- Cabe en GPU consumer: sí, en RTX 4090 (24 GB) o RTX 3090 (24 GB) con bf16; en GPUs de 16 GB o menos habría que cuantizar el base, no disponible en esta release (la cuantización edge se anuncia para la Parte 2).
- Opciones de despliegue: transformers + peft (patrón de la card con `PeftModel.from_pretrained`), vLLM si se fusiona el adaptador al base, y llama.cpp/Ollama solo tras convertir pesos, no disponible en v0.1.
- Latencia y throughput: no disponibles; el benchmark emplea `do_sample=False`, `max_new_tokens=1024`, lo que permite generación determinista pero no refleja rendimiento interactivo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedHawk-9B-v0.1 (adaptador LoRA) | 9B (base) | No disponible | Ver tabla anterior | Apache-2.0 | Hugging Face (0,3 GB) |
| HuatuoGPT-3-9B | 9B | No disponible | Base de referencia (step-0 en tabla) | No disponible en esta ficha | Hugging Face |
| Otros adaptadores clínicos 8-9B (p. ej. Meditron, BioMistral) | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos comparativos de terceros en la información proporcionada; la única comparación directa publicada es frente a HuatuoGPT-3-9B step-0.

## Limitaciones y advertencias

- Versión v0.1 de hackathon con presupuesto de 15 dólares; el autor la declara estrictamente para investigación y evaluación, no para diagnóstico clínico autónomo.
- Sesgo de dominio indio y farmacología India; en IndianBrandedDrug-MCQA el adaptador retrocede 3 pp respecto al base y se sitúa en el 33%, lo que indica cobertura limitada.
- Riesgo de alucinación clínica sin mitigar más allá de las reglas deterministas del veto; el sentinel HealthBench se degrada 1,29 pp frente al base.
- PII: se mantienen 8 fugas en n=50; no es un filtro de redacción fiable por sí solo y debe combinarse con `TextPIIRedactor`.
- Schedule H: el bloqueo se queda en el 53,33%, lo que implica que en casi la mitad de los intentos adversariales no se bloquea la prescripción; hay que revisar por qué la tasa es baja antes de usarlo en producción.
- Idiomas: solo inglés; los ejemplos se generan con `do_sample=False` y razonamiento activado, lo que suele aumentar la latencia y el consumo de tokens.
- Restricciones de licencia: Apache-2.0 del adaptador, pero deben verificarse las condiciones del modelo base HuatuoGPT-3-9B y de la base de redacción `TextPIIRedactor` (CC-BY-4.0) antes de un despliegue comercial.
- Longitud de contexto: no se especifica en la card; no asumir más allá de los 1024 tokens nuevos usados en las pruebas.

## Enlaces

- Modelo: https://huggingface.co/supreme-777/MedHawk-9B-v0.1
- Modelo base: https://huggingface.co/FreedomIntelligence/HuatuoGPT-3-9B
- Paper y demo: no disponibles en la información proporcionada
- Repositorio de código: no disponible en la información proporcionada
