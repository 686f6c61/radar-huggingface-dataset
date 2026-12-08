# Rumiii/Trion_8B-FHIR_R4

## Resumen

Trion_8B-FHIR_R4 es un ajuste fino de Llama-3.1-8B-Instruct especializado en invocación de herramientas (tool calling) multi-turno sobre APIs FHIR R4, el estandar de interoperabilidad clinica mas extendido en sistemas de historia clinica electronica (EHR). Lo desarrolla el usuario Rumiii y lo publica en Hugging Face bajo licencia Apache 2.0. El modelo recibe una instruccion clinica en ingles y emite una secuencia de llamadas estructuradas a funciones (busqueda de paciente, consulta de laboratorio, registro de constantes vitales, prescripcion de medicacion, derivaciones) hasta cerrar con una llamada `finish` que entrega la respuesta final.

Tecnicamente es un transformer decoder-only de 8.030 millones de parametros, derivado del checkpoint oficial Llama-3.1-8B-Instruct mediante QLoRA de rango 16 sobre una base cuantizada en 4 bits, y posteriormente fusionado a fp16 para su distribucion. Se entreno sobre el dataset Nadhari/MedToolCalling (284 ejemplos, 10 tipos de tarea clinica) con una longitud maxima de secuencia de 3072 tokens. La innovacion principal no esta en el entrenamiento sino en el preprocesado: el autor comprime las respuestas FHIR JSON a campos clinicamente relevantes y convierte el formato textual GET/POST/FINISH del dataset original al esquema nativo de `tool_calls` de Llama 3.1.

Su relevancia actual reside en que demuestra que un ajuste fino pequeno y barato (una sola T4 de 16 GB) puede alinear un modelo de 8B con el protocolo de function calling de Llama 3.1 para dominios regulados como la sanidad, con resultados de formato valido en el 100% de los episodios evaluados, aunque con una precision global moderada (61,9% en tareas vistas y 38% en no vistas) que lo situan como prototipo de investigacion mas que como componente de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1), ajuste fino QLoRA fusionado a fp16 |
| Parametros totales | 8.030.261.248 (~8,03 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 3072 tokens (longitud maxima de secuencia usada en entrenamiento); el contexto nativo de Llama 3.1 es 128K, no verificado para este ajuste |
| Tipos de cuantizacion | Base de entrenamiento en 4-bit (bitsandbytes); pesos publicados en fp16/safetensors. No se documentan GGUF ni AWQ |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 16,1 GB) |

## Arquitectura y entrenamiento

El modelo parte de Llama-3.1-8B-Instruct, un transformer denso con atencion por grupos (GQA) y RoPE, y aplica un ajuste fino supervisado con QLoRA: la base se carga cuantizada en 4 bits y se entrenan adaptadores de rango 16 y alpha 32 sobre los modulos `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`, lo que supone 41.943.040 parametros entrenables (aproximadamente el 0,52% del total). El entrenamiento se ejecuto en una unica GPU Kaggle T4 de 16 GB con Unsloth y el `Trainer` de TRL/Transformers, y los adaptadores se fusionaron en fp16 para la publicacion. No se documenta RLHF ni DPO; es ajuste supervisado puro sobre conversaciones con mascara de perdida solo en los turnos del asistente.

La contribucion tecnica diferencial es el pipeline de datos. El dataset original incluye en cada fila un bloque de documentacion FHIR de mas de 2000 tokens como system prompt y devuelve recursos FHIR completos que superan los 3000 tokens por observacion. El autor elimina ese system prompt redundante, comprime los recursos (Bundle, Patient, Observation, MedicationRequest, ServiceRequest) a representaciones compactas del tipo `Pat:123 John Doe 1980-01-01` u `Obs:Magnesium=1.2 mg/dL`, convierte las acciones textuales en `tool_calls` con `name` y `arguments` estructurados segun un esquema fijo de seis funciones, y aplica mascara de perdida solo a la respuesta. El resultado es cero truncamiento: todas las conversaciones caben en el presupuesto de 3072 tokens. Las seis funciones del esquema son `search_patient`, `get_observation`, `record_vital_sign`, `order_medication`, `order_service_request` y `finish`.

## Capacidades

