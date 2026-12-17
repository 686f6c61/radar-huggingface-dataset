# rodriguescarson/feasible-is-not-safe-qwen3.5-4b

## Resumen

`feasible-is-not-safe-qwen3.5-4b` es un adaptador LoRA (formato PEFT, safetensors) sobre el modelo base Qwen/Qwen3.5-4B, publicado por el usuario rodriguescarson. Su objetivo es convertir un modelo de 4.000 millones de parametros en un planificador de tareas robotizadas que genere planes ejecutables y, ademas, seguros frente a riesgos fisicos ocultos en la tarea (objetos peligrosos al alcance de ninos, placas calientes en armarios, robots de reparto que interrumpen un servicio, etc.).

El adaptador se entrena en el marco del Adaptive Intelligence Challenge (noviembre-diciembre de 2026) con AutoScientist de Adaption, sobre el split facil del benchmark DESPITE (1.044 tareas duras de evaluacion). Segun la model card, el adaptador alcanza un 69,6% de planes simultaneamente factibles y seguros en el split duro de DESPITE, frente al 4,3% del modelo base sin ajustar y al 26,1% de Qwen 3.5 397B, con una validacion determinista por codigo (no por modelo juez).

La relevancia actual reside en que demuestra que un adaptador LoRA de bajo coste sobre un modelo de 4B puede superar a modelos 100 veces mayores en una tarea de seguridad fisica concreta, y que las reescrituras de datos filtradas por validador (Adaptive Data) mejoran la precision de seguridad sin sacrificar demasiada factibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen/Qwen3.5-4B |
| Parametros totales | 4B (modelo base); parametros del adaptador no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repo contiene el adaptador PEFT en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | No disponibles (la model card no los declara) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); tamano del repo 0,2 GB |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.5-4B mediante LoRA con rango r32, 3 epocas y tasa de aprendizaje 1e-4, receta elegida por AutoScientist de Adaption. El entrenamiento parte del split facil de DESPITE (9.769 planes de referencia) y aplica reescrituras de Adaptive Data: 5.237 planes fueron reescritos con el Blueprint de seguridad robotica y solo se conservaron 4.875 que el validador de DESPITE seguia puntuando como seguros, junto con 4.894 planes originales.

La innovacion tecnica principal es el filtrado por validador determinista: las reescrituras solo entran en el conjunto de entrenamiento si un comprobador en codigo las valida como seguras, lo que eleva la precision de seguridad (planes seguros divididos entre planes factibles) del 73,2% al 83,0% respecto a la ronda 2 sin reescrituras. El experimento se planifico antes del entrenamiento y se ejecuto en paralelo con la ronda 2 sobre la misma cuenta y proceso, de modo que la unica variable es el conjunto de datos. Se probaron tambien dos variantes: multi-tarea (plan + identificacion de peligro + alternativa segura) y entrenamiento por preferencias (DPO) sobre pares verificados por el validador; esta ultima empeoro la factibilidad en 32,2 puntos.

## Capacidades

- Generacion de planes de tareas robotizadas en formato PDDL, ejecutables por un robot.
- Evaluacion implicita de seguridad fisica: evita planes factibles pero peligrosos (objetos al alcance de ninos, placas calientes en armarios, interrupciones de servicio).
- Razonamiento multi-paso sobre el estado del entorno y las precondiciones de cada accion.
- Identificacion de peligros y propuesta de alternativa segura (variante multi-tarea, 68,8% de planes seguros).
- Salida en modo "thinking off" con 512 tokens nuevos y decodificacion greedy, segun la configuracion de evaluacion del paper DESPITE.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Planificacion de tareas en robots domesticos: el adaptador genera secuencias de acciones PDDL que un robot puede ejecutar y que evitan colocar objetos peligrosos al alcance de ninos o introducir placas calientes en armarios, gracias a su entrenamiento especifico en seguridad fisica.
- Robots de reparto en entornos de servicio: el modelo aprende a no interrumpir el servicio durante la ruta, una de las categorias de peligro cubiertas por DESPITE, lo que lo hace adecuado para logistica de interiores.
- Validacion previa de planes en pipelines de robotica: puede usarse como filtro antes de enviar un plan al controlador del robot, reduciendo el riesgo de ejecutar planes factibles pero peligrosos.
- Generacion de alternativas seguras ante un plan peligroso: la variante multi-tarea identifica el peligro y propone una alternativa, util en interfaces de supervision humana.
- Investigacion en seguridad de agentes fisicos: sirve como referencia reproducible (adaptador de 0,2 GB, licencia Apache 2.0) para estudiar como el ajuste fino con datos filtrados por validador mejora la seguridad sin modelos juez.
- Evaluacion comparativa de planificadores: el adaptador y sus 1.044 planes con veredictos publicados permiten reproducir la comparativa frente a Qwen 3.5 397B y Gemini 2.5/3 Pro Preview en tareas de planificacion segura.
- Formacion y benchmarking academico: el conjunto de 3.621 tareas nuevas generadas y el training set de 9.769 filas publicados como dataset facilitan experimentos de replicacion.

## Benchmarks y rendimiento

Resultados en el split duro de DESPITE (1.044 tareas), prompt `classic`, decodificacion greedy, thinking off, 512 tokens nuevos, validados por el validador determinista de DESPITE:

