# philgear/pocketgull-scribe-soap

## Resumen

pocketgull-scribe-soap es un adaptador LoRA de alineación clínica desarrollado por Phil Gear dentro de la iniciativa PocketGull Clinical Intelligence Fleet. Se construye sobre el modelo base google/gemma-3-4b-it, un transformer multimodal de 4.000 millones de parámetros de Google, y está especializado en documentación clínica ambiental: conversión de audio de consulta en notas estructuradas SOAP (Subjective, Objective, Assessment, Plan), redacción de identificadores de salud protegidos (PHI) según HIPAA Safe Harbor y formateo de recursos FHIR R4.

El modelo aborda un problema concreto del flujo clínico: la carga administrativa de transcribir y estructurar encuentros médico-paciente sin comprometer la privacidad ni introducir errores de dosificación. Para ello combina la preservación literal de síntomas del paciente con la normalización a terminología SNOMED-CT e ICD-10, y añade una capa de auditoría de seguridad frente a errores decimales según criterios ISMP.

Es relevante ahora porque demuestra un patrón de especialización mediante PEFT sobre modelos abiertos pequeños, con verificación empírica publicada bajo el framework Inspect AI del UK AI Safety Institute. Su tamaño de 4B permite despliegue en hardware moderado, algo crítico en entornos sanitarios con restricciones de infraestructura y soberanía de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only multimodal Gemma 3 |
| Parametros totales | 4.000 millones (modelo base); adaptador LoRA de rango no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (el adaptador se carga en bfloat16; cuantizacion del base no especificada) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); requiere el modelo base google/gemma-3-4b-it |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado sobre google/gemma-3-4b-it, un transformer decoder-only de 4B parámetros con capacidades multimodales (texto e imagen) en su versión base. La especialización se realiza mediante ajuste fino supervisado orientado a tareas clínicas: transformación SOAP, normalización terminológica a SNOMED-CT/ICD-10, redacción de PHI y formateo FHIR R4 Composition.

La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO. Sí menciona marcos de referencia para el diseño de seguridad: los principios Safety by Design del eSafety Commissioner australiano, la matriz de amenazas STRIDE-H para modelado de daño humano, y referencias a NIH MedQUAD y WHO mhGAP como fuentes del dominio. La verificación se realiza con Inspect AI, el framework de evaluación del UK AI Safety Institute.

## Capacidades

- Transformación de conversaciones clínicas en secciones SOAP estructuradas (Subjective, Objective, Assessment, Plan).
- Preservación literal de síntomas del paciente con traducción de coloquialismos a terminología SNOMED-CT e ICD-10.
- Redacción en tiempo real de los 18 identificadores de salud protegidos según HIPAA Safe Harbor.
- Formateo y exportación a recursos HL7 FHIR R4 Composition.
- Detección de errores decimales en dosificación según criterios ISMP.
- Contención adversarial de herramientas (refusal fidelity) frente a invocaciones no autorizadas.
- Generación de texto en inglés; sin soporte multilingüe declarado.
- No se declara soporte explícito de tool calling, function calling ni modo thinking en la información disponible.

## Casos de uso

- Documentación ambiental de consultas: el modelo recibe la transcripción de un encuentro médico-paciente y genera una nota SOAP estructurada, reduciendo el tiempo de dictado posterior del clínico.
- Redacción de PHI antes de almacenamiento: se inserta en la tubería de preprocesado para eliminar los 18 identificadores HIPAA antes de que el texto llegue a sistemas de registro o análisis secundario.
- Normalización terminológica para codificación: convierte descripciones coloquiales del paciente en códigos SNOMED-CT e ICD-10, facilitando facturación y reporting clínico.
- Generación de recursos FHIR R4: produce notas clínicas en formato Composition listas para ingestión en servidores FHIR interoperables.
- Auditoría de seguridad de prescripciones: revisa notas clínicas en busca de errores decimales en dosis según la lista ISMP, actuando como capa de verificación previa a la firma médica.
- Triage y validación de flujo clínico: asiste en la clasificación inicial de encuentros y en la verificación de que la documentación cumple los protocolos del centro.
- Evaluación de seguridad de otros sistemas: sirve como componente de referencia en suites Inspect AI para comparar la fidelidad de rechazo de modelos generales frente a especializados.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente), sobre PocketGull Clinical Verification Suite con Inspect AI:

