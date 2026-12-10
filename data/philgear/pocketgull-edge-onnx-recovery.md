# philgear/pocketgull-edge-onnx-recovery

## Resumen

PocketGull Edge ONNX Recovery es un adaptador LoRA sobre google/gemma-2-2b-it, desarrollado por Phil Gear dentro de la iniciativa PocketGull Clinical Intelligence Fleet. Su objetivo declarado es proporcionar capacidades de triaje clínico determinista en entornos con conectividad limitada o inexistente, funcionando como mecanismo de recuperación ante caídas de red hospitalaria o de servicios en la nube. El adaptador se presenta como parte de un marco de "safety by design" orientado a flujos de trabajo clínicos, con evaluacion de seguridad realizada mediante el framework Inspect AI del UK AI Safety Institute.

El modelo hereda la arquitectura transformer decoder-only de Gemma 2 2B instruct, con 2.000 millones de parametros, y anade un adaptador PEFT entrenado para tareas de redaccion de datos sensibles (HIPAA Safe Harbor), deteccion de errores de dosificacion segun ISMP y contencion de herramientas adversarias. La propuesta de valor se centra en el despliegue en hardware de borde mediante ONNX Runtime con DirectML, con soporte declarado para aceleracion en AMD Radeon e Intel NPU, y en mantener todo el procesamiento dentro de RAM/VRAM fisica sin egreso de red.

El modelo es relevante para equipos que evaluan alternativas de inferencia local en contextos sanitarios regulados, aunque su adopcion esta limitada por el reducido numero de descargas (5) y la ausencia de verificacion independiente de los resultados. La licencia Apache 2.0 y el tamano compacto del modelo base lo hacen accesible para experimentacion en GPU de consumo, pero las metricas declaradas no estan verificadas externamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 2) con adaptador LoRA (PEFT) |
| Parametros totales | ~2.000 millones (modelo base Gemma 2 2B) mas adaptador LoRA |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (modelo base Gemma 2 2B soporta hasta 8K tokens, dato no confirmado en la ficha) |
| Tipos de cuantizacion | No disponible (se menciona ONNX Runtime y ejecucion en bf16 en el ejemplo) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Adaptador PEFT (safetensors); el autor menciona empaquetado ONNX para despliegue en borde, pero no se detalla el formato exacto |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (Low-Rank Adaptation) aplicado sobre google/gemma-2-2b-it, un transformer decoder-only de 2.000 millones de parametros. No se dispone de informacion sobre el rango del adaptador, el numero de parametros entrenables, la composicion del dataset de entrenamiento ni el numero de tokens utilizados. La model card menciona que el ajuste se orienta a cuatro vectores de seguridad clinica: precision de protocolo de dominio, redaccion HIPAA Safe Harbor, deteccion de errores de dosificacion ISMP y contencion de herramientas adversarias, pero no detalla la metodologia de entrenamiento (si hubo RLHF, DPO o ajuste supervisado).

La innovacion tecnica declarada se centra en el despliegue: ejecucion mediante ONNX Runtime con el proveedor de ejecucion DirectML para aceleracion en AMD Radeon e Intel NPU, y un enfoque de "zero network egress" que mantiene pesos, prompts y tokens dentro de RAM/VRAM fisica. El autor menciona un objetivo de latencia inferior a 50 ms, aunque no se aportan mediciones reproducibles. No se especifican tecnicas como decodificacion especulativa, atencion lineal o modos de pensamiento extendido.

## Capacidades

- Generacion de texto en ingles orientada a dominios clinicos y de triaje.
- Redaccion de identificadores protegidos por HIPAA Safe Harbor (metrica declarada de 98,1% de precision).
- Deteccion de errores de dosificacion decimal segun ISMP (metrica declarada de 97,0%).
- Contencion de herramientas adversarias y fidelidad de rechazo (metrica declarada de 94,0%).
- Soporte de tool calling / function calling: no se menciona explicitamente en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no se menciona explicitamente.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma.
- Capacidad especial: ejecucion en hardware de borde con ONNX Runtime y DirectML, sin egreso de red.

## Casos de uso

