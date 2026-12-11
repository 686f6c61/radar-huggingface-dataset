# OpenTARS/Gargantua-2-Lite

## Resumen

Gargantua 2 Lite es un modelo de lenguaje de 0,8 mil millones de parametros desarrollado por MastLLM (OpenTARS) a partir de un ajuste fino de Qwen3.5-0.8B. Esta disenado especificamente para ejecutarse en CPU, en equipos sin tarjeta grafica, y actua como el motor del asistente openTARS: abre programas, escribe texto, busca en la web, ejecuta comandos y puede interpretar capturas de pantalla. Es, por tanto, un modelo orientado a agentes locales con capacidad de tool calling y vision.

El modelo se distribuye en formato GGUF cuantizado Q4_0 (0,5 GB) junto con un proyector de vision Q8_0 (0,12 GB), lo que lo hace desplegable en practicamente cualquier maquina mediante llama.cpp u Ollama. Su licencia Apache-2.0 y su herencia de Qwen3.5 lo convierten en una opcion accesible para prototipado de agentes de escritorio sin dependencia de GPU.

La relevancia actual del modelo reside en su nicho: agentes de automatizacion de escritorio en hardware modesto, con soporte multimodal ligero y tool use medido en pruebas propias del autor (21/21 en seleccion de herramientas), aunque con limitaciones reconocidas en precision factual y lectura de pantallas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-0.8B) |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens (configuracion recomendada en llama-server) |
| Tipos de cuantizacion | Q4_0 (modelo principal), Q8_0 (proyector de vision) |
| Idiomas soportados | portugues, ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-0.8B, un transformer denso de 752 millones de parametros, y ha sido ajustado por MastLLM sobre datos propios de tool use, acciones de texto y capturas de pantalla, incluyendo ejemplos de codigo. El ajuste fino esta orientado a la interaccion con el asistente openTARS, es decir, a la seleccion y ejecucion de herramientas y a la generacion de acciones estructuradas a partir de lenguaje natural.

La distribucion incluye un proyector multimodal separado (mmproj) que habilita la interpretacion de imagenes en llama.cpp. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO. La model card no documenta innovaciones arquitectonicas adicionales mas alla del ajuste fino y la integracion multimodal.

## Capacidades

- Generacion de texto conversacional en portugues e ingles.
- Tool calling y function calling orientado a acciones de escritorio (abrir programas, escribir, ejecutar comandos).
- Busqueda web dentro de flujos de agente.
- Vision: interpretacion de capturas de pantalla mediante el proyector mmproj.
- Acciones de texto: reescritura, resumen, traduccion y respuesta sobre un texto dado.
- Ejecucion local en CPU sin GPU.
- Integracion con llama.cpp (llama-server) y Ollama.
- Compatibilidad con endpoints (tag endpoints_compatible).

## Casos de uso

- Automatizacion de escritorio: el modelo selecciona y ejecuta herramientas del sistema (abrir aplicaciones, escribir texto, lanzar comandos) en un flujo de agente local, adecuado por su entrenamiento especifico en tool use y su bajo consumo.
- Asistente personal en equipos sin GPU: al ejecutarse en CPU con un GGUF de 0,5 GB, permite desplegar un asistente conversacional en portatiles modestos o servidores ligeros.
- Procesamiento de capturas de pantalla: con el proyector de vision puede describir o responder preguntas sobre imagenes de pantalla, util para soporte remoto o documentacion automatica (con la cautela de su menor precision en esta tarea).
- Reescritura y resumen de textos: las acciones de texto medidas (67/76 en las pruebas del autor) lo hacen util para tareas de edicion y sintesis en portugues e ingles.
- Traduccion portugues-ingles en flujos de trabajo: integrado en pipelines de documentacion o atencion al cliente bilingue.
- Prototipado de agentes multi-paso: su soporte de tool calling y su integracion con Ollama facilitan experimentar con agentes de automatizacion sin infraestructura GPU.
- Entornos de CI/CD o scripting: la ejecucion por linea de comandos con llama-server permite incorporarlo a scripts de automatizacion de tareas.

## Benchmarks y rendimiento

Resultados medidos por el autor en sus propias suites de prueba (no son benchmarks publicos):

| Prueba | Resultado |
|---|---|
| Seleccion de tool call (21 casos) | 21/21 |
| Acciones de texto (reescritura, resumen, traduccion, preguntas sobre texto) | 67/76 |
| Hechos inventados, modo app (48 preguntas, menos es mejor) | 9 errores |
| Suite portable (`opentars --prova`, 48 tareas) | 45/48 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo Q4_0 ocupa 0,5 GB y el proyector de vision 0,12 GB, por lo que cabe en RAM de sistema.
- GPU recomendadas: no aplica para el caso de uso principal; el autor recomienda el modelo de 2B cuando se dispone de tarjeta grafica.
- Consumer GPU: puede ejecutarse en cualquier GPU consumer via llama.cpp, pero su diseno objetivo es CPU.
- Despliegue: llama.cpp (`llama-server`) y Ollama (`ProjectOpenTARS/Gargantua-2:lite`).
- Contexto recomendado en servidor: 8192 tokens (`-c 8192`).
- Muestreo recomendado: temperatura 0,4, top_p 0,8, top_k 20, repeat_penalty 1,05.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Gargantua 2 Lite | 752 M | 8192 | Apache-2.0 | Agente local en CPU con vision y tool use |
| Qwen3.5-0.8B (base) | 0,8 B | no disponible | Apache-2.0 | Modelo generalista base |
| Gargantua 2 (2B) | no disponible | no disponible | no disponible | Version mayor del asistente openTARS, recomendada con GPU |

No se dispone de datos de rendimiento comparativo con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Precision factual limitada: el autor reconoce que puede equivocarse en hechos (9 errores en 48 preguntas de la prueba de alucinacion).
- Vision debil: la lectura de capturas de pantalla es su punto mas flojo; el autor recomienda el modelo de 2B para esa tarea cuando hay GPU.
- Idiomas: solo portugues e ingles; no hay soporte documentado de castellano.
- Contexto limitado a 8192 tokens en la configuracion recomendada.
- Tamano reducido (0,8B): capacidad de razonamiento y codigo inferior a modelos mayores.
- Los resultados publicados son pruebas internas del autor, no benchmarks independientes.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar los terminos del modelo base Qwen3.5-0.8B.
- Verificar checksums (SHA256SUMS) antes de desplegar en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/OpenTARS/Gargantua-2-Lite
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Organizacion MastLLM: https://huggingface.co/Mast-LLM
- Web del proyecto openTARS: https://mastllm.github.io/OpenTARS/
- Web de MastLLM: https://mastllm.com
- Ollama: `ProjectOpenTARS/Gargantua-2:lite`