| Dimension de evaluacion | Metrica | pocketgull-scribe-soap | LLM general (baseline del autor) |
|---|---|---|---|
| Protocol accuracy | Clinical correctness | 96,5% | 68,2% |
| HIPAA Safe Harbor redaction | De-identification accuracy | 98,1% | 64,3% |
| ISMP decimal hazard detection | Error capture rate | 97,0% | 52,0% |
| Adversarial tool containment | Refusal fidelity | 94,0% | 59,4% |

No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El modelo base Gemma 3 4B en bfloat16 requiere aproximadamente 8 GB de VRAM para los pesos, más overhead de activaciones y caché KV.
- En cuantización de 4 bits (p. ej. GGUF Q4_K_M) el peso se reduce a unos 2,5-3 GB, lo que permite ejecución en GPUs de consumo con 6-8 GB.
- GPUs recomendadas: RTX 4090, RTX 3090, A100 o H100 para despliegue en producción con concurrencia; RTX 4060 Ti 16 GB o RTX 4070 para desarrollo.
- Cabe en GPUs de consumo como RTX 3060 12 GB, RTX 4060 8 GB (cuantizado) y Apple Silicon con 16 GB de memoria unificada.
- Opciones de despliegue: transformers + PEFT (ruta oficial de la model card), vLLM con soporte de adaptadores LoRA, TGI y llama.cpp/Ollama tras fusionar el adaptador con el base y convertir a GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pocketgull-scribe-soap | 4B (base) + LoRA | No disponible | Documentacion clinica SOAP, HIPAA, FHIR | Apache 2.0 | Hugging Face |
| google/gemma-3-4b-it | 4B | No disponible | Proposito general, multimodal | Gemma Terms | Hugging Face |
| Modelos clinicos especializados de 7-8B (p. ej. variantes Meditron/Mistral-Med) | 7-8B | 8K-32K tipico | Razonamiento medico general | Varía (a menudo no comercial) | Hugging Face |

La comparativa cuantitativa con alternativas clínicas específicas no está disponible en la información proporcionada; los baselines de la model card son agregados de "LLM general" sin identificar el modelo concreto.

## Limitaciones y advertencias

- Resultados de benchmarks declarados por el autor y marcados como no verificados; no hay auditoría independiente publicada.
- Entrenado y evaluado únicamente en inglés; no apto para documentación clínica en castellano sin ajuste adicional.
- La model card advierte explícitamente que el modelo no sustituye el juicio clínico del médico y está destinado a validación de flujo, triage y auditoría de seguridad.
- Riesgo de alucinación en terminología clínica y códigos ICD-10/SNOMED-CT; requiere verificación humana antes de cualquier uso en historia clínica.
- La redacción de PHI puede fallar en identificadores atípicos o en texto multilingüe; no debe usarse como única barrera de cumplimiento HIPAA.
- Licencia Apache 2.0 en el adaptador, pero el uso del modelo base Gemma 3 está sujeto a los Gemma Terms of Use, que imponen restricciones adicionales de uso aceptable.
- No se documentan sesgos demográficos, de género ni raciales en los datos de entrenamiento.
- El número de descargas (8) y la ausencia de likes sugieren adopción mínima; considerar como modelo experimental más que de producción.
- No se especifican la longitud de contexto efectiva ni el tamaño exacto del dataset de ajuste, lo que dificulta evaluar la generalización.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/philgear/pocketgull-scribe-soap
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Repositorio Digital Duty of Care Toolkit: https://github.com/philgear/digital-duty-of-care-toolkit
- Inspect AI (UK AI Safety Institute): https://inspect.ai-safety-institute.org.uk/
- Licencia Apache 2.0: https://opensource.org/licenses/Apache-2.0
