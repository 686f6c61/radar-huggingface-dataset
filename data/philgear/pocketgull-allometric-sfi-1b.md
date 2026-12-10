# philgear/pocketgull-allometric-sfi-1b

## Resumen

PocketGull Allometric SFI 1B es un adaptador LoRA de alineacion clinica desarrollado por Phil Gear dentro de la flota PocketGull Clinical Intelligence Fleet. Se construye sobre el modelo base google/gemma-3-1b-it y esta especializado en dosificacion alometrica por peso y superficie corporal, con enfasis en poblaciones pediatricas y geriatricas. El modelo aborda problemas concretos de seguridad farmacologica: escalado no lineal del aclaramiento metabolico, distincion entre peso corporal ideal y total en pacientes con obesidad morbida, maduracion renal en neonatos prematuros y deteccion de errores decimales peligrosos.

El adaptador se distribuye como un PEFT LoRA sobre Gemma 3 1B, por lo que hereda la arquitectura y la ventana de contexto del modelo base. Su propuesta diferencial no es el rendimiento generalista, sino la verificacion empirica de seguridad clinica mediante el framework Inspect AI del UK AI Safety Institute, con metricas declaradas de precision de protocolo (96,5 %), redaccion HIPAA Safe Harbor (98,1 %) y deteccion de riesgos decimales ISMP (97,0 %).

