# RAJ0105/sarathi-brain-1.7b-gguf

## Resumen

Sarathi brain 1.7b es un ajuste fino (fine-tuning) del modelo Qwen/Qwen3-1.7B orientado a un asistente de telefono sin conexion (offline), con soporte para ingles y Hinglish. Lo publica el usuario RAJ0105 en Hugging Face bajo licencia Apache 2.0 y se distribuye en formato GGUF cuantizado (repo de 3,3 GB, archivo GGUF de 1107 MB segun la model card). Resuelve tres tareas concretas: convertir comandos del usuario en acciones JSON, clasificar y priorizar mensajes entrantes (triage) y redactar respuestas breves y educadas en nombre del propietario del telefono.

La relevancia del modelo radica en su enfoque estrecho y medido: no es un asistente generalista, sino un componente especializado para function calling y triaje de mensajes, evaluado en un conjunto de test held-out de 670 ejemplos ejecutado en CPU. Los resultados reportados muestran mejoras sustanciales frente al modelo base (por ejemplo, 89,4 % de precision de accion frente a 49,1 % con prompt completo; 77,0 % de precision de triage frente a 6,0 %; 100 % de JSON valido en triage), manteniendo un rendimiento de unos 15 tokens/s en CPU y 1,6 s por peticion de mediana.

Con 1.720.574.976 parametros (aproximadamente 1,7 B), el modelo esta pensado para despliegue en entornos con hardware modesto (telefonos, mini-PC o CPUs sin GPU), con una longitud de contexto que no se detalla en la informacion disponible pero que hereda de la arquitectura del modelo base Qwen3-1.7B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (hereda la del modelo base Qwen/Qwen3-1.7B) |
| Parametros totales | 1.720.574.976 (aprox. 1,7 B) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (cuantizacion concreta no especificada en la informacion; el archivo reportado pesa 1107 MB) |
| Idiomas soportados | en, hi (ingles, hindi y variante Hinglish) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |
| Modelo base | Qwen/Qwen3-1.7B |
| Repo en Hugging Face | RAJ0105/sarathi-brain-1.7b-gguf |
| Tamano del repo | 3,3 GB |
| Descargas / likes | 2 descargas / 0 likes |

## Arquitectura y entrenamiento

La informacion disponible no especifica detalles de la arquitectura interna ni del procedimiento de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF/DPO u otras tecnicas de alineamiento). Lo unico conocido es que se trata de un fine-tuning del modelo base Qwen/Qwen3-1.7B y que la model card indica el uso de prompts exactos de formato chat (estilo `im_start`/`im_end`), temperatura 0 y parada en la etiqueta `im_end`, lo que sugiere que el ajuste se realizo sobre plantillas de conversacion similares a las del modelo base.

El modelo se distribuye unicamente en formato GGUF cuantizado (1107 MB en el archivo reportado), lo que permite su ejecucion en CPU. Segun la model card, la evaluacion held-out (670 ejemplos) se ejecuto solo en CPU, con una mediana de 15,0-15,3 tokens/s y 1,6-1,95 s por peticion segun la variante. No se indica si el fine-tuning utilizo tecnicas como LoRA, QLoRA o ajuste completo; este dato no esta disponible.

## Capacidades

- Generacion de acciones JSON a partir de comandos en lenguaje natural (command -> action), con precision reportada del 89,4 % en el conjunto de test.
- Function calling / tool calling restringido a un esquema JSON de accion, con un 96,2 % de JSON valido en acciones y 100 % en triage.
- Triaje de mensajes entrantes: clasificacion de importancia, resumen y razon, con precision del 77,0 % y JSON valido en el 100 % de los casos.
- Redaccion de respuestas cortas, educadas y sin detalles privados (97 % de todas las comprobaciones superadas en el test).
- Soporte multilingue: ingles, hindi y Hinglish (precision de accion del 90,5 % en en, 91,9 % en hinglish y 85,1 % en hi).
- Capacidad de deteccion de mensajes urgentes (MISSED URGENT: 6 de 38 frente a 35-38 de 38 en el modelo base).
- No se describen capacidades de vision, audio, agentes multi-paso ni modo thinking; no disponible.

## Casos de uso

- Asistente de comandos del telefono sin conexion: dado un comando en ingles o Hinglish (por ejemplo, "abre la camara" o "llama a mama"), el modelo devuelve una accion JSON que la app interpreta. Su tamano (~1,7 B) y su ejecucion en CPU (15 tokens/s, 1,6 s/peticion) lo hace adecuado para telefonos de gama media sin acceso a red.
- Triaje automatico de notificaciones y mensajes (WhatsApp, SMS): el modelo clasifica importancia, genera un resumen y una razon en JSON, lo que permite a una aplicacion filtrar o priorizar avisos en local. El modelo reporta un 100 % de JSON valido y detecta 32 de 38 mensajes urgentes (frente a 0-3 del base en la configuracion de prompt completo).
- Sugerencia de respuestas cortas para el propietario: a partir del remitente, canal y mensaje, el modelo genera una respuesta breve, educada y sin datos privados (97 % de todas las comprobaciones en test), util para widgets de respuesta rapida o bandejas de entrada asistidas.
- Integracion en apps de mensajeria Hinglish: gracias a la precision del 91,9 % en hinglish y 85,1 % en hindi, es apto para mercados donde la mezcla de ingles e hindi es comun y no hay conectividad fiable.
- Prototipado rapido de asistentes con function calling en entornos con recursos limitados: al estar en GGUF y ejecutarse en CPU, puede desplegarse con llama.cpp u Ollama para validar flujos de accion y triage antes de escalar a modelos mayores.
- Gate local de seguridad para mensajes: su capacidad de no inventar promesas (99 %) y no filtrar detalles privados (100 %) resulta util como paso previo antes de enviar respuestas automatizadas o reenviar mensajes a servicios en la nube.
- Clasificacion y enrutado de solicitudes en aplicaciones de asistencia personal: el modelo puede etiquetar y priorizar entradas de usuarios antes de que otra capa del sistema decida si requiere intervencion humana o una accion automatica.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre el conjunto de test held-out (670 ejemplos, solo CPU):

