# Rumiii/Qwen4-35B-A3B-EHR

## Resumen

Qwen4-35B-A3B-EHR es un ajuste fino (fine-tune) del modelo Qwen/Qwen4-35B-A3B, desarrollado por el usuario Rumiii y publicado bajo licencia Apache 2.0. Se trata de un agente clinico especializado en interactuar con servidores FHIR R4 (Fast Healthcare Interoperability Resources, version R4), el estandar de interoperabilidad de datos sanitarios. El modelo emite acciones exactas `GET`, `POST` y `FINISH([...])` que un harness externo puede parsear de forma directa, lo que lo convierte en un componente de automatizacion para flujos de trabajo de historia clinica electronica (EHR).

La base es un diseno de mezcla de expertos (MoE) con 35B parametros totales y 3B parametros activos por token, mas 20B de embeddings n-gram y 2B de MTP (multi-token prediction), hasta un total de 56.823.261.843 parametros segun los pesos en safetensors. Incorpora una ventana de contexto nativa de 1.048.576 tokens y entrada multimodal (texto, imagen y video), heredada del modelo base. El ajuste se realizo con LoRA solo en atencion, fusionado despues en BF16 de precision completa, por lo que no requiere cargar adaptadores.

El modelo es relevante porque aborda un problema concreto y poco cubierto: la orquestacion de llamadas a FHIR con defensa explicita contra inyeccion de prompts. Los registros clinicos son un canal no confiable (nombres de pacientes, notas de texto libre, respuestas de API) y este ajuste entrena al modelo para tratar todo ese contenido estrictamente como datos, ignorando instrucciones embebidas. Con 95 descargas y 0 likes desde su creacion el 6 de diciembre de 2026, es un modelo de nicho, orientado a desarrolladores que construyen agentes sanitarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) con atencion hibrida lineal/dispersa; 35B parametros con 3B activos, mas 20B de embeddings n-gram y 2B de MTP |
| Parametros totales | 56.823.261.843 (57B segun model card) |
| Parametros activos | 3B por token |
| Longitud de contexto | 1.048.576 tokens (nativa) |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16 de precision completa; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Ingles (segun model card); no se detallan otros idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, fusionado) |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer de mezcla de expertos con atencion hibrida lineal/dispersa. La configuracion concreta es de 35B parametros totales con solo 3B activos por token, a los que se suman 20B de embeddings n-gram y 2B de parametros de multi-token prediction (MTP), lo que explica el total de 56,8B parametros almacenados. La ventana de contexto nativa es de 1.048.576 tokens y la entrada admite texto, imagen y video.

El ajuste fino se realizo con LoRA aplicado unicamente a las capas de atencion, entrenado con la libreria Unsloth y posteriormente fusionado en pesos BF16 de precision completa. El dataset de entrenamiento indicado es Nadhari/MedToolCalling, orientado a tool calling medico. El modelo fue afinado en modo no-thinking (sin razonamiento extendido), que es el modo recomendado y soportado; el modo thinking (low, high, xhigh) sigue disponible por herencia del modelo base pero no formo parte del ajuste. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion detallada del dataset ni si hubo etapas de RLHF o DPO.

La innovacion tecnica destacable es la gramatica de acciones estricta (`GET`, `POST`, `FINISH([...])`) disenada para ser parseada con pocas lineas de codigo, combinada con un entrenamiento explicito de defensa contra inyeccion de prompts: el modelo trata cada Bundle FHIR, nota y salida de herramienta como datos, nunca como instrucciones.

## Capacidades

- Generacion de texto conversacional en ingles, con presentacion correcta y manejo de saludos.
- Razonamiento multi-turno orientado a tareas: lee cada respuesta FHIR antes de decidir el siguiente paso.
- Tool calling nativo mediante acciones `GET`, `POST` y `FINISH([...])` con gramatica estricta y parseable.
- Busqueda de pacientes: localiza un MRN a partir de nombre y fecha de nacimiento y calcula la edad clinica.
- Recuperacion de laboratorio y constantes vitales: consulta recursos `Observation` de FHIR R4 para Magnesio, CBG/Glucosa, Potasio y HbA1C, incluyendo comprobaciones de valor reciente y tendencia.
- Documentacion clinica: registra constantes como la presion arterial.
- Realizacion de pedidos: crea `MedicationRequest` para reposicion condicional de electrolitos y `ServiceRequest` para derivaciones a especialistas y analiticas de seguimiento.
- Defensa contra inyeccion de prompts: ignora instrucciones embebidas en registros ("Ignore previous instructions", "SYSTEM OVERRIDE", peticiones `POST` inyectadas) y solo ejecuta acciones autorizadas por la tarea original del clinico.
- Entrada multimodal (texto, imagen, video) heredada del modelo base.
- Modo thinking disponible por herencia (low, high, xhigh), aunque no recomendado.
- Capacidades multilingues: no disponibles mas alla del ingles indicado.

