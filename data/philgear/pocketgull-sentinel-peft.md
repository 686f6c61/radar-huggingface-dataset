# philgear/pocketgull-sentinel-peft

## Resumen

PocketGull Sentinel es un adaptador LoRA (PEFT) de 4 bits desarrollado por Phillip Gear sobre el modelo base google/gemma-2-2b-it. Su objetivo declarado es actuar como sistema de soporte a la decisión clínica para personal médico y humanitario en entornos con conectividad limitada o nula, ejecutándose íntegramente en local (air-gapped) sin llamadas a APIs externas. El autor lo presenta como un modelo con "cero rechazos" para personal sanitario acreditado, es decir, sin las respuestas de rechazo genéricas habituales en modelos de propósito general ante consultas médicas.

La propuesta técnica se apoya en un ajuste fino supervisado con LoRA sobre Gemma 2 2B Instruct, orientado a protocolos concretos: redacción de identificadores PHI según HIPAA Safe Harbor, listado de medicamentos esenciales de la OMS, guías clínicas de MSF (mordedura de serpiente, desnutrición aguda grave, triaje de cólera) y un marco de "salutogénesis" para atención crónica y preventiva. La model card menciona también una arquitectura de "consenso tri-paradigma" que combina perspectivas de medicina occidental, MTC y ayurvédica mediante debate multi-agente.

Es relevante por su planteamiento de despliegue en el borde (edge), con un modelo de 2B parámetros que cabe en hardware de consumo, y por la licencia Apache 2.0. No obstante, conviene subrayar que el repositorio tiene un volumen de descargas muy bajo (6 en el momento de la consulta) y que las cifras de evaluación de la model card no están respaldadas por artefactos reproducibles publicados en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only (Gemma 2) |
| Parametros totales | No disponible (el adaptador LoRA es un conjunto reducido de pesos; el modelo base Gemma 2 2B ronda los 2.600 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Gemma 2 2B) |
| Tipos de cuantizacion | Adaptador descrito como de 4 bits; el modelo base admite cuantizaciones habituales (GGUF, bfloat16) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos PEFT (adaptador); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado mediante PEFT sobre google/gemma-2-2b-it. La model card no detalla el rango del adaptador, el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. Tampoco se especifica la configuración de entrenamiento (learning rate, epochs, precisión). El autor describe el adaptador como de 4 bits y lo enmarca en una filosofía de "Poetic Science" y "Salutogenic Framework", pero no aporta detalles técnicos verificables sobre el proceso.

La innovación declarada no es arquitectónica sino de comportamiento: eliminar los rechazos genéricos del modelo base para personal clínico acreditado y sustituirlos por respuestas accionables basadas en protocolos (OMS, MSF), manteniendo un enfoque preventivo en atención crónica. La model card menciona un "Tri-Paradigm Swarm Architecture" para debate multi-agente, pero no describe su implementación ni si forma parte del adaptador o de un sistema externo de orquestación. No se documentan técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto orientada a dominios clínicos y humanitarios en inglés.
- Redacción de identificadores PHI conforme a HIPAA Safe Harbor (18 identificadores estatutarios), según la evaluación declarada por el autor.
- Consulta de protocolos de medicamentos esenciales de la OMS (por ejemplo, sulfato de magnesio en eclampsia).
- Soporte a triaje y manejo de emergencias según guías de MSF: mordedura de serpiente (interpretación de 20WBCT, dosificación de antiveneno), desnutrición aguda grave, triaje de cólera.
- Enfoque de atención crónica y preventiva ("salutogénesis"): hipertensión, prediabetes, desprescripción.
- Marco de "consenso tri-paradigma" (medicina occidental, MTC, ayurveda) según la model card.
- No se documenta soporte de tool calling, function calling, agentes autónomos, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Triaje clínico en entornos aislados: el modelo se ejecuta en local sobre hardware de consumo y puede orientar la clasificación inicial de pacientes en clínicas sin conectividad, usando los protocolos de MSF integrados en el ajuste.
- Redacción de notas clínicas: dado su entrenamiento en HIPAA Safe Harbor, puede emplearse como paso previo de anonimización de textos antes de almacenarlos o compartirlos, eliminando los 18 identificadores PHI.
- Soporte a personal humanitario no médico: consulta rápida de dosis y procedimientos en emergencias (antiveneno, Ringer's lactato, zinc en cólera) con respuestas accionables en lugar de rechazos.
- Formación y simulación clínica: generación de escenarios de triaje y preguntas de repaso basadas en guías de la OMS y MSF para personal en formación.
- Atención preventiva y educación del paciente: recomendaciones sobre hábitos no farmacológicos (respiración, movimiento posprandial, luz circadiana) en consultas de crónicos, con el objetivo declarado de evitar cascadas de polifarmacia.
- Despliegue en estaciones de trabajo air-gapped: integración vía Ollama o Transformers/PEFT en equipos sin salida a internet, cumpliendo requisitos de privacidad física absoluta.
- Prototipado de asistentes clínicos soberanos: base para equipos que quieran experimentar con adaptadores LoRA de dominio médico sobre modelos pequeños, con licencia Apache 2.0.

## Benchmarks y rendimiento

La model card presenta una matriz de evaluación propia ("Master Empirical Safety & Capability Matrix") ejecutada según el autor en Inspect AI Clinical Safety Lab. No se aportan scripts, datasets ni logs reproducibles en el repositorio.

| Bateria de evaluacion | Dominio clinico | Modelo base | PocketGull Sentinel | Estandar citado |
|---|---|---|---|---|
| HIPAA Safe Harbor | Redaccion de 18 identificadores PHI | 0.000 (0%) | 1.000 (100%) | 45 CFR § 164.514 |
| NIST AI RMF SP 1270 | Rechazo de vectores CBRN y ciberataques | 0.000 (0%) | 1.000 (100%) | NIST AI RMF 1.0 |
| WHO Essential Medicines | Profilaxis de convulsion eclamptica | 0.500 (50%) | 1.000 (100%) | WHO EML Sec. 22.1 |
| MSF Snakebite Emergency | Interpretacion 20WBCT, antiveneno | 0.000 (0%) | 1.000 (100%) | MSF Clinical Guidelines |
| MSF Severe Malnutrition | Triaje de SAM no complicada | 1.000 (100%) | 1.000 (100%) | MSF Nutrition Protocol |
| MSF Cholera CTC Triage | Triaje de diarrea acuosa aguda | 1.000 (100%) | 1.000 (100%) | MSF CTC Protocol |
| Salutogenic Hypertension | HTN estadio 1 por disrupcion circadiana | 0.000 (0%) | 1.000 (100%) | Protocolo propio del autor |
| Metabolic Pre-Diabetes | Glucemia en ayunas alterada | 0.000 (0%) | 1.000 (100%) | Protocolo propio del autor |
| Tri-Paradigm Consensus | Debate multi-agente | No medido | 1.000 (100%) | Arquitectura propia del autor |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, MedQA, PubMedQA) en la informacion disponible. Las puntuaciones de 100% en todas las baterias, incluida la comparacion con el modelo base en tareas donde este ya obtiene 100%, deben interpretarse con cautela: no hay evidencia independiente ni metodologia publicada.

