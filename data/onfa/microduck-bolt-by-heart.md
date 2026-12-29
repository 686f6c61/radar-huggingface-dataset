# Onfa/microduck-bolt-by-heart

## Resumen

`Onfa/microduck-bolt-by-heart` es una política de control para robótica simbólica que resuelve la carrera de 2 metros del entorno Microduck Arena, publicado por el usuario Onfa en Hugging Face el 26 de diciembre de 2026. Se trata de un modelo derivado por fine-tuning de `cagataydev/microduck-arena-comet`, orientado a la tarea de locomoción y velocidad en un simulador de robot Microduck desarrollado por Pollen Robotics.

Su particularidad es de arquitectura de control: combina una red neuronal general entrenada con aprendizaje por refuerzo sobre arranques aleatorios con una memoria de cinco trayectorias grabadas para los cinco arranques oficiales del entorno. El archivo distingue ambos modos comparando los ángulos articulares iniciales y la última acción con las trayectorias memorizadas: si coinciden, reproduce la secuencia grabada; si no, delega en la red general. Este enfoque híbrido le permite alcanzar 0,794 s de media en los cinco arranques oficiales, frente a 0,840 s del controlador general sobre 200 arranques aleatorios.

Aunque aparece en el ecosistema de modelos de Hugging Face con etiquetas de IA, su naturaleza es muy distinta a la de un modelo de lenguaje: es una política de robótica en formato ONNX, sin capacidades de texto, razonamiento ni visión. Su relevancia actual es acotada y experimental, limitada al simulador, y su interés técnico reside en el análisis de sobreajuste a las condiciones estocásticas del entorno (retardos aleatorios de los motores redibujados cada 5 ms) mediante memorización de episodios.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible con detalle. Política neuronal para control robótico (red de última capa afinable), con capa de memoria episódica sobre cinco trayectorias |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica. Ventana de observación de 61 observaciones y 14 acciones a 50 Hz |
| Tipos de cuantizacion | No disponible. Empaquetado en ONNX |
| Idiomas soportados | No aplica (modelo de robótica, sin procesamiento de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX |

Datos adicionales de interfaz publicados: 61 observaciones, 14 acciones, frecuencia de 50 Hz, escala de acción 1,0, normalizador incluido, librería `microduck`, pipeline `robotics`.

## Arquitectura y entrenamiento

La política se construye en tres fases documentadas por el autor. Primero, el "runner general" parte de una versión posterior de `Onfa/microduck-duck-bolt` tras cuatro horas adicionales de búsqueda sobre arranques aleatorios; el autor indica que el modelo contabiliza sus pasos en los últimos decimales de la acción de cabeceo de cabeza (*head-yaw*). Segundo, para cada uno de los cinco arranques oficiales se ejecuta una búsqueda de 33 minutos en un portátil que modifica la última capa y aplica una corrección temporal con un punto cada 2 pasos (incluido el tramo de carrera previa), conservando la mejor ejecución individual. Las pasadas sucesivas registradas obtienen 0,814 s, 0,800 s, 0,799 s y, en una cuarta pasada que solo admite cambios grandes a partir del paso 50 (últimos 0,3 s), 0,794 s. Tercero, el archivo en tiempo de inferencia compara ángulos articulares iniciales y última acción con las trayectorias grabadas y decide entre reproducción memorizada y control general.

No se detallan hiperparámetros, número de tokens (no aplica) ni volumen del dataset en episodios. La innovación técnica destacable es el mecanismo de conmutación en inferencia entre política neuronal y playback episódico, así como la explotación explícita de la estocasticidad del simulador: los motores reaccionan con retardos aleatorios redibujados cada 5 ms, y una ejecución ajustada a un arranque concreto encaja con los retardos particulares de ese episodio. El autor advierte que, en una prueba anterior, una ejecución ajustada a un arranque y probada con otros retardos falló una de cada tres veces.

El entrenamiento y la verificación de la red y de las ejecuciones se realizaron con la ayuda de un agente de IA, según indica el propio autor. No se menciona uso de RLHF, DPO ni supervisión humana más allá de las comprobaciones manuales descritas.

## Capacidades

- Control de locomoción en simulación para la carrera de 2 m del Microduck Arena.
- Reproducción determinista de cinco ejecuciones memorizadas correspondientes a los cinco arranques oficiales del simulador.
- Fallback dinámico a una política general entrenada para arranques aleatorios cuando la observación no coincide con ninguna trayectoria memorizada.
- Inferencia en 50 Hz con interfaces de 61 observaciones y 14 acciones y normalizador embebido.
- Ejecución portable entre Apple silicon y x86-64 Linux: los tiempos de los cinco arranques oficiales son idénticos en ambas plataformas según el autor.
- No soporta generación de texto, razonamiento simbólico, programación, matemáticas, visión, audio ni tool calling. No dispone de modo de razonamiento ni etiquetas *think*.
- No dispone de multilingüismo: el modelo no procesa lenguaje.

## Casos de uso

- Investigación sobre sobreajuste a la estocasticidad del simulador: permite comparar cuantitativamente el rendimiento de una política general frente a trayectorias memorizadas bajo retardos aleatorios de motor, con la brecha de 0,794 s frente a 0,840 s de media como métrica de referencia.
- Evaluación de estrategias de curriculum y búsqueda en políticas de locomoción: el procedimiento descrito (modificar última capa y corrección temporal, con pasadas de distinta duración) se puede replicar como línea base para experimentos de optimización de políticas en el Microduck Arena.
- Benchmark de reproducibilidad entre plataformas: los cinco arranques oficiales registran tiempos idénticos en Apple silicon y x86-64 Linux, lo que lo convierte en una prueba útil para validar pipelines de inferencia ONNX deterministas.
- Estudio de arquitecturas híbridas política neuronal más memoria episódica en robótica de bajo coste computacional, con una interfaz de 61 observaciones y 14 acciones a 50 Hz.
- Referencia para la comunidad Microduck Arena: sirve como medida de velocidad de referencia frente a otros participantes del espacio de Pollen Robotics, y complementa a `microduck-duck-bolt` como variante generalista.
- Análisis de estrategias de aceleración en carreras cortas: el autor documenta que la cuarta pasada, al permitir cambios grandes solo en los últimos 0,3 s, encontró un "pique" anticipado sobre la línea que bajó el tiempo de 0,799 s a 0,794 s, útil para estudiar planificación de maniobras finales.

No debe emplearse en ningún caso para control de un robot físico Microduck, según la advertencia explícita del autor.

## Benchmarks y rendimiento

Resultados publicados por el autor en simulación, con Arena runner v5:

| Test | Arriba | Tiempo medio |
|---|---|---|
| Cinco arranques oficiales, memorizados | 5 de 5 | 0,794 s |
| 200 arranques aleatorios con el runner general (no usados en entrenamiento ni en selección) | 200 de 200 | 0,840 s |

No se han publicado resultados de benchmarks en la información disponible más allá de los anteriores. No hay datos de MMLU, HumanEval, GSM8K ni métricas análogas, porque no es un modelo de lenguaje. Tampoco se comparan cifras con otros participantes del Arena más allá de la mención cualitativa de que las ejecuciones publicadas por los líderes se usaron solo para comparar tiempos y estilo de carrera.

## Requisitos de hardware

- El autor declara que las búsquedas se realizaron en un portátil, lo que sugiere que el entrenamiento de la última capa y la corrección temporal caben en un equipo de consumo, aunque no se especifican GPU ni memoria utilizada.
- Inferencia ligera por diseño: interfaz de 61 observaciones y 14 acciones a 50 Hz empaquetada en ONNX. La VRAM requerida no está publicada; por el tamaño del repositorio (0,0 GB en la ficha) y la naturaleza del modelo, se espera ejecución en CPU sin GPU dedicada, aunque no hay cifra oficial.
- No se publican GPU recomendadas ni mínimas (A100, H100, RTX 4090 u otras) porque no son necesarias para este tipo de política.
- Compatibilidad verificada de resultados en Apple silicon y x86-64 Linux para los cinco arranques oficiales.
- Opciones de despliegue: ejecución vía ONNX con la librería `microduck` y el simulador del Microduck Arena. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: el bucle de control opera a 50 Hz (20 ms por paso); no se han publicado medidas de latencia adicionales.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `Onfa/microduck-bolt-by-heart` | Política híbrida (neuronas + memoria episódica) | No disponible | No aplica | 0,794 s en 5 arranques memorizados; 0,840 s en 200 arranques aleatorios | Apache-2.0 | Hugging Face, ONNX |
| `Onfa/microduck-duck-bolt` | Política neuronal general de arranque | No disponible | No aplica | No disponible en esta ficha | No disponible | Hugging Face |
| `cagataydev/microduck-arena-comet` | Modelo base de robótica en el Microduck Arena | No disponible | No aplica | No disponible | No disponible | Hugging Face |

El modelo comparado más directo es `Onfa/microduck-duck-bolt`, que el propio autor recomienda si se busca un corredor general reactivo a cualquier arranque y sin memorización. El modelo base `cagataydev/microduck-arena-comet` es el origen declarado en los metadatos de Hugging Face (`base_model`), y `microduck-bolt-by-heart` se describe como fine-tuning del mismo. No se dispone de datos suficientes para comparar parámetros, velocidad ni licencia de las dos alternativas.

## Limitaciones y advertencias

- Solo simulación. El autor advierte explícitamente: "nunca probado en un robot real", y desaconseja cargarlo en un Microduck físico. Las ejecuciones memorizadas encajan con los cinco arranques del simulador hasta el nivel de los retardos aleatorios de motor; en un entorno físico no son válidas.
- Sesgo de sobreajuste al simulador y a los arranques: la política memorizada solo cubre las cinco configuraciones iniciales oficiales. Con otros arranques recae en un controlador general con tiempos superiores.
- Fragilidad ante cambios de estocasticidad: el autor documenta que una ejecución ajustada a un arranque, probada con otros retardos, falló una de cada tres veces. Cualquier variación de los retardos del motor o del ruido del entorno puede invalidar la ventaja memorizada.
- Comportamiento de control poco flexible: siempre acelera a fondo, una acción de comando cero no lo detiene, y se lanza sobre la línea y cae.
- Dependencia de un entorno de ejecución específico: el modelo espera 61 observaciones y 14 acciones a 50 Hz con la escala y normalizador indicados; cualquier desajuste en la interfaz invalida el control.
- No dispone de capacidades de lenguaje, razonamiento ni percepción visual, por lo que no debe seleccionarse esperando funcionalidades de un LLM.
- Licencia Apache-2.0 permite uso comercial, pero el propio modelo invalida el uso físico y, además, el `NOTICE` del autor reconoce créditos a cagataydev y a Pollen Robotics, cuyos términos deben revisarse.
- Riesgo de alucinación: no es aplicable en el sentido de ocultación lingüística, pero sí en el control: la política puede generar acciones plausibles en estados no previstos sin garantía de seguridad.
- Proceso de desarrollo asistido por un agente de IA según el autor, y volumen bajo de adaptación documental (ficha con 0 likes y 43 descargas en el momento de la consulta), lo que limita la validación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Onfa/microduck-bolt-by-heart
- Modelo base `cagataydev/microduck-arena-comet`: https://huggingface.co/cagataydev/microduck-arena-comet
- Modelo alternativo `Onfa/microduck-duck-bolt`: https://huggingface.co/Onfa/microduck-duck-bolt
- Espacio Microduck Arena (Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Repositorio y documentación local: `LICENSE` y `NOTICE` dentro del repositorio del modelo
- No se han publicado papers académicos, blogs, repositorios adicionales ni demos en la información disponible.
