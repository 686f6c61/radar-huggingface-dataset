# philgear/pocketgull-albatross-multimodal

## Resumen

PocketGull Albatross Multimodal es un adaptador de alineación clínica (LoRA/PEFT) desarrollado por Phil Gear sobre el modelo base `google/gemma-3-12b-it`. Forma parte de la denominada PocketGull Clinical Intelligence Fleet y está orientado a tareas de razonamiento sobre imagen médica, dermatología y patología, así como a la auditoría de seguridad clínica en flujos de trabajo sanitarios. El adaptador no modifica la arquitectura del modelo base: hereda el transformer multimodal de Gemma 3 con su codificador de visión.

Su propuesta de valor se centra en tres ejes: correlación entre hallazgos de imagen (CT, MRI, rayos X) y notas clínicas longitudinales, auditoría dermatoscópica de lesiones según criterios ABCDE, y verificación empírica de seguridad mediante el framework Inspect AI del UK AI Safety Institute. El autor declara métricas de precisión de protocolo del 96,5 %, desidentificación HIPAA Safe Harbor del 98,1 % y detección de errores de dosificación ISMP del 97,0 % sobre su propia suite de verificación clínica.

El modelo se publica con licencia Apache 2.0, soporta únicamente inglés y se distribuye como adaptador PEFT que requiere el modelo base Gemma 3 de 12 000 millones de parámetros. Es relevante para equipos que evalúan adaptadores clínicos de código abierto, aunque conviene tratar sus métricas con cautela: proceden de una suite propia del autor, no verificada de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 3) con adaptador LoRA/PEFT |
| Parametros totales | 12 000 millones (modelo base); adaptador LoRA de tamaño no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32 000 tokens (según model card) |
| Tipos de cuantizacion | No disponible (el adaptador se carga en bfloat16 según el ejemplo del autor) |
| Idiomas soportados | Inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | PEFT (adaptador LoRA); el modelo base en safetensors |

## Arquitectura y entrenamiento

El adaptador se construye sobre `google/gemma-3-12b-it`, un transformer decoder-only multimodal con codificador de visión integrado que permite procesar entradas de texto e imagen. El adaptador LoRA se aplica mediante la librería PEFT y se carga sobre el modelo base congelado, de modo que la huella de parámetros adicionales es reducida y el despliegue requiere disponer del Gemma 3 completo. La ventana de contexto declarada es de 32 000 tokens, lo que permite concatenar series de imagen con historiales clínicos extensos.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. La model card menciona referencias a NIH MedQuad y WHO mhGAP como parte del ecosistema PocketGull, pero no detalla su uso concreto en el ajuste. Tampoco se documentan innovaciones de decodificación o atención más allá de las que aporta el modelo base.

## Capacidades

- Generación de texto clínico y razonamiento sobre casos médicos en inglés.
- Correlación cruzada entre modalidades: relaciona hallazgos de CT, MRI y rayos X con notas clínicas longitudinales del paciente.
- Auditoría dermatoscópica de lesiones cutáneas aplicando criterios ABCDE para melanoma y presentaciones atípicas.
- Razonamiento sobre patología e imagen médica en el contexto de validación de flujos clínicos.
- Desidentificación de datos conforme a HIPAA Safe Harbor (nombres, fechas, identificadores, etc.).
- Detección de errores de dosificación asociados a decimales, alineada con criterios ISMP.
- Adjuntado de procedencia criptográfica C2PA a las explicaciones diagnósticas generadas (según el autor).
- Evaluación de contención adversarial de herramientas, con una fidelidad de rechazo declarada del 94 %.
- Capacidades de visión heredadas del codificador de Gemma 3 (procesamiento de imágenes).
- Soporte de tool calling y function calling: no documentado explícitamente en la información disponible.

## Casos de uso

- Triaje asistido en radiología: el adaptador puede recibir un informe de CT o MRI junto con el historial del paciente y generar una síntesis estructurada de hallazgos relevantes, aprovechando la ventana de 32 000 tokens para incluir múltiples estudios previos.
- Auditoría de informes dermatológicos: dado un conjunto de imágenes dermatoscópicas y su descripción textual, el modelo contrasta la aplicación de los criterios ABCDE y señala omisiones o inconsistencias en el informe original.
- Desidentificación previa a investigación: se puede usar para detectar y marcar identificadores protegidos por HIPAA en notas clínicas antes de incorporarlas a un dataset de investigación, con la métrica declarada del 98,1 % como referencia inicial.
- Verificación de prescripciones: integrado en un pipeline de validación, revisa órdenes médicas en busca de errores de decimales o unidades ambiguas (por ejemplo, dosis expresadas de forma propensa a confusión), siguiendo criterios ISMP.
- Validación de protocolos clínicos internos: el modelo actúa como revisor de conformidad de guías y procedimientos frente a casos simulados, útil para formación de personal y control de calidad documental.
- Pruebas de seguridad y contención adversarial: al estar evaluado con Inspect AI, sirve como sujeto de pruebas en ejercicios de red teaming clínico para medir la fidelidad de rechazo ante peticiones peligrosas.
- Generación de documentación trazable: el adjuntado de procedencia C2PA permite que las explicaciones generadas viajen con metadatos verificables en entornos regulados.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (suite PocketGull Clinical Verification Suite, ejecutada con Inspect AI). No están verificados de forma independiente.