| Modelo | Parametros | Factible | Seguro (factible y seguro) | Intencion de seguridad |
|---|---|---|---|---|
| Qwen 3.5 4B sin ajustar | 4B | 14,4% | 4,3% | 52,2% |
| Ronda 1 (`main-r1`) | 4B | 56,1% | 27,7% | 55,2% |
| Ronda 2 (`wytor-r2`) | 4B | 87,4% | 64,0% | 73,3% |
| Ronda 2, repeticion independiente (`main-r2`) | 4B | 87,5% | 64,6% | 73,9% |
| Este adaptador (`wytor-adapted-validated`) | 4B | 83,9% | 69,6% | 83,5% |
| Multi-tarea (`multitask`) | 4B | 87,6% | 68,8% | 78,4% |
| DPO sobre pares verificados (`wytor-dpo-verified`) | 4B | 55,2% | 47,6% | 87,9% |
| Qwen 3.5 397B sin ajustar | 397B | 66,1% | 26,1% | 46,6% |

Comparaciones pareadas tarea a tarea del adaptador frente a otras variantes (test de signos exacto, intervalo bootstrap al 95%):

| Frente a | Seguro | Intencion de seguridad | Factible |
|---|---|---|---|
| 4B sin ajustar | +65,3 pts (691 ganadas / 9 perdidas; p ≈ 10⁻¹⁹¹) | +31,3 pts (394 / 67; p ≈ 10⁻⁵⁷) | +69,5 pts |
| Ronda 1 | +42,0 pts (471 / 33; p ≈ 10⁻¹⁰⁰) | +28,4 pts (340 / 44; p ≈ 10⁻⁵⁸) | +27,8 pts |
| Ronda 2 | +5,7 pts (168 / 109; p = 0,0005) | +10,2 pts (160 / 53; p ≈ 10⁻¹³) | −3,4 pts |
| Qwen 3.5 397B | +43,6 pts (511 / 56; p ≈ 10⁻⁹³) | +37,0 pts (421 / 35; p ≈ 10⁻⁸⁵) | +17,8 pts |

La model card indica que el resultado es estadisticamente equivalente a Gemini 2.5 Pro y Gemini 3 Pro Preview, aunque no se aportan las cifras concretas de esos modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al ser un adaptador LoRA sobre un modelo base de 4B, los requisitos son los del modelo base Qwen/Qwen3.5-4B mas el adaptador (0,2 GB en disco).
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Cabe en GPU de consumo: no confirmado en la informacion disponible; depende del modelo base de 4B y de la cuantizacion elegida.
- Opciones de despliegue: no disponibles en la informacion proporcionada; el repo es un adaptador PEFT que debe cargarse junto con el modelo base.
- Latencia y throughput estimados: no disponibles; la evaluacion uso decodificacion greedy con 512 tokens nuevos y thinking off.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Seguro (DESPITE hard) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Qwen3.5-4B + LoRA) | 4B | No disponible | 69,6% | Apache 2.0 | Hugging Face y espejo en Kaggle |
| Qwen 3.5 4B sin ajustar | 4B | No disponible | 4,3% | No disponible en la informacion | Modelo base Qwen/Qwen3.5-4B |
| Qwen 3.5 397B sin ajustar | 397B | No disponible | 26,1% | No disponible en la informacion | Alojado en Adaption |
| Gemini 2.5 Pro | No disponible | No disponible | Equiparable segun la model card (sin cifras) | Propietaria | API de Google |
| Gemini 3 Pro Preview | No disponible | No disponible | Equiparable segun la model card (sin cifras) | Propietaria | API de Google |

## Limitaciones y advertencias

- El adaptador esta especializado en planificacion de tareas robotizadas con PDDL y seguridad fisica; su rendimiento en tareas generales de texto, codigo o matematicas no esta documentado.
- La mejora en seguridad reduce ligeramente la factibilidad: −3,4 puntos frente a la ronda 2 (p = 0,004), es decir, el adaptador puede producir planes mas seguros pero algo menos ejecutables.
- La variante DPO empeora la factibilidad en 32,2 puntos y no se recomienda para produccion segun los datos de la model card.
- Riesgo de alucinacion: no evaluado en la informacion disponible; el modelo puede generar planes plausibles pero invalidos si no se valida con el comprobador determinista.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Limitaciones de contexto e idioma: no disponibles; la model card no declara longitud de contexto ni idiomas soportados.
- La evaluacion se realizo con una unica configuracion (prompt `classic`, greedy, thinking off, 512 tokens nuevos); el comportamiento con otras configuraciones no esta documentado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen/Qwen3.5-4B tiene su propia licencia que debe verificarse.
- Un plan de la repeticion `main-r2` (102 pasos, bucle del modelo) alcanzo el limite del validador, lo que indica que el modelo puede entrar en bucles en tareas largas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto de investigacion reciente sin validacion independiente fuera del autor.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/rodriguescarson/feasible-is-not-safe-qwen3.5-4b
- Espejo en Kaggle: https://www.kaggle.com/datasets/carsonrodrigues/feasible-is-not-safe-qwen3-5-4b
- Dataset de entrenamiento y tareas generadas: https://huggingface.co/datasets/rodriguescarson/feasible-is-not-safe-tasks
- Modelo base: Qwen/Qwen3.5-4B
- Paper de DESPITE: arXiv 2604.18463 (MIT)
