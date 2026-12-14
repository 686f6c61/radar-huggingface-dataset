# opirs/Margaux-Guardian-0.1-GGUF

## Resumen

Margaux Guardian 0.1 GGUF es la version cuantizada en formato GGUF del modelo Margaux Guardian 0.1, desarrollado por OPIRS (operado por SILPION LIMITED). Se trata de un modelo de lenguaje pequeno especializado en seguridad informatica, construido sobre Gemma 4 E2B de Google DeepMind, orientado a tareas de analisis de vulnerabilidades (CVE/CWE), evaluacion de logs y respuesta a consultas de ciberseguridad en lenguaje natural.

El modelo esta disenado para profesionales que protegen sistemas y redes: funciona mejor cuando se le proporciona material (un aviso de seguridad, un extracto de log, una tarea programada) y se le pide un juicio o dictamen. Con aproximadamente 4.647 millones de parametros en los pesos completos y un repo de 8,4 GB, se distribuye en dos cuantizaciones (Q4_K_M de 3,4 GB y Q8_0 de 5,0 GB) para su uso en Ollama, llama.cpp y LM Studio.

Su relevancia radica en ser un modelo especializado y ligero de dominio vertical, con licencia Apache 2.0, que puede ejecutarse en hardware de consumo y que mantiene un rendimiento cercano al modelo completo tras la cuantizacion: segun la model card, el fichero de 4 bits obtuvo un 72,5% frente al 74,4% del modelo completo en 160 preguntas de la prueba de seguridad de OPIRS, con la misma respuesta en el 86% de los casos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (construido sobre Gemma 4 E2B de Google DeepMind) |
| Parametros totales | 4.647.450.147 (pesos completos, metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (4 bits, 3,4 GB), Q8_0 (8 bits, 5,0 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La informacion disponible indica que Margaux Guardian 0.1 esta construido sobre Gemma 4 E2B de Google DeepMind, pero no se detallan en la model card los detalles de arquitectura interna (tipo de transformer, atencion, etc.), el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se especifica la longitud de contexto.

Lo que si se documenta es el proceso de cuantizacion a GGUF y su impacto en calidad: sobre 160 preguntas de la prueba de seguridad de OPIRS, el fichero Q4_K_M alcanzo un 72,5% frente al 74,4% del modelo completo, coincidiendo en la respuesta en el 86% de las preguntas; el fichero Q8_0 es el mas cercano al modelo original. El modelo es solo de texto.

## Capacidades

- Generacion de texto orientada a ciberseguridad y seguridad informatica.
- Analisis de CVE y avisos de seguridad: identificar la debilidad (CWE) asociada y priorizar que comprobar primero.
- Evaluacion de extractos de logs y tareas programadas para detectar amenazas o compromisos, con dictamenes del tipo THREAT, SUSPICIOUS o CLEAN.
- Respuesta a preguntas de seguridad en lenguaje natural.
- Formato conversacional compatible con el formato de chat de Gemma 4 (renderer y parser `gemma4` en Ollama).
- Compatible con endpoints (tag `endpoints_compatible`).
- No se documentan capacidades de vision, audio, tool calling ni modo de razonamiento extendido.

## Casos de uso

- Triaje de vulnerabilidades: pegar un CVE o un aviso de seguridad y pedir al modelo que identifique la debilidad (CWE) y que indique que comprobar primero, acelerando la priorizacion en equipos de gestion de parches.
- Analisis de logs de seguridad: introducir un extracto de log y solicitar un dictamen (THREAT, SUSPICIOUS o CLEAN) para filtrar eventos en un flujo de monitorizacion antes de la revision humana.
- Revision de tareas programadas (cron jobs): pegar la definicion de un job y preguntar si presenta indicios de compromiso o configuracion sospechosa.
- Asistente de consultas para analistas junior: responder en lenguaje natural a preguntas sobre conceptos, procedimientos o interpretacion de hallazgos de seguridad.
- Soporte en runbooks y documentacion: generar explicaciones o resumenes de avisos de seguridad para equipos no especializados, dado su enfoque conversacional.
- Despliegue local en entornos aislados: al ser un GGUF ligero (3,4-5,0 GB) ejecutable con Ollama o llama.cpp, puede usarse en estaciones de trabajo sin conexion a internet donde no se permite enviar datos de seguridad a servicios en la nube.

## Benchmarks y rendimiento

| Evaluacion | Q4_K_M | Q8_0 | Modelo completo |
|---|---|---|---|
| Prueba de seguridad OPIRS (160 preguntas) | 72,5% | no disponible | 74,4% |
| Coincidencia de respuesta con el modelo completo | 86% | no disponible | - |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,4 GB para Q4_K_M y 5,0 GB para Q8_0 (mas overhead de contexto y KV cache).
- GPU recomendadas: no se especifican en la documentacion; por tamano, cabe en GPUs de consumo con 6-8 GB de VRAM o mas (por ejemplo, RTX 3060, RTX 4060, RTX 4070, RTX 4090) y en GPUs de datacenter (A100, H100) sin problema.
- Cabe en GPU de consumo: si, en cualquier GPU con al menos 6 GB de VRAM para Q4_K_M y 8 GB para Q8_0; tambien puede ejecutarse en CPU.
- Opciones de despliegue: Ollama (con `Modelfile` y renderer/parser `gemma4`), llama.cpp (`llama-server -hf ... --jinja`) y LM Studio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada. Como referencia estructural, el modelo esta construido sobre Gemma 4 E2B de Google DeepMind, pero no se han facilitado cifras comparativas con otros modelos de seguridad o del mismo tamano.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Margaux Guardian 0.1 GGUF | 4.647.450.147 (pesos completos) | no disponible | Apache 2.0 | GGUF |
| Gemma 4 E2B (base) | no disponible | no disponible | no disponible | no disponible |
| Alternativas de seguridad de tamano similar | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo lee lo que se le proporciona y no monitoriza sistemas por si mismo; no es una herramienta de deteccion automatica.
- Su juicio debe ser verificado por una persona antes de actuar sobre el, segun advierte la propia model card.
- Riesgo de alucinacion inherente a los modelos de lenguaje: puede generar identificadores CVE/CWE o conclusiones incorrectas; conviene contrastar con fuentes oficiales.
- La cuantizacion Q4_K_M introduce una perdida de calidad medible (72,5% frente a 74,4% del modelo completo en la prueba OPIRS); para maxima fidelidad se recomienda Q8_0.
- Idiomas soportados no documentados; no hay garantia de rendimiento multilingue.
- Longitud de contexto no documentada, lo que limita la planificacion de casos con entradas largas (logs extensos, avisos completos).
- Licencia Apache 2.0: permite uso comercial, pero deben respetarse las condiciones de atribucion y las posibles restricciones heredadas del modelo base Gemma 4 E2B, que no se detallan en la informacion disponible.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: ecosistema y soporte comunitario practicamente inexistentes.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/opirs/Margaux-Guardian-0.1-GGUF
- Modelo base: https://huggingface.co/opirs/Margaux-Guardian-0.1
- Rankings y resultados: https://opirs.org/rankings.html
- Web del autor: https://opirs.org
