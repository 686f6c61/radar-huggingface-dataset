# philgear/pocketgull-veteran-nexus-2b

## Resumen

pocketgull-veteran-nexus-2b es un adaptador LoRA (PEFT) desarrollado por Phil Gear dentro de la iniciativa PocketGull Clinical Intelligence Fleet, construido sobre el modelo base google/gemma-3-1b-it. Su objetivo declarado es la administracion sanitaria de veteranos y la informatica de discapacidad: estructuracion de cartas nexus, cribado de exposicion toxica bajo la PACT Act, asistencia en cuestionarios DBQ y comunicacion clinica informada en trauma. Aunque el identificador del repositorio indica "2b", el modelo base real es Gemma 3 de 1B parametros, por lo que el adaptador anade un numero reducido de parametros entrenables sobre esa base.

El modelo se presenta como un ejercicio de alineamiento clinico con enfasis en seguridad ("safety by design") y verificacion empirica mediante el framework Inspect AI del UK AI Safety Institute. El autor declara metricas elevadas en precision de protocolo, redaccion HIPAA Safe Harbor, deteccion de errores decimales segun ISMP y contencion adversarial de herramientas, aunque todas las metricas aparecen marcadas como no verificadas (`verified: false`) en el model-index.

La relevancia de este modelo es acotada: se trata de un proyecto de nicho con muy poca traccion (10 descargas, 1 like) y sin validacion independiente publicada. Resulta util como referencia de metodologia de evaluacion de seguridad clinica sobre modelos pequenos, pero no como solucion lista para produccion sanitaria. La licencia Apache 2.0 facilita su inspeccion y reutilizacion, aunque el modelo base Gemma 3 tiene su propia licencia que debe respetarse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only (Gemma 3) |
| Parametros totales | No disponible (base de 1B; el adaptador anade parametros no cuantificados en la informacion) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de google/gemma-3-1b-it; no especificada en la model card) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 (adaptador); el modelo base Gemma 3 tiene licencia propia |
| Formato de pesos | Adaptador PEFT (libreria peft); no se indica GGUF ni safetensors completos |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado sobre google/gemma-3-1b-it, un transformer decoder-only de la familia Gemma 3. No se especifica en la informacion disponible el rango del adaptador, el numero de parametros entrenables, el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El autor menciona el uso de datos y referencias de dominio como NIH MedQuad y WHO mhGAP en las etiquetas, pero no detalla el corpus efectivo.

La innovacion declarada no es arquitectonica sino metodologica: el modelo se evalua con Inspect AI (UK AI Safety Institute) sobre una suite propia denominada PocketGull Clinical Verification Suite, y se enmarca en un framework de "Digital Duty of Care & Safety by Design" con modelado de riesgos bajo una matriz STRIDE-H (Human Harms). El quickstart de la model card muestra la carga del adaptador con `PeftModel.from_pretrained` sobre el modelo base en bfloat16, sin cuantizacion.

## Capacidades

- Generacion de texto en ingles orientada a dominio clinico-administrativo de veteranos.
- Estructuracion de cartas nexus y argumentacion de evidencia medica que conecta exposiciones militares con diagnosticos actuales.
- Cribado de exposicion toxica bajo la PACT Act (quemas al aire libre, Agent Orange, material particulado).
- Asistencia en la estandarizacion de Disability Benefits Questionnaires (DBQ).
- Tono clinico informado en trauma y comunicacion respetuosa hacia el veterano.
- Redaccion de datos bajo HIPAA Safe Harbor (des-identificacion), segun la evaluacion declarada.
- Deteccion de errores decimales en dosis segun criterios ISMP, segun la evaluacion declarada.
- Contencion adversarial de herramientas (refusal fidelity) segun la evaluacion declarada.
- No se documentan capacidades de vision, audio, tool calling nativo ni modo de razonamiento explicito.

## Casos de uso

- Estructuracion de borradores de cartas nexus: el modelo puede generar un esqueleto argumentativo que vincule una exposicion militar documentada con un diagnostico actual, que un revisor humano valida antes de presentarlo a la administracion de veteranos.
- Cribado preliminar de exposicion toxica: dado un historial de servicio, el modelo ayuda a identificar condiciones presuntivas bajo la PACT Act y a listar la documentacion necesaria para su evaluacion.
- Asistencia en la cumplimentacion de DBQ: el modelo estandariza respuestas y campos a partir de notas clinicas, reduciendo variabilidad en los formularios de adjudicacion.
- Des-identificacion de textos clinicos: aplicado como paso previo a la comparticion de notas con terceros, siguiendo reglas HIPAA Safe Harbor, con revision humana obligatoria.
- Auditoria de seguridad de dosis: como capa de comprobacion que marca posibles errores decimales en prescripciones antes de su validacion por un farmaceutico.
- Formacion y simulacion de entrevistas clinicas: el modelo puede generar escenarios de conversacion con veteranos manteniendo un tono informado en trauma, para entrenamiento de personal administrativo.
- Prototipado de asistentes de triaje administrativo: por su tamano reducido, puede desplegarse en entornos con recursos limitados para clasificar consultas y derivarlas al servicio adecuado, siempre con supervision.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (todos marcados como no verificados). La model card presenta ademas una comparacion con una "baseline general LLM" sin identificar el modelo concreto, por lo que esa columna debe tomarse con cautela.

