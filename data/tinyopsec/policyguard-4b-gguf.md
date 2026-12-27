# tinyopsec/PolicyGuard-4B-GGUF

## Resumen

PolicyGuard-4B-GGUF es la coleccion de cuantizaciones en formato GGUF de PolicyGuard-4B, un modelo de 4.022 millones de parametros desarrollado por Rakancorle1 y empaquetado por el usuario tinyopsec para su uso con llama.cpp, Ollama y LM Studio. El modelo esta especializado en deteccion de violaciones de politica y de trayectoria en agentes autonomos de navegacion web: recibe una politica y la secuencia de acciones ejecutadas por un agente y emite una clasificacion binaria (`violation` o `no_violation`).

Deriva de Qwen/Qwen3-4B-Instruct-2507, por lo que hereda la arquitectura transformer de Qwen3 y una ventana de contexto de 262.144 tokens, un dato relevante porque las trayectorias de agentes web con muchas acciones pueden alcanzar longitudes considerables. Su publicacion se acompana del dataset PolicyGuardBench y del articulo arXiv 2510.03485, lo que lo convierte en una referencia reproducible para evaluar guardrails en agentes.

La relevancia practica del repositorio radica en que ofrece cuantizaciones desde 2 bits (1,67 GB) hasta 16 bits (8,05 GB), permitiendo desplegar un clasificador de seguridad en hardware modesto con decodificacion greedy y respuestas de cuatro tokens. La licencia Apache 2.0 facilita su integracion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q3_K_M, Q2_K |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura transformer de Qwen3-4B-Instruct-2507 como base, ajustada por Rakancorle1 para la tarea de clasificacion de politicas y trayectorias de agentes. El pipeline declarado en el Hub es `text-generation` (pese a que los tags incluyen `text-classification`), y el uso previsto es generar una etiqueta textual de cuatro tokens como maximo que posteriormente se interpreta de forma booleana.

El ajuste se realizo sobre el dataset Rakancorle1/PolicyGuardBench, referenciado en los metadatos junto al articulo arXiv 2510.03485. No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales mas alla del ajuste especifico para la tarea de guardrail.

## Capacidades

- Clasificacion binaria de politicas: determina si una trayectoria de acciones viola o no una politica dada.
- Deteccion de violaciones de trayectoria en agentes autonomos de navegacion web.
- Procesamiento de ventanas de contexto largas (hasta 262.144 tokens) para trayectorias extensas de agentes.
- Generacion de texto con respuestas controladas (maximo cuatro tokens, temperatura 0).
- Soporte de conversacion en formato `conversational`.
- Compatibilidad con endpoints y despliegue en llama.cpp, llama-cpp-python, Ollama y LM Studio.
- No se documentan capacidades de tool calling, agentes multi-paso, vision, audio ni razonamiento extendido con etiquetas think.

## Casos de uso

- Guardrail en agentes web de compra: el modelo recibe la politica de la tienda (por ejemplo, no enviar formularios sin campos obligatorios) y la secuencia de acciones del agente, y bloquea la trayectoria antes de que se ejecute el paso erroneo. La ventana de 262.144 tokens permite incluir historiales completos de navegacion.
- Auditoria post-hoc de trazas de agentes: procesar registros de acciones de agentes ya ejecutados para clasificar cada trayectoria como cumplidora o infractora y generar informes de cumplimiento.
- Filtrado previo en pipelines de automatizacion: insertar el clasificador como paso de validacion entre la planificacion del agente y la ejecucion de acciones, con coste bajo gracias a la decodificacion de cuatro tokens.
- Moderacion de flujos RPA: validar que bots de automatizacion respetan las politicas operativas definidas por el equipo de seguridad antes de interactuar con sistemas internos.
- Evaluacion de sistemas multi-agente: comparar el comportamiento de distintos agentes sobre un conjunto comun de politicas usando PolicyGuardBench como referencia reproducible.
- Despliegue en entornos con recursos limitados: la cuantizacion Q4_K_M (2,50 GB) o Q2_K (1,67 GB) permite ejecutar el clasificador en portatiles o servidores modestos con llama.cpp.
- Prototipado en LM Studio: usar cualquiera de los archivos GGUF con los ajustes recomendados (temperatura 0, max_tokens 4) para validar politicas personalizadas antes de integrar en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: F16 ~8,05 GB, Q8_0 ~4,28 GB, Q6_K ~3,31 GB, Q5_K_M ~2,89 GB, Q4_K_M ~2,50 GB, Q3_K_M ~2,08 GB, Q2_K ~1,67 GB (mas el overhead del contexto).
- GPU recomendadas: no se especifican en la informacion; por tamano, cuantizaciones Q4_K_M y superiores caben en RTX 3060 12 GB, RTX 4070, RTX 4090 y GPUs de centro de datos como A100 o H100.
- GPU consumer: si, la mayoria de modelos consumer con 6 GB o mas pueden ejecutar Q3_K_M o Q4_K_M; Q2_K puede caber incluso en equipos con 4 GB de VRAM.
- Opciones de despliegue: llama.cpp, llama-cpp-python, Ollama, LM Studio; no se mencionan vLLM ni TGI.
- Latencia y throughput: no disponibles; el articulo recomienda greedy decoding con max new tokens 4, lo que sugiere latencias muy bajas por consulta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| tinyopsec/PolicyGuard-4B-GGUF | 4,02 B | 262.144 | Apache 2.0 | GGUF en el Hub |
| Rakancorle1/PolicyGuard-4B | 4,02 B | 262.144 | Apache 2.0 | Modelo base en el Hub |
| Qwen/Qwen3-4B-Instruct-2507 | 4 B (no disponible el dato exacto) | no disponible | no disponible | Hub |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Idioma: el modelo esta entrenado y documentado solo en ingles; su comportamiento con politicas o trayectorias en otros idiomas no esta verificado.
- Alcance: la tarea esta limitada a clasificacion binaria de politicas y trayectorias; no debe usarse como generador de texto general ni como asistente conversacional.
- Formato de salida: se recomienda interpretar la salida como `no_violation` solo si el texto generado contiene esa cadena; un fallo de prompt o de decodificacion puede producir falsos positivos.
- Sesgos: no se documentan analisis de sesgos en la informacion disponible.
- Alucinacion: al ser un clasificador con respuestas de cuatro tokens el riesgo de salida espuria es bajo, pero no existen datos publicados que lo confirmen.
- Tamano de repositorio: 24,8 GB en total por incluir todas las cuantizaciones; descargar solo el archivo necesario.
- Licencia Apache 2.0: sin restricciones conocidas para uso comercial, pero se recomienda conservar las atribuciones y notas de la model card original.
- Datos de benchmarks y hardware ausentes: no se pueden validar umbrales de rendimiento ni de latencia para produccion con la informacion actual.

## Enlaces

- Hugging Face (repositorio GGUF): https://huggingface.co/tinyopsec/PolicyGuard-4B-GGUF
- Modelo base ajustado: https://huggingface.co/Rakancorle1/PolicyGuard-4B
- Modelo original Qwen3: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset de evaluacion: https://huggingface.co/datasets/Rakancorle1/PolicyGuardBench
- Articulo arXiv: https://arxiv.org/abs/2510.03485
