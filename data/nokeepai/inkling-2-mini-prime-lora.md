# nokeepai/Inkling-2-Mini-Prime-LoRA

## Resumen

Inkling-2-Mini-Prime-LoRA es un adaptador LoRA de rango 32 desarrollado por nokeepai que se aplica sobre el modelo de razonamiento abierto Inkling-2-Mini de Thinking Machines Lab. El adaptador no busca mejorar la capacidad bruta del modelo base, sino corregir dos patologías concretas del comportamiento en produccion: el exceso de pensamiento (respuestas que se alargan innecesariamente) y los bucles repetitivos, tanto en pasajes de razonamiento como en llamadas repetidas a la misma herramienta con los mismos argumentos durante sesiones de agente largas.

La version v1.1 que contiene este repositorio es el adaptador v1.0 entrenado 20 pasos adicionales especificamente contra bucles. Mantiene el mismo tamano y forma (rango 32, pesos de atencion y de expertos), por lo que sustituye al fichero v1.0 en lugar de apilarse sobre el. El repositorio pesa 2,9 GB e incluye el script de fusion para reconstruir el modelo publicado byte a byte.

Es relevante porque aborda un problema de coste operativo muy concreto en despliegues de agentes: el modelo original consumia 23.920 tokens por tarea de depuracion y tardaba 119,9 segundos por respuesta cotidiana, mientras que con el adaptador fusionado esas cifras bajan a 2.092 tokens y 39,9 segundos respectivamente, con una tasa de exito superior en tareas de depuracion dificiles (100% frente a 80%).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE de razonamiento (modelo base Inkling-2-Mini) |
| Parametros totales | no disponible (adaptador LoRA; el modelo base no reporta cifra en la informacion disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en este repositorio; existe variante GGUF en nokeepai/Inkling-2-Mini-Prime-GGUF |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT), rango 32 sobre pesos de atencion y de expertos |
| Tamano del repositorio | 2,9 GB |
| Libreria | peft |
| Modelo base | thinkingmachines/Inkling-2-Mini |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un modelo base de tipo transformer con mezcla de expertos (MoE), segun las etiquetas del repositorio, orientado a razonamiento. El LoRA tiene rango 32 y modifica pesos de atencion y de expertos. El repositorio incluye un script de fusion que permite reconstruir el modelo publicado (Inkling-2-Mini-Prime v1.1) de forma verificable.

El entrenamiento se realizo con aprendizaje por refuerzo: el modelo intentaba tareas y recibia recompensa por terminarlas correctamente sin pensamiento desperdiciado, y penalizacion por respuestas que se descontrolaban; en los pasos de la v1.1 se anadio penalizacion especifica por pasajes repetidos en prompts propensos a bucles. Todos los prompts de entrenamiento fueron inofensivos (depuracion, matematicas, escritura, preguntas cotidianas y, para v1.1, prompts propensos a bucles de los mismos tipos). No se usaron peticiones daninas ni preguntas de benchmarks. Para preservar longitud y calidad de respuesta, cada paso de entrenamiento incluyo tambien algunas respuestas del propio modelo original. La v1.1 parte del adaptador v1.0 y lo entrena 20 pasos mas, centrados en reducir bucles.

## Capacidades

- Razonamiento con modo de pensamiento: hereda del modelo base la generacion de trazas de razonamiento, con etiquetas think, pero el adaptador acorta de forma sustancial su longitud (mediana de 318 a 137 tokens en prompts cotidianos).
- Depuracion de codigo iterativa: en tareas con salida de test fallida, propone correcciones, observa la nueva salida y repite hasta 12 turnos; con el adaptador escribe codigo en el 100% de los turnos de depuracion (frente al 13,8% del original).
- Generacion de codigo: el adaptador convierte respuestas meramente descriptivas en codigo ejecutable en tareas de depuracion.
- Uso de herramientas y agentes: soporta sesiones de agente multi-paso; la v1.1 reduce las llamadas repetidas a la misma herramienta con los mismos argumentos.
- Matematicas y escritura: el adaptador se entreno con prompts de estos dominios, aunque no se reclama mejora de precision.
- Multilingue: no disponible en la informacion proporcionada.
- Vision o audio: no disponible.

## Casos de uso

- Depuracion automatizada en CI/CD: el adaptador esta optimizado para el ciclo de ver test fallido, proponer parche, ver nueva salida y repetir. Con 15 tareas dificiles resueltas al 100% y 2.092 tokens por tarea, encaja en pipelines donde el coste por intento importa.
- Agentes de larga duracion: la reduccion de bucles (tasa de bucle del 0,8% frente al 1,6% en prompts retenidos a temperatura 0,6) disminuye el riesgo de que un agente consuma la ventana de contexto repitiendo el mismo razonamiento o la misma llamada de herramienta.
- Asistentes de atencion al cliente con latencia ajustada: la reduccion de 119,9 s a 39,9 s por respuesta cotidiana en el mismo servidor hace viable la conversacion interactiva sin cambiar de infraestructura.
- Generacion de codigo en produccion: al escribir codigo en lugar de solo describirlo en turnos de depuracion, el adaptador sirve para tareas de reparacion de codigo dentro de pipelines automatizados.
- Control de coste de inferencia: al recortar la mediana de tokens de pensamiento de 318 a 137, reduce el gasto por peticion en despliegues con facturacion por token.
- Reproducibilidad y auditoria de modelos: el repositorio incluye el script de fusion para reconstruir el modelo publicado byte a byte, util para equipos que necesitan verificar artefactos antes de desplegarlos.
- Ajuste sobre copias propias del modelo base: pensado para quien quiera aplicar el adaptador a su propia instancia de Inkling-2-Mini en lugar de descargar el modelo ya fusionado.