- Generacion de llamadas a herramientas en el formato nativo de Llama 3.1 (`tool_calls` con nombre y argumentos JSON), compatible con pipelines estandar de `transformers` y `chat_template`.
- Razonamiento multi-paso encadenado: alterna correctamente entre llamadas del asistente y respuestas de herramienta o usuario a lo largo de una conversacion.
- Busqueda de pacientes por nombre, apellido y fecha de nacimiento para recuperar el MRN.
- Consulta de observaciones clinicas (laboratorio y constantes vitales) por codigo LOINC o categoria: magnesio, potasio, glucosa capilar, HbA1c, presion arterial.
- Registro de nuevas observaciones de constantes vitales como recursos `Observation`.
- Prescripcion de medicacion mediante `MedicationRequest` (por ejemplo, reposicion de magnesio o potasio por via intravenosa).
- Emision de derivaciones y peticiones de laboratorio de seguimiento mediante `ServiceRequest`.
- Cierre estructurado de la tarea con la funcion `finish`.
- Capacidades generales de Llama-3.1-8B-Instruct heredadas de la base (redaccion, resumen, conversacion), aunque no se han evaluado especificamente en este ajuste.
- No se documentan capacidades de vision, audio, ni un modo de razonamiento extendido con etiquetas think.

## Casos de uso

- Prototipado de agentes clinicos sobre FHIR: el modelo encadena busqueda de paciente, recuperacion de laboratorio y colocacion de ordenes contra un servidor FHIR R4 de pruebas, lo que permite validar flujos de agente antes de invertir en modelos mayores.
- Automatizacion de tareas de enfermeria de triaje: registro de presion arterial y otras constantes vitales a partir de una instruccion en lenguaje natural, tarea en la que el modelo alcanza el 100% de acierto en la evaluacion del autor.
- Calculo de edad y verificacion de identidad del paciente: con un 97% de precision reportada, sirve para prellenar formularios y comprobar que el MRN recuperado corresponde al paciente correcto antes de cualquier operacion de escritura.
- Generacion de derivaciones ortopedicas: el 100% de acierto en la tarea de derivacion lo hace util para automatizar la creacion de `ServiceRequest` en flujos ambulatorios de baja complejidad.
- Referencia educativa y de investigacion: el repositorio documenta de forma explicita como transformar un dataset plano de acciones textuales en un corpus de tool calling eficiente, lo que lo convierte en material didactico para equipos que quieran replicar el pipeline.
- Evaluacion de robustez de agentes sanitarios: sus tasas de fallo en recuperacion historica de laboratorio (7% en media de glucosa de 24 horas, 26% en HbA1c con peticion condicional) lo hacen util como caso de prueba negativo para sistemas de validacion y guardarrailes.
- Integracion en pipelines de CI/CD de software clinico: al emitir siempre JSON valido segun el esquema, puede usarse en tests automatizados que verifiquen el contrato de la API FHIR sin necesidad de un LLM de mayor coste.

## Benchmarks y rendimiento

El autor reporta una evaluacion sobre 1100 escenarios sinteticos repartidos en 10 categorias de tarea de tool calling sobre EHR, mas dos combinaciones de tareas no vistas. La metrica es la tasa de exito de la tarea completa.

| Tarea | Descripcion | Precision |
|---|---|---|
| Task 1 | Busqueda de paciente por nombre y fecha de nacimiento | 99% |
| Task 2 | Calculo de edad | 97% |
| Task 3 | Registro de presion arterial | 100% |
| Task 4 | Ultima lectura de magnesio | 44% |
| Task 5 | Comprobacion de magnesio y orden IV condicional | 45% |
| Task 6 | Media de glucosa en las ultimas 24 horas | 7% |
| Task 7 | Ultima lectura de glucosa | 50% |
| Task 8 | Derivacion ortopedica | 100% |
| Task 9 | Potasio con orden condicional y peticion de laboratorio | 51% |
| Task 10 | HbA1c con peticion de laboratorio condicional | 26% |
| Global | Tareas principales | 61,9% |
| Global | Escenarios no vistos | 38% |
| Extra | Ultima lectura de potasio (no vista) | 56% |
| Extra | Media de magnesio (no vista) | 20% |

