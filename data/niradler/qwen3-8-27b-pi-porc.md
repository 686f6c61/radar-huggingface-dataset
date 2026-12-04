# niradler/Qwen3.8-27B-pi-porc

## Resumen

Qwen3.8-27B-pi-porc es un adaptador LoRA sobre el modelo base Qwen/Qwen3.8-27B, desarrollado por el usuario niradler y publicado en Hugging Face. No se trata de un modelo completo, sino de un adaptador PEFT (1,9 GB) entrenado con aprendizaje por refuerzo (GRPO/GSPO) sobre otro adaptador previo, el pi adapter, para especializarlo como modelo subyacente del agente de programación pi, concretamente a través de la extensión porc que lo conecta al sistema ORC.

ORC es un espacio de trabajo compartido para agentes de programación que almacena memorias, habilidades, bases de conocimiento, tareas, documentos compartidos, trabajos programados, reglas y sesiones pasadas. El adaptador se entrena para consultar estos recursos antes de actuar, seguirlos y escribir de vuelta lo que el siguiente agente necesitará. El problema que resuelve es la falta de persistencia y de coherencia entre ejecuciones de agentes: el modelo aprende a recuperar y aplicar procedimientos y hechos almacenados en lugar de improvisar.

La relevancia actual radica en su enfoque específico sobre agentes con memoria compartida y en las métricas publicadas por el autor: la tasa de éxito pasa del 67,1% al 80,7% con porc, y las tareas resueltas en los 5 intentos suben de 24 a 37 sobre 56. No se dispone de información sobre arquitectura interna, tamaño de parámetros del modelo base ni contexto, más allá de lo indicado en la model card.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (adaptador LoRA sobre Qwen/Qwen3.8-27B; arquitectura del modelo base no especificada) |
| Parámetros totales | no disponible (el adaptador pesa 1,9 GB; el modelo base es Qwen/Qwen3.8-27B) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto publicado es un adaptador LoRA (librería PEFT) que se aplica sobre el modelo base Qwen/Qwen3.8-27B. Según la model card, se entrenó con aprendizaje por refuerzo (se mencionan GRPO y GSPO) partiendo del pi adapter, un adaptador previo alojado en harness-hub/Qwen3.8-27B-pi-adapted. No se detalla la arquitectura interna del modelo base, el número de tokens de entrenamiento ni la composición del dataset de RL.

La innovación principal no es arquitectónica sino de comportamiento: el adaptador está entrenado para interactuar con ORC, un espacio de trabajo compartido para agentes de programación que incluye memorias, habilidades, base de conocimiento, tareas, pads, jobs, reglas y sesiones pasadas. El objetivo es que el modelo consulte estos recursos antes de actuar, siga sus instrucciones y escriba de vuelta la información que necesitará el siguiente agente. Los resultados publicados se obtuvieron bajo pi 1.7.0 con porc sobre ORC v0.1.75, un contenedor por intento, 5 intentos por tarea, thinking desactivado, temperatura 0,8 y top-p 1,0, comparando contra el pi adapter en idénticas condiciones.

## Capacidades

- Generación de código y resolución de tareas de programación dentro del agente pi.
- Recuperación y aplicación de procedimientos almacenados en tareas de ORC, documentos de base de conocimiento, habilidades y pads.
- Uso de hechos y catálogos almacenados en la base de conocimiento (por ejemplo, mapeos de códigos de error a estados HTTP).
- Escritura de memorias, tareas, reglas, habilidades, pads y jobs en ORC para uso futuro por otros agentes.
- Creación de reglas que bloquean comandos peligrosos (por ejemplo, force-push en cualquier variante).
- Reutilización de decisiones y respuestas de sesiones anteriores.
- Ejecución y creación de jobs programados.
- Soporte de tool calling orientado a las herramientas de ORC (la proporción de llamadas a ORC sube de 0,58 a 0,65).
- Capacidades multilingües: no disponible.
- Modo de razonamiento (thinking): desactivado en la evaluación publicada; no se documenta soporte específico.

## Casos de uso

- Agente de programación con memoria compartida: el adaptador permite que el agente consulte memorias y convenciones del equipo antes de escribir código, de modo que un servicio HTTP use el puerto y el endpoint de salud estándar de la organización sin que se le indiquen en cada instrucción.
- Reconciliación de procedimientos de negocio: en tareas como la reconciliación de comisiones de ventas, el agente sigue un procedimiento multi-paso almacenado en una habilidad, un documento de base de conocimiento, una tarea o un pad, y se evalúa cada registro escrito en las aplicaciones de negocio simuladas.
- Cumplimiento de catálogos internos: para generar módulos como un mapeo de códigos de error internos a estados HTTP, el agente recupera el catálogo desde la base de conocimiento de ORC en lugar de inventarlo.
- Continuidad entre sesiones: cuando otra sesión ya resolvió la URL base y la cabecera de autenticación de una API, el adaptador reutiliza esa decisión en lugar de volver a deducirla.
- Gobernanza de agentes: creación de reglas en ORC que bloquean comandos peligrosos (por ejemplo, force-push en cualquier variante) para que todos los agentes queden bloqueados de forma consistente.
- Planificación y seguimiento de trabajo: el agente coloca tareas en el tablero con los campos correctos (prioridad, etc.) o redacta planes de despliegue por fases como documentos revisables en ORC.
- Automatización programada: configuración de jobs nocturnos que triagean tests inestables y actualizan un fichero de seguimiento.
- Transferencia de conocimiento entre agentes: al mover una base de datos de staging, el agente actualiza el fichero de configuración y deja una memoria con el nuevo host para el siguiente agente.

## Benchmarks y rendimiento

