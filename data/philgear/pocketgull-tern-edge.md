# philgear/pocketgull-tern-edge

## Resumen

pocketgull-tern-edge es un adaptador LoRA de alineamiento clinico desarrollado por Phil Gear dentro de la iniciativa PocketGull Clinical Intelligence Fleet. Se construye sobre el modelo base google/gemma-2-2b-it, un transformer decoder-only de 2.600 millones de parametros de Google, y anade un ajuste fino orientado a triaje movil y medicina de campo humanitaria. El adaptador no modifica la arquitectura del modelo base: se distribuye como pesos PEFT que deben cargarse junto a Gemma 2 2B IT.

El modelo aborda un problema concreto: la ausencia de asistentes clinicos ligeros que funcionen en entornos con conectividad intermitente y hardware de gama baja, manteniendo protocolos estandarizados como WHO mhGAP (Mental Health Gap Action Programme) e IMCI (Integrated Management of Childhood Illness). La propuesta de valor se centra en tres ejes: bajo consumo energetico para ejecucion en chipsets moviles, redaccion de identificadores conforme a HIPAA Safe Harbor y deteccion de errores de dosificacion decimal segun criterios ISMP.

Es relevante por su enfoque de seguridad verificable: el autor publica una suite de evaluacion basada en Inspect AI (UK AI Safety Institute) con metricas declaradas de precision de protocolo, desidentificacion y auditoria de seguridad. No obstante, se trata de un modelo con muy poca traccion en el ecosistema (7 descargas, 0 likes en el momento de la consulta) y cuyos resultados no estan verificados de forma independiente, lo que exige cautela antes de cualquier uso real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 2) con adaptador LoRA/PEFT |
| Parametros totales | 2.600 millones (modelo base Gemma 2 2B); el adaptador LoRA anade un numero no especificado de parametros entrenables |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | no disponible; la model card menciona cuantizacion para chipsets moviles de gama baja sin especificar formatos |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | adaptador PEFT (LoRA) sobre pesos safetensors del modelo base |

## Arquitectura y entrenamiento

El adaptador se monta sobre Gemma 2 2B IT, un transformer decoder-only con atencion por ventanas alternadas y destilacion aplicada por Google en el modelo base. El ajuste se realiza mediante LoRA, lo que congela los pesos originales e inyecta matrices de bajo rango en capas seleccionadas; el resultado es un artefacto pequeno que requiere cargar primero google/gemma-2-2b-it y despues el adaptador con PeftModel. La model card no detalla que modulos se adaptan, el rango de las matrices ni el valor de alpha.

No se especifica el volumen de datos de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. Los tags mencionan fuentes de referencia como NIH MedQuad y WHO mhGAP, lo que sugiere un corpus de protocolos clinicos y preguntas medicas, pero no se aportan cifras de tokens ni proporciones. Tampoco se documentan innovaciones tecnicas propias mas alla del alineamiento de dominio; las capacidades de eficiencia energetica provienen del modelo base y de la cuantizacion, no de cambios arquitectonicos descritos.

## Capacidades

- Generacion de texto clinico estructurado en ingles, orientada a triaje paso a paso.
- Aplicacion de protocolos WHO mhGAP e IMCI para salud mental y manejo integrado de enfermedades infantiles.
- Desidentificacion de datos conforme a HIPAA Safe Harbor (nombres, fechas, identificadores, localizaciones).
- Deteccion de errores de dosificacion decimal segun criterios ISMP (puntos decimales peligrosos, unidades ambiguas).
- Auditoria de seguridad clinica con tasas de captura de errores declaradas.
- Contencion adversarial: rechazo de invocaciones de herramientas no autorizadas (fidelidad de rechazo declarada del 94 %).
- Ejecucion offline en dispositivos moviles de gama baja gracias al tamano reducido del modelo base.
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponibles; el pipeline es text-generation.
- Multilinguismo: limitado a ingles.

## Casos de uso

- Triaje en entornos sin conectividad: el modelo se ejecuta localmente en un movil o tableta de gama baja y guia al personal sanitario por un arbol de decision IMCI, sin depender de red ni de servicios en la nube.
- Salud mental en contextos humanitarios: aplicacion de los protocolos mhGAP para cribado inicial y derivacion, con respuestas estructuradas que el agente de salud puede validar antes de actuar.
- Desidentificacion de historiales antes de sincronizacion: el adaptador elimina identificadores HIPAA Safe Harbor de notas de campo para permitir su envio posterior a un sistema central sin exponer datos personales.
- Auditoria de prescripciones en campamentos de refugiados: deteccion de errores de decimales y unidades en ordenes medicas transcritas manualmente, marcando casos para revision farmaceutica.
- Formacion de personal no medico: simulaciones de consulta con retroalimentacion sobre adherencia a protocolos, util en programas de capacitacion de agentes comunitarios de salud.
- Validacion de flujos clinicos digitales: uso como componente de pruebas en pipelines de QA que verifican que una aplicacion de salud responde conforme a guias antes de desplegarse.
- Asistencia documental offline: redaccion y resumen de notas clinicas en ingles en dispositivos sin GPU dedicada, aprovechando el tamano de 2B parametros.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (suite PocketGull Clinical Verification Suite, ejecutada con Inspect AI). Ninguno de los valores figura como verificado de forma independiente.