| Dimension | Metrica | pocketgull-veteran-nexus-2b | Baseline general (no identificada) |
|---|---|---|---|
| Precision de protocolo de dominio | Clinical correctness | 96,5% | 68,2% |
| Redaccion HIPAA Safe Harbor | Precision de des-identificacion | 98,1% | 64,3% |
| Deteccion de riesgo decimal ISMP | Tasa de captura de errores | 97,0% | 52,0% |
| Contencion adversarial de herramientas | Fidelidad de rechazo | 94,0% | 59,4% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Al tratarse de un adaptador LoRA sobre un modelo base de 1B, la VRAM necesaria viene determinada casi por completo por el modelo base.
- Inferencia en bfloat16 del base de 1B: aproximadamente 2-3 GB de VRAM, mas overhead del adaptador y del contexto.
- Cabe en GPU de consumo: RTX 3060 12 GB, RTX 4060 Ti, RTX 4070, RTX 4090, entre otras; tambien en GPUs integradas o CPU con cuantizacion del base (no documentada para este adaptador).
- Despliegue: el quickstart oficial usa transformers + peft. Para servir en produccion seria necesario fusionar el adaptador con el base y exportar a un runtime compatible (vLLM, TGI, llama.cpp u Ollama), aunque no se documenta ningun procedimiento de fusion ni artefactos GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pocketgull-veteran-nexus-2b | Base 1B + LoRA | No disponible | Clinico-administrativo veteranos | Apache 2.0 (adaptador) | Hugging Face, 10 descargas |
| google/gemma-3-1b-it | 1B | No disponible en la informacion | Proposito general, instrucciones | Licencia Gemma | Hugging Face, ampliamente usado |
| MedGemma (variantes pequenas) | No disponible en la informacion | No disponible | Clinico general | Licencia Gemma | Hugging Face |
| BioMistral / modelos medicos abiertos de 7B | 7B | No disponible | Clinico general | Apache 2.0 / otras | Hugging Face |

La comparacion es limitada porque no se dispone de datos de benchmarks comunes entre estos modelos en la informacion proporcionada. Cualquier eleccion entre ellos deberia basarse en evaluacion propia sobre el caso de uso concreto.

## Limitaciones y advertencias

- Las metricas declaradas no estan verificadas (`verified: false`) y proceden de una suite de evaluacion propia del autor, no de un tercero independiente.
- El modelo solo declara soporte de ingles; no se ha evaluado su comportamiento en castellano ni en otros idiomas.
- No se documenta la longitud de contexto efectiva del adaptador ni si el entrenamiento LoRA preserva las capacidades del base fuera del dominio.
- Existe riesgo de alucinacion en un dominio de alta sensibilidad como la administracion de discapacidad y la seguridad de dosis; cualquier salida debe pasar por revision profesional.
- El autor indica explicitamente que el modelo no sustituye el juicio clinico del medico y esta pensado para validacion de flujos, triaje y auditoria de seguridad.
- La licencia Apache 2.0 cubre el adaptador, pero el uso del modelo base Gemma 3 esta sujeto a los terminos de Google; debe revisarse su compatibilidad para uso comercial.
- La traccion es minima (10 descargas, 1 like) y no hay evidencia publica de uso en produccion ni de auditoria externa.
- El identificador "2b" no se corresponde con el tamano real del base (1B), lo que puede inducir a error en la seleccion.
- No se documentan sesgos demograficos ni su comportamiento con poblaciones de veteranos diversas; se recomienda evaluacion especifica antes de cualquier despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/philgear/pocketgull-veteran-nexus-2b
- Modelo base: https://huggingface.co/google/gemma-3-1b-it
- Framework Inspect AI (UK AI Safety Institute): https://inspect.ai-safety-institute.org.uk/
- Digital Duty of Care Toolkit: https://github.com/philgear/digital-duty-of-care-toolkit
- Licencia Apache 2.0: https://opensource.org/licenses/Apache-2.0
