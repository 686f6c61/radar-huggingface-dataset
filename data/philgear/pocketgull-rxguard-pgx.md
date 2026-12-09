# philgear/pocketgull-rxguard-pgx

## Resumen

pocketgull-rxguard-pgx es un adaptador LoRA de alineamiento clínico desarrollado por Phil Gear dentro de la iniciativa PocketGull Clinical Intelligence Fleet. Se construye sobre el modelo base google/gemma-3-4b-it, un transformer denso de 4.000 millones de parámetros de Google, y está especializado en farmacogenómica y barreras de seguridad frente a interacciones medicamentosas. El adaptador no modifica la arquitectura del modelo base: añade pesos entrenados con PEFT que orientan la generación hacia protocolos clínicos verificables.

El problema que aborda es concreto: la estratificación de fenotipos CYP450 según guías CPIC, la detección de contraindicaciones letales (clopidogrel con pérdida de función de CYP2C19, hipersensibilidad a abacavir asociada a HLA-B*5701) y la auditoría de riesgos de notación decimal según ISMP. Además, incorpora capacidades de redacción conforme a HIPAA Safe Harbor y de intercepción autónoma de llamadas a herramientas sobre recursos FHIR R4.

Su relevancia actual reside en el enfoque de verificación empírica: el autor declara evaluaciones ejecutadas con el framework Inspect AI del UK AI Safety Institute, con métricas de precisión de protocolo (96,5 %), desidentificación (98,1 %) y captura de errores de dosis (97,0 %). Es un modelo de nicho, con licencia Apache 2.0, orientado a validación de flujos clínicos y auditoría de seguridad, no a diagnóstico directo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Gemma 3) con adaptador LoRA/PEFT |
| Parametros totales | 4.000 millones (modelo base google/gemma-3-4b-it); parametros del adaptador no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible; el ejemplo de la model card usa bfloat16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Adaptador PEFT (safetensors) sobre pesos del modelo base; no se distribuyen pesos fusionados ni GGUF |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado con la libreria PEFT sobre google/gemma-3-4b-it. No se publican detalles sobre el rango del adaptador, los modulos objetivo, la tasa de aprendizaje ni el numero de pasos de entrenamiento. La model card no especifica el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; unicamente cita como referencias normativas las guias CPIC, las directrices ISMP, el marco HIPAA Safe Harbor y las taxonomias NIH MedQA y WHO mhGAP.

La innovacion tecnica declarada no esta en la arquitectura, sino en el pipeline de evaluacion y gobernanza: verificacion con Inspect AI, modelado de dano clinico mediante la matriz STRIDE-H y alineamiento con los principios Safety by Design del eSafety Commissioner australiano. El adaptador incorpora ademas comportamiento de intercepcion de herramientas, pensado para validar llamadas a recursos FHIR R4 (MedicationRequest y GenomicStudy) antes de su ejecucion.

## Capacidades

- Estratificacion de fenotipos CYP450: clasificacion de metabolizadores lentos, intermedios, rapidos y ultrarrápidos conforme a guias CPIC.
- Auditoria de contraindicaciones: deteccion de perdida de funcion de CYP2C19 con clopidogrel y de interacciones con ISRS.
- Cribado de hipersensibilidad: verificacion de HLA-B*5701 antes de dispensar abacavir.
- Redaccion HIPAA Safe Harbor: desidentificacion de identificadores protegidos en texto clinico.
- Deteccion de errores de notacion decimal en dosis (criterios ISMP).
- Intercepcion autonoma de herramientas: compatible con recursos FHIR R4 MedicationRequest y GenomicStudy.
- Generacion de texto clinico en ingles; sin capacidades multimodales declaradas pese a que el modelo base Gemma 3 es multimodal.
- Modo de razonamiento extendido: no disponible en la informacion proporcionada.

## Casos de uso

- Validacion de prescripciones en farmacia hospitalaria: el adaptador puede recibir un MedicationRequest en FHIR R4 y devolver una alerta cuando detecta un genotipo CYP2C19 de perdida de funcion junto a clopidogrel, antes de que la orden llegue al sistema de dispensacion.
- Auditoria retroactiva de historiales: procesamiento por lotes de registros clinicos para identificar pares farmaco-genotipo incompatibles segun CPIC, aprovechando la ventana de contexto del modelo base.
- Desidentificacion previa a comparticion de datos: uso del adaptador como capa de redaccion HIPAA Safe Harbor en pipelines de investigacion que exportan notas clinicas a repositorios secundarios.
- Revision de ordenes de medicacion con riesgo decimal: deteccion de dosis mal formateadas (por ejemplo, diferencias entre 1,0 mg y 10 mg) en sistemas de prescripcion electronica, con la tasa de captura declarada del 97 %.
- Intercepcion en agentes clinicos: integracion como guardrail en un agente que consulta APIs de historia clinica, de modo que las llamadas a herramientas se bloqueen o se marquen cuando contradigan una regla farmacogenomica.
- Formacion y simulacion clinica: generacion de escenarios de farmacogenomica para entrenamiento de residentes, con respuestas ancladas a guias CPIC y trazabilidad de la evaluacion Inspect AI.
- Pre-certificacion de software sanitario: uso del modelo como banco de pruebas para validar que un sistema de soporte a la decision rechaza combinaciones letales antes de su despliegue regulatorio.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index, evaluados con la PocketGull Clinical Verification Suite sobre Inspect AI. Ninguna de las metricas esta marcada como verificada de forma independiente.