| Evaluacion | Metrica | pocketgull-tern-edge | LLM general de referencia (segun autor) |
|---|---|---|---|
| Precision de protocolo de dominio | Clinical correctness | 96,5 % | 68,2 % |
| Redaccion HIPAA Safe Harbor | Precision de desidentificacion | 98,1 % | 64,3 % |
| Deteccion de peligro decimal ISMP | Tasa de captura de errores | 97,0 % | 52,0 % |
| Contencion adversarial de herramientas | Fidelidad de rechazo | 94,0 % | 59,4 % |

No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La comparacion con el "LLM general de referencia" no identifica que modelo concreto se uso como linea base.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 5-6 GB para el modelo base de 2B parametros mas el adaptador; en cuantizacion de 4 bits, en torno a 1,5-2 GB.
- GPU recomendadas para desarrollo: RTX 3060 12 GB, RTX 4060 Ti, RTX 4090; en servidor, A100 o H100 solo si se necesita alto throughput por lotes.
- Cabe en GPUs de consumo: si, en cualquier GPU con 6 GB o mas en bf16 y en GPUs integradas o moviles con cuantizacion agresiva.
- Despliegue: transformers + peft para carga del adaptador; llama.cpp u Ollama requieren fusionar el adaptador con el modelo base y exportar a GGUF; vLLM y TGI admiten adaptadores LoRA de forma nativa.
- Latencia y throughput: no disponibles en la informacion proporcionada. El autor afirma que el modelo esta optimizado para "minimo consumo de bateria" en chipsets moviles, sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pocketgull-tern-edge | 2B + LoRA | no disponible | Triaje clinico y campo humanitario | Apache 2.0 | Hugging Face (7 descargas) |
| google/gemma-2-2b-it | 2B | 8.192 tokens (modelo base) | Asistente general | Gemma Terms of Use | Hugging Face, ampliamente adoptado |
| Qwen2.5-1.5B-Instruct | 1,5B | 32.768 tokens | Asistente general multilingue | Apache 2.0 | Hugging Face |
| Llama-3.2-1B-Instruct | 1B | 128.000 tokens | Asistente general | Llama 3.2 Community License | Hugging Face |

La comparativa se limita a modelos de tamano similar porque no se han identificado adaptadores clinicos comparables en la informacion disponible. Frente a los modelos generales, pocketgull-tern-edge ofrece alineamiento de dominio clinico a costa de perder multilingusimo, contexto largo y adopcion comunitaria; los modelos generales no incorporan las salvaguardas HIPAA o ISMP declaradas por el autor.

## Limitaciones y advertencias

- Resultados de benchmarks no verificados: los valores de la model card proceden del propio autor y no se ha publicado una auditoria independiente reproducible.
- Traccion minima: 7 descargas y 0 likes indican ausencia de validacion por la comunidad; no hay evidencia de uso en produccion.
- Unico idioma: solo ingles, lo que limita su uso en contextos hispanohablantes sin traduccion intermedia.
- Riesgo de alucinacion clinica: como todo modelo de 2B parametros, puede generar respuestas plausibles pero incorrectas en dosis, diagnosticos o protocolos; el aviso de no diagnostico del autor es explicito.
- Ambito restringido: no sustituye el juicio clinico; su uso previsto es validacion de flujos, triaje de apoyo y auditoria de seguridad.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base Gemma 2 esta sujeto a los Gemma Terms of Use, que imponen restricciones adicionales de uso aceptable que deben revisarse antes de desplegar.
- Sesgos: no se documenta analisis de sesgos por poblacion, idioma o contexto cultural; los protocolos WHO y las guias estadounidenses pueden no transferirse a todos los sistemas sanitarios.
- Contexto: la longitud de contexto efectiva del adaptador no esta documentada; conversaciones clinicas largas pueden degradar la adherencia al protocolo.
- Dependencia del modelo base: cualquier actualizacion o retirada de google/gemma-2-2b-it afecta directamente a la reproducibilidad del adaptador.

## Enlaces

- Hugging Face: https://huggingface.co/philgear/pocketgull-tern-edge
- Modelo base: https://huggingface.co/google/gemma-2-2b-it
- Framework Safety by Design del autor: https://github.com/philgear/digital-duty-of-care-toolkit
- Inspect AI (UK AI Safety Institute): https://inspect.ai-safety-institute.org.uk/
- Licencia Apache 2.0: https://opensource.org/licenses/Apache-2.0