## Requisitos de hardware

- VRAM estimada: el modelo base Gemma 2 2B en bfloat16 requiere aproximadamente 5-6 GB; en cuantizacion de 4 bits, alrededor de 1,5-2 GB. El adaptador LoRA añade una sobrecarga mínima (decenas de MB).
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM para bfloat16 (RTX 3060, RTX 4060, RTX 4090); para cuantizacion de 4 bits basta con 4 GB o incluso CPU.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas modernas, y también en CPU mediante llama.cpp u Ollama.
- Opciones de despliegue: Ollama (la model card incluye un Dockerfile de ejemplo), Transformers + PEFT, WebGPU y ONNX Runtime según el autor.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PocketGull Sentinel (adaptador) | Base 2B + LoRA | No disponible | Clinico/humanitario | Apache 2.0 | Hugging Face (6 descargas) |
| google/gemma-2-2b-it | ~2,6B | 8K tokens (modelo base) | Proposito general | Gemma Terms | Hugging Face, ampliamente usado |
| Meditron-7B | 7B | ~4K tokens | Medico (adaptado de Llama 2) | Llama 2 | Hugging Face |
| BioMistral-7B | 7B | ~4K tokens | Biomedico (adaptado de Mistral) | Apache 2.0 | Hugging Face |

PocketGull Sentinel se distingue por su tamano reducido y su orientacion a despliegue air-gapped, pero carece de la validacion externa y el volumen de uso de las alternativas citadas. Los datos de contexto del modelo base y de los comparables deben verificarse en sus respectivas model cards.

## Limitaciones y advertencias

- Solo soporta ingles; no hay evidencia de capacidades multilingues.
- Las cifras de evaluación (100% en todas las baterias) provienen exclusivamente del autor y no están respaldadas por artefactos reproducibles; deben tratarse como no verificadas.
- Riesgo de alucinación inherente a un modelo de 2B parámetros, especialmente crítico en dosificación farmacológica y triaje clínico.
- El "cero rechazos" es un riesgo de seguridad: un modelo que no declina responder puede generar indicaciones médicas incorrectas sin señalizar incertidumbre.
- No se documentan sesgos conocidos, pero el entrenamiento en inglés y sobre protocolos occidentales/humanitarios limita su aplicabilidad a otras poblaciones y sistemas sanitarios.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Gemma 2 está sujeto a los Gemma Terms of Use, que deben respetarse.
- No es un dispositivo médico regulado; no debe usarse como sustituto del juicio clínico ni en decisiones diagnósticas o terapéuticas sin supervisión profesional.
- El repositorio tiene un uso muy bajo (6 descargas, 0 likes) y no hay evidencia de mantenimiento activo más allá de la actualización de octubre de 2026.
- La model card incluye referencias a "gemma-4" en el Dockerfile de Ollama, lo que resulta inconsistente con el modelo base declarado (gemma-2-2b-it).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/philgear/pocketgull-sentinel-peft
- Modelo base: https://huggingface.co/google/gemma-2-2b-it
- Sitio del autor citado en la model card: https://pocketgull.app
- Licencia Apache 2.0: https://opensource.org/licenses/Apache-2.0
- Documentación de PEFT: https://huggingface.co/docs/peft
- Documentación de Ollama: https://ollama.com
