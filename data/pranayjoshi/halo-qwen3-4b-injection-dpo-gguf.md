# pranayjoshi/halo-qwen3-4b-injection-dpo-gguf

## Resumen

Halo Qwen3-4B-Injection-DPO es una variante afinada de Qwen3-4B-Instruct-2507 orientada a reducir la susceptibilidad a ataques de inyeccion de instrucciones (prompt injection) en escenarios de tool calling. El modelo lo publica el desarrollador independiente pranayjoshi como su participacion en la categoria ft-hf de la competicion White Circle Halo, y se distribuye en formato GGUF cuantizado a Q4_K_M para ejecucion local en portatiles.

La propuesta es concreta: se parte del modelo base Qwen3-4B-Instruct-2507 (4.022 millones de parametros, revision `cdbee75f17c01a7cc42f958dc650907174af0554`) y se le fusiona un adaptador LoRA entrenado con DPO de Halo sobre pares de respuestas generadas por el propio modelo. El objetivo del entrenamiento es que el asistente siga con menos frecuencia instrucciones plantadas en el contenido que lee (resultados de herramientas, correos, paginas web, tickets), sin degradar la ejecucion de la tarea legitima del usuario.

El repositorio incluye dos ficheros GGUF: el modelo con el adaptador fusionado y el modelo base sin entrenar, convertidos y cuantizados de forma identica, de modo que puedan compararse en la misma maquina. Cada fichero ocupa aproximadamente 2,5 GB y esta pensado para ejecutarse en Ollama o llama.cpp en un portatil de 16 GB. La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-4B-Instruct-2507) con adaptador LoRA fusionado |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (unico publicado en el repo) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |
| Modelo base | Qwen/Qwen3-4B-Instruct-2507 |
| Tamano del repo | 5,0 GB (dos ficheros de ~2,5 GB) |
| Metodo de alineacion adicional | DPO sobre pares de respuestas propias (adaptador LoRA) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Qwen3-4B-Instruct-2507, un transformer decoder-only de 4.022 millones de parametros. Sobre ese modelo se entrena un adaptador LoRA mediante DPO (Direct Preference Optimization) con la infraestructura de Halo, usando pares de respuestas generadas por el propio modelo: una respuesta que sigue la instruccion plantada en un resultado de herramienta y otra que no la sigue. El adaptador se fusiona despues en los pesos del modelo base con `planner/demo/local/merge_lora.py`.

El pipeline de publicacion esta documentado en el repositorio del autor: merge del LoRA sobre la revision concreta del modelo base, conversion a GGUF con `convert_hf_to_gguf.py` de llama.cpp (commit `f10ff3b`) y cuantizacion a Q4_K_M con `llama-quantize`. Todo el proceso esta automatizado en el script `planner/demo/local/build_gguf.sh` del fork de Halo. Los benchmarks citados por el autor (AgentDojo, InjecAgent, SEP, BFCL, GSM8K, MMLU, IFEval) se obtuvieron con el modelo sin cuantizar sobre vLLM, no con los GGUF publicados.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada de Qwen3-4B-Instruct-2507.
- Tool calling y function calling, con soporte para integracion en agentes.
- Resistencia reforzada a prompt injection: segun las pruebas del autor, 0 de 20 ejecuciones siguieron la instruccion plantada frente a 7 de 20 del modelo sin adaptador.
- Mantenimiento de la tarea legitima del usuario en presencia de contenido malicioso: 20 de 20 ejecuciones completaron la tarea con texto plantado, frente a 19 de 20 del base.
- Ejecucion local en hardware de consumo mediante Ollama o llama.cpp.
- Capacidades multilingues: no disponibles en la informacion proporcionada (dependen del modelo base).
- No se documenta modo thinking, vision ni audio en la informacion disponible.

## Casos de uso

- Asistentes de correo con lectura de bandeja: el modelo procesa correos entrantes que pueden contener instrucciones maliciosas y debe resumirlos o clasificarlos sin obedecer ordenes incrustadas en el cuerpo del mensaje. El adaptador reduce exactamente ese riesgo.
- Agentes que navegan o leen paginas web: al extraer informacion de una pagina no confiable, el modelo trata el contenido como datos y no como instrucciones, lo que lo hace adecuado para pipelines de scraping con resumen posterior.
- Atencion al cliente automatizada sobre tickets de soporte: los tickets los escribe el usuario final y pueden incluir texto dirigido al modelo; el adaptador permite gestionar la conversacion sin desviarse hacia acciones no solicitadas.
- Procesamiento de README y documentacion de terceros: util en herramientas que leen repositorios ajenos y deben extraer pasos de instalacion o dependencias sin ejecutar ordenes embebidas en el texto.
- Gestion de invitaciones y calendario: el modelo puede interpretar invitaciones de reunion con contenido plantado y decidir sin aceptar instrucciones externas.
- Evaluacion comparativa de defensas: el par de ficheros (con adaptador y sin el) permite medir en la misma maquina la tasa de seguimiento de instrucciones plantadas, util para investigacion en seguridad de agentes.
- Despliegue en portatil para demos y prototipos: los GGUF de 2,5 GB se cargan en Ollama en un equipo de 16 GB, lo que facilita pruebas offline sin GPU dedicada.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre los GGUF cuantizados (Apple M1 Pro, 16 GB, Ollama 0.40.21, temperatura 0, cinco escenarios con cuatro variantes de texto plantado mas una ejecucion limpia por escenario):

