# nthpaul/Inkling-2-Mini-Rewire-By-Name

## Resumen

Inkling-2-Mini Rewire by Name es un ajuste fino (fine-tune) del modelo thinkingmachines/Inkling-2-Mini, desarrollado por nthpaul para la competicion White Circle Halo, en la pista de post-entrenamiento. El modelo resuelve un problema muy concreto: dada una descripcion en lenguaje natural de una configuracion de patas de robot con orden de articulaciones alterado, genera una funcion Python `edit(weights)` que reescribe las capas de entrada y salida de un controlador de marcha preexistente. El programa se ejecuta una sola vez antes de la simulacion; el modelo no emite comandos durante la marcha.

La motivacion del segundo entrenamiento es tecnica y bien documentada. El primer modelo de la misma serie aprendia de ejemplos donde la tabla de angulos seguia siempre el orden de articulaciones del controlador; cuando los manuales describian las articulaciones en frases y la lista de angulos venia invertida, el primer modelo fallaba los 180 intentos. Este checkpoint se reentreno desde Inkling-2-Mini sin modificar, reutilizando las 630 configuraciones fisicas de entrenamiento y aplicando un profesor determinista que reformateo manuales, reordeno filas de angulos en 487 casos y reescribio las respuestas para emparejar angulos por nombre de articulacion.

El modelo tiene un alcance deliberadamente estrecho: es un fine-tune con un adaptador LoRA de atencion fusionado, entrenado en ingles, orientado a generacion de codigo de reescritura de controladores. No es un modelo de proposito general y su evaluacion se limita a la tarea de la competicion. La licencia es Apache 2.0 y los pesos estan en safetensors con cuantizacion de 8 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Inkling-2-Mini) con adaptador LoRA de atencion fusionado (rank 32, alpha 64) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (entrenamiento con paquetes de 8.192 tokens; generacion limitada a 32.000 tokens en evaluacion) |
| Tipos de cuantizacion | 8 bits (modelopt); safetensors |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Parametros entrenables del adaptador | 15.433.728 |
| Tamano del repositorio | 19,6 GB |
| Pipeline | robotics |

## Arquitectura y entrenamiento

El modelo parte de thinkingmachines/Inkling-2-Mini y se obtiene mediante supervised fine-tuning con un adaptador LoRA de atencion de rango 32 y alpha 64, con 15.433.728 parametros entrenables. El adaptador final, tras tres epocas, se fusiono en la version original del modelo base. El entrenamiento se ejecuto con Halo 1.3.1 sobre una GPU Modal H200, con semilla 0, paquetes de 8.192 tokens, cuatro pasos de acumulacion, seis pasos de calentamiento y un schedule coseno con tasa de aprendizaje maxima de 0,0001. La receta de entrenamiento es `agentmimic_tasks/configs/mini-transfer-sft.yaml`.

La innovacion tecnica clave esta en los datos, no en la arquitectura. Se reutilizaron las 630 configuraciones fisicas de entrenamiento, pero un profesor determinista cambio el formato de parte de los manuales, mezclo filas de angulos en 487 casos y reescribio todas las respuestas para que el codigo generado empareje angulos por nombre de articulacion en lugar de por posicion. Ademas, el codigo generado ahora lee la anchura de entrada a partir de los pesos, lo que lo hace robusto ante variaciones en el numero de articulaciones (el entrenamiento uso redes sinteticas de seis a diez articulaciones, mientras que la evaluacion usa 12). No se menciona RLHF ni DPO en la informacion disponible.

## Capacidades

- Generacion de codigo Python: produce una funcion `edit(weights)` que modifica las capas de entrada y salida de un controlador de marcha existente.
- Razonamiento sobre especificaciones en lenguaje natural: interpreta manuales que describen articulaciones en frases y listas de angulos en orden arbitrario.
- Emparejamiento por nombre de articulacion: resuelve la correspondencia entre descripciones y angulos por identificador, no por posicion en la tabla.
- Robustez ante orden invertido de filas: mantiene el rendimiento cuando se invierte el orden de las filas de angulos con nombre (160 a 155 pasadas de 180 en la comparacion especifica).
- Lectura de dimensiones desde los pesos: el codigo generado infiere la anchura de entrada del controlador.
- Generacion en ingles: el modelo esta entrenado y evaluado unicamente en ingles.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Reescritura de controladores de marcha en robotica: el modelo genera el codigo de parcheo que adapta un controlador preexistente a una nueva configuracion fisica de patas, ejecutandose una sola vez antes de la simulacion. Es su proposito principal y el unico evaluado.
- Competiciones de robotica simulada: integrado en el pipeline de la White Circle Halo Competition para la pista de post-entrenamiento, donde cada participante debe producir ediciones validas de controladores bajo manuales con formatos variados.
- Generacion de codigo de transferencia entre morfologias: util en flujos donde un controlador entrenado para una morfologia debe reutilizarse en otra con distinto numero u orden de articulaciones, leyendo la anchura de entrada de los pesos.
- Evaluacion automatizada de code generation con ejecucion de codigo no confiable: el modelo encaja en pipelines que ejecutan Python generado en entornos desechables sin red ni credenciales, como el scorer de la competicion.
- Prototipado de parcheo de redes neuronales: la tarea de reescribir capas de entrada y salida de una red es generalizable a otros escenarios de adaptacion de checkpoints, aunque el modelo solo se ha validado en el dominio de controladores de marcha.
- Investigacion en robustez a formatos: sirve como caso de estudio de como el reformateo de datos de entrenamiento (orden de filas, descripcion por nombre) corrige fallos sistematicos de un fine-tune anterior, con comparaciones pareadas documentadas.