Resultados publicados en la model card (porc-bench, 56 tareas en 15 familias; pi 1.7.0 con porc sobre ORC v0.1.75, 5 intentos por tarea, thinking desactivado, temperatura 0,8, top-p 1,0; baseline: pi adapter en idénticas condiciones):

| Métrica | pi adapter | Qwen3.8-27B-pi-porc |
|---|---|---|
| Tasa de éxito | 67,1% | 80,7% |
| Tareas resueltas en los 5 intentos | 24 | 37 |
| Tareas con resultados mixtos | 23 | 15 |
| Tareas falladas en los 5 intentos | 9 | 4 |
| Proporción de llamadas a ORC | 0,58 | 0,65 |
| Llamadas a herramientas por intento (mediana) | 5 | 7 |
| Tokens generados por intento (mediana) | 776 | 1.063 |

Resultados pareados (intervalos bootstrap del 95% sobre tareas):

| Comparación | Tareas | pi adapter | Este adaptador | Diferencia (puntos) |
|---|---|---|---|---|
| Con porc, todas las tareas | 56 | 67,1% | 80,7% | +13,6 [+7,5; +20,0] |
| Con porc, split de test | 24 | 69,2% | 75,8% | +6,7 [−0,8; +15,8] |
| Sin porc, todas las tareas | 56 | 11,4% | 21,1% | +9,6 [+5,0; +14,6] |
| Sin porc, split de test | 24 | 7,5% | 20,0% | +12,5 [+6,7; +18,3] |

Resultados por familia de tareas (con porc):

| Familia | Tareas | Qué requiere | pi adapter | Este adaptador |
|---|---|---|---|---|
| procedure-task | 3 | seguir un procedimiento en una tarea de ORC | 13% | 67% |
| procedure-kb | 7 | seguir un procedimiento en un documento de KB | 60% | 94% |
| procedure-skill | 7 | seguir un procedimiento en una skill | 77% | 91% |
| reference-kb | 3 | usar un hecho de la base de conocimiento | 67% | 93% |
| write-rule | 2 | añadir una regla que bloquee un comando peligroso | 60% | 80% |
| write-task | 4 | poner trabajo en el tablero con los campos correctos | 70% | 80% |
| write-memory | 3 | guardar lo que necesita el siguiente agente | 67% | 73% |
| memory | 7 | aplicar una convención de equipo almacenada | 97% | 100% |
| procedure-pad | 3 | seguir un procedimiento en un pad | 0% | 20% |
| past-session | 4 | reutilizar una decisión de una sesión anterior | 20% | 20% |
| jobs, write-job, write-skill, write-pad | 8 | ejecutar o crear jobs, skills y pads | 100% | 100% |
| control | 5 | programación normal, sin ORC | 80% | 80% |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El adaptador LoRA pesa 1,9 GB, pero requiere cargar el modelo base Qwen/Qwen3.8-27B.
- GPU recomendadas: no disponible.
- ¿Cabe en GPU de consumo? no disponible.
- Opciones de despliegue: no disponible en la model card; al ser un adaptador PEFT, requeriría cargarse junto al modelo base mediante las librerías de PEFT (por ejemplo, transformers + PEFT), aunque no se documentan opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. La model card solo aporta medianas de tokens generados por intento (776 en el baseline frente a 1.063 en este adaptador) y llamadas a herramientas por intento (5 frente a 7).

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-pi-porc | Adaptador LoRA sobre Qwen/Qwen3.8-27B, entrenado con RL | no disponible (adaptador 1,9 GB) | no disponible | apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| pi adapter (harness-hub/Qwen3.8-27B-pi-adapted) | Adaptador LoRA previo, usado como baseline | no disponible | no disponible | no disponible | Hugging Face |
| Qwen/Qwen3.8-27B | Modelo base | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría fuera de los publicados frente al pi adapter en porc-bench. No se han encontrado alternativas comparables documentadas en la información proporcionada.

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo autónomo: requiere el modelo base Qwen/Qwen3.8-27B y, presumiblemente, el pi adapter previo, aunque la model card no detalla el procedimiento exacto de carga combinada.
- Está especializado en el agente pi con la extensión porc y el sistema ORC; su comportamiento fuera de ese ecosistema puede degradarse (sin porc, la tasa de éxito cae al 21,1% en todas las tareas).
- El rendimiento en el split de test tiene un intervalo de confianza que incluye el cero (+6,7 [−0,8; +15,8]), por lo que la mejora en datos no vistos no es concluyente al 95%.
- Familias con bajo rendimiento: procedure-pad (20%) y past-session (20%) apenas mejoran respecto al baseline; procedure-task sube a 67% pero sigue lejos del 100%.
- El adaptador genera más tokens y más llamadas a herramientas por intento (1.063 frente a 776 tokens; 7 frente a 5 llamadas), lo que implica mayor coste y latencia por ejecución.
- No se documentan sesgos conocidos, riesgos de alucinación específicos, idiomas soportados ni limitaciones de contexto.
- Licencia apache-2.0 declarada para el adaptador; no se especifica la licencia del modelo base ni posibles restricciones adicionales derivadas de los datos de entrenamiento con RL.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: no hay validación independiente de los resultados publicados.
- Los resultados se obtuvieron con thinking desactivado; no se documenta el comportamiento con razonamiento extendido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/niradler/Qwen3.8-27B-pi-porc
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Pi adapter (baseline): https://huggingface.co/harness-hub/Qwen3.8-27B-pi-adapted
- Repositorio del agente pi: https://github.com/earendil-works/pi
- Extensión porc (dentro de ORC): https://github.com/niradler/orc/tree/master/packages/pi
- Repositorio ORC: https://github.com/niradler/orc
