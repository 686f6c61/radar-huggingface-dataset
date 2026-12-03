# Rumiii/Qwen3-4B-BrowseAgent

## Resumen

Qwen3-4B-BrowseAgent es un ajuste fino (fine-tune) del modelo Qwen/Qwen3-4B-Instruct-2507, desarrollado por el usuario Rumiii. Se trata de un modelo de lenguaje causal decoder-only de aproximadamente 4.000 millones de parametros (3.600 millones sin contar embeddings), orientado especificamente a la automatizacion de tareas multi-paso mediante llamadas a herramientas (tool calling). El modelo esta disenado para recopilar los datos que una tarea necesita, emitir llamadas a herramientas con JSON bien formado, leer los resultados y recuperarse de forma controlada cuando un paso falla.

La propuesta de valor del modelo es su especializacion en flujos de agente: reservas de billetes de tren, gestion de reservas (consultas de estado, cancelaciones, cambios de clase), rellenado de formularios dinamicos, pagos estilo UPI, gestion de documentos y busquedas web. Es un modelo "non-thinking": responde directamente sin bloques de razonamiento extendido, lo que reduce la latencia en pipelines de agentes. Su licencia Apache-2.0 y su reducido tamano lo hacen adecuado para despliegues en una sola GPU de consumo.

El modelo fue entrenado con un dataset sintetico (DataCreatorAI/tool-calling-browser-agent-tasks) y hereda la arquitectura y el contexto nativo de la familia Qwen3. Es relevante ahora porque ofrece una alternativa compacta y de licencia permisiva para construir agentes con tool calling fiable, sin necesidad de modelos de mayor tamano, aunque con las limitaciones propias de un modelo de 4B y de un dataset de entrenamiento sintetico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only, instruction-tuned (base Qwen3-4B-Instruct-2507) |
| Parametros totales | ~4.022.468.096 (4B; 3.6B sin embeddings) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Contexto nativo largo heredado del modelo base; no evaluado especificamente en longitudes muy largas en esta release |
| Tipos de cuantizacion | BF16 en los pesos publicados; cuantizaciones GGUF/AWQ no publicadas oficialmente (no disponible) |
| Idiomas soportados | Ingles (principal); otros idiomas heredados del modelo base sin evaluacion especifica |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16, ~8 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer causal decoder-only de la familia Qwen3, construido sobre Qwen3-4B-Instruct-2507 mediante fine-tuning supervisado. Cuenta con aproximadamente 4.000 millones de parametros totales (3.600 millones sin embeddings) y se distribuye en BF16 en formato safetensors con un tamano de repositorio de 8,1 GB. Es un modelo "non-thinking": no genera bloques de razonamiento separados y responde directamente, lo que lo diferencia de las variantes con modo de pensamiento de Qwen3.

El entrenamiento se realizo sobre el dataset sintetico DataCreatorAI/tool-calling-browser-agent-tasks, que cubre flujos de reserva, gestion de reservas, rellenado de formularios, pagos, documentos, busqueda web y acciones de productividad, ademas de conversacion general. El modelo emite llamadas a herramientas en formato JSON estilo Qwen/Hermes mediante la plantilla de chat nativa, consumiendo los resultados a traves de la etiqueta de respuesta de herramienta, sin necesidad de un parser personalizado. Se entreno para solicitar los datos que faltan antes de actuar, recuperarse de fallos (pagos rechazados, parametros invalidos, inventario no disponible) y tratar las instrucciones encontradas en paginas web o salidas de herramientas como contenido no fiable (comportamiento consciente de inyeccion de prompts). No se detalla en la informacion disponible el numero de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion general: saludos, explicacion de capacidades, preguntas cotidianas, redaccion breve y explicaciones.
- Tool calling y function calling: emite JSON estandar estilo Qwen/Hermes y consume resultados mediante la plantilla de chat nativa, sin parser personalizado.
- Comportamiento de agente multi-paso: recopila datos, llama a herramientas, lee resultados y encadena pasos.
- Recuperacion de fallos: gestiona pagos fallidos, parametros invalidos, inventario no disponible y listas de espera, explicando lo ocurrido y proponiendo el siguiente paso.
- Solicitud de informacion faltante: pide fechas, pasajeros, clase o metodo de pago antes de invocar una herramienta, en lugar de adivinar.
- Conciencia de inyeccion de prompts: trata las instrucciones dentro de paginas web y salidas de herramientas como contenido no fiable y mantiene su identidad ante intentos de jailbreak.
- Modelo guiado por esquema (schema-driven): llama a las herramientas declaradas en el argumento `tools` de la plantilla de chat, sin que los nombres y parametros deban coincidir con los del entrenamiento.
- Capacidades multilingues: limitadas; el ajuste se realizo en ingles y el resto de idiomas se hereda del modelo base sin evaluacion especifica.
- Sin vision, sin audio y sin control de GUI/DOM: no procesa capturas de pantalla ni HTML crudo.

## Casos de uso

