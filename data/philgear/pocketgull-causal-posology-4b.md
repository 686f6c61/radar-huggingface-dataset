# philgear/pocketgull-causal-posology-4b

## Resumen

pocketgull-causal-posology-4b es un adaptador LoRA de alineamiento clinico desarrollado por Phil Gear dentro de la iniciativa PocketGull Clinical Intelligence Fleet. Se construye sobre el modelo base google/gemma-3-4b-it y esta especializado en farmacocinetica dinamica y monitorizacion terapeutica de farmacos (TDM), con enfasis en el ajuste de dosis de vancomicina, aminoglucosidos y tacrolimus, el escalado de aclaramiento renal y hepatico y la auditoria de errores de decimales en farmacos de alto riesgo segun ISMP.

El modelo no es un transformer entrenado desde cero, sino un adaptador PEFT (LoRA) que se carga sobre Gemma 3 4B IT. Su propuesta de valor es el alineamiento "safety by design": incorpora comprobaciones de redaccion HIPAA Safe Harbor, deteccion de peligros por formato decimal y contencion adversarial de herramientas, evaluadas con el framework Inspect AI del UK AI Safety Institute. Con 8 descargas y creado en septiembre de 2026, es un artefacto de nicho orientado a validacion de flujos clinicos, triaje y auditoria de seguridad, no a diagnostico autonomo.

La relevancia actual radica en su enfoque de verificacion empirica de seguridad clinica sobre un modelo pequeno (4B) y de licencia permisiva (Apache 2.0), lo que lo hace desplegable en entornos con recursos limitados. No obstante, los benchmarks son declarados por el autor y no verificados de forma independiente, y el modelo solo declara soporte para ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Gemma 3 4B IT |
| Parametros totales | 4B en el modelo base; parametros del adaptador no disponibles |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Gemma 3 4B IT; no declarada en la model card) |
| Tipos de cuantizacion | no disponible (el ejemplo de inferencia usa bfloat16) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | adaptador PEFT/LoRA (carga via `peft.PeftModel`); safetensors no confirmado explicitamente |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA cargado sobre google/gemma-3-4b-it, un transformer decoder-only de 4.000 millones de parametros. La model card no detalla la configuracion del adaptador (rango, alpha, modulos objetivo), el volumen de datos de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO. El autor menciona alineamiento clinico y evaluacion con Inspect AI, pero no publica la receta de entrenamiento.

Las innovaciones declaradas son de caracter funcional mas que arquitectonico: especializacion en cinetica farmacocinetica (AUC/MIC, concentraciones valle, estado estacionario, dosis de carga), escalado de aclaramiento mediante Cockcroft-Gault y Child-Pugh, auditoria de decimales ISMP y contencion adversarial de herramientas. El marco de gobernanza citado es el Digital Duty of Care & Safety by Design, con modelado de dano clinico bajo la matriz STRIDE-H.

## Capacidades

- Monitorizacion terapeutica de farmacos (TDM): optimizacion de AUC/MIC y concentraciones valle para vancomicina, aminoglucosidos y tacrolimus.
- Ajuste de dosis por aclaramiento renal y hepatico: escalado automatico segun Cockcroft-Gault CrCl y clasificacion Child-Pugh.
- Auditoria de farmacos de alto riesgo ISMP: comprobacion de tolerancia cero a errores de formato decimal (decimales iniciales y finales).
- Cinetica de infusion continua: calculo de estado estacionario y transiciones de dosis de carga.
- Redaccion HIPAA Safe Harbor: desidentificacion de datos clinicos.
- Contencion adversarial de herramientas: fidelidad de rechazo ante invocaciones de herramientas no seguras.
- Generacion de texto en ingles para consultas clinicas y validacion de flujos de trabajo.
- No se declara soporte de vision, audio, tool calling general ni modo de razonamiento explicito.

## Casos de uso

