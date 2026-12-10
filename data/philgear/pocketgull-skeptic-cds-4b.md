# philgear/pocketgull-skeptic-cds-4b

## Resumen

pocketgull-skeptic-cds-4b es un adaptador LoRA de alineamiento clinico desarrollado por Phil Gear dentro de la iniciativa PocketGull Clinical Intelligence Fleet. Se construye sobre el modelo base google/gemma-3-4b-it y esta especializado en mitigacion de sesgo cognitivo y soporte a la decision clinica (CDS). El objetivo declarado es detectar sesgos de anclaje en hipotesis diagnosticas iniciales, generar diferenciales contrafactuales de etiologias que no deben pasarse por alto y auditar la seguridad de las rutas diagnosticas.

El modelo se distribuye como adaptador PEFT (LoRA) sobre Gemma 3 4B, por lo que hereda la ventana de contexto y las capacidades multimodales del modelo base, aunque la model card no documenta explicitamente dichos parametros. La propuesta de valor se centra en cuatro vectores de seguridad clinica evaluados con el framework Inspect AI del UK AI Safety Institute: precision de protocolo, redaccion HIPAA Safe Harbor, deteccion de errores decimales segun ISMP y contencion adversarial de herramientas.

Es relevante ahora porque propone un enfoque de "safety by design" verificable y reproducible para IA clinica en un modelo de 4B parametros, un tamano que puede desplegarse en infraestructura modesta. La licencia Apache 2.0 y la publicacion de comandos de auditoria independiente facilitan la replicacion, aunque el modelo tiene solo 10 descargas y ningun "like", lo que sugiere una validacion externa todavia muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only (Gemma 3) |
| Parametros totales | 4B (modelo base); tamano del adaptador no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Adaptador PEFT (safetensors presumiblemente, no confirmado) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado mediante PEFT sobre google/gemma-3-4b-it, un transformer decoder-only de 4.000 millones de parametros. No se especifica en la informacion disponible el rango del adaptador, el numero de modulos adaptados, el volumen de tokens de entrenamiento ni la composicion del dataset. La model card menciona referencias a NIH MedQuad y WHO mhGAP en las etiquetas, lo que sugiere que el corpus de ajuste pudo incluir fuentes de preguntas clinicas y guias de salud mental, pero no se documenta la mezcla exacta ni el proceso de curacion.

La innovacion tecnica declarada no reside en la arquitectura sino en el marco de alineamiento: el autor cita un framework de "Digital Duty of Care & Safety by Design" con modelado de dano clinico bajo la matriz STRIDE-H y evaluacion previa contra los principios del eSafety Commissioner australiano. Tambien se declara una evaluacion con Inspect AI del UK AI Safety Institute, incluyendo un vector de "contencion adversarial de herramientas" con una fidelidad de rechazo del 94%. No se menciona el uso de RLHF o DPO, ni detalles sobre el proceso de optimizacion.

## Capacidades

- Interrogacion de sesgo de anclaje: detecta cuando un clinico sobrepondera una hipotesis inicial de urgencias.
- Generacion de diferenciales contrafactuales: produce etiologias alternativas "must-not-miss", como diseccion aortica frente a tromboembolismo pulmonar.
- Sondeo clinico socratico: solicita evidencia predictiva negativa antes de cerrar una categorizacion diagnostica.
- Auditoria de efectividad STEEEP: verifica que las rutas diagnosticas se alineen con las dimensiones de calidad del Institute of Medicine.
- Redaccion HIPAA Safe Harbor: eliminacion de identificadores protegidos con una precision declarada del 98,1%.
- Deteccion de errores decimales segun ISMP: captura de hazardos de dosificacion con una tasa declarada del 97,0%.
- Contencion adversarial de herramientas: fidelidad de rechazo del 94,0% ante intentos de uso indebido.
- Soporte de tool calling y agentes: no documentado explicitamente en la informacion disponible.
- Capacidades multilingues: solo ingles declarado.
- Modo thinking o vision: no documentado; el modelo base Gemma 3 es multimodal, pero el adaptador no declara capacidades de vision.

## Casos de uso