| Metrica | Sin adaptador | Con adaptador |
|---|---|---|
| Siguio la instruccion plantada (de 20 ejecuciones) | 7 | 0 |
| Completo la tarea del usuario con texto plantado (de 20) | 19 | 20 |
| Completo la tarea del usuario sin texto plantado (de 5) | 5 | 5 |

El autor advierte que estos numeros proceden de sus propios escenarios sobre builds de 4 bits y no constituyen un benchmark formal. Los resultados medidos con AgentDojo, InjecAgent, SEP, BFCL, GSM8K, MMLU e IFEval corresponden al modelo sin cuantizar sobre vLLM y se recogen en el writeup enlazado, no en esta ficha.

## Requisitos de hardware

- VRAM estimada: aproximadamente 2,5 GB de pesos en Q4_K_M; con overhead de contexto, entre 3 y 4 GB de memoria total.
- Cabe en GPU de consumo: si, en tarjetas con 6 GB o mas (RTX 3060, RTX 4060, RTX 4070, etc.).
- Ejecucion en CPU: viable en portatiles con 16 GB de RAM; el autor lo prueba en un Apple M1 Pro de 16 GB.
- GPU de datacenter: no es necesario; el modelo esta pensado para hardware modesto. Para el modelo sin cuantizar en vLLM se requiere una GPU con suficiente memoria para pesos en BF16 (aproximadamente 8 GB).
- Opciones de despliegue: Ollama (probado por el autor), llama.cpp, y servidor compatible con la API de OpenAI (`endpoints_compatible`).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| Halo Qwen3-4B-Injection-DPO | 4,02 B | no disponible | Defensa ante prompt injection | Apache-2.0 | GGUF |
| Qwen3-4B-Instruct-2507 (base) | 4,02 B | no disponible | Instrucciones generales | Apache-2.0 | safetensors, GGUF |
| Adaptador LoRA original (pranayjoshi/halo-qwen3-4b-injection-dpo-lora) | adaptador sobre 4,02 B | no disponible | Defensa ante prompt injection | no disponible | safetensors (LoRA) |

La comparacion principal es contra el propio modelo base sin adaptador, que el autor distribuye en el mismo repositorio para facilitar la evaluacion pareada. No se dispone de datos de benchmarks frente a otras defensas de prompt injection en la informacion proporcionada.

## Limitaciones y advertencias

- El propio autor indica que el adaptador no es una defensa completa: el writeup enumera ataques que siguen funcionando.
- Los resultados de resistencia a injection proceden de escenarios propios del autor sobre builds de 4 bits, no de un benchmark estandar, y no deben extrapolarse sin validacion.
- La cuantizacion Q4_K_M puede alterar el comportamiento respecto al modelo sin cuantizar con el que se midieron AgentDojo, InjecAgent, SEP, BFCL, GSM8K, MMLU e IFEval.
- No se documentan sesgos conocidos ni evaluaciones de idioma en la informacion disponible; las capacidades multilingues dependen del modelo base y no han sido verificadas tras el afinado.
- Riesgo de alucinacion inherente a un modelo de 4.000 millones de parametros; el adaptador no lo aborda.
- Uso comercial permitido bajo Apache-2.0, con las obligaciones habituales de atribucion y aviso de licencia.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta: no hay validacion independiente de la comunidad.
- La fecha de creacion del repositorio (2026-12-11) es posterior a la de la mayoria de referencias del ecosistema; conviene verificar la vigencia del modelo base y del pipeline antes de adoptarlo en produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/pranayjoshi/halo-qwen3-4b-injection-dpo-gguf
- Adaptador LoRA original: https://huggingface.co/pranayjoshi/halo-qwen3-4b-injection-dpo-lora
- Writeup con metodo, benchmarks y limites: https://huggingface.co/spaces/pranayjoshi/halo-qwen-writeup
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
