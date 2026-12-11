# oursship/Oursship-4B

## Resumen

Oursship-4B Open es un modelo de lenguaje de aproximadamente 4.210 millones de parametros desarrollado por Oursship Inc. (Awa-zu Shippu K.K.), una empresa japonesa. Se trata de un ajuste fino mediante LoRA del modelo base Qwen/Qwen3.5-4B (licencia Apache 2.0), especializado en una unica tarea: convertir correos electronicos comerciales de SES (Staffing Engineering Service, el sector japones de intermediacion de personal IT) en un JSON estructurado de 31 campos, incluyendo citas textuales de evidencia del correo original.

El modelo resuelve un problema muy concreto del sector de recursos humanos tecnologico en Japon: la extraccion automatica de datos estructurados (nombre del proyecto, tecnologias requeridas, tarifas, ubicacion, modalidad de trabajo, cadena de intermediacion, etc.) a partir de correos redactados de forma libre y heterogenea. Se distribuye unicamente como un archivo GGUF cuantizado en Q6_K (3,46 GB) que funciona con llama.cpp estandar en una GPU de 8 GB.

Su relevancia actual radica en que, segun la model card, sus pesos en BF16 alcanzan un macro-F1 de 0,9238 en un conjunto de validacion propio de 500 correos, sin diferencia estadisticamente significativa respecto a Claude Opus 5.5 (0,9081). Es la version inicial y gratuita de un producto comercial (Turbo) mas rapido, y esta pensado para despliegue local y on-premise.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen/Qwen3.5-4B), ajuste fino LoRA |
| Parametros totales | 4.205.751.296 (~4,21B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (recomendado en llama.cpp; contexto del modelo base no disponible) |
| Tipos de cuantizacion | Q6_K (unica distribucion publicada); pesos BF16 usados en evaluacion |
| Idiomas soportados | japones (con terminos IT en ingles), ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`oursship-4b-open-Q6_K.gguf`, 3,46 GB); repo de 3,5 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B (revision `851bf6e8`), un transformer decoder-only de aproximadamente 4.210 millones de parametros, y se somete a un ajuste fino supervisado mediante LoRA para la tarea de extraccion de informacion estructurada. No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO; la model card solo indica que el ajuste se realizo sobre correos comerciales SES japoneses y que la evaluacion se hizo sobre 500 correos no usados ni en entrenamiento ni en ajuste.

La innovacion tecnica principal no esta en la arquitectura sino en el diseno de la tarea y del esquema de salida: el modelo genera un unico objeto JSON con los campos `schema_version`, `mail_type` y `records`, donde cada valor incorpora un campo `evidence` con la cita textual del correo original que lo justifica. El sistema de prompts (`prompts/system.md` y `prompts/user.md`) se distribuye junto al modelo y debe usarse sin modificaciones, ya que coincide con el empleado durante el entrenamiento. La decodificacion se realiza con temperatura 0,0 y `enable_thinking: False` en los parametros de la plantilla de chat. No se mencionan tecnicas como decodificacion especulativa o atencion lineal en la informacion disponible (la version Turbo del producto comercial incorpora MTP de prelectura y reduccion de vocabulario, pero no forma parte de esta publicacion).

## Capacidades

- Extraccion de JSON estructurado de 31 campos a partir de un correo electronico comercial SES en japones.
- Generacion de evidencia textual: cada valor extraido incluye una cita del texto original que lo respalda.
- Clasificacion del tipo de correo (`mail_type`), incluyendo correos de respuesta y correos con multiples proyectos o perfiles.
- Manejo de vocabulario tecnico IT en ingles dentro de texto japones (tecnologias, frameworks, modalidades de trabajo).
- Cumplimiento estricto de esquema: 100,0 de tasa de conformidad de esquema en la evaluacion de 300 correos.
- Inferencia local sin conexion mediante llama.cpp con soporte de plantilla de chat Jinja.
- Compatibilidad con endpoints estilo OpenAI (`/v1/chat/completions`).
- No soporta tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido segun la informacion disponible.

## Casos de uso

- Extraccion automatica de datos de ofertas de proyectos: el modelo convierte un correo de propuesta de proyecto en JSON con campos como nombre del proyecto, tecnologias requeridas, tarifa, ubicacion y modalidad, listo para insertar en un ATS o CRM.
- Procesamiento de propuestas de perfiles de ingenieros: a partir de correos de presentacion de candidatos, extrae experiencia, habilidades y disponibilidad, con evidencia textual para auditoria.
- Integracion en pipelines de seleccion de personal: el JSON de salida con `evidence` permite revision humana rapida y trazabilidad de cada dato extraido, util en flujos donde la exactitud es critica.
- Despliegue on-premise en empresas de intermediacion IT: al ejecutarse en una GPU de 8 GB con llama.cpp, permite procesar correos internos sin enviar datos a servicios en la nube.
- Clasificacion y enrutamiento de correos entrantes: el campo `mail_type` permite separar correos de propuesta, respuesta y correos con multiples registros para dirigirlos al equipo adecuado.
- Automatizacion de tareas repetitivas de back-office: con un tiempo de unos 12,89 segundos por correo en una RTX 3070, es adecuado para procesamiento por lotes nocturno de bandejas de correo.
- Generacion de borradores de respuesta: aunque el modelo no esta especializado en redaccion libre, la evaluacion mide el subconjunto de correos de respuesta (macro-F1 de 0,9733), lo que lo hace util para extraer los datos necesarios antes de redactar una contestacion.

