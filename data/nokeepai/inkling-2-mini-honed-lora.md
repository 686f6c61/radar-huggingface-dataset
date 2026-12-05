# nokeepai/Inkling-2-Mini-Honed-LoRA

## Resumen

Inkling-2-Mini-Honed-LoRA es un adaptador LoRA de tipo PEFT publicado por el usuario nokeepai sobre el modelo de razonamiento abierto Inkling-2-Mini, desarrollado por Thinking Machines Lab. El adaptador no es un modelo independiente, sino un conjunto de pesos delta (rank 32, aplicado a las capas de atencion y a los pesos de expertos) que, fusionado con el modelo base, da lugar a la variante denominada Inkling-2-Mini-Prime v1.1. Su proposito es corregir un comportamiento problematico del modelo original: el exceso de razonamiento y los bucles repetitivos en tareas de depuracion y en sesiones de agente largas.

El adaptador se entreno mediante aprendizaje por refuerzo sobre prompts inofensivos (depuracion, matematicas, redaccion y preguntas cotidianas), recompensando respuestas correctas y concisas y penalizando las divagaciones y las repeticiones. Segun la model card, la version v1.1 anade 20 pasos de entrenamiento respecto a v1.0 orientados especificamente a reducir bucles. El resultado declarado es una reduccion del 1,6 % al 0,8 % en la tasa de bucles sobre prompts no vistos, y una disminucion muy marcada del consumo de tokens en tareas de depuracion (de 23.920 a 2.092 por tarea).

El interes actual del repositorio es doble: por un lado, ofrece una via para aplicar el ajuste uno mismo sobre una copia del modelo original; por otro, permite verificar la reproducibilidad de los pesos publicados. El autor advierte explicitamente de que la mayoria de usuarios deberia descargar directamente el modelo ya fusionado (Inkling-2-Mini-Prime o su version GGUF), no este adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre modelo base MoE de razonamiento |
| Parametros totales | no disponible (adaptador; el modelo base no reporta cifra en la informacion) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; existe version GGUF del modelo fusionado) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT); el modelo fusionado dispone de GGUF |
| Rango del adaptador | 32 |
| Modulos adaptados | atencion y pesos de expertos |
| Tamano del repositorio | 2,9 GB |
| Modelo base | thinkingmachines/Inkling-2-Mini |
| Fecha de publicacion | 2026-11-30 (repo creado 2026-11-26) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Inkling-2-Mini, un modelo de arquitectura Mixture of Experts (MoE) orientado al razonamiento y publicado con pesos abiertos por Thinking Machines Lab. El LoRA tiene rango 32 y modifica tanto los pesos de atencion como los de los expertos, lo que permite alterar el comportamiento de enrutamiento y de generacion sin reentrenar el modelo completo. El repositorio incluye, ademas de los pesos, el script de fusion necesario para combinar el adaptador con el modelo base.

El entrenamiento se realizo con aprendizaje por refuerzo: el modelo intentaba tareas y recibia recompensa por terminarlas correctamente sin razonamiento desperdiciado, y penalizacion por respuestas que se alargaban en exceso o, en los pasos de la v1.1, por pasajes repetidos en prompts propensos a bucles. Todos los prompts de entrenamiento fueron inofensivos y no se incluyeron preguntas de benchmarks. Para preservar la longitud y calidad de las respuestas, cada paso de entrenamiento incorporo tambien algunas respuestas generadas por el propio modelo original. La v1.1 corresponde a la v1.0 entrenada 20 pasos adicionales, con el mismo tamano y forma, por lo que sustituye al fichero anterior en lugar de apilarse sobre el.

## Capacidades

- Razonamiento con modo de pensamiento: el modelo base genera cadenas de razonamiento antes de responder; el adaptador acorta esa fase sin eliminar la capacidad.
- Depuracion de codigo: segun la model card, en tareas de depuracion dificiles el modelo fusionado escribe codigo en el 100 % de los turnos, frente al 86,2 % de turnos sin codigo del original.
- Generacion de codigo y matematicas: el adaptador se entreno sobre prompts de depuracion, matematicas y redaccion, aunque no se reclama mejora de precision en benchmarks publicos.
- Uso de herramientas en sesiones de agente: la v1.1 reduce la repeticion de llamadas a la misma herramienta con los mismos argumentos.
- Redaccion y preguntas cotidianas: el razonamiento mediano por prompt cotidiano baja de 318 a 137 tokens.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Vision o audio: no disponible.

## Casos de uso

- Depuracion automatizada en pipelines de CI: el modelo fusionado recibe la salida de tests fallidos, propone parches y repite hasta 12 turnos; el adaptador reduce el consumo de tokens por tarea de 23.920 a 2.092, lo que abarata cada iteracion.
- Agentes de codigo de larga duracion: al disminuir la tasa de bucles (del 1,6 % al 0,8 % sobre prompts no vistos), se reducen las sesiones que se quedan repitiendo la misma llamada a herramienta hasta agotar el contexto.
- Asistentes de respuesta rapida: con una mediana de 137 tokens de pensamiento por pregunta cotidiana y 39,9 s por respuesta en el mismo servidor (frente a 119,9 s del original), es adecuado para interfaces conversacionales con requisitos de latencia estrictos.
- Generacion de parches en produccion: el adaptador hace que el modelo escriba codigo en lugar de solo razonar sobre el, lo que encaja en flujos donde la salida debe ser un diff aplicable.
- Reproducibilidad y auditoria de modelos: el repositorio incluye el script de fusion para reconstruir el modelo publicado byte a byte y compararlo, util para equipos que necesitan verificar artefactos antes de desplegarlos.
- Aplicacion del ajuste sobre copias propias del modelo base: equipos que ya tienen una instancia de Inkling-2-Mini pueden fusionar el adaptador y obtener el comportamiento Prime sin descargar el modelo completo.
- Investigacion en RLHF y control de bucles: sirve como referencia de como un ajuste de rango 32 sobre atencion y expertos modifica la verbosidad y la tendencia a repetir en un MoE.

