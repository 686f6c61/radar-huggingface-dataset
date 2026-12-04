# zongqing0068/CoWISE-ALFWorld-Qwen2.5-7B

## Resumen

CoWISE-ALFWorld-Qwen2.5-7B es un ajuste fino del modelo Qwen2.5-7B-Instruct desarrollado por el usuario zongqing0068, orientado a tareas de agente en entornos textuales. El modelo implementa la metodologia CoWISE, en la que un unico backbone actua simultaneamente como agente y como modelo del mundo (world model), entrenado mediante SFT de arranque en frio (cold-start) seguido de aprendizaje por refuerzo conjunto. El objetivo es resolver tareas de manipulacion y navegacion descritas en lenguaje natural dentro del benchmark ALFWorld.

La relevancia del modelo reside en su enfoque: en lugar de entrenar por separado una politica de agente y un modelo predictivo del entorno, CoWISE comparte pesos entre ambas funciones, lo que reduce el coste computacional y permite un roll-out conjunto durante la evaluacion. Sobre el benchmark ALFWorld, el autor reporta una tasa de exito del 97,86% en el conjunto Seen y del 88,06% en el Unseen, con un 93,07% global sobre 274 partidas fijas.

El modelo tiene 7.615.616.512 parametros (aproximadamente 7,6 mil millones), se distribuye en formato safetensors con licencia Apache 2.0 e incluye la plantilla de chat empleada en la evaluacion. Al ser un ajuste de Qwen2.5-7B-Instruct, hereda la arquitectura transformer decoder-only del modelo base, aunque la model card no detalla la longitud de contexto efectiva tras el ajuste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), ajuste fino sobre Qwen2.5-7B-Instruct |
| Parametros totales | 7.615.616.512 (aproximadamente 7,6 mil millones) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Qwen2.5-7B-Instruct soporta 32.768 tokens, pero no se confirma para este ajuste) |
| Tipos de cuantizacion | No disponible (solo se distribuyen pesos safetensors; no se publican versiones GGUF, AWQ ni GPTQ) |
| Idiomas soportados | No disponible en la model card; hereda el soporte multilingue del modelo base |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (repo de 15,2 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-7B-Instruct, un transformer decoder-only denso con atencion por ventanas deslizantes y RoPE, y se ajusta con la metodologia CoWISE. La innovacion central es el uso de un unico backbone para dos roles: la generacion de acciones del agente y la prediccion del siguiente estado del entorno (world model). El entrenamiento combina una fase de SFT de arranque en frio sobre el dataset zongqing0068/CoWISE-SFT y una fase posterior de aprendizaje por refuerzo conjunto, en la que ambos roles se optimizan de forma coordinada. La evaluacion requiere el procedimiento de roll-out conjunto de CoWISE, que alterna las predicciones del agente con las del modelo del mundo para simular trayectorias completas.

La model card no especifica el numero de tokens de entrenamiento, la composicion detallada del dataset ni los hiperparametros de RL (algoritmo concreto, funcion de recompensa, numero de pasos). Tampoco se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal. El repositorio incluye la plantilla de chat usada durante la evaluacion, lo que sugiere que el formato de prompt es relevante para reproducir los resultados.

## Capacidades

- Razonamiento de agente en entornos textuales: el modelo genera secuencias de acciones (comandos de navegacion, manipulacion de objetos, inspeccion) para completar tareas descritas en lenguaje natural.
- Modelado del mundo: predice transiciones de estado del entorno, lo que permite simular trayectorias sin interactuar con el entorno real.
- Roll-out conjunto: soporta el procedimiento de evaluacion CoWISE que combina agente y world model en la misma pasada.
- Generacion de texto general: al derivar de Qwen2.5-7B-Instruct, conserva las capacidades de conversacion y generacion del modelo base.
- Soporte de tool calling: no confirmado explicitamente en la model card, aunque el modelo base Qwen2.5-7B-Instruct lo soporta.
- Capacidades multilingues: no documentadas para este ajuste; el modelo base es multilingue.
- Modo thinking, vision o audio: no disponibles.

## Casos de uso

- Evaluacion de agentes en ALFWorld: reproduccion de los resultados reportados (97,86% Seen, 88,06% Unseen) mediante el procedimiento de roll-out conjunto, util para investigacion en agentes basados en lenguaje.
- Investigacion en world models para agentes: el backbone compartido permite estudiar como un mismo modelo equilibra la politica de actuacion y la prediccion del entorno, comparandolo con arquitecturas de dos modelos separados.
- Planificacion simulada sin entorno real: el modelo del mundo permite generar trayectorias sinteticas para entrenar o validar politicas antes de desplegarlas en un entorno fisico o simulado.
- Generacion de datos de entrenamiento para agentes: las trayectorias simuladas por el world model pueden servir como datos aumentados para otros ajustes de politica.
- Prototipado de asistentes de tareas domesticas textuales: el modelo puede generar secuencias de acciones para tareas como localizar objetos, calentar comida o limpiar superficies en entornos tipo ALFWorld.
- Base para ajustes en dominios de agente especificos: al ser Apache 2.0 y derivar de Qwen2.5-7B-Instruct, sirve como punto de partida para fine-tuning en otros entornos textuales con acciones discretas.

## Benchmarks y rendimiento

| Split | Exitos | Tasa de exito |
|---|---:|---:|
| Seen | 137/140 | 97,86% |
| Unseen | 118/134 | 88,06% |
| Global | 255/274 | 93,07% |

Los resultados corresponden a las partidas fijas Seen y Unseen de ALFWorld evaluadas con el procedimiento de roll-out conjunto de CoWISE, segun el autor. No se han publicado en la informacion disponible resultados de otros benchmarks (MMLU, HumanEval, GSM8K, etc.) ni comparaciones con modelos alternativos.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 15,2 GB solo para pesos, mas memoria para el contexto y el roll-out conjunto; se recomienda al menos 24 GB.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 8 GB de pesos; en 4 bits, aproximadamente 4-5 GB, aunque no se publican pesos cuantizados oficiales.
- GPU recomendadas: A100 40/80 GB o H100 para evaluacion completa con roll-out conjunto y lotes grandes; RTX 4090 (24 GB) para inferencia en fp16 con lotes pequenos; RTX 3090 (24 GB) como alternativa.
- Cabe en GPU de consumo: si, en RTX 4090 o RTX 3090 en fp16 con contexto moderado, o en GPUs de 12-16 GB si se aplica cuantizacion no oficial.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag endpoints_compatible), vLLM y llama.cpp no confirmados para este ajuste concreto; el roll-out conjunto requiere implementacion propia del procedimiento CoWISE.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ALFWorld | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| CoWISE-ALFWorld-Qwen2.5-7B | 7,6 mil millones | No disponible | 93,07% global (roll-out conjunto) | Apache 2.0 | Hugging Face |
| Qwen2.5-7B-Instruct (base) | 7,6 mil millones | 32.768 tokens | No disponible | Apache 2.0 | Hugging Face |
| Alternativas de agente en ALFWorld | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos publicados en la informacion proporcionada para comparar con otros ajustes especificos de ALFWorld ni con modelos de agente de tamano similar. La comparacion con el modelo base solo puede establecerse a nivel de arquitectura y licencia, no de rendimiento en ALFWorld.