## Benchmarks y rendimiento

Resultados publicados en la model card comparando el modelo original con el modelo fusionado (Inkling-2-Mini-Prime v1.1), con los mismos ajustes:

| Metrica | Original | Con el adaptador Prime |
|---|---|---|
| Tareas de depuracion dificiles resueltas (15 tareas) | 80,0% [54,8; 93,0] | 100,0% [79,6; 100,0] |
| Turnos de depuracion sin escribir codigo | 86,2% | 0,0% |
| Tokens por tarea de depuracion | 23.920 | 2.092 |
| Pensamiento por prompt cotidiano (mediana de tokens) | 318 | 137 |
| Segundos por respuesta cotidiana (mismo servidor) | 119,9 s | 39,9 s |

Tasa de bucles en prompts retenidos no usados en entrenamiento, a temperatura 0,6:

| Version | Tasa de bucles | Intervalo 95% |
|---|---|---|
| v1.0 | 1,6% | [0,8; 2,9] |
| v1.1 | 0,8% | [0,3; 1,8] |

Diferencia pareada v1.0 frente a v1.1: -0,8 puntos [-1,9; +0,2]. La regla de publicacion no se cumplio del todo: la tasa de bucles en retenidos frente a Prime v1.0 mejoro -0,9 puntos [-1,6; -0,2] (por encima del ruido), pero una metrica de la release quedo por debajo de Prime v1.0 mas alla del ruido; el detalle figura en la model card de Inkling-2-Mini-Prime. No se publican resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- El adaptador en si ocupa 2,9 GB en safetensors; el requisito real de VRAM lo determina el modelo base Inkling-2-Mini, cuyas dimensiones no se detallan en la informacion disponible.
- GPU recomendadas: no disponible para el modelo base en la informacion proporcionada; la model card menciona despliegue en servidor con GPU y variante GGUF para equipo local.
- Cabe en GPU de consumo: existe la variante nokeepai/Inkling-2-Mini-Prime-GGUF orientada a llama.cpp, LM Studio y Ollama, lo que sugiere viabilidad en hardware local, aunque sin cifras de VRAM confirmadas.
- Opciones de despliegue: PEFT para fusionar el adaptador; llama.cpp, LM Studio y Ollama mediante la variante GGUF; el modelo fusionado completo para servidor.
- Latencia y throughput: 39,9 s por respuesta cotidiana en el mismo servidor usado para la comparacion, frente a 119,9 s del original.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-Prime-LoRA (este) | Adaptador LoRA sobre Inkling-2-Mini | rango 32, repo de 2,9 GB | no disponible | Apache 2.0 | Reduce bucles y pensamiento excesivo |
| Inkling-2-Mini (base) | Modelo MoE de razonamiento | no disponible | no disponible | no disponible en la informacion | Punto de partida; 80% en depuracion dificil, 23.920 tokens por tarea |
| Inkling-2-Mini-Unbound v3.1 | Modelo fusionado sin censura con el mismo adaptador | no disponible | no disponible | no disponible en la informacion | Variante sin censura de nokeepai; el repositorio Unbound conserva copia en lora-v3.1/ |

No se dispone de datos de benchmarks de terceros (MMLU, HumanEval) para establecer comparaciones cuantitativas con modelos de la misma categoria.

## Limitaciones y advertencias

- No hace al modelo mas inteligente: los benchmarks publicos de codigo, matematicas y conocimiento se usan solo como comprobacion de que no se pierde capacidad; no se reclama ninguna ganancia de precision.
- No es un modelo sin censura: el modelo fusionado rechaza peticiones con una frecuencia similar al original, y la v1.1 es ligeramente mas cauta que la v1.0 en peticiones sensibles.
- Los bucles se reducen, no desaparecen: la tasa en retenidos baja al 0,8%, con un intervalo que llega hasta el 1,8%.
- La regla de publicacion de la v1.1 no se cumplio completamente: una metrica de la release quedo por debajo de Prime v1.0 mas alla del ruido, segun reconoce la propia model card.
- El adaptador sustituye al v1.0; no debe apilarse sobre el. El v1.0 sigue accesible en la etiqueta v1.0 del repositorio.
- Entrenado solo con prompts inofensivos; no se documento comportamiento especifico en dominios sensibles mas alla de la cautela mencionada.
- Idiomas soportados no documentados, lo que impide garantizar calidad multilingue.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.
- Para uso comercial aplica la licencia Apache 2.0 del adaptador, pero conviene verificar la licencia del modelo base Inkling-2-Mini, no detallada aqui.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/nokeepai/Inkling-2-Mini-Prime-LoRA
- Etiqueta v1.0 del adaptador: https://huggingface.co/nokeepai/Inkling-2-Mini-Prime-LoRA/tree/v1.0
- Modelo fusionado para servidor: https://huggingface.co/nokeepai/Inkling-2-Mini-Prime
- Variante GGUF para local: https://huggingface.co/nokeepai/Inkling-2-Mini-Prime-GGUF
- Variante sin censura: https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Sitio del autor: https://nokeep.ai/?ref=huggingface
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