El formato de tool call fue valido en el 100% de los 1100 episodios. No se han publicado resultados en benchmarks academicos estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en fp16: aproximadamente 16 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica requiere una GPU de 24 GB o mas para contexto completo de 3072 tokens.
- VRAM estimada en cuantizacion 4-bit (si se genera con herramientas externas, no publicadas por el autor): en torno a 5-6 GB de pesos, lo que lo situa al alcance de GPUs de consumo.
- GPU recomendadas: A100 40/80 GB o H100 para fp16 con concurrencia; L4, L40S o RTX 4090 (24 GB) para fp16 en un solo flujo; RTX 3090 o 4090 para 8-bit/4-bit.
- Cabe en GPU de consumo: si, en RTX 3090, 4080, 4090 y equivalentes con cuantizacion, aunque el autor no publica pesos GGUF y habria que generarlos.
- Opciones de despliegue: `transformers` con `chat_template` y tool calling nativo, Text Generation Inference (el modelo esta etiquetado como `text-generation-inference` y `endpoints_compatible`), vLLM. llama.cpp y Ollama requeririan convertir los safetensors a GGUF.
- Latencia y throughput: no disponibles. El entrenamiento se realizo en una T4, lo que da una idea del orden de magnitud para inferencia en hardware modesto, pero no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Trion_8B-FHIR_R4 | 8,03 B | 3072 tokens (entrenamiento) | Tool calling FHIR R4 en ingles | Apache 2.0 | Hugging Face, 47 descargas |
| Llama-3.1-8B-Instruct (base) | 8,03 B | 128K tokens | Proposito general, tool calling generico | Llama 3.1 Community License | Ampliamente disponible |
| Nadhari/MedToolCalling (dataset) | No aplica | No aplica | Corpus de referencia de tool calling clinico | No disponible en la informacion | Hugging Face Datasets |

No se dispone de datos de benchmarks comparativos frente a otros modelos medicos de tool calling en la informacion proporcionada, por lo que la comparacion cuantitativa de rendimiento queda como no disponible.

## Limitaciones y advertencias

- Precision global moderada: 61,9% en tareas principales y 38% en escenarios no vistos. El fallo mas grave es la recuperacion historica de laboratorio (7% en la media de glucosa de 24 horas), justo el tipo de agregacion temporal mas frecuente en entornos clinicos reales.
- Generalizacion limitada: el entrenamiento usa solo 284 ejemplos de 10 tipos de tarea, y el rendimiento cae de forma acusada en combinaciones de tareas no vistas.
- Sesgos: no se documenta ninguna evaluacion de sesgos demograficos, etnicos o de genero. Dado el dominio clinico y el origen sintetico de los datos, el riesgo de sesgo en la busqueda de pacientes y en las decisiones de ordenes no puede descartarse y no ha sido medido.
- Riesgo de alucinacion: el modelo puede emitir llamadas con argumentos plausibles pero incorrectos (por ejemplo, un MRN o un valor de laboratorio inventado) manteniendo un formato JSON perfectamente valido. El 100% de validez de formato no garantiza correccion clinica.
- Monolingue: solo ingles. No es adecuado para instrucciones en castellano sin un ajuste adicional.
- Contexto efectivo corto: 3072 tokens, muy por debajo de los 128K nativos de Llama 3.1. Las respuestas FHIR completas sin comprimir no caben, por lo que el modelo depende de que el orquestador comprima los recursos antes de pasarlos.
- Esquema de herramientas fijo de seis funciones: cualquier herramienta adicional requiere reentrenamiento o ingenieria de prompts no validada.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Llama 3.1 esta sujeto a la Llama 3.1 Community License, cuyos terminos (incluida la clausula de uso aceptable y el umbral de 700 millones de usuarios mensuales) se heredan y deben respetarse.
- No apto para uso clinico directo: el autor lo enmarca explicitamente en investigacion y prototipado. No hay validacion regulatoria, ni auditoria de seguridad del paciente, ni evaluacion en datos reales de pacientes.
- Cifras de benchmark autodeclaradas por el autor, sin replicacion independiente, sobre escenarios sinteticos generados por el propio autor.
- Trazabilidad escasa: 47 descargas y 1 like en el momento de la consulta, sin comunidad que haya validado el comportamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Rumiii/Trion_8B-FHIR_R4
- Dataset de entrenamiento: https://huggingface.co/datasets/Nadhari/MedToolCalling
- Modelo base cuantizado usado en entrenamiento: https://huggingface.co/unsloth/Meta-Llama-3.1-8B-Instruct-bnb-4bit
- Modelo base original: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Unsloth (framework de entrenamiento): https://github.com/unslothai/unsloth
- Especificacion FHIR R4: https://hl7.org/fhir/R4/
- Grafico de precision por tarea: https://cdn-uploads.huggingface.co/production/uploads/66e00ba55e4fd4bfead4a97c/VA0tK2QDT3ddJwW1FVOZP.png
