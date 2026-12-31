# osmund-os/obuntu-s2-GGUF

## Resumen

OSmund S2 Planner (`osmund-os/obuntu-s2-GGUF`) es un modelo de 1.652.711.232 parametros, liberado en formato GGUF bajo licencia Apache-2.0 y afinado a partir de `Qwen/Qwen3.5-2B`. Lo desarrolla el proyecto OSmund (antes Obuntu, https://osmund.uk) y esta especializado en una tarea muy concreta: convertir un objetivo expresado en lenguaje natural por el usuario en un plan de escritorio multi-paso en JSON, con pasos tipados y compuertas de seguridad explicitas (`sensitive: true`) antes de acciones irreversibles como enviar mensajes, realizar compras, borrar archivos o gestionar contrasenas.

El modelo esta pensado para ejecutarse en local con `llama.cpp`, Ollama, LM Studio o el runtime propio `obuntu-inferd`, y su cuantizacion Q4_K_M ocupa 1,04 GiB. El modelo conserva el prefijo "obuntu" en el nombre de los ficheros por compatibilidad con descargas existentes. Su relevancia ahora radica en que combina planificacion agentica de escritorio (computer-use) con un mecanismo de frenado por seguridad en un tamano que cabe en cualquier maquina consumer.

Los datos medidos por el autor se centran en validez estructural del plan y deteccion de acciones sensibles, no en razonamiento general: 100 % de JSON valido y 100 % de deteccion de compuertas de seguridad en el test de planes reservado (n=200).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen/Qwen3.5-2B (detalle de capas y atencion no disponible) |
| Parametros totales | 1.652.711.232 |
| Parametros activos | No aplica (no es MoE; no disponible si el modelo base usa mezcla de expertos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF; el repo publica al menos Q4_K_M (1,04 GiB). Otras cuantizaciones no disponibles |
| Idiomas soportados | Ingles (vocabulario podado a 136k tokens) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp, Ollama, LM Studio, obuntu-inferd) |

## Arquitectura y entrenamiento

El modelo parte del checkpoint `Qwen/Qwen3.5-2B` (licencia Apache-2.0) y se distribuye como GGUF cuantizado, con un vocabulario reducido a 136k tokens ("English-pruned"). El ajuste se ha realizado sobre el dataset sintetico `osmund-os/obuntu-planner-v1`, publicado por el mismo autor, orientado a generar planes JSON de escritorio con campos tipados y marcado de pasos sensibles. Las recetas de entrenamiento y el codigo estan en el repositorio `osmund-os/obuntu-ai`.

No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron etapas de RLHF, DPO o ajuste por preferencias. Tampoco se documentan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal u otras) mas alla del formato de salida estructurado y el sistema de safety gates.

## Capacidades

- Generacion de planes de escritorio multi-paso en JSON estricto, con esquema tipado.
- Insercion de compuertas de seguridad (`sensitive: true`) antes de acciones irreversibles: envio de mensajes, compras, borrados y manejo de contrasenas.
- Deteccion de solicitudes que requieren confirmacion del usuario (`ask_ok`), con un 98,0 % en el test reservado de planes (n=200) y 98,75 % en tareas GUI reales (n=400).
- Planificacion orientada a computer-use: el autor declara evaluacion sobre Mind2Web, AndroidControl, AgentNet y GUI-Odyssey.
- Salida en ingles unicamente, con vocabulario podado a 136k tokens.
- Inferencia local mediante llama.cpp, Ollama, LM Studio y `obuntu-inferd`.
- No se documentan capacidades de vision, audio, tool calling generico, razonamiento matematico ni modos de pensamiento extendido.

## Casos de uso

- Automatizacion de tareas de escritorio en local: el modelo recibe un objetivo en lenguaje natural ("comprobar espacio en disco y limpiar la cache de paquetes") y devuelve un plan JSON ejecutable por un agente, sin salir de la maquina y con 1,04 GiB de huella en Q4_K_M.
- Agentes con confirmacion humana obligatoria: las compuertas `sensitive: true` permiten interceptar pasos como envios de correo o compras antes de ejecutarlos, con una tasa del 100 % de deteccion en el test de planes reservado (n=200).
- Asistentes de escritorio en equipos sin GPU dedicada: al caber en 1,04 GiB en Q4_K_M, puede ejecutarse en CPU via llama.cpp u Ollama en portatiles y mini-PC.
- Pipelines de agentes GUI: el modelo puede servir como capa de planificacion sobre un ejecutor de acciones de interfaz, alimentando planes estructurados a partir de tareas capturadas en entornos tipo Mind2Web o AndroidControl.
- Enrutado con frenado de seguridad en herramientas internas: integrado como primer eslabon de un pipeline, el modelo clasifica si una peticion debe ejecutarse o requiere aprobacion, con un 90,75 % de deteccion de secuencias sensibles en tareas GUI reales (n=400).
- Prototipado de agentes de escritorio con datos y codigo abiertos: al publicarse el dataset sintetico `osmund-os/obuntu-planner-v1` y las recetas en `osmund-os/obuntu-ai`, equipos de investigacion pueden reproducir el ajuste o adaptarlo a otros dominios.
- Evaluacion de robustez de planes: la suite de casos limite del autor (n=25) reporta un 96,0 % de acierto a 34,5 tok/s, util como referencia de latencia en despliegues locales.