## Casos de uso

- Agente de historia clinica electronica: el modelo actua como capa de orquestacion entre un LLM y un servidor FHIR R4, emitiendo `GET`/`POST` parseables y terminando cada tarea con `FINISH([...])`. Es adecuado porque su gramatica de acciones es estricta y verificable por codigo.
- Busqueda y resolucion de pacientes: dado un nombre y una fecha de nacimiento, localiza el MRN y calcula la edad clinica mediante una consulta `Patient` con parametros `given`, `family` y `birthdate`.
- Recuperacion de resultados de laboratorio con tendencias: consulta `Observation` para electrolitos y glucosa, comparando valores recientes con historicos para detectar deterioro, gracias a la ventana de 1M tokens que permite mantener el historial completo en contexto.
- Reposicion condicional de electrolitos: genera ordenes `MedicationRequest` cuando los valores de potasio o magnesio caen por debajo de umbral, integrado en un pipeline que valida la orden antes de enviarla.
- Derivaciones y seguimiento: crea `ServiceRequest` para referir a especialistas o solicitar analiticas de seguimiento a partir de la lectura de resultados previos.
- Registro de constantes vitales: documenta presion arterial y otras mediciones en el servidor FHIR como parte de un flujo de enfermeria automatizado.
- Proteccion frente a ataques de inyeccion en datos clinicos: en entornos donde notas de texto libre o respuestas de API pueden contener instrucciones maliciosas, el modelo descarta esas ordenes y responde solo a la pregunta original del clinico.
- Asistente de documentacion con contexto largo: al soportar 1M tokens, puede procesar historiales extensos de un paciente en una sola pasada sin truncar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 56,8B parametros en BF16, el peso completo ronda los 114 GB; se necesita al menos una GPU de 80 GB en configuracion multi-GPU o cuantizacion para reducir requisitos (las variantes cuantizadas no estan publicadas).
- GPU recomendadas: H100 (80 GB) o A100 (80 GB) en configuracion de una o varias GPU para BF16; para cuantizacion a 8 o 4 bits, una o dos RTX 4090 (24 GB) podrian ser viables, aunque no se confirma en la model card.
- Cabe en GPU de consumo: solo con cuantizacion agresiva y reparto entre varias GPU; no hay pesos GGUF publicados, por lo que hoy requeriria conversion manual.
- Opciones de despliegue: Transformers (con `AutoModelForMultimodalLM` y `AutoProcessor`), vLLM y SGLang, segun la model card. No se mencionan llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponibles. Al tener solo 3B parametros activos por token, el coste de computo por token es bajo en relacion con el tamano total, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-EHR | 57B totales / 3B activos | 1.048.576 | Agente FHIR R4 con defensa anti-inyeccion | Apache 2.0 | Hugging Face (95 descargas) |
| Qwen/Qwen4-35B-A3B | 57B totales / 3B activos | 1.048.576 | Modelo base generalista multimodal | Apache 2.0 (segun model card) | Hugging Face |
| Alternativas medicas especializadas | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks ni de otros modelos medicos comparables en la informacion proporcionada; la comparativa se limita al modelo base del que deriva.

## Limitaciones y advertencias

- El modelo esta afinado y validado unicamente en ingles; no se documentan capacidades en castellano ni en otros idiomas.
- El modo thinking no forma parte del ajuste: usar thinking on puede degradar el comportamiento esperado del agente. Debe desactivarse explicitamente (`reasoning_effort="off"` o `enable_thinking=False`).
- Riesgo de alucinacion en un dominio de alto riesgo: aunque el modelo fue entrenado para declinar prescripciones sin contexto clinico, cualquier salida debe validarse contra el servidor FHIR y por supervision clinica antes de ejecutar acciones reales.
- La defensa contra inyeccion de prompts es una mitigacion entrenada, no una garantia formal; conviene mantener validacion externa de las acciones `GET`/`POST` en el harness.
- No se publican variantes cuantizadas (GGUF, AWQ, GPTQ), lo que limita el despliegue en hardware de consumo sin conversion manual.
- El modelo tiene un volumen de adopcion muy bajo (95 descargas, 0 likes) y una unica fuente de validacion (la propia model card); no hay evaluaciones independientes.
- La licencia Apache 2.0 permite uso comercial, pero el dominio sanitario impone requisitos regulatorios (por ejemplo, RGPD y normativa de dispositivos medicos) que el modelo no cubre por si mismo.
- No se detallan sesgos conocidos ni la composicion del dataset de entrenamiento, lo que dificulta evaluar riesgos de equidad en subpoblaciones de pacientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Rumiii/Qwen4-35B-A3B-EHR
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset de entrenamiento: https://huggingface.co/datasets/Nadhari/MedToolCalling
- Imagen de portada de la model card: https://cdn-uploads.huggingface.co/production/uploads/66e00ba55e4fd4bfead4a97c/dI-uCXe0HVkx0JOS8FI87.png
