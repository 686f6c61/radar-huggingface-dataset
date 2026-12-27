# zisuh/EnvOpt-Qwen3-4B-BFCL

## Resumen

EnvOpt-Qwen3-4B-BFCL es un modelo de lenguaje de 4.022 millones de parametros (4,02 B) desarrollado por el usuario zisuh, que parte de Qwen/Qwen3-4B-Instruct-2507 y lo entrena mediante EnvOpt, un metodo de aprendizaje por refuerzo que evoluciona los entornos de entrenamiento del agente. El checkpoint publicado corresponde a la decima y ultima iteracion de un proceso que construyo 62 versiones de entornos y 758 tareas de entrenamiento, orientado especificamente a la resolucion de tareas multi-turno del benchmark BFCL (Berkeley Function Calling Leaderboard).

El problema que aborda es la debilidad de los modelos pequenos en llamadas a funciones a traves de conversaciones de varios turnos, especialmente cuando faltan funciones o parametros y el agente debe pedir aclaraciones o recuperarse de errores. El modelo base, Qwen3-4B-Instruct-2507, es un transformer denso de la familia Qwen3 con licencia Apache 2.0, cuantizable a formatos GGUF y desplegable en GPU de consumo.

Su relevancia radica en que demuestra que el entrenamiento por refuerzo guiado por entornos ejecutables puede mejorar de forma medible las capacidades de agente de un modelo de 4B en una tarea acotada, pasando de un 21,92 % en el conjunto Dev a un 39,25 % tras diez iteraciones. No obstante, el autor no publica comparativas contra modelos externos ni los hiperparametros de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de la familia Qwen3 (modelo base: Qwen/Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 (4,02 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la model card; el ajuste de evaluacion trabaja con hasta 24.576 tokens de entrada y 8.192 de salida |
| Tipos de cuantizacion | No disponible en la model card (pesos en safetensors BF16, convertibles a GGUF/INT8/4-bit con herramientas estandar de Qwen3) |
| Idiomas soportados | No disponible en la model card; hereda los idiomas del modelo base Qwen3-4B-Instruct-2507 |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers; repo de 8,1 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de Qwen3 de 4,02 B de parametros, derivado del checkpoint instruct Qwen3-4B-Instruct-2507 mediante un ajuste fino por refuerzo ejecutado con EnvOpt. El proceso consta de diez iteraciones en las que EnvOpt analiza las trayectorias del modelo sobre un conjunto Dev, planifica que capacidades conviene reforzar, construye entornos ejecutables y tareas para esas capacidades, entrena con RL sobre esas tareas y evalua el nuevo checkpoint en el conjunto Dev. En total se generaron 62 versiones de entorno y 758 tareas de entrenamiento.

El conjunto Dev contiene 400 tareas (100 de cada categoria multi-turno de BFCL: base, long context, missing function y missing parameter) y se evalua tres veces por checkpoint. La curva de Dev evoluciona desde 21,92 % en la iteracion 0 hasta 39,25 % en la iteracion 10, con altibajos marcados (26,83 % en la iteracion 2, 30,08 % en la 5, 35,58 % en la 9). La evaluacion final se realiza a temperatura 0 con hasta 24.576 tokens de entrada y 8.192 de salida. No se especifican en la model card el algoritmo RL concreto, el numero de tokens de entrenamiento ni el dataset externo utilizado.

## Capacidades

- Generacion de texto enriquecida con razonamiento multi-paso, heredada de Qwen3-4B-Instruct-2507.
- Llamada a funciones (tool calling / function calling) con especial enfasis en escenarios multi-turno de BFCL.
- Gestion de conversaciones de varios turnos con agente: encadenamiento de llamadas, recuperacion de errores y peticiones de aclaracion cuando falta una funcion o un parametro.
- Razonamiento sobre contexto largo dentro de los limites indicados para la evaluacion (hasta 24.576 tokens de entrada).
- Capacidad multilingue heredada del modelo base (no documentada en la model card).
- Integracion con bibliotecas estandar: transformers, text-generation-inference y endpoints compatibles con Hugging Face Inference Endpoints.
- Entrenado especificamente para comportarse como agente RL sobre entornos ejecutables, lo que lo hace adecuado para bucles de planificacion-accion-observacion.

## Casos de uso

- Agentes de atencion al cliente con API: el modelo puede encadenar consultas a funciones de CRM, facturacion o devoluciones y pedir al usuario los datos que falten gracias al entrenamiento en BFCL missing parameter y missing function.
- Automatizacion de procesos internos con herramientas: integracion en un orquestador que exponga herramientas via function calling (crear tickets, calendario, correo) y requiera conversaciones de varios turnos.
- Asistentes de codigo con ejecucion de herramientas: el modelo puede invocar funciones de analisis estatico, ejecutar tests o consultar repositorios y corregir su plan tras observar el error.
- Copilotos de operaciones sobre bases de datos: traduccion de preguntas en lenguaje natural a llamadas a funciones estructuradas y gestion de aclaraciones cuando faltan filtros o parametros.
- Bots de comercio electronico: exploracion de catalogo, verificacion de stock y confirmacion de pedido mediante herramientas, manteniendo contexto de conversacion.
- Evaluacion y benchmarking de agentes: uso como linea base ligera (4B) en pipelines de investigacion sobre BFCL y comparativas de RL para agentes.
- Sistemas embebidos o edge con GPU de consumo: el modelo cabe en una GPU de 16 GB en BF16 y en 8-12 GB con cuantizacion, por lo que sirve para asistentes locales con acceso a herramientas.
- Prototipado rapido de agentes via Hugging Face Inference Endpoints: gracias a la compatibilidad con text-generation-inference y endpoints compatibles.

## Benchmarks y rendimiento

Resultados publicados por el autor en el conjunto de test (400 tareas, 100 por categoria), con tres repeticiones por tarea y temperatura 0:

| Categoria | Tareas | Mean (%) | Repeat 1 (%) | Repeat 2 (%) | Repeat 3 (%) |
|---|---:|---:|---:|---:|---:|
| Overall | 400 | 40,00 | 40,75 | 40,50 | 38,75 |
| Base | 100 | 55,33 | 56,00 | 55,00 | 55,00 |
| Long context | 100 | 42,33 | 41,00 | 43,00 | 43,00 |
| Missing function | 100 | 30,67 | 31,00 | 34,00 | 27,00 |
| Missing parameter | 100 | 31,67 | 35,00 | 30,00 | 30,00 |

Curva de desarrollo (Dev %, media de tres evaluaciones por checkpoint):

| Iteracion | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Dev (%) | 21,92 | 29,33 | 26,83 | 27,33 | 27,33 | 30,08 | 34,17 | 35,00 | 34,17 | 35,58 | 39,25 |

No se han publicado datos comparativos frente a otros modelos ni resultados de benchmarks generales como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- Inferencia en BF16: aproximadamente 8,05 GB solo de pesos (4,02 B x 2 bytes), mas memoria de activaciones y KV cache; se recomienda al menos 12-16 GB de VRAM para contextos moderados.
- Cuantizacion 8-bit (INT8/FP8): ~4,1 GB de pesos; cuantizacion 4-bit (~2,3 GB) permite ejecucion en GPUs de 8 GB con contexto corto.
- GPU recomendadas: RTX 4090 (24 GB) o RTX 4080 (16 GB) para BF16; RTX 3090/4070 Ti para 8-bit; A100, H100 o L40S para despliegue de produccion y contextos largos cercanos a los 24.576 tokens.
- Cabe en GPU de consumo: si, en tarjetas de 16 GB o mas en BF16 y en tarjetas de 8-12 GB con cuantizacion.
- Opciones de despliegue: transformers, vLLM, TGI (text-generation-inference), llama.cpp y Ollama mediante conversion a GGUF, y Hugging Face Inference Endpoints (endpoints compatibles declarados en los tags).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; dependen de la cuantizacion, de la GPU y de la longitud de contexto.

## Comparativa con modelos similares

No se dispone de comparativas publicadas por el autor frente a modelos de la misma categoria. La tabla siguiente resume caracteristicas objetivas del modelo frente a alternativas de tamano y/o proposito comparable; los datos de rendimiento de los comparadores no estan disponibles en la informacion proporcionada.

| Modelo | Parametros | Contexto | Licencia | Wikilink y disponibilidad |
|---|---:|---|---|---|
| EnvOpt-Qwen3-4B-BFCL | 4,02 B | No disponible (evaluado hasta 24.576 tokens de entrada) | Apache-2.0 | Hugging Face (repo propio), transformadores y TGI |
| Qwen3-4B-Instruct-2507 (modelo base) | 4,02 B | No disponible en esta ficha | Apache-2.0 | Hugging Face (Qwen/Xun) |
| Herramientas agenticas de 7B (p. ej. Qwen2.5-7B Instruct con tool calling) | 7 B | 128 K declarado por el autor del modelo base (no verificado aqui) | Apache-2.0 en variantes Qwen | Hugging Face |

Comparativas cuantitativas de rendimiento con otros modelos de function calling: no disponibles.

## Limitaciones y advertencias

- El autor no documenta sesgos; se heredan los del modelo base Qwen3-4B-Instruct-2507, no evaluados en esta model card.
- Riesgo de alucinacion en llamadas a funciones inventadas o parametros erroneos; el resultado medio de 40,00 % en BFCL multi-turno indica que mas de la mitad de las tareas siguen sin resolverse correctamente en el test publicado.
- La categoria "missing function" obtiene 30,67 % de media con alta varianza entre repeticiones (27-34 %), lo que sugiere inestabilidad en escenarios de recuperacion.
- No se especifica la longitud de contexto nativa del modelo en la model card; se debe validar antes de utilizarlo en contextos superiores a los 24.576 tokens de entrada del ajuste de evaluacion.
- Los idiomas soportados no se documentan; aunque el modelo base es multilingue, el entrenamiento RL se realizo sobre BFCL, en gran parte en ingles.
- Es un checkpoint experimental de investigacion (0 descargas y 0 likes en el momento de la recopilacion); no hay garantia de robustez en produccion.
- La licencia Apache-2.0 permite uso comercial, pero debe conservarse el aviso de copyright y las atribuciones correspondientes, incluidas las del modelo base.
- El entrenamiento se ha realizado sobre un conjunto Dev y test de BFCL divididos con semilla 1234; los resultados en Tareas fuera de distribucion de BFCL pueden ser sensiblemente peores.
- La fecha de publicacion (diciembre de 2026) y el historial limitado del autor implican que no existe validacion independiente de los resultados publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zisuh/EnvOpt-Qwen3-4B-BFCL
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Registro completo de experimentos (carpeta `experiment_logs` del repo): https://huggingface.co/zisuh/EnvOpt-Qwen3-4B-BFCL/tree/main/experiment_logs
- Descripcion de los archivos de logs: https://huggingface.co/zisuh/EnvOpt-Qwen3-4B-BFCL/blob/main/experiment_logs/readme.md
- Curva de desarrollo: https://huggingface.co/zisuh/EnvOpt-Qwen3-4B-BFCL/blob/main/experiment_logs/curve.png
