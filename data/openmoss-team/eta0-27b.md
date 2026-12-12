# OpenMOSS-Team/ETA0-27B

## Resumen

ETA0-27B es un modelo de lenguaje y vision orientado a agentes encarnados (embodied agents) desarrollado por el equipo OpenETA del Shanghai Innovation Institute. Se trata de un ajuste fino derivado de Qwen3.8-27B que lee multiples vistas de camara junto con el estado del robot, razona sobre el siguiente paso y emite llamadas a herramientas estructuradas que el entorno OpenETA ejecuta, devolviendo observaciones para que el modelo compruebe el resultado y ajuste su accion siguiente.

El modelo resuelve el problema del control de robots manipuladores mediante un bucle cerrado de razonamiento y accion: en lugar de generar directamente comandos de bajo nivel, produce tool calls que un runtime externo interpreta. Esta separacion permite validar y supervisar cada paso antes de su ejecucion en hardware.

Con 27.781.427.952 parametros (aproximadamente 27,8 mil millones) en BF16, una ventana de contexto maxima de 262.144 tokens y licencia Apache 2.0, el checkpoint corresponde al paso JSON 2279 del entrenamiento. Su relevancia actual radica en que combina capacidades de vision-lenguaje con tool calling estructurado para robótica, un area donde la mayoria de los modelos generalistas no ofrecen integracion nativa con el bucle de control del agente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3_5ForConditionalGeneration) |
| Parametros totales | 27.781.427.952 (aproximadamente 27,8 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (maximo configurado; el contexto usable depende del runtime y la memoria) |
| Tipos de cuantizacion | BF16 en el checkpoint principal; se mencionan pesos NVFP4 como artefacto separado |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (18 shards numerados mas model-mtp.safetensors) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen3_5ForConditionalGeneration, un transformer multimodal que procesa entradas de imagen y texto (pipeline image-text-to-text). El checkpoint incluye un fichero adicional, `model-mtp.safetensors`, con pesos entrenados de prediccion multi-token (multi-token prediction, MTP), lo que sugiere el uso de decodificacion especulativa o entrenamiento auxiliar con prediccion de varios tokens por paso. El repositorio tambien menciona pesos draft de DFlash2 (K=7) como artefacto separado, empleados en la evaluacion para inferencia especulativa con TP2.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card indica unicamente que los pesos han sido modificados mediante entrenamiento sobre la base Qwen3.8-27B y que el checkpoint publicado corresponde al paso JSON 2279. La evaluacion se realizo con simulacion en CPU e inferencia TP2 usando DFlash2 con K=7.

## Capacidades

- Razonamiento multimodal: procesa multiples vistas de camara junto con el estado del robot para decidir la siguiente accion.
- Generacion de tool calls estructuradas: emite llamadas a herramientas que el runtime OpenETA ejecuta y devuelve como observaciones.
- Bucle de agente de multiples pasos: comprueba el resultado de cada accion y ajusta la siguiente en funcion de la observacion.
- Soporte de tool calling / function calling nativo, integrado en el bucle de control.
- Capacidades de vision-lenguaje para interpretar escenas y objetos en el entorno del robot.
- Contexto largo de hasta 262.144 tokens, util para historiales de interaccion prolongados.
- Prediccion multi-token (MTP) entrenada, que puede aprovecharse para decodificacion especulativa.
- Capacidades multilingues: no disponible.

## Casos de uso

- Manipulacion robotica en simulacion: el modelo recibe vistas de camara y estado del robot, propone tool calls y OpenETA las ejecuta; los resultados de LIBERO y LIBERO-Pro (89,75 % y 82,38 % de exito) respaldan su uso en entornos simulados antes de pasar a hardware.
- Validacion de politicas antes de despliegue fisico: sirve para probar secuencias de acciones en simuladores y detectar fallos en tareas de horizonte largo (por ejemplo, LIBERO-10, donde la tasa baja al 65 %) antes de autorizar pruebas con robots reales.
- Automatizacion de tareas de pick-and-place: el bucle cerrado de observacion-accion permite corregir errores de agarre o posicionamiento en pasos sucesivos sin reentrenar el modelo.
- Investigacion en agentes encarnados: como checkpoint abierto con licencia Apache 2.0, facilita reproducir experimentos de razonamiento y accion con tool calling estructurado.
- Integracion en pipelines de robotica con runtime propio: al cargar tokenizer, processor y chat template desde el checkpoint, puede conectarse a un ejecutor de herramientas personalizado para tareas de navegacion o manipulacion.
- Generacion de trazas de razonamiento para depuracion: las tool calls estructuradas y las observaciones devueltas permiten auditar por que el agente eligio cada accion en una secuencia.
- Evaluacion comparativa de modelos de robotica: su conjunto de resultados en LIBERO, LIBERO-Pro y RoboCasa Cosmos ofrece una referencia para comparar variantes cuantizadas o ajustes posteriores.

## Benchmarks y rendimiento

| Benchmark | Episodios exitosos / validos | Tasa de exito | Tiempo medio por episodio exitoso |
|---|---:|---:|---:|
| LIBERO | 359 / 400 | 89,75 % | 6 min 13 s |
| LIBERO-Pro | 823 / 999 | 82,38 % | 8 min 01 s |
| RoboCasa Cosmos | 125 / 239 | 52,30 % | 19 min 20 s |
| Total | 1.307 / 1.638 | 79,79 % | no disponible |

Desglose en LIBERO: 100/100 en Spatial, 98/100 en Object, 96/100 en Goal y 65/100 en LIBERO-10. La evaluacion se realizo con 1.640 episodios, simulacion en CPU e inferencia TP2 con DFlash2 (K=7); los timeouts cuentan como fallos y dos fallos de compresion de contexto se excluyeron como errores de infraestructura (uno en LIBERO-Pro y otro en RoboCasa Cosmos). No se han publicado resultados en benchmarks de texto general (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 55,6 GB solo para pesos, mas memoria para KV cache y activaciones; con contexto de 262.144 tokens el consumo adicional puede ser muy elevado.
- Cuantizacion NVFP4: existe un artefacto separado de pesos NVFP4 que reduce el requisito de memoria, aunque no se detallan sus cifras exactas.
- GPU recomendadas: la evaluacion oficial uso TP2 (dos GPU) con inferencia especulativa DFlash2; para BF16 se requieren GPUs de 80 GB o superiores (A100 80 GB, H100 80 GB) o configuraciones multi-GPU.
- GPU de consumo: no cabe en una RTX 4090 de 24 GB en BF16; seria necesario recurrir a cuantizacion agresiva, no documentada en la informacion disponible.
- Opciones de despliegue: transformers 5.12.1 segun la configuracion; el bucle de control y el entorno se gestionan desde el repositorio OpenETA. No se confirma soporte de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible; los tiempos por episodio incluyen simulacion e inferencia y no aíslan el coste del modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ETA0-27B | 27,8 B | 262.144 tokens | Vision-lenguaje para robotica con tool calling | Apache 2.0 | Hugging Face |
| Qwen3.8-27B (base) | no disponible | no disponible | Modelo generalista multimodal | no disponible | no disponible |
| Alternativas de robotica embodied | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos publicados de otros modelos comparables de robotica encarnada en la informacion proporcionada, por lo que la comparacion cuantitativa de rendimiento queda como no disponible.

## Limitaciones y advertencias

- La manipulacion de horizonte largo sigue siendo dificil: en LIBERO-10 la tasa de exito cae al 65 %, muy por debajo de las tareas cortas.
- Los resultados describen este checkpoint bajo la configuracion de evaluacion del equipo; no establecen tasas de exito para robots fisicos ni para variantes cuantizadas.
- Es obligatorio validar las tool calls y el comportamiento de la tarea en simulacion antes de usar el modelo en hardware.
- Para pruebas fisicas deben mantenerse limites de movimiento independientes y supervision humana.
- Riesgo de alucinacion en las tool calls: el modelo puede proponer acciones no validas, por lo que el runtime debe comprobar cada llamada.
- El contexto usable de 262.144 tokens depende del runtime y la memoria disponible; en la practica puede ser menor.
- No se dispone de informacion sobre sesgos, cobertura idiomatica ni evaluaciones de seguridad.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenMOSS-Team/ETA0-27B
- Proyecto y demos: https://openmoss.ai/OpenETA/
- Codigo de OpenETA: https://github.com/OpenMOSS/OpenETA
- Coleccion de modelos OpenETA: https://huggingface.co/collections/OpenMOSS-Team/openeta