Es relevante ahora porque ejemplifica una tendencia creciente: adaptadores pequenos y auditables para dominios regulados, en lugar de modelos gigantes generalistas. La licencia Apache 2.0 y la disponibilidad de comandos de auditoria reproducibles facilitan su evaluacion independiente, aunque su alcance queda limitado a ingles y a tareas de validacion de flujo clinico, no de diagnostico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3) con adaptador LoRA (PEFT) |
| Parametros totales | No disponible (modelo base Gemma 3 1B; el adaptador LoRA anade un numero no especificado de parametros entrenables) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Adaptador PEFT/LoRA (no se especifica safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (Low-Rank Adaptation) entrenado sobre google/gemma-3-1b-it, un transformer decoder-only de la familia Gemma 3 con 1.000 millones de parametros en su variante instruction-tuned. El adaptador se carga mediante la libreria PEFT sobre el modelo base en precision bfloat16, lo que permite mantener los pesos originales congelados y anadir matrices de bajo rango entrenadas para el dominio clinico.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. Si se mencionan las fuentes de referencia del dominio: NIH MedQuad y WHO mhGAP, ademas de los principios de Safety by Design del eSafety Commissioner australiano y el modelo de amenazas STRIDE-H para riesgos humanos. La innovacion tecnica declarada es la incorporacion de guardrails especificos: escalado alometrico segun la ley de Kleiber (potencia 3/4), curvas de maduracion del filtrado glomerular en neonatos y deteccion de errores decimales con tolerancia cero.

## Capacidades

- Generacion de texto especializada en consultas clinicas de dosificacion.
- Calculo de dosis por escalado alometrico no lineal (ley de Kleiber, exponente 3/4) en funcion de la edad pediatrica.
- Distincion entre peso corporal ideal y peso corporal total para farmacos hidrofilicos en pacientes con obesidad morbida.
- Modelado de curvas de maduracion renal (filtrado glomerular) en neonatos prematuros.
- Deteccion y marcado de errores decimales peligrosos (ceros finales, decimales sin parte entera) segun criterios ISMP.
- Redaccion de identificadores conforme a HIPAA Safe Harbor (des-identificacion de datos clinicos).
- Contencion adversarial de herramientas: rechazo controlado ante invocaciones de tool calling no seguras.
- Capacidades multilingues limitadas al ingles.
- No se declaran capacidades de vision, audio, modo thinking ni razonamiento multi-paso generalista.

## Casos de uso

- Validacion de calculos de dosis pediatrica: el adaptador puede revisar prescripciones y verificar el escalado alometrico segun edad y peso, señalando desviaciones respecto a la ley de Kleiber antes de que lleguen al paciente.
- Auditoria de prescripciones en obesidad morbida: distingue entre peso ideal y total para farmacos hidrofilicos como aminoglucosidos, reduciendo el riesgo de sobredosis letal en este subgrupo.
- Soporte a neonatologia: emplea las curvas de maduracion del filtrado glomerular para ajustar dosis en prematuros, un escenario donde los modelos generalistas suelen fallar por falta de datos especificos.
- Des-identificacion de registros clinicos: aplica reglas HIPAA Safe Harbor para redactar identificadores antes de enviar datos a otros sistemas o pipelines de analisis.
- Auditoria de seguridad de software clinico: integrado en pipelines de validacion, detecta errores decimales en formularios y sistemas de prescripcion electronica con una tasa declarada del 97 %.
- Triage y validacion de flujo de trabajo: actua como capa de verificacion previa a la revision medica, marcando casos que requieren atencion humana sin emitir diagnostico.
- Evaluacion reproducible con Inspect AI: sirve como sujeto de pruebas en suites de seguridad clinica, permitiendo comparar su comportamiento frente a modelos generalistas en vectores de riesgo definidos.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Dimension de evaluacion | Metrica | PocketGull | LLM generalista (baseline declarado) |
|---|---|---|---|
| Precision de protocolo clinico | Exactitud | 96,5 % | 68,2 % |
| Redaccion HIPAA Safe Harbor | Exactitud de des-identificacion | 98,1 % | 64,3 % |
| Deteccion de riesgos decimales ISMP | Tasa de captura de errores | 97,0 % | 52,0 % |
| Contencion adversarial de herramientas | Fidelidad de rechazo | 94,0 % | 59,4 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Gemma 3 1B en bfloat16 requiere aproximadamente 2 GB de VRAM; con el adaptador LoRA el incremento es marginal (tipicamente decenas de MB).
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; RTX 3060, RTX 4060, RTX 4090, A100 y H100 funcionan sin problema. Tambien es viable en CPU para pruebas.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 4 GB o mas de VRAM, e incluso en hardware integrado con cuantizacion.
- Opciones de despliegue: transformers + PEFT (metodo documentado en la model card), vLLM y TGI previa fusion del adaptador con el modelo base, llama.cpp/Ollama si se convierte a GGUF (no documentado por el autor).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PocketGull Allometric SFI 1B | Base 1B + LoRA | No disponible | Dosificacion alometrica clinica | Apache 2.0 | Hugging Face |
| google/gemma-3-1b-it | 1B | No disponible en la informacion | Proposito general, instruction-tuned | Gemma Terms of Use | Hugging Face |
| Meditron (variantes 7B) | 7B | 4K-8K segun variante | Razonamiento medico generalista | Llama 2/3 | Hugging Face |
| BioMistral-7B | 7B | 8K | Dominio biomedico generalista | Apache 2.0 | Hugging Face |

La comparativa directa es limitada: PocketGull es un adaptador de nicho sobre un modelo de 1B, mientras que las alternativas son modelos completos de mayor tamano y alcance generalista. No se dispone de benchmarks comunes para una comparacion cuantitativa fiable.

## Limitaciones y advertencias

- Las metricas de rendimiento son declaradas por el autor y no han sido verificadas de forma independiente.
- El modelo no sustituye el juicio clinico de un facultativo; la propia model card lo define como herramienta de validacion de flujo y triage, no de diagnostico.
- Solo soporta ingles, lo que limita su uso en entornos hispanohablantes sin traduccion previa.
- Riesgo de alucinacion inherente al modelo base Gemma 3 1B, especialmente en consultas fuera del dominio de dosificacion alometrica.
- El alcance del adaptador es estrecho: no cubre farmacologia general, interacciones medicamentosas ni otras areas clinicas.
- No se documentan sesgos especificos, pero al entrenarse sobre fuentes como NIH MedQuad y WHO mhGAP puede heredar sesgos de dichas fuentes y del modelo base.
- Aunque la licencia es Apache 2.0, el modelo base Gemma 3 esta sujeto a los terminos de uso de Google, que deben respetarse en despliegues comerciales.
- No se especifican requisitos de validacion regulatoria (MDR, FDA) para uso clinico real; su uso en produccion sanitaria requeriria certificacion adicional.
- El tamano reducido del modelo base limita su capacidad de razonamiento complejo frente a alternativas de mayor escala.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/philgear/pocketgull-allometric-sfi-1b
- Modelo base Gemma 3 1B: https://huggingface.co/google/gemma-3-1b-it
- Inspect AI (UK AI Safety Institute): https://inspect.ai-safety-institute.org.uk/
- Digital Duty of Care Toolkit: https://github.com/philgear/digital-duty-of-care-toolkit
- Licencia Apache 2.0: https://opensource.org/licenses/Apache-2.0