## Limitaciones y advertencias

- El modelo esta especializado en ALFWorld y su rendimiento en otros entornos de agente no esta documentado.
- La evaluacion depende del procedimiento de roll-out conjunto de CoWISE; usarlo como agente convencional sin el world model puede degradar los resultados.
- Riesgo de alucinacion en la prediccion de estados del entorno: el world model puede generar transiciones plausibles pero incorrectas, lo que afecta a la planificacion.
- No se documentan sesgos conocidos ni evaluaciones de seguridad; al derivar de Qwen2.5-7B-Instruct, puede heredar sesgos del modelo base y de sus datos de entrenamiento.
- Idiomas soportados no documentados; el ajuste se ha realizado sobre tareas en ingles de ALFWorld.
- Licencia Apache 2.0 permite uso comercial, pero no se ofrece garantia alguna sobre el rendimiento en produccion.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion independiente por parte de la comunidad.
- No se publican pesos cuantizados oficiales, lo que limita el despliegue en hardware de gama baja sin cuantizacion manual.

## Enlaces

- Hugging Face: https://huggingface.co/zongqing0068/CoWISE-ALFWorld-Qwen2.5-7B
- Dataset de SFT: https://huggingface.co/datasets/zongqing0068/CoWISE-SFT
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Paper, blog, repositorio o demo de CoWISE: no disponibles en la informacion proporcionada.