## Benchmarks y rendimiento

Datos declarados en la model card para el modelo fusionado (Inkling-2-Mini-Prime v1.1) frente al original, con los mismos ajustes:

| Metrica | Original | Con el adaptador Prime |
|---|---|---|
| Tareas de depuracion dificiles resueltas (15 tareas) | 80,0 % [54,8; 93,0] | 100,0 % [79,6; 100,0] |
| Turnos de depuracion sin escribir codigo | 86,2 % | 0,0 % |
| Tokens por tarea de depuracion | 23.920 | 2.092 |
| Pensamiento por prompt cotidiano (mediana de tokens) | 318 | 137 |
| Segundos por respuesta cotidiana (mismo servidor) | 119,9 s | 39,9 s |
| Tasa de bucles en prompts no vistos (temperatura 0,6) | 1,6 % [0,8; 2,9] (v1.0) | 0,8 % [0,3; 1,8] (v1.1) |

La diferencia pareada en tasa de bucles entre v1.0 y v1.1 es de -0,8 puntos [-1,9; +0,2]. El autor indica que la regla de publicacion no se cumplio del todo: la tasa de bucles frente a Prime v1.0 mejoro de forma significativa (-0,9 puntos [-1,6; -0,2]), pero una metrica de publicacion quedo por debajo de Prime v1.0 mas alla del ruido. No se declaran resultados de MMLU, HumanEval ni GSM8K.

## Requisitos de hardware

- El adaptador pesa 2,9 GB en safetensors; para inferencia hay que fusionarlo con el modelo base, por lo que los requisitos de VRAM son los del modelo base, no disponibles en la informacion.
- El autor distribuye una version GGUF del modelo fusionado (Inkling-2-Mini-Prime-GGUF) pensada para llama.cpp, LM Studio y Ollama, lo que permite ejecucion en equipos de consumo.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Despliegue en servidor GPU con la version fusionada en safetensors; en local, mediante llama.cpp, LM Studio u Ollama con el GGUF.
- Latencia declarada: 39,9 s por respuesta cotidiana en el servidor de referencia del autor, frente a 119,9 s del modelo original.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini (original) | no disponible | no disponible | MoE de razonamiento | no disponible | Hugging Face |
| Inkling-2-Mini-Prime v1.1 (base + este adaptador) | no disponible | no disponible | MoE con razonamiento acortado | Apache 2.0 | Hugging Face (safetensors y GGUF) |
| Inkling-2-Mini-Unbound v3.1 | no disponible | no disponible | Variante sin censura con el mismo adaptador | no disponible | Hugging Face |

No se dispone de datos de benchmarks publicos que permitan comparar con modelos de otros desarrolladores del mismo tamano o categoria.

## Limitaciones y advertencias

- El adaptador no hace al modelo mas inteligente: segun la model card, los benchmarks publicos de codigo, matematicas y conocimiento se usan solo como comprobacion de que no se pierde rendimiento, y no se reclama ninguna mejora de precision.
- No es un modelo sin censura: el modelo fusionado rechaza peticiones con una frecuencia similar al original, y la v1.1 es ligeramente mas cauta que la v1.0 en solicitudes sensibles.
- Los bucles se reducen, no desaparecen: la tasa baja al 0,8 % en prompts no vistos, de modo que en sesiones de agente largas sigue siendo necesario un mecanismo externo de corte.
- La regla de publicacion de la v1.1 no se cumplio por completo: una metrica de publicacion quedo por debajo de Prime v1.0 mas alla del ruido, segun reconoce el autor.
- El adaptador sustituye a la v1.0 y no se apila sobre ella; quien quiera la version anterior debe usar la etiqueta v1.0 del repositorio.
- No hay informacion sobre idiomas soportados, sesgos conocidos ni riesgo de alucinacion especifico del adaptador.
- El autor recomienda no usar este repositorio para ejecutar el modelo: para eso existen las versiones fusionadas. Este repositorio esta pensado para aplicar el ajuste uno mismo o para auditar los pesos.
- Licencia Apache 2.0, que permite uso comercial con las obligaciones habituales de atribucion y aviso.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/nokeepai/Inkling-2-Mini-Honed-LoRA
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Modelo fusionado (servidor GPU): https://huggingface.co/nokeepai/Inkling-2-Mini-Prime
- Modelo fusionado en GGUF: https://huggingface.co/nokeepai/Inkling-2-Mini-Prime-GGUF
- Variante sin censura: https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound
- Etiqueta v1.0 del adaptador: https://huggingface.co/nokeepai/Inkling-2-Mini-Prime-LoRA/tree/v1.0
- Sitio del autor: https://nokeep.ai/?ref=huggingface
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