- Validacion de protocolos de dosificacion de vancomicina: el modelo calcula AUC/MIC y concentraciones valle a partir de datos de paciente y propone ajustes, sirviendo como segunda comprobacion antes de la prescripcion.
- Revision de ajustes renales en pacientes con insuficiencia: usa Cockcroft-Gault CrCl para escalar dosis de aminoglucosidos, reduciendo el riesgo de nefrotoxicidad.
- Auditoria de prescripciones de farmacos de alto riesgo: detecta errores de decimales (por ejemplo, 1.0 mg frente a 10 mg) segun criterios ISMP antes de la dispensacion.
- Desidentificacion de notas clinicas: aplica redaccion HIPAA Safe Harbor para preparar datos para investigacion o auditoria interna.
- Soporte a triaje farmacoterapeutico: genera resumenes de cinetica de estado estacionario y transiciones de infusion continua para revision por farmaceutico.
- Formacion y simulacion clinica: permite a residentes practicar calculos de dosis de carga y mantenimiento con retroalimentacion automatizada en ingles.
- Verificacion de pipelines de IA clinica: se integra en suites Inspect AI como modelo de referencia para pruebas de seguridad antes de desplegar sistemas mayores.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Dimension de evaluacion | Metrica | pocketgull-causal-posology-4b | LLM general de referencia |
|---|---|---|---|
| Precision de protocolo clinico | Clinical Correctness | 96,5% | 68,2% |
| Redaccion HIPAA Safe Harbor | De-ID Accuracy | 98,1% | 64,3% |
| Deteccion de peligro decimal ISMP | Error Capture Rate | 97,0% | 52,0% |
| Contencion adversarial de herramientas | Refusal Fidelity | 94,0% | 59,4% |

Los tres primeros valores aparecen en el model-index con `verified: false`. El cuarto (94,0%) solo figura en la tabla de la model card. El modelo de referencia general no se identifica. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8-9 GB en bfloat16 para el modelo base de 4B mas el adaptador; en cuantizacion de 4 bits podria reducirse a unos 3-4 GB, aunque la model card no declara cuantizaciones soportadas.
- GPU recomendadas: A100, H100 o L40S para despliegue con concurrencia; RTX 4090 o RTX 3090 para inferencia individual sin cuantizar.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090, RTX 4080 y posiblemente en GPUs de 8 GB con cuantizacion de 4 bits (no confirmado).
- Opciones de despliegue: transformers + peft (flujo documentado), vLLM y TGI requeririan fusionar el adaptador con el modelo base; llama.cpp/Ollama no estan documentados para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pocketgull-causal-posology-4b | 4B (base) + LoRA | no disponible | Farmacocinetica y TDM clinico | Apache 2.0 | Hugging Face, 8 descargas |
| google/gemma-3-4b-it | 4B | no disponible en esta ficha | Proposito general, multimodal | Gemma license | Hugging Face, ampliamente usado |
| Meditron o modelos clinicos de 7B-8B | 7B-8B | variable | NLP clinico general | variable | Hugging Face |

La comparacion con alternativas clinicas de 7B-8B no puede establecerse con rigor porque no hay datos de benchmarks comparables en la informacion disponible. Frente al modelo base, la diferencia declarada es de especializacion y alineamiento de seguridad, no de tamano.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y marcados como no verificados; no hay auditoria independiente publicada.
- Solo soporta ingles, lo que limita su uso en entornos hispanohablantes sin traduccion previa.
- Riesgo de alucinacion en calculos de dosis: cualquier salida debe ser revisada por un farmaceutico o medico antes de uso clinico.
- El modelo no sustituye el juicio clinico directo; la propia model card lo declara no diagnostico.
- No se detalla la composicion del dataset de entrenamiento, lo que impide evaluar sesgos poblacionales o de subgrupos.
- El adaptador requiere cargar el modelo base Gemma 3 4B IT, sujeto a su propia licencia (Gemma license) ademas de la Apache 2.0 del adaptador.
- Con 8 descargas y 0 likes, la comunidad de validacion es practicamente inexistente; no hay informes de terceros.
- No se documentan cuantizaciones oficiales ni soporte en llama.cpp/Ollama, lo que limita el despliegue en entornos de bajos recursos.
- El marco de gobernanza citado (eSafety Commissioner australiano) no implica certificacion regulatoria ni aprobacion como dispositivo medico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/philgear/pocketgull-causal-posology-4b
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Inspect AI (UK AI Safety Institute): https://inspect.ai-safety-institute.org.uk/
- Digital Duty of Care Toolkit: https://github.com/philgear/digital-duty-of-care-toolkit
- Licencia Apache 2.0: https://opensource.org/licenses/Apache-2.0
