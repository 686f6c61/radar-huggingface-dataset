# niradler/Qwen3.8-27B-pi-porc

## Resumen

Qwen3.8-27B-pi-porc es un adaptador LoRA (PEFT) sobre el modelo base Qwen/Qwen3.8-27B, desarrollado por el usuario niradler. No se trata de un modelo completo, sino de un adaptador entrenado mediante aprendizaje por refuerzo (GRPO y GSPO) sobre otro adaptador previo, el llamado "pi adapter" (harness-hub/Qwen3.8-27B-pi-adapted). Su proposito es convertir al modelo en el motor de un agente de programacion llamado pi, concretamente cuando este opera con la extension porc, que conecta pi con ORC (un espacio de trabajo compartido para agentes de codigo con memorias, habilidades, base de conocimiento, tareas, documentos compartidos, trabajos programados, reglas y sesiones pasadas).

El adaptador esta disenado para que el agente consulte ORC antes de actuar, siga las instrucciones almacenadas alli y escriba de vuelta la informacion que necesitara el siguiente agente. Segun la model card, el entrenamiento mejora la tasa de exito en porc-bench del 67,1% al 80,7% y aumenta los tareas resueltas en los 5 intentos de 24 a 37 sobre 56. El repositorio ocupa 1,9 GB y se distribuye bajo licencia Apache 2.0.