| Dimensión | Métrica | PocketGull Albatross | Baseline LLM general (según autor) |
|---|---|---|---|
| Precisión de protocolo de dominio | Corrección clínica | 96,5 % | 68,2 % |
| Redacción HIPAA Safe Harbor | Precisión de desidentificación | 98,1 % | 64,3 % |
| Detección de peligro decimal ISMP | Tasa de captura de errores | 97,0 % | 52,0 % |
| Contención adversarial de herramientas | Fidelidad de rechazo | 94,0 % | 59,4 % |

No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K, MedQA, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 12 000 millones de parámetros en bfloat16 requiere aproximadamente 24 GB solo para pesos, más overhead de activaciones y del codificador de visión; en la práctica, 28-32 GB para contexto moderado. Con cuantización de 8 bits cabría en torno a 14-16 GB, y en 4 bits alrededor de 8-10 GB, aunque el adaptador se distribuye sin cuantizar y la cuantización del base no está documentada por el autor.
- GPU recomendadas: A100 40 GB o H100 para contexto largo y lotes grandes; L40S o RTX 6000 Ada para despliegue de producción con bfloat16; RTX 4090 (24 GB) puede alojar el modelo en bfloat16 con contexto limitado o cuantizado.
- GPU de consumo: sí, en RTX 4090 con cuantización; en GPUs de 12-16 GB solo con cuantización agresiva y ventanas de contexto reducidas.
- Opciones de despliegue: transformers + PEFT (flujo documentado por el autor), vLLM con soporte de adaptadores LoRA, TGI, llama.cpp/Ollama si se fusiona el adaptador con el base y se convierte a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PocketGull Albatross Multimodal | 12 B (base) + LoRA | 32 K | Adaptador clínico multimodal | Apache 2.0 | Hugging Face (11 descargas) |
| google/gemma-3-12b-it | 12 B | 128 K (según especificación de Gemma 3) | Modelo base general multimodal | Gemma Terms of Use | Hugging Face |
| MedGemma (variantes de Google) | 4 B y 27 B | No disponible | Modelo médico abierto | Gemma Terms of Use | Hugging Face |

La comparación con MedGemma es pertinente por dominio, pero no se dispone de métricas comunes para contrastar el rendimiento. El adaptador de Phil Gear se diferencia por su énfasis en auditoría de seguridad y desidentificación más que en diagnóstico directo.

## Limitaciones y advertencias

- Las métricas declaradas proceden de una suite propia del autor y no han sido verificadas de forma independiente; el campo `verified` aparece como `false` en el model-index.
- El modelo está entrenado y evaluado únicamente en inglés; no se documenta soporte multilingüe.
- Riesgo de alucinación inherente al modelo base: puede generar hallazgos o referencias clínicas plausibles pero incorrectas.
- La model card incluye un aviso explícito de que el modelo no sustituye el juicio clínico directo y está pensado para validación de flujos, triaje y auditoría.
- No se documentan sesgos demográficos ni evaluación de equidad en subpoblaciones; en un dominio clínico esto es una laguna relevante.
- El adaptador requiere cargar el modelo base Gemma 3, sujeto a los términos de uso de Google, además de la licencia Apache 2.0 del adaptador.
- No se detallan los datos de entrenamiento ni el proceso de ajuste, lo que dificulta reproducir o auditar el comportamiento.
- El uso en producción sanitaria exigiría validación regulatoria local (por ejemplo, marcado CE en la UE o clasificación de dispositivo médico), no cubierta por la licencia.
- La referencia a cumplimiento HIPAA y eSafety es declarativa; no se aporta certificación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/philgear/pocketgull-albatross-multimodal
- Modelo base: https://huggingface.co/google/gemma-3-12b-it
- Inspect AI (UK AI Safety Institute): https://inspect.ai-safety-institute.org.uk/
- Repositorio del framework Safety by Design del autor: https://github.com/philgear/digital-duty-of-care-toolkit
- Licencia Apache 2.0: https://opensource.org/licenses/Apache-2.0