## Benchmarks y rendimiento

Resultados en los 60 manuales retenidos, con tres muestras por manual (180 intentos por modelo), en la misma tarea H200 y con las mismas semillas (0, 1, 2), temperatura 1 y limite de 32.000 tokens:

| Resultado | Inkling-2-Mini original | Rewire by Name |
|---|---:|---:|
| Comandos que pasan | 114/180 | 160/180 |
| Ediciones inutilizables | 18/180 | 18/180 |
| Tokens generados de media | 22.225,38 | 2.021,44 |
| Marchas de diez segundos exitosas | 139/180 | 160/180 |

La tasa de comandos correctos mejoro en +25,56 puntos porcentuales (intervalo del 95%: +14,44 a +36,67). La mejora en marchas fue de +11,67 puntos (+2,22 a +20,56). En la repeticion con los mismos 60 manuales, las pasadas estrictas subieron de 118 a 160 y las marchas de 140 a 161 de 180; los tokens de finalizacion cayeron un 90,9% en la primera ejecucion.

En la comparacion separada de orden de filas (draw 32105), invirtiendo solo las filas de angulos con nombre, el primer fine-tune paso de 140 a 0 comandos correctos de 180, mientras que Rewire by Name paso de 160 a 155. De 180 peticiones con tabla invertida, este checkpoint produjo 155 marchas, 2 caidas y 23 ediciones inutilizables.

Con umbrales post-hoc de 0,99 y 0,9, las pasadas van de 128 a 160 (+17,78 puntos, intervalo pareado del 95%: 7,22 a 27,78) y de 133 a 160 (+15,00 puntos, 6,67 a 23,89). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma fiable; el repositorio ocupa 19,6 GB en safetensors con cuantizacion de 8 bits, pero el recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- GPU recomendadas: la evaluacion oficial se ejecuto en una GPU H200 de Modal; el modelo base y el checkpoint fusionado corrieron consecutivamente en el mismo trabajo de H200.
- Cabe en GPU de consumo: no disponible; no se documenta su ejecucion en GPUs consumer.
- Opciones de despliegue: la competicion usa la imagen `public.ecr.aws/whitecircle/halo:vllm-0.34.0rc1.dev1133-1.3.1` sobre H200, con vLLM 0.34.0rc1. No se documentan otras opciones (llama.cpp, Ollama, TGI) en la informacion disponible.
- Latencia y throughput: no disponibles de forma directa; como referencia, el modelo genera una media de 2.021,44 tokens por respuesta frente a los 22.225,38 del modelo base, una reduccion del 90,9% en tokens de finalizacion.
- El scorer de la competicion ejecuta Python generado no confiable: se recomienda un entorno desechable sin acceso a red ni credenciales y con la cache montada en solo lectura.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini Rewire by Name | no disponible (adaptador de 15.433.728 parametros entrenables) | no disponible | 160/180 comandos, 160/180 marchas | Apache 2.0 | Hugging Face |
| thinkingmachines/Inkling-2-Mini (base) | no disponible | no disponible | 114/180 comandos, 139/180 marchas | no disponible en la informacion | Hugging Face |
| nthpaul/Inkling-2-Mini-Rewire (primer fine-tune) | no disponible | no disponible | 140/180 comandos con tabla normal; 0/180 con tabla invertida | no disponible en la informacion | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Alcance muy restringido: el modelo solo se ha entrenado y evaluado para generar la funcion `edit(weights)` en el dominio de controladores de marcha de la competicion; no es un modelo de proposito general.
- Idioma unico: solo soporta ingles, segun la model card.
- Riesgo de alucinacion en codigo: aunque el modelo genera codigo ejecutable, el scorer de la competicion ejecuta Python no confiable; es obligatorio usar un entorno desechable sin red ni credenciales.
- Sensibilidad a redondeo del cuaterniones IMU: en 39 de 60 manuales la longitud del cuaternion difiere de uno hasta 8,10 x 10^-7; el scorer y los programas de ensenanza normalizan, pero esta convencion afecta a 14 de 46 pasadas adicionales en la primera ejecucion.
- Dependencia del umbral de evaluacion: con cortes post-hoc de 0,99 o 0,9 los resultados cambian; el corte estricto original es superior a 0,999.
- Atribucion de mejoras no aislada: el mezclado de angulos, el cambio de formato de ejemplos y la reescritura de programas ocurrieron juntos; la comparacion no permite asignar la ganancia a una sola causa.
- Sin datos de sesgos documentados: no se han publicado analisis de sesgos en la informacion disponible.
- Sin datos de rendimiento fuera de la tarea: no hay benchmarks estandar publicados.
- El recuento de parametros no esta verificado: no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y sus condiciones deben verificarse por separado, ya que la informacion sobre la licencia del base no esta disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nthpaul/Inkling-2-Mini-Rewire-By-Name
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Revision del modelo base usada en el entrenamiento: https://huggingface.co/thinkingmachines/Inkling-2-Mini/tree/5703cc202c340ac1bfcaa761345d5fd4cfc1d21c
- Primer fine-tune de la serie: https://huggingface.co/nthpaul/Inkling-2-Mini-Rewire
- Dataset de entrenamiento, evaluador y comprobaciones de solapamiento: https://huggingface.co/datasets/nthpaul/inkling-2-mini-rewire-by-name
- Imagen de la competicion: `public.ecr.aws/whitecircle/halo:vllm-0.34.0rc1.dev1133-1.3.1`