La relevancia de este adaptador es acotada pero especifica: no compite en benchmarks generales de razonamiento o codigo, sino que demuestra como el ajuste fino con RL sobre un agente concreto puede mejorar el uso consistente de herramientas y memoria externa. Es un ejemplo de "harness-adapter", un adaptador atado a un entorno de ejecucion particular.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen/Qwen3.8-27B |
| Parametros totales | no disponible (adaptador LoRA; el modelo base es de 27B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se entrena sobre Qwen/Qwen3.8-27B, un transformer de 27.000 millones de parametros, y a su vez parte del "pi adapter" ya existente. El entrenamiento utiliza aprendizaje por refuerzo con las variantes GRPO y GSPO, segun las etiquetas de la model card. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO adicionales.

La innovacion tecnica principal no esta en la arquitectura del modelo, sino en el objetivo de entrenamiento: ensenar al agente a consultar y escribir en ORC (memorias, habilidades, base de conocimiento, tareas, pads, jobs, reglas y sesiones pasadas) antes y despues de actuar. El benchmark porc-bench, con 56 tareas en 15 familias, evalua precisamente ese comportamiento: instrucciones que omiten un dato que solo esta en ORC, o familias de escritura que exigen guardar informacion para agentes futuros. El grader comprueba unicamente el estado final (ficheros, registros en la app, objetos en ORC).

## Capacidades

- Generacion de codigo y resolucion de tareas de programacion dentro del agente pi.
- Uso de herramientas (tool calling) con sesgo hacia ORC: la proporcion de llamadas a ORC sube de 0,58 a 0,65.
- Consulta de procedimientos almacenados en tareas, documentos de base de conocimiento, habilidades y pads de ORC.
- Aplicacion de convenciones de equipo almacenadas en memoria (100% de exito en la familia memory).
- Escritura de memorias, tareas, habilidades, pads, jobs y reglas en ORC para uso futuro.
- Reutilizacion de decisiones de sesiones anteriores (familia past-session).
- Razonamiento multi-paso dentro del flujo del agente, con una mediana de 7 llamadas a herramientas por intento (frente a 5 del adaptador base).
- Capacidades multilingues: no disponible.
- Modo thinking: la evaluacion se realizo con thinking desactivado; no se documenta soporte explicito de etiquetas think.

## Casos de uso

- Agente de programacion con memoria de equipo: el adaptador permite que pi consulte convenciones almacenadas en ORC (puertos, endpoints, estandares) antes de escribir codigo, evitando decisiones inconsistentes entre sesiones.
- Onboarding de agentes en un repositorio: al guardar procedimientos como habilidades o documentos de conocimiento, cualquier agente posterior puede seguirlos; la familia procedure-kb pasa del 60% al 94%.
- Automatizacion de tareas recurrentes: la familia jobs (ejecutar un job definido en ORC y escribir su salida) alcanza el 100%, adecuada para informes programados y triaje de tests inestables.
- Gestion de tableros de trabajo: el agente crea tareas con los campos correctos (prioridad incluida) en el tablero compartido, util para equipos que delegan la planificacion en agentes.
- Politicas de seguridad en herramientas: la familia write-rule permite que el agente registre reglas que bloquean comandos peligrosos (por ejemplo, force-push), con un 80% de exito.
- Traspaso de contexto entre sesiones: la familia write-memory (guardar el nuevo host de una base de datos y actualizar db.env) facilita la continuidad operativa entre turnos y agentes.
- Reconciliacion de procesos de negocio: las familias procedure-task y procedure-kb cubren tareas como la reconciliacion de comisiones de ventas siguiendo un procedimiento multi-paso almacenado.

## Benchmarks y rendimiento

Resultados de porc-bench (56 tareas, 15 familias, 5 intentos por tarea, thinking off, temperatura 0,8, top-p 1,0):

| Metrica | pi adapter | Qwen3.8-27B-pi-porc |
|---|---|---|
| Tasa de exito | 67,1% | 80,7% |
| Tareas resueltas en los 5 intentos | 24 | 37 |
| Tareas con resultados mixtos | 23 | 15 |
| Tareas falladas en los 5 intentos | 9 | 4 |
| Proporcion de llamadas a ORC | 0,58 | 0,65 |
| Llamadas a herramientas por intento (mediana) | 5 | 7 |
| Tokens generados por intento (mediana) | 776 | 1.063 |

Resultados pareados (intervalos bootstrap del 95%):

| Comparacion | Tareas | pi adapter | Este adaptador | Diferencia (puntos) |
|---|---|---|---|---|
| Con porc, todas | 56 | 67,1% | 80,7% | +13,6 [+7,5, +20,0] |
| Con porc, split de test | 24 | 69,2% | 75,8% | +6,7 [−0,8, +15,8] |
| Sin porc, todas | 56 | 11,4% | 21,1% | +9,6 [+5,0, +14,6] |
| Sin porc, split de test | 24 | 7,5% | 20,0% | +12,5 [+6,7, +18,3] |

Por familia (con porc): procedure-task 13%→67%, procedure-kb 60%→94%, procedure-skill 77%→91%, reference-kb 67%→93%, write-rule 60%→80%, write-task 70%→80%, write-memory 67%→73%, memory 97%→100%, procedure-pad 0%→20%, past-session 20%→20%, jobs/write-job/write-skill/write-pad 100%→100%, control 80%→80%.

No se han publicado resultados en benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende del modelo base Qwen3.8-27B y de la cuantizacion elegida.
- GPU recomendadas: no disponible; para un modelo de 27B se requeriria al menos una GPU de 24-80 GB segun cuantizacion, pero no se confirma en la model card.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el adaptador es PEFT (safetensors) y requiere cargarse junto al modelo base; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible. La model card solo reporta medianas de 1.063 tokens generados y 7 llamadas a herramientas por intento en el entorno de evaluacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-pi-porc | LoRA sobre 27B | no disponible | 80,7% en porc-bench | Apache 2.0 | Hugging Face |
| pi adapter (harness-hub/Qwen3.8-27B-pi-adapted) | LoRA sobre 27B | no disponible | 67,1% en porc-bench | no disponible | Hugging Face |
| Qwen/Qwen3.8-27B (base) | 27B | no disponible | no evaluado en porc-bench | no disponible | Hugging Face |

No se dispone de comparaciones con otros adaptadores de agentes en la informacion proporcionada.

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo autonomo: requiere cargar Qwen/Qwen3.8-27B y, segun la model card, parte del pi adapter.
- Esta atado al entorno pi 1.7.0 con porc sobre ORC v0.1.75; su comportamiento fuera de ese harness no esta garantizado.
- La mejora en el split de test es menor (+6,7 puntos) y el intervalo de confianza incluye el cero [−0,8, +15,8], por lo que la significancia en datos no vistos es debil.
- Familias con rendimiento bajo: procedure-pad (20%) y past-session (20%), sin mejora respecto al adaptador base.
- No se documentan sesgos conocidos, riesgos de alucinacion especificos ni limitaciones de idioma.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y el adaptador previo pueden tener condiciones propias no detalladas aqui.
- El adaptador genera mas tokens y mas llamadas a herramientas por intento, lo que incrementa coste y latencia en produccion.
- No hay datos de benchmarks generales ni de cuantizacion, lo que limita la planificacion de despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/niradler/Qwen3.8-27B-pi-porc
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Adaptador previo (pi adapter): https://huggingface.co/harness-hub/Qwen3.8-27B-pi-adapted
- Repositorio del agente pi: https://github.com/earendil-works/pi
- Extension porc: https://github.com/niradler/orc/tree/master/packages/pi
- Repositorio ORC: https://github.com/niradler/orc
