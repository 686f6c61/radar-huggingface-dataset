# Radiant28/mt_slm_ctx_compress-3b-120k

## Resumen

mt_slm_ctx_compress-3b-120k es un modelo de lenguaje de aproximadamente 3.190 millones de parametros publicado por el usuario Radiant28 en Hugging Face. Se trata de un ajuste fino (fine-tuning) del modelo ibm-granite/granite-4.0-h-micro de IBM, orientado a una tarea muy concreta: la compresion de contextos largos de sesiones de agentes de programacion de hasta 120.000 tokens en un resumen estructurado con un formato de nueve encabezados exigido por el validador de una arena.

El modelo nace en el ecosistema de Bittensor, concretamente en la subred SN129 gestionada por microtensor, donde se plantea como una "SLM-pool task". Su proposito no es la generacion generalista, sino producir resumenes comprimidos y conformes a un esquema fijo a partir de transcripciones extensas de sesiones de coding agents. Esto lo convierte en una pieza de infraestructura para pipelines de agentes que necesitan condensar historial de contexto sin perder informacion relevante.

Por su tamano y su base (una arquitectura hibrida de tipo Granite MoE), resulta relevante para quienes buscan un modelo pequeno, desplegable en hardware modesto, especializado en compresion de contexto. La informacion publica disponible es escasa: la model card describe el entrenamiento y el uso basico, pero no detalla idiomas, benchmarks ni la mayoria de las especificaciones tecnicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | granitemoehybrid (hibrida, segun tags; derivada de ibm-granite/granite-4.0-h-micro) |
| Parametros totales | 3.191.396.096 (3,19 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 120.000 tokens (contexto de entrada de la tarea; ventana nativa del modelo no disponible) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16/safetensors) |
| Idiomas soportados | no disponible |
| Licencia | other (microtensor-submission), enlace a terminos de microtensor.cloud |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de ibm-granite/granite-4.0-h-micro, un modelo de IBM cuya familia se etiqueta como "granitemoehybrid", lo que sugiere una arquitectura hibrida con componentes de mezcla de expertos. El ajuste fino se realizo mediante LoRA de rango 64 que posteriormente se fusiono (merged) en los pesos, en precision bf16 y en tres etapas. Las tasas de aprendizaje fueron 4,5e-5, 4,0e-5 y 3,5e-5 con decaimiento coseno por etapa, con 180, 120 y 90 pasos respectivamente y semillas 11, 11 y 17.

Los datos de entrenamiento provienen del split de entrenamiento del dataset microtensor-io/ctx-compress-3b-120k, que combina datos reales y sinteticos filtrados por calidad, complementado con sesiones reales adicionales de agentes de programacion. La tarea objetivo es generar un resumen comprimido en el formato de nueve encabezados que exige el validador de la arena. No se detalla el numero total de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Compresion de contextos largos: recibe sesiones de coding agents de hasta 120.000 tokens y produce un resumen condensado.
- Generacion de resumenes con formato estructurado: salida conforme al esquema de nueve encabezados del validador de la arena.
- Procesamiento de transcripciones de sesiones de programacion (historial de conversacion y acciones de agente).
- Generacion de texto autoregresiva estandar mediante transformers (AutoModelForCausalLM).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad declarada; el modelo es consumidor de contexto de agentes, no orquestador.
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Compresion de historial en agentes de codigo: integrar el modelo en un pipeline de agentes para condensar sesiones largas de hasta 120k tokens en un resumen de nueve encabezados, reduciendo el contexto que se reinyecta en pasos posteriores y ahorrando coste de tokens.
- Memoria a largo plazo de asistentes de programacion: usar el resumen generado como memoria persistente entre sesiones, de modo que el agente recupere decisiones, cambios y estado del proyecto sin arrastrar toda la transcripcion.
- Participacion en la subred Bittensor SN129: el modelo esta entrenado especificamente para la tarea ctx_compress-3b-120k de la arena de microtensor, por lo que encaja como candidato en ese entorno de validacion.
- Post-procesado de logs de CI/CD y sesiones de depuracion: resumir transcripciones extensas de ejecuciones y conversaciones tecnicas para generar informes breves y estructurados destinados a revision humana.
- Generacion de resumenes de documentacion tecnica extensa: aprovechar la ventana de 120k tokens para condensar documentos largos en un formato fijo y consistente.
- Prototipado en hardware de consumo: con 3,19 mil millones de parametros, puede ejecutarse en GPUs de gama consumer para experimentar con la tarea de compresion sin infraestructura dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 6,4 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda reservar entre 10 y 16 GB para contextos largos.
- En cuantizacion de 8 bits: alrededor de 3,2 GB de pesos; en 4 bits, alrededor de 1,6 GB, aunque no se han publicado pesos cuantizados oficiales.
- GPU recomendadas: A100 o H100 para procesar contextos de 120k tokens con comodidad; RTX 4090 (24 GB) como opcion de gama alta consumer.
- Cabe en GPU consumer: si, en tarjetas con 16-24 GB (RTX 4080, 4090, A6000) para contextos moderados; los 120k tokens completos exigen atencion al consumo de cache KV.
- Opciones de despliegue: transformers (metodo documentado en la model card); vLLM, llama.cpp, Ollama y TGI no estan confirmados para esta arquitectura hibrida.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mt_slm_ctx_compress-3b-120k | 3,19 mil millones | 120k (tarea) | Compresion de contexto de coding agents | other (microtensor-submission) | Hugging Face |
| ibm-granite/granite-4.0-h-micro | no disponible | no disponible | Modelo base generalista | no disponible | Hugging Face |
| Modelos de ~3B generalistas (p. ej. Llama 3.2 3B, Qwen2.5 3B) | ~3 mil millones | 128k en algunos casos | Generacion general | licencias abiertas | Hugging Face |

La comparacion con alternativas generalistas es limitada porque este modelo esta especializado en una unica tarea y no se han publicado metricas que permitan contrastar su rendimiento frente a otros.

## Limitaciones y advertencias

- Modelo altamente especializado: su entrenamiento esta orientado a la tarea ctx_compress-3b-120k; el rendimiento fuera de ese dominio (generacion general, codigo, matematicas) no esta documentado y probablemente sea limitado.
- Riesgo de alucinacion: al ser un modelo de resumen generativo, puede introducir contenido no presente en el contexto original o omitir detalles relevantes.
- Idiomas soportados no declarados: no hay garantia de comportamiento correcto fuera del idioma o idiomas de entrenamiento.
- Licencia restrictiva: la licencia "other" con nombre microtensor-submission remite a los terminos de microtensor.cloud; es imprescindible revisarlos antes de cualquier uso comercial.
- Escasa documentacion: no se publican benchmarks, datos de contexto nativo, cuantizaciones ni idiomas, lo que dificulta evaluar su calidad en produccion.
- Adopcion muy baja: 26 descargas y 0 likes en el momento de la consulta, sin validacion independiente conocida.
- Dependencia del formato de salida: el modelo espera y produce el esquema de nueve encabezados del validador; desviarse de ese formato puede degradar los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Radiant28/mt_slm_ctx_compress-3b-120k
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-h-micro
- Repositorio de la subred: https://github.com/microtensor-io/microtensor-subnet
- Terminos de licencia: https://www.microtensor.cloud/terms
- Dataset de entrenamiento: microtensor-io/ctx-compress-3b-120k (referenciado en la model card)