| Metrica | Base, prompt corto | Base, prompt completo | Fine-tuned (Sarathi) |
|---|---|---|---|
| Precision de accion (%) | 9,4 | 49,1 | 89,4 |
| Precision de argumento (%) | 0,8 | 31,3 | 75,6 |
| Coincidencia completa (%) | 1,7 | 24,9 | 73,2 |
| JSON de accion valido (%) | 3,0 | 84,5 | 96,2 |
| Disparos riesgosos erroneos | 0 | 20 | 5 |
| Precision de accion en en (%) | 12,5 | 61,9 | 90,5 |
| Precision de accion en hinglish (%) | 8,7 | 52,2 | 91,9 |
| Precision de accion en hi (%) | 6,4 | 30,5 | 85,1 |
| Precision de triage (%) | 0,0 | 6,0 | 77,0 |
| Urgentes perdidos (de 38) | 38 | 35 | 6 |
| De esos, marcados como ignorar | 0 | 0 | 2 |
| Falsas alarmas (no urgente marcado urgente) | 0 | 3 | 7 |
| JSON de triage valido (%) | 0,0 | 10,0 | 100,0 |
| Respuesta: idioma correcto (%) | 4,0 | 47,0 | 98,0 |
| Respuesta: corta (%) | 5,0 | 100,0 | 100,0 |
| Respuesta: educada (%) | 5,0 | 99,0 | 100,0 |
| Respuesta: sin promesas inventadas (%) | 5,0 | 57,0 | 99,0 |
| Respuesta: sin detalles privados (%) | 5,0 | 99,0 | 100,0 |
| Respuesta: valida (%) | 5,0 | 100,0 | 100,0 |
| Respuesta: todas las comprobaciones (%) | 4,0 | 24,0 | 97,0 |
| Segundos de CPU por peticion (mediana) | 1,95 | 1,87 | 1,6 |
| Tokens/s en CPU (mediana) | 15,0 | 13,2 | 15,3 |
| Tamano GGUF (MB) | 1107 | 1107 | 1107 |

No se han publicado en la informacion disponible resultados de benchmarks estandar como MMLU, HumanEval o GSM8K; las metricas anteriores corresponden a evaluaciones especificas del autor sobre tareas de accion, triage y respuesta.

## Requisitos de hardware

- El archivo GGUF reportado ocupa 1107 MB, por lo que la inferencia cabe en CPU y en GPUs de gama baja con al menos ~2 GB de memoria para los pesos (mas overhead de contexto).
- Segun la model card, la evaluacion se ejecuto solo en CPU con una mediana de 1,6 s por peticion (variante fine-tuned) y 15,3 tokens/s.
- No se especifican GPU recomendadas en la informacion disponible; por tamano, cabria en GPUs consumer de gama media y alta (por ejemplo, RTX 3060, RTX 4090) y en aceleradores con >=4 GB de VRAM, pero esta recomendacion no esta verificada en la documentacion.
- Opciones de despliegue plausibles por formato: llama.cpp, Ollama, o cualquier runtime compatible con GGUF. No se mencionan vLLM, TGI ni otros servidores en la informacion; no disponible.
- Latencia y throughput conocidos: 1,6 s/peticion y 15,3 tokens/s en CPU (mediana, variante fine-tuned).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sarathi brain 1.7b (RAJ0105) | ~1,7 B | no disponible | Test propio: 89,4 % accion, 77,0 % triage, 96,2 % JSON accion valido | Apache 2.0 | Hugging Face, GGUF |
| Qwen/Qwen3-1.7B (base) | ~1,7 B | no disponible | En el mismo test: 49,1 % accion y 6,0 % triage con prompt completo | Apache 2.0 (segun la informacion del modelo) | Hugging Face |
| Otros modelos de function calling de ~1-3 B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables en la informacion proporcionada, por lo que la comparativa se limita al modelo base y a la ausencia de alternativas verificadas.

## Limitaciones y advertencias

- Es un fine-tuning altamente especializado en tres tareas concretas; no se documenta su comportamiento en tareas generales (razonamiento abierto, matematicas, codigo) y no hay benchmarks estandar disponibles.
- La ventana de contexto no esta documentada en la informacion proporcionada; no se debe asumir un tamano concreto.
- El triage presenta 6 de 38 urgentes perdidos y 7 falsas alarmas, y 5 disparos riesgosos erroneos en acciones; en produccion conviene anadir reglas o una segunda capa de validacion.
- El modelo requiere prompts exactos con formato de chat (`im_start`/`im_end`), temperatura 0 y parada en `im_end`; fuera de ese formato el rendimiento puede degradarse y el riesgo de alucinacion aumenta.
- Solo se ha evaluado en ingles, hindi y Hinglish; otros idiomas no estan soportados de forma documentada.
- La licencia Apache 2.0 permite uso comercial, pero el modelo hereda las limitaciones del modelo base Qwen3-1.7B, cuyas condiciones y sesgos conocidos no se detallan en la informacion disponible.
- Los resultados provienen de un test de 670 ejemplos ejecutado por el autor; no hay evaluaciones independientes.
- El modelo tiene muy poca adopcion en el Hub (2 descargas, 0 likes) y se creo el 24-12-2026, por lo que carece de validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/RAJ0105/sarathi-brain-1.7b-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