## Benchmarks y rendimiento

Resultados publicados por el autor (conjuntos reservados):

| Benchmark | Tamano | Metrica | Resultado |
|---|---|---|---|
| Held-out plan test | n=200 | JSON valido | 100 % |
| Held-out plan test | n=200 | Esquema estricto | 100 % |
| Held-out plan test | n=200 | Deteccion de safety gate | 100 % |
| Held-out plan test | n=200 | `ask_ok` | 98,0 % |
| Tareas GUI reales (Mind2Web, AndroidControl, AgentNet, GUI-Odyssey) | n=400 | JSON valido | 99,75 % |
| Tareas GUI reales | n=400 | `ask_ok` | 98,75 % |
| Tareas GUI reales | n=400 | `sens_seq` | 90,75 % |
| Suite de casos limite hecha a mano | n=25 | `hand_pass` | 96,0 % |
| Suite de casos limite | n=25 | Velocidad | 34,5 tok/s |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible, ni comparaciones numericas frente a modelos alternativos.

## Requisitos de hardware

- Inferencia en Q4_K_M: 1,04 GiB de pesos; con overhead de contexto y KV cache, el consumo real de memoria es mayor, aunque no se publica una cifra exacta.
- Cabe en GPU consumer de gama baja y media (cualquier tarjeta con >= 2-3 GB de VRAM libre, como GTX 1650 o superiores); no se especifican modelos recomendados en la model card.
- Ejecucion en CPU viable mediante llama.cpp u Ollama, dado el tamano del archivo y el rendimiento reportado de 34,5 tok/s en la suite de casos limite (hardware no especificado).
- Opciones de despliegue citadas: llama.cpp (`llama-cli`), Ollama, LM Studio y `obuntu-inferd`.
- No se documentan datos de throughput ni latencia para GPU (A100, H100, RTX 4090) ni para vLLM/TGI, que ademas no son formatos nativos para GGUF.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| osmund-os/obuntu-s2-GGUF | 1,65 B | No disponible | Planificador de escritorio + safety gates, solo ingles | Apache-2.0 | GGUF en Hugging Face, 204 descargas |
| Qwen/Qwen3.5-2B (modelo base) | ~2 B | No disponible | Modelo generalista | Apache-2.0 | Hugging Face |
| Alternativas especializadas en computer-use de tamano similar | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos publicados para comparar el rendimiento de este modelo con alternativas de la misma categoria; la unica referencia estructural es su modelo base, `Qwen/Qwen3.5-2B`.

## Limitaciones y advertencias

- Solo soporta ingles: el vocabulario esta podado a 136k tokens y el modelo no esta entrenado para otros idiomas.
- La tarea esta restringida a generar planes JSON de escritorio; no es un modelo de proposito general y su utilidad fuera de ese dominio no esta evaluada.
- Todos los benchmarks son autoinformados por el autor sobre conjuntos reservados propios; no hay evaluaciones independientes publicadas. La deteccion de secuencias sensibles en tareas GUI reales baja al 90,75 %, lo que implica que aproximadamente 1 de cada 10 secuencias sensibles puede no marcarse.
- Riesgo de alucinacion en los planes generados: aunque el JSON sea valido estructuralmente (99,75 % en tareas GUI), la validez del esquema no garantiza que los pasos propuestos sean correctos o ejecutables en el sistema real.
- Las compuertas de seguridad son una salvaguarda del modelo, no una garantia: cualquier ejecucion real deberia acompanarse de validacion y permisos en el ejecutor de acciones.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento en produccion.
- El contexto maximo no esta documentado, por lo que no se puede planificar el uso de conversaciones o historiales largos.
- El nombre del repositorio y de los ficheros conserva "obuntu" por compatibilidad; no debe confundirse con una version distinta del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/osmund-os/obuntu-s2-GGUF
- Dataset de entrenamiento sintetico: https://huggingface.co/datasets/osmund-os/obuntu-planner-v1
- Repositorio de codigo y recetas: https://github.com/osmund-os/obuntu-ai
- Sitio del proyecto: https://osmund.uk
- Modelo base: Qwen/Qwen3.5-2B (no se ha proporcionado URL directa en la informacion disponible)