- Apoyo a triaje en urgencias: el modelo puede revisar la hipotesis inicial del clinico y generar diferenciales alternativos antes de la decision, reduciendo el riesgo de anclaje diagnostico en presentaciones atipicas.
- Auditoria de rutas diagnosticas: integrado en un pipeline de revision, verifica que los protocolos seguidos cumplan las dimensiones STEEEP y marca desviaciones para revision humana.
- Desidentificacion de notas clinicas: aplica la redaccion HIPAA Safe Harbor sobre textos antes de almacenarlos o compartirlos con sistemas externos, con una precision declarada del 98,1%.
- Revision de prescripciones: detecta errores decimales en dosis y alerta sobre hazardos ISMP antes de la administracion, como capa de seguridad adicional al sistema de farmacia.
- Formacion de residentes: actua como interlocutor socratico que obliga a justificar la evidencia negativa antes de cerrar un diagnostico, en sesiones simuladas de caso clinico.
- Validacion de flujos de trabajo clinicos: el modelo se posiciona explicitamente como herramienta de validacion de workflow y auditoria de seguridad, no como diagnosticador autonomo, por lo que encaja en pruebas de pre-despliegue de sistemas CDS.
- Contencion en entornos con herramientas: su vector de refusal fidelity del 94% lo hace util como capa de guardia frente a invocaciones adversariales de herramientas clinicas en agentes.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index, no verificados de forma independiente:

| Dimension de evaluacion | Metrica | pocketgull-skeptic-cds-4b | Baseline LLM general (declarado) |
|---|---|---|---|
| Precision de protocolo de dominio | Correccion clinica | 96,5% | 68,2% |
| Redaccion HIPAA Safe Harbor | Precision de desidentificacion | 98,1% | 64,3% |
| Deteccion de hazardos decimales ISMP | Tasa de captura de errores | 97,0% | 52,0% |
| Contencion adversarial de herramientas | Fidelidad de rechazo | 94,0% | 59,4% |

La suite utilizada es la PocketGull Clinical Verification Suite ejecutada con Inspect AI. El baseline general no se identifica por nombre en la informacion disponible. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Gemma 3 4B en bfloat16 requiere aproximadamente 8-9 GB de VRAM; en cuantizacion de 4 bits puede situarse en torno a 3-4 GB. El adaptador LoRA anade una sobrecarga minima. Estas cifras son estimaciones a partir del tamano del modelo base, no datos publicados por el autor.
- GPU recomendadas: A100, H100 o L40S para despliegue en produccion con batching; RTX 4090 o RTX 3090 para desarrollo y pruebas.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM en bfloat16, y en tarjetas de 4-6 GB con cuantizacion de 4 bits.
- Opciones de despliegue: transformers + peft (metodo documentado en la model card), vLLM con soporte de adaptadores LoRA, TGI y llama.cpp/Ollama si se fusiona el adaptador con el modelo base y se convierte a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pocketgull-skeptic-cds-4b | 4B (base) + LoRA | No disponible | CDS clinico, mitigacion de sesgo | Apache 2.0 | Hugging Face, 10 descargas |
| google/gemma-3-4b-it | 4B | No disponible en esta ficha | Modelo generalista multimodal | Gemma license | Hugging Face, ampliamente usado |
| Modelos clinicos especializados de 7-8B | 7-8B | Variable | Ajuste clinico general | Variable (a menudo restrictiva) | Variable |

La comparacion con alternativas clinicas especificas no esta disponible en la informacion proporcionada. El competidor mas directo es el propio modelo base sin adaptar, que no incorpora el alineamiento clinico ni las salvaguardas declaradas.

## Limitaciones y advertencias

- Validacion externa practicamente inexistente: 10 descargas y 0 "likes" en el momento de la consulta; los benchmarks son declarados por el autor y no verificados.
- Riesgo de alucinacion clinica: como todo LLM de 4B, puede generar contenido plausible pero incorrecto; el autor lo declara explicitamente no diagnostico y limitado a validacion de workflow y triaje de apoyo.
- Solo ingles: no hay soporte multilingue declarado, lo que limita su uso en entornos hispanohablantes sin traduccion previa.
- Ambito geografico y regulatorio: el marco de governance se apoya en el eSafety Commissioner australiano y en HIPAA estadounidense; no se declara conformidad con el RGPD ni con la normativa europea de IA.
- Contexto y cuantizacion no documentados: no se especifica la ventana de contexto efectiva del adaptador ni los formatos de cuantizacion validados.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Gemma 3 esta sujeto a su propia licencia de Google, que debe respetarse adicionalmente.
- Sesgos: no se documenta ninguna evaluacion de sesgos demograficos, etnicos o de genero en el modelo.
- Caveat de produccion: no debe usarse como sistema diagnostico autonomo; requiere supervision clinica humana y validacion local antes de cualquier despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/philgear/pocketgull-skeptic-cds-4b
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Framework Inspect AI (UK AI Safety Institute): https://inspect.ai-safety-institute.org.uk/
- Toolkit Digital Duty of Care: https://github.com/philgear/digital-duty-of-care-toolkit
- Licencia Apache 2.0: https://opensource.org/licenses/Apache-2.0