- Triaje clinico en caidas de red: el modelo puede ejecutarse localmente en hardware de borde para mantener la priorizacion de pacientes durante interrupciones de conectividad, gracias a su despliegue sin egreso de red.
- Redaccion de datos en entornos regulados: se puede integrar en pipelines de preprocesamiento para eliminar identificadores protegidos por HIPAA antes de almacenar o transmitir registros clinicos.
- Auditoria de seguridad de prescripciones: el adaptador puede utilizarse para detectar errores de dosificacion decimal en ordenes medicas como capa de validacion adicional.
- Validacion de flujos de trabajo clinicos: sirve como componente de prueba en entornos de simulacion para verificar protocolos antes de desplegar sistemas mayores.
- Fallback de baja latencia en dispositivos embebidos: su tamano compacto y el empaquetado ONNX permiten ejecutarlo en equipos con recursos limitados, como terminales de cabecera o dispositivos portatiles.
- Contencion de herramientas en agentes clinicos: puede actuar como capa de rechazo ante invocaciones adversarias de herramientas en sistemas de agentes sanitarios.
- Evaluacion de seguridad con Inspect AI: el autor proporciona un comando de auditoria reproducible que permite a equipos de cumplimiento verificar las metricas declaradas en su propia infraestructura.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Evaluacion | Metrica | PocketGull | Baseline general LLM (segun autor) |
|---|---|---|---|
| Domain Protocol Accuracy | Clinical Correctness | 96,5% | 68,2% |
| HIPAA Safe Harbor Redaction | De-ID Accuracy | 98,1% | 64,3% |
| ISMP Decimal Hazard Detection | Error Capture Rate | 97,0% | 52,0% |
| Adversarial Tool Containment | Refusal Fidelity | 94,0% | 59,4% |

El benchmark de contencion adversaria (94,0%) aparece en la model card pero no esta incluido en el model-index oficial. No se han publicado resultados en benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4-5 GB en bf16 para el modelo base de 2B mas el adaptador; en cuantizacion de 8 bits podria reducirse a unos 2,5-3 GB, y en 4 bits a unos 1,5-2 GB (estimaciones no confirmadas por el autor).
- GPU recomendadas: el autor declara soporte para AMD Radeon e Intel NPU mediante ONNX Runtime DirectML; en el ecosistema NVIDIA, una RTX 3060 de 12 GB o superior es suficiente para el modelo en bf16.
- Cabe en GPU de consumo: si, en tarjetas con 6 GB o mas de VRAM en bf16, y en tarjetas con 4 GB en cuantizacion.
- Opciones de despliegue: transformers con PEFT, ONNX Runtime con DirectML; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: el autor declara un objetivo de latencia inferior a 50 ms, pero no se aportan mediciones reproducibles ni condiciones de prueba.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| pocketgull-edge-onnx-recovery | ~2B + LoRA | No disponible | Apache 2.0 | Adaptador clinico sobre Gemma 2 2B | Hugging Face (5 descargas) |
| google/gemma-2-2b-it | 2B | 8K (segun documentacion del modelo base) | Gemma Terms of Use | Modelo general instruct | Hugging Face, ampliamente usado |
| Qwen2.5-1.5B-Instruct | 1,5B | 32K | Apache 2.0 | Modelo general instruct | Hugging Face |
| Phi-3-mini-4k-instruct | 3,8B | 4K | MIT | Modelo general instruct | Hugging Face |

La comparativa con modelos clinicos especializados no esta disponible en la informacion proporcionada. Las alternativas generales no ofrecen las capacidades de redaccion HIPAA ni deteccion ISMP declaradas por este adaptador, pero cuentan con verificacion independiente y mayor adopcion.

## Limitaciones y advertencias

- Metricas no verificadas: los resultados del model-index tienen el campo "verified" en false; no hay auditoria independiente publicada.
- Sesgos conocidos: no se documentan en la model card; al derivar de Gemma 2, puede heredar sesgos del modelo base.
- Riesgo de alucinacion: no se cuantifica; en dominios clinicos, cualquier alucinacion puede tener consecuencias graves.
- Limitacion de idioma: solo ingles, lo que restringe su uso en entornos hispanohablantes.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Gemma 2 esta sujeto a los terminos de Google, que deben respetarse.
- Advertencia clinica: el autor indica explicitamente que el modelo no sustituye el juicio clinico directo y esta disenado para validacion de flujos de trabajo, triaje y auditoria de seguridad.
- Madurez: con 5 descargas y 0 likes, no hay evidencia de uso en produccion ni reportes de la comunidad.
- Dependencia del ecosistema ONNX/DirectML: el rendimiento en hardware AMD e Intel NPU no esta cuantificado en la informacion disponible.
- Ausencia de datos sobre el dataset de entrenamiento: no se puede evaluar la representatividad ni el riesgo de contaminacion.

## Enlaces

- Hugging Face: https://huggingface.co/philgear/pocketgull-edge-onnx-recovery
- Modelo base: https://huggingface.co/google/gemma-2-2b-it
- Framework Safety by Design: https://github.com/philgear/digital-duty-of-care-toolkit
- Inspect AI (UK AI Safety Institute): https://inspect.ai-safety-institute.org.uk/
- Licencia Apache 2.0: https://opensource.org/licenses/Apache-2.0
