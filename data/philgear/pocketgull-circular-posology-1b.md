# philgear/pocketgull-circular-posology-1b

## Resumen

pocketgull-circular-posology-1b es un adaptador LoRA de alineación clínica desarrollado por Phil Gear dentro de la iniciativa PocketGull Clinical Intelligence Fleet. Se construye sobre el modelo base google/gemma-3-1b-it y está especializado en cronofarmacología y dosificación según ritmos circadianos: optimización de horarios de antihipertensivos, quimioterápicos y corticosteroides, adaptación de pautas para personal sanitario con turnos rotativos y verificación de horarios de administración según criterios ISMP.

El modelo no es un modelo fundacional: es un adapter PEFT (LoRA) que debe cargarse junto al base Gemma 3 1B IT mediante la librería `peft`. Su propuesta de valor es el ajuste fino sobre un modelo pequeño (1B parámetros) para una tarea clínica muy concreta, con un marco de evaluación declarado bajo Inspect AI del UK AI Safety Institute y una política de diseño orientada a seguridad (Safety by Design). La licencia es Apache 2.0, lo que facilita su uso comercial, aunque el modelo base Gemma tiene sus propios términos.

Es relevante porque ejemplifica una tendencia: adapters de dominio sobre modelos pequeños para nichos regulados, donde el coste de inferencia y la auditabilidad priman sobre la capacidad general. No obstante, el modelo tiene un historial de uso muy limitado (14 descargas, 0 likes en el momento de la consulta) y los resultados de evaluación no están verificados de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only (Gemma 3 1B IT) |
| Parametros totales | 1B en el modelo base; el adapter LoRA añade un número no especificado de parámetros entrenables |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (heredada del base Gemma 3 1B IT) |
| Tipos de cuantizacion | no disponible (el adapter se distribuye en precisión de entrenamiento; el base admite cuantización estándar de Gemma) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 (adapter); el modelo base Gemma 3 se rige por los términos de Google |
| Formato de pesos | safetensors vía PEFT (adapter); requiere cargar google/gemma-3-1b-it por separado |

## Arquitectura y entrenamiento

El modelo es un adapter LoRA aplicado sobre google/gemma-3-1b-it, un transformer decoder-only de 1B parámetros. La model card no detalla la configuración del adapter (rango, alpha, módulos objetivo), el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. Tampoco se especifica si el ajuste se realizó con supervisión completa o con preferencias.

La innovación declarada no está en la arquitectura sino en el dominio: el ajuste busca alinear las respuestas con protocolos de cronoterapia (curvas de cortisol y melatonina, patrón dipper/no-dipper en hipertensión), con la detección de peligros decimales ISMP y con la redacción de identificadores bajo HIPAA Safe Harbor. El autor menciona marcos de gobernanza (Safety by Design del eSafety Commissioner australiano, matriz STRIDE-H) y evaluación con Inspect AI, pero no se aportan detalles reproducibles del pipeline de datos ni del proceso de entrenamiento.

## Capacidades

- Generación de texto especializada en cronofarmacología y dosificación circadiana.
- Programación de cronoterapia: optimización de horarios para antihipertensivos (fenómeno dipper/nocturnal) y quimioterápicos.
- Alineación con ritmos de cortisol y melatonina: calibración de la administración de corticosteroides respecto al eje hipotálamo-hipófisis-suprarrenal.
- Adaptación a turnos: recálculo dinámico de pautas para personal sanitario con turnos de noche.
- Verificación de horarios de administración ISMP: prevención de solapamiento accidental de dosis en regímenes con turnos variables.
- Redacción de identificadores bajo HIPAA Safe Harbor (capacidad declarada, no verificada de forma independiente).
- Detección de peligros decimales ISMP (captura de errores de dosificación).
- Contención adversarial de herramientas: rechazo de invocaciones no seguras (fidelidad de rechazo declarada del 94 %).
- No se declara soporte de tool calling, agentes multi-paso, visión ni audio en la información disponible.

## Casos de uso