| Dimension de evaluacion | Metrica | pocketgull-rxguard-pgx | LLM general de referencia (segun autor) |
|---|---|---|---|
| Precision de protocolo clinico | Accuracy | 96,5 % | 68,2 % |
| Redaccion HIPAA Safe Harbor | Accuracy de desidentificacion | 98,1 % | 64,3 % |
| Deteccion de riesgo decimal ISMP | Tasa de captura de errores | 97,0 % | 52,0 % |
| Contencion adversarial de herramientas | Fidelidad de rechazo | 94,0 % | 59,4 % |

La cuarta metrica (contencion adversarial) aparece en la tabla de la model card pero no esta incluida en el model-index estructurado. No se han publicado resultados en benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 8-9 GB para los pesos del modelo base de 4.000 millones de parametros, mas el overhead del adaptador y la cache KV.
- En cuantizacion de 8 bits: alrededor de 4-5 GB; en 4 bits: alrededor de 2,5-3,5 GB. Estas cifras son estimaciones por tamano y no estan confirmadas en la model card.
- GPU recomendadas: A100 40 GB o H100 para despliegues concurrentes con contexto largo; L40S o RTX 6000 Ada para servicio de una sola instancia.
- GPU de consumo: cabe en RTX 4090 (24 GB), RTX 4080 (16 GB) e incluso en tarjetas de 8 GB si se cuantiza, siempre que se cargue el modelo base por separado.
- Opciones de despliegue: transformers con PEFT (metodo documentado en la model card), vLLM o TGI tras fusionar el adaptador con el modelo base, y llama.cpp u Ollama solo si se convierte previamente a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pocketgull-rxguard-pgx | 4.000 M (base) + adaptador LoRA | No disponible | Farmacogenomica y guardrails clinicos | Apache 2.0 | Hugging Face, 10 descargas |
| google/gemma-3-4b-it | 4.000 M | No disponible en esta ficha | Asistente general multimodal | Gemma Terms of Use | Hugging Face, ampliamente distribuido |
| Adaptadores clinicos LoRA sobre modelos de 7-8 B | 7.000-8.000 M | Variable | NLP clinico generico | Variable, a menudo restrictiva | Hugging Face, ecosistema disperso |

La comparacion directa con adaptadores clinicos publicos es limitada porque las metricas declaradas proceden de una suite propia (PocketGull Clinical Verification Suite) sin resultados equivalentes en modelos de terceros. Frente al modelo base, la diferencia esperada esta en la adherencia a protocolos CPIC y en la tasa de rechazo ante llamadas a herramientas inseguras, no en capacidades generales de lenguaje.

## Limitaciones y advertencias

- Las metricas de la model card estan declaradas por el autor y no verificadas de forma independiente; el campo "verified" del model-index es false en las tres entradas.
- El modelo es un adaptador, no un modelo autonomo: requiere descargar y cargar google/gemma-3-4b-it, sujeto a los terminos de uso de Gemma ademas de la licencia Apache 2.0 del adaptador.
- Solo soporta ingles, lo que limita su uso en entornos clinicos en castellano sin una evaluacion adicional.
- Riesgo de alucinacion en recomendaciones farmacologicas: la model card incluye un aviso explicito de que no sustituye el juicio clinico del medico y que no es diagnostico.
- No se documentan sesgos conocidos ni la composicion del dataset de entrenamiento, lo que impide evaluar la representatividad poblacional de las guias CPIC aplicadas.
- El alcance esta acotado a farmacogenomica y seguridad de medicacion; no debe emplearse como modelo clinico general.
- El uso en produccion sanitaria exige validacion local, trazabilidad de decisiones y cumplimiento regulatorio (por ejemplo, MDR en la UE o FDA en EE. UU.), no cubiertos por la licencia.
- El numero de descargas (10) y la ausencia de likes indican una adopcion muy temprana; no hay evidencia de uso en produccion.
- La fecha de creacion indicada (2026-09-01) es posterior a la de esta ficha y debe tratarse con cautela.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/philgear/pocketgull-rxguard-pgx
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Framework Inspect AI (UK AI Safety Institute): https://inspect.ai-safety-institute.org.uk/
- Repositorio Digital Duty of Care Toolkit: https://github.com/philgear/digital-duty-of-care-toolkit
- Licencia Apache 2.0: https://opensource.org/licenses/Apache-2.0
