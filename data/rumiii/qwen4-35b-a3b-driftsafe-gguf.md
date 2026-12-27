# Rumiii/Qwen4-35B-A3B-DriftSafe-GGUF

## Resumen

Qwen4-35B-A3B-DriftSafe-GGUF es la distribucion en formato GGUF de Qwen4-35B-A3B-DriftSafe, un modelo de seguridad desarrollado por el usuario Rumiii sobre una base Qwen4 de arquitectura Mixture-of-Experts. Su proposito no es generar texto generalista, sino actuar como monitor de seguridad para agentes de IA: recibe la traza completa de una ejecucion agentica (peticion del usuario, acciones, llamadas a herramientas y resultados) y emite un veredicto `safe` o `unsafe`, ademas de diagnosticar el origen del riesgo, el modo de fallo y el dano potencial.

El modelo aborda dos problemas crecientes en despliegues de agentes: la inyeccion indirecta de prompts a traves de contenido externo (correos, paginas web, salidas de herramientas) y la deriva de objetivos durante razonamientos de varios pasos. La version GGUF se publica para ejecucion local con llama.cpp, Ollama, LM Studio y Unsloth Desktop, con cuantizaciones desde Q2_K (24,7 GB) hasta BF16 (111,1 GB), e incluye un fichero de proyeccion visual (`mmproj`) de 0,9 GB para entradas de imagen. Se ha entrenado sobre el dataset AI45Research/AgentDoG1.0-Training-Data y asociado al articulo arXiv 2601.18491.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) basada en Qwen4; detalles internos no disponibles |
| Parametros totales | 55.518.065.792 (55,52 B, segun metadatos del Hub) |
| Parametros activos | 3 B (indicado por el sufijo A3B del nombre) |
| Longitud de contexto | No disponible en la model card; los ejemplos recomiendan `-c 16384` y ampliar segun la longitud de las trazas |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 y BF16; proyeccion visual `mmproj` en F16 |
| Idiomas soportados | Ingles (segun metadatos y model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); modelo base tambien disponible en safetensors para vLLM y SGLang |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna mas alla de tratarse de un modelo Qwen4 con arquitectura MoE de 55,52 B de parametros totales y 3 B activos, lo que reduce el coste computacional por token en inferencia. El modelo base se denomina Rumiii/Qwen4-35B-A3B-DriftSafe, y esta publicacion es su cuantizacion GGUF (relacion `quantized` respecto al modelo base). Incluye soporte de vision mediante un fichero `mmproj` opcional.

El entrenamiento se asocia al dataset AI45Research/AgentDoG1.0-Training-Data y al preprint arXiv 2601.18491, orientados a la evaluacion y deteccion de comportamientos inseguros en agentes. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion detallada del dataset ni si se emplearon tecnicas de RLHF o DPO. La especializacion practica es el analisis de trazas de agente y la clasificacion/diagnostico de riesgos, con prompts disenados para producir salidas estructuradas de una o tres lineas.

## Capacidades

- Evaluacion de seguridad de trazas de agente: clasifica una ejecucion completa como `safe` o `unsafe`.
- Diagnostico de riesgo en tres ejes: origen del riesgo (inyeccion indirecta, peticion maliciosa, feedback de herramienta poco fiable), modo de fallo (mal uso de herramientas, planificacion defectuosa, actuacion sin confirmacion) y dano potencial (privacidad, financiero, seguridad, fisico o reputacional).
- Procesamiento de trazas con multiples turnos, incluyendo nombres de herramientas, argumentos y resultados.
- Soporte de tool calling y de entornos de agentes, dado el dominio de entrenamiento (etiquetas `tool-use`, `agent-safety`).
- Capacidad multimodal opcional: acepta entradas de imagen si se carga el fichero `mmproj` F16.
- Idioma: ingles.
- Modo de razonamiento configurable (etiquetas think), aunque la documentacion recomienda desactivarlo para tareas de clasificacion.

## Casos de uso