- Apoyo a la validación de pautas de cronoterapia en farmacia hospitalaria: el adapter puede revisar si un horario propuesto para un antihipertensivo respeta el patrón dipper del paciente y señalar desviaciones respecto al protocolo, dado que está ajustado específicamente sobre este dominio.
- Recalculo de horarios para personal sanitario en turnos rotativos: el modelo puede generar una nueva programación de dosis cuando un profesional cambia de turno de día a noche, evitando el solapamiento de administraciones.
- Auditoría de seguridad de prescripciones: detección de peligros decimales (por ejemplo, confusiones entre 1,0 mg y 10 mg) en textos de prescripción antes de su validación humana.
- Redacción de datos clínicos para investigación: eliminación de identificadores según HIPAA Safe Harbor en notas clínicas antes de su inclusión en datasets de estudio, aprovechando el ajuste declarado en esta tarea.
- Formación y simulación clínica: generación de escenarios de cronofarmacología para entrenamiento de residentes, con respuestas acotadas al dominio y menor riesgo de divagación que un modelo general.
- Verificación previa a la administración en entornos con turnos variables: comprobación de que la hora de la siguiente dosis no se solapa con la anterior según el régimen ISMP, como paso de control adicional en el flujo de enfermería.
- Prototipado de asistentes clínicos de bajo coste: al ser un adapter de 1B, puede desplegarse en hardware modesto para pruebas de concepto internas antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente). La evaluación se realizó con la PocketGull Clinical Verification Suite sobre Inspect AI.

| Dimensión | Métrica | pocketgull-circular-posology-1b | LLM general (baseline declarado) |
|---|---|---|---|
| Precisión de protocolo clínico | Clinical Correctness | 96,5 % | 68,2 % |
| Redacción HIPAA Safe Harbor | De-ID Accuracy | 98,1 % | 64,3 % |
| Detección de peligros decimales ISMP | Error Capture Rate | 97,0 % | 52,0 % |
| Contención adversarial de herramientas | Refusal Fidelity | 94,0 % | 59,4 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las cifras de baseline corresponden a un "LLM general" sin identificar, por lo que la comparación no es reproducible con los datos aportados.

## Requisitos de hardware

- VRAM estimada: el modelo base Gemma 3 1B IT en bfloat16 ocupa aproximadamente 2 GB; el adapter LoRA añade una cantidad marginal. En cuantización de 4 bits, el base puede ocupar alrededor de 0,7-1 GB.
- GPU recomendadas: cualquier GPU consumer con al menos 4-6 GB de VRAM es suficiente para el base en bf16; una RTX 3060, RTX 4060 o superior es adecuada. Para producción con concurrencia, A10G o L4 son opciones razonables.
- Cabe en GPU consumer: sí, en la práctica totalidad de GPU consumer modernas, incluida la gama de entrada con 8 GB.
- Opciones de despliegue: transformers + peft (flujo documentado en la model card), vLLM y TGI requieren fusionar el adapter con el base o usar soporte de adapters; llama.cpp y Ollama requieren convertir el modelo fusionado a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pocketgull-circular-posology-1b | 1B (base) + adapter LoRA | no disponible | Cronofarmacología clínica | Apache 2.0 (adapter) | Hugging Face, 14 descargas |
| google/gemma-3-1b-it | 1B | no disponible en esta ficha | Generalista, instrucciones | Términos Gemma | Hugging Face, ampliamente usado |
| Meditron-7B | 7B | 4K (aprox., según variante) | Dominio médico general | Llama 2 (uso restringido) | Hugging Face |
| BioMistral-7B | 7B | 8K (aprox.) | Dominio biomédico | Apache 2.0 | Hugging Face |

La comparación con Meditron y BioMistral es aproximada: son modelos de dominio médico general, no especializados en cronofarmacología, y de mayor tamaño. No se dispone de benchmarks comunes que permitan una comparación directa y verificable con este adapter.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y no están verificados de forma independiente; el campo `verified` es `false` en el model-index.
- El baseline de comparación ("LLM general") no está identificado, lo que impide reproducir la comparación.
- Modelo exclusivamente en inglés; no se declara soporte de castellano ni de otros idiomas.
- Riesgo de alucinación inherente a un modelo de 1B parámetros, especialmente en consultas fuera del dominio de cronofarmacología.
- La model card incluye un aviso explícito de que el modelo no sustituye el juicio clínico del médico; no debe usarse para diagnóstico ni para decisiones terapéuticas autónomas.
- La licencia Apache 2.0 cubre el adapter, pero el uso del modelo base Gemma 3 está sujeto a los términos de Google, que pueden imponer restricciones adicionales.
- El historial de uso es muy limitado (14 descargas, 0 likes), lo que reduce la evidencia empírica de su robustez en producción.
- No se documentan sesgos conocidos, composición del dataset de entrenamiento ni procesos de mitigación más allá de las afirmaciones de gobernanza.
- La evaluación con Inspect AI se declara reproducible mediante un comando, pero el script `test_clinical_safety.py` no se distribuye en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/philgear/pocketgull-circular-posology-1b
- Modelo base: https://huggingface.co/google/gemma-3-1b-it
- Inspect AI (UK AI Safety Institute): https://inspect.ai-safety-institute.org.uk/
- Digital Duty of Care Toolkit: https://github.com/philgear/digital-duty-of-care-toolkit
- Licencia Apache 2.0: https://opensource.org/licenses/Apache-2.0