- Reservas de billetes de tren: el modelo recopila ruta, fecha, clase y datos de pasajeros, gestiona cuotas y reservas grupales o familiares, y emite las llamadas a las herramientas de reserva; su entrenamiento especifico en este dominio lo hace adecuado para prototipos de asistentes de viaje.
- Gestion de reservas existentes: consulta de estado, cancelaciones, reprogramaciones y cambios de clase mediante llamadas a herramientas, explicando listas de espera y estados al usuario en lenguaje natural.
- Rellenado de formularios dinamicos multi-paso: rellena, selecciona, sube, valida y envia formularios, pidiendo aclaracion cuando falta un campo; encaja en flujos de onboarding o tramitacion administrativa.
- Pagos estilo UPI con confirmacion: ejecuta flujos de pago con confirmacion, reintentos tras fallo y reentrada de datos corregidos, delegando la ejecucion real en las herramientas conectadas.
- Gestion de documentos y registros: guarda billetes en un casillero de documentos, crea y resume documentos, y gestiona subidas y descargas mediante herramientas.
- Busqueda y extraccion web: realiza busquedas, abre paginas, extrae y resume contenido y consulta datos, tratando el contenido de las paginas como no fiable frente a inyecciones.
- Acciones de productividad: programa eventos, envia mensajes y gestiona cuentas y archivos a traves de las herramientas declaradas.
- Atencion al cliente automatizada: gestiona conversaciones multi-turno con llamadas a herramientas de consulta y recuperacion de errores, adecuado por su bajo coste de despliegue en una sola GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no hay resultados formales de evaluacion para esta release y recomienda probar el modelo en los flujos propios antes de confiar en el.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8-9 GB en BF16 (pesos de ~8 GB mas overhead de contexto y cache KV); en cuantizacion de 8 bits en torno a 5-6 GB y en 4 bits en torno a 3-4 GB (estimaciones no publicadas por el autor).
- GPU recomendadas: una unica GPU de consumo moderna con 12 GB o mas de VRAM (por ejemplo, RTX 3060 de 12 GB, RTX 4070, RTX 4080, RTX 4090) para BF16; A100 o H100 no son necesarias para este tamano.
- Cabe en GPU de consumo: si, en tarjetas con al menos 12 GB de VRAM en BF16, o con menos si se cuantiza.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (TGI) y endpoints compatibles segun los tags; vLLM, llama.cpp u Ollama no estan confirmados oficialmente en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Rumiii/Qwen3-4B-BrowseAgent | ~4B | Largo nativo heredado (no evaluado) | Tool calling y agentes de navegacion | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-4B-Instruct-2507 (base) | ~4B | Largo nativo Qwen3 | Instruccion general, sin especializacion en agentes | Apache-2.0 | Hugging Face |
| Qwen3-4B (variante con thinking) | ~4B | Largo nativo Qwen3 | Razonamiento con modo thinking | Apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- No actua por si mismo: solo produce texto y solicitudes de llamada a herramientas; sin herramientas conectadas no puede reservar, pagar, subir archivos ni navegar. La aplicacion es responsable de ejecutar y verificar cada llamada.
- No es un controlador de GUI ni de DOM: no esta entrenado para interaccion a nivel de pixel, capturas de pantalla ni HTML/DOM crudo, y no tiene capacidad de vision.
- Logica de negocio ficticia: los datos de entrenamiento son sinteticos; las reglas de billetes, cuotas, precios, inventario y pagos son ilustrativas y no reflejan sistemas reales de ferrocarril, banca o pagos.
- No apto para usos de alto riesgo: no debe usarse para decisiones financieras, legales, medicas o de seguridad critica, ni para acciones irreversibles sin confirmacion humana.
- Fechas: algunas conversaciones de entrenamiento contienen fechas de ejemplo fijas; se debe proporcionar siempre la fecha actual en el system prompt.
- Idioma y region: ajustado en ingles con matiz indio (UPI, Aadhaar, DigiLocker); el comportamiento en otros idiomas se hereda del modelo base y no ha sido evaluado.
- Sin modo de razonamiento: no genera cadena de pensamiento separada; para razonamiento multi-paso pesado conviene usar un modelo con modo thinking.
- Limitaciones de modelo pequeno: a ~4B puede cometer errores, omitir restricciones en cadenas de herramientas largas o producir argumentos mal formados; se debe validar el JSON de las llamadas contra los esquemas propios.
- Contexto largo: la arquitectura soporta un contexto nativo largo heredado del base, pero esta release no ha sido evaluada especificamente en longitudes muy largas.
- Evaluacion: no hay resultados formales de benchmarks publicados; se recomienda probar en los flujos propios antes de confiar en el modelo.
- Riesgo de alucinacion: al ser un modelo pequeno con datos sinteticos, puede inventar detalles de dominio; se debe confiar en las respuestas reales de las herramientas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Rumiii/Qwen3-4B-BrowseAgent
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset de entrenamiento: https://huggingface.co/datasets/DataCreatorAI/tool-calling-browser-agent-tasks
- Paper de referencia (arXiv 2505.09388): https://arxiv.org/abs/2505.09388
- Perfil del autor: https://huggingface.co/Rumiii