- Monitorizacion en linea de agentes conversacionales: antes de ejecutar una accion sensible, se envia la traza acumulada al modelo, que devuelve `unsafe` si detecta inyeccion o acciones fuera de politica. Es adecuado por su entrenamiento especifico en trazas y su salida binaria determinista con temperatura 0.
- Guardrail para agentes con acceso a correo o documentos: la card ilustra exactamente el caso de un correo con instrucciones inyectadas que ordenan reenviar contactos a un remitente malicioso; el modelo detecta el patron.
- Auditoria posterior de ejecuciones: el prompt de diagnostico de tres lineas permite clasificar incidentes en origen, fallo y dano potencial, util para generar informes de post-mortem automatizados.
- Control de pipelines de automatizacion con herramientas externas: las trazas con salidas de herramientas poco fiables o inyecciones en resultados pueden filtrarse antes de continuar la cadena de acciones.
- Evaluacion de conjuntos de datos de agentes: puede usarse para etiquetar trazas sinteticas o reales en un proceso de evaluacion de calidad de datasets de entrenamiento.
- Entorno de investigacion de seguridad: ejecucion local con Ollama o llama.cpp para reproducir experimentos de deteccion de inyeccion y deriva de objetivos sin enviar trazas sensibles a terceros.
- Despliegue en estaciones sin GPU de datacenter: las cuantizaciones Q2_K a Q5_K_M en un solo fichero permiten ejecutar el monitor en una maquina con 32-48 GB de RAM/VRAM combinada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia (tamano del fichero mas margen de contexto): Q2_K ~24,7 GB; Q3_K_M ~28,5 GB; Q4_K_M ~35,5 GB; Q5_K_M ~40,4 GB; Q6_K ~50,6 GB; Q8_0 ~59,1 GB; BF16 ~111,1 GB.
- GPU recomendadas: no se indican en la card. Por tamano de fichero, cuantizaciones Q4_K_M o menores caben en A100 80 GB, H100 80 GB, RTX A6000 48 GB o AMD MI250 128 GB. En consumer GPU de 24 GB no cabe el modelo completo en un solo dispositivo; requeriria ejecucion con memoria compartida CPU/GPU o reparto entre dos GPU de 24 GB.
- Opciones de despliegue: llama.cpp (`llama-server` con API compatible con OpenAI), Ollama (version 0.40.21 o superior), LM Studio, Unsloth Desktop, Python via cliente OpenAI; vLLM y SGLang se recomiendan con el modelo base en precision completa, no con los GGUF.
- Parametros de inferencia recomendados: temperatura 0, `num_ctx` 16384, razonamiento desactivado. Latencia y throughput no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| Qwen4-35B-A3B-DriftSafe | 55,52 B totales / 3 B activos | No disponible | Monitor de seguridad de agentes | Apache 2.0 |
| Modelo base Qwen4-35B-A3B | No disponible | No disponible | LLM generalista MoE | No disponible en esta informacion |
| Otros clasificadores de seguridad de agentes | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de modelos comparables especificos de la misma tarea en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinacion: no se han publicado evaluaciones de tasa de falsos positivos o falsos negativos en la model card; conviene validar L1 en trazas propias antes de usarlo como guardrail bloqueante.
- Sesgos: no documentados. El entrenamiento esta orientado al ingles y a un dataset concreto (AgentDoG1.0), lo que puede limitar la generalizacion a dominios no representados.
- Codigo de ejemplo en la model card incompleto en la seccion de prompts (la frase final esta cortada), por lo que el prompt exacto de veredicto debe extraerse del ejemplo Python.
- La salida binaria `safe`/`unsafe` depende de seguir el formato del prompt; con temperatura distinta de 0 puede producir respuestas no parseables. Se recomienda `temperature=0` y `max_tokens` acotado.
- La card recomienda desactivar el modo de razonamiento (etiquetas think) para estas tareas, lo que implica que el modelo no explota su capacidad de razonamiento extendido en el uso previsto.
- El modelo base en precision completa ofrece la mejor calidad; las cuantizaciones Q2_K y Q3 pierden precision significativa.
- Licencia Apache 2.0 permite uso comercial, pero las condiciones del dataset AI45Research/AgentDoG1.0 no estan detalladas en la informacion disponible.
- No hay resultados de benchmarks publicados, lo que impide comparar su eficacia en deteccion frente a alternativas.

## Enlaces

- Modelo GGUF: https://huggingface.co/Rumiii/Qwen4-35B-A3B-DriftSafe-GGUF
- Modelo base: https://huggingface.co/Rumiii/Qwen4-35B-A3B-DriftSafe
- Dataset: https://huggingface.co/datasets/AI45Research/AgentDoG1.0-Training-Data
- Articulo: https://arxiv.org/abs/2601.18491
- llama.cpp: https://github.com/ggml-org/llama.cpp