## Benchmarks y rendimiento

Evaluacion de produccion sobre 500 correos no vistos (macro-F1, pesos BF16):

| Modelo | Global (macro-F1) | Respuesta (17) | Multiples registros (17) | Conteo correcto (multiples) |
|---|---:|---:|---:|---:|
| Oursship-4B (v10, BF16) | 0,9238 | 0,9733 | 0,8427 | 14/17 |
| Claude Opus 5.5 | 0,9081 | 0,9224 | 0,9060 | 14/17 |
| DeepSeek V4.1 Flash (sin razonamiento) | 0,8163 | 0,7746 | 0,6906 | 9/17 |
| Qwen3.5-4B (sin ajuste) | 0,4118 | 0,1164 | 0,3379 | 3/17 |

Diferencias: frente a Claude Opus 5.5, +1,57 puntos (IC 95% [-0,77, +3,58], sin significacion estadistica); frente a DeepSeek V4.1 Flash, +10,75 puntos (IC 95% [+7,81, +13,49]).

Evaluacion del archivo Q6_K distribuido sobre 300 correos (escala 0-100):

| Modelo | Global (macro-F1) | micro-F1 | Conformidad de esquema | Valores sin evidencia (menor es mejor) |
|---|---:|---:|---:|---:|
| Oursship-4B Open (Q6_K) | 93,8 | 94,3 | 100,0 | 0,8 |
| Oursship-4B (BF16, mismos pesos) | 93,4 | 94,3 | 100,0 | 0,3 |
| Oursship-4B Turbo (producto) | 91,8 | 93,1 | 99,3 | 0,1 |
| Claude Opus 5.5 | 93,0 | 93,1 | 100,0 | 16,5 |
| Gemini 4 Neon | 91,8 | 92,7 | 100,0 | 0,8 |
| GPT-6.2 Astra | 89,9 | 89,7 | 100,0 | 0,0 |
| DeepSeek V4.1 Flash | 84,8 | 86,9 | 100,0 | 3,4 |
| Qwen3.5-4B (sin ajuste) | 47,5 | 55,4 | 57,7 | 30,0 |

Mediciones realizadas en NVIDIA L4 con llama.cpp y cache KV en f16. Se trata de un benchmark propio del autor, no de un benchmark publico.

## Requisitos de hardware

- VRAM estimada: aproximadamente 4-5 GB para el archivo Q6_K de 3,46 GB mas cache KV; la model card indica que funciona en una GPU de 8 GB.
- GPU recomendadas: NVIDIA L4 (usada en la evaluacion de precision), RTX 3070 (usada en la medicion de latencia), cualquier GPU consumer con 8 GB o mas.
- Cabe en GPU consumer: si, en RTX 3070, RTX 4060 Ti 8 GB, RTX 4070 y superiores.
- Despliegue: llama.cpp (`llama-server`) con `-ngl 99 -fa on -c 32768 --jinja`; compatible con la API de chat completions estilo OpenAI.
- Latencia y throughput: aproximadamente 12,89 segundos por correo en RTX 3070 con una sola instancia; la version comercial Turbo alcanza 2,29 segundos por correo (1,76 s/correo con 2 en paralelo) en el mismo hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Macro-F1 (benchmark del autor) | Licencia | Distribucion |
|---|---|---|---|---|---|
| Oursship-4B Open | ~4,21B | 32K (recomendado) | 93,8 (Q6_K) | Apache 2.0 | GGUF local |
| Qwen3.5-4B (base) | ~4,21B | no disponible | 47,5 | Apache 2.0 | safetensors/GGUF |
| Claude Opus 5.5 | no disponible | no disponible | 93,0 | propietaria | API |
| Gemini 4 Neon | no disponible | no disponible | 91,8 | propietaria | API |
| DeepSeek V4.1 Flash | no disponible | no disponible | 84,8 | no disponible | API |

La comparacion se limita al benchmark propio del autor sobre la tarea de extraccion SES; no hay datos de benchmarks publicos generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Limitaciones y advertencias

- Modelo de proposito unico: solo funciona con correos comerciales SES en japones; no es util para conversacion general, resumen, traduccion ni otros dominios.
- Rendimiento inferior a los mejores modelos generales en correos con multiples proyectos o perfiles en un mismo mensaje (0,8427 frente a 0,9060 de Claude Opus 5.5).
- El benchmark es propio del autor, construido con datos internos, y no ha sido validado de forma independiente.
- El esquema de salida no incluye campos dedicados para nombres de personas, empresas, direcciones de correo electronico ni numeros de telefono.
- Riesgo de alucinacion mitigado pero no eliminado: la evaluacion registra un 0,8 de valores sin evidencia en la version Q6_K.
- La licencia Apache 2.0 permite uso comercial y on-premise, pero la model card no ofrece garantias ni soporte para la version Open (el soporte y las actualizaciones son exclusivos de la version Turbo de pago).
- La latencia de 12,89 segundos por correo en RTX 3070 puede ser limitante para flujos en tiempo real.
- Solo se distribuye en Q6_K; no hay otras cuantizaciones oficiales publicadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oursship/Oursship-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Pagina del proyecto y demo: https://www.oursship.co.jp/oursship4b
- Version comercial Turbo y consultas de implantacion: https://www.oursship.co.jp/oursship4b#pricing
