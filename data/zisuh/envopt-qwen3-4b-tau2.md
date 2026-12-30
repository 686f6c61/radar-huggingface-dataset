# zisuh/EnvOpt-Qwen3-4B-Tau2

## Resumen

EnvOpt-Qwen3-4B-Tau2 es un ajuste fino del modelo Qwen3-4B-Instruct-2507 desarrollado por el usuario de Hugging Face zisuh. El modelo se ha entrenado mediante refuerzo (reinforcement learning) aplicando el método EnvOpt, un procedimiento iterativo que evoluciona los entornos de entrenamiento del agente: en cada iteracion se analizan las trayectorias del modelo sobre un conjunto de desarrollo, se planifican las capacidades a mejorar, se construyen entornos y tareas ejecutables, se entrena con RL y se evalua el nuevo checkpoint. En esta ejecucion se generaron 67 versiones de entorno y 765 tareas de entrenamiento a lo largo de diez iteraciones.

El objetivo concreto es mejorar el comportamiento agente y el uso de herramientas en el benchmark tau2-bench, que cubre los dominios de aerolineas (airline), comercio minorista (retail) y telecomunicaciones (telecom). El checkpoint publicado corresponde a la iteracion 10 y alcanza una puntuacion media de 59,47 en el conjunto de test (139 tareas), frente a los 38,37 puntos de partida del modelo base en el conjunto de desarrollo.

Con 4.022.468.096 parametros y una arquitectura derivada de Qwen3, el modelo es relevante porque demuestra que un ajuste fino con RL guiado por entornos puede mejorar sustancialmente las habilidades de agente en un modelo de 4B, un tamano desplegable en GPU de consumo. La licencia Apache 2.0 facilita su uso comercial y su integracion en pipelines existentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen3 (modelo base Qwen3-4B-Instruct-2507); detalles internos (capas, atencion, etc.) no disponibles |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponibles (el repo esta en safetensors; no se documentan cuantizaciones GGUF ni similares) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B-Instruct-2507 y se ajusta con el metodo EnvOpt, descrito por el autor como un proceso que "evoluciona los entornos de entrenamiento del agente". Cada iteracion consta de cuatro fases: analisis de las trayectorias del modelo sobre un conjunto de desarrollo, planificacion de las capacidades a atacar, construccion de entornos y tareas ejecutables, y entrenamiento con reinforcement learning sobre esas tareas seguido de evaluacion en el conjunto de desarrollo. El checkpoint publicado es el resultado de la decima y ultima iteracion.

Durante las diez iteraciones se construyeron 67 versiones de entorno y 765 tareas de entrenamiento. La curva de desarrollo muestra una mejora progresiva desde 38,37 (iteracion 0) hasta 56,35 (iteracion 10), con altibajos intermedios (por ejemplo, 37,41 en la iteracion 5 y 53,48 en las iteraciones 7 y 9). El conjunto de desarrollo consta de 139 tareas de los dominios airline, retail y telecom, evaluadas tres veces por checkpoint. La evaluacion se realiza con temperatura 0 para el agente, un maximo de 200 pasos por tarea, una prueba por repeticion y un simulador de usuario basado en gpt-6.1-terra a temperatura 0. El repositorio incluye tambien los checkpoints intermedios de las iteraciones 1 a 9 en checkpoints/iter_01 a checkpoints/iter_09.

## Capacidades

- Generacion de texto conversacional orientada a tareas de agente multi-turno.
- Uso de herramientas (tool calling) y ejecucion de acciones dentro de entornos simulados.
- Razonamiento multi-paso con un limite de hasta 200 pasos por tarea en la evaluacion.
- Comportamiento de agente en dominios especificos: reservas de aerolineas, operaciones de comercio minorista y gestion de telecomunicaciones.
- Aprendizaje por refuerzo aplicado a la mejora de politicas de agente (no es una capacidad de inferencia, pero define el perfil del modelo).
- Capacidades multilingues: no disponibles segun la informacion del repositorio.
- Capacidades de vision o audio: no disponibles; el pipeline es text-generation.

## Casos de uso

- Atencion al cliente en telecomunicaciones: el modelo puede gestionar conversaciones multi-turno para resolver incidencias (cambios de plan, facturacion, soporte tecnico) dentro de un entorno simulado, apoyandose en su entrenamiento especifico en el dominio telecom de tau2-bench.
- Gestion de reservas de aerolineas: como agente que consulta disponibilidad, modifica billetes y gestiona cancelaciones mediante tool calling, gracias a su ajuste en el dominio airline.
- Soporte postventa en comercio minorista: tramitacion de devoluciones, cambios y consultas de pedidos en conversaciones con el usuario, donde el modelo muestra su mejor rendimiento (73,68 de media en retail).
- Prototipado de agentes con RL: el repositorio incluye los entornos, tareas y logs completos de las diez iteraciones, lo que permite reutilizar EnvOpt como metodologia para entrenar agentes propios.
- Evaluacion comparativa de agentes: el checkpoint puede servir como referencia de partida para medir mejoras en tau2-bench o en benchmarks similares de uso de herramientas.
- Despliegue en infraestructura modesta: con 4B parametros, el modelo es candidato para servir como agente en entornos con GPU de consumo o en la nube con coste reducido, siempre que se valide su comportamiento fuera de los dominios entrenados.
- Investigacion en evolucion de entornos: los logs de experimentos (analisis de desarrollo, planes, codigo de entornos, auditorias de entrenamiento) permiten estudiar como la construccion automatica de entornos afecta al rendimiento del agente.

## Benchmarks y rendimiento

Resultados en el conjunto de test de tau2-bench (139 tareas, tres repeticiones):

| Dominio | Tareas | Media | Repeticion 1 | Repeticion 2 | Repeticion 3 |
|---|---|---|---|---|---|
| Overall | 139 | 59,47 | 58,27 | 56,83 | 63,31 |
| Airline | 25 | 40,00 | 40,00 | 36,00 | 44,00 |
| Retail | 57 | 73,68 | 70,18 | 71,93 | 78,95 |
| Telecom | 57 | 53,80 | 54,39 | 50,88 | 56,14 |

Curva de desarrollo por iteracion:

| Iteracion | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Dev (%) | 38,37 | 39,81 | 45,32 | 43,65 | 42,69 | 37,41 | 44,36 | 53,48 | 52,28 | 53,48 | 56,35 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia orientativa para un modelo de 4B en precision completa se situaria en torno a 8-10 GB, y en cuantizaciones de 8 o 4 bits por debajo de 5 GB, pero estos valores no estan confirmados por el autor.
- GPU recomendadas: no disponibles. Por tamano, el modelo deberia caber en GPU de consumo como RTX 3090, RTX 4090 o RTX 5090 en precision reducida, y en A100/H100 para precision completa o mayor concurrencia.
- Cabe en GPU de consumo: probablemente si en cuantizacion, aunque el repositorio no publica versiones GGUF ni cuantizadas; seria necesario generar la cuantizacion a partir de los safetensors.
- Opciones de despliegue: compatible con transformers y text-generation-inference segun los tags del repositorio; tambien podria servirse con vLLM o llama.cpp tras conversion a GGUF, aunque no esta documentado.
- Latencia y throughput estimados: no disponibles.
- Tamano del repositorio: 80,5 GB, lo que sugiere que incluye checkpoints intermedios y logs de experimentos ademas de los pesos del checkpoint final.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento tau2-bench | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EnvOpt-Qwen3-4B-Tau2 | 4,02B | No disponible | 59,47 (test, media de 3 repeticiones) | Apache 2.0 | Hugging Face |
| Qwen3-4B-Instruct-2507 (modelo base) | 4,02B | No disponible | No disponible en tau2-bench en la info; 38,37 en el conjunto de desarrollo como punto de partida | Apache 2.0 | Hugging Face |
| Alternativas de 4B para agentes | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de comparativas con otros modelos ajustados para tau2-bench en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado en los dominios de tau2-bench (airline, retail, telecom); su rendimiento fuera de esos escenarios no esta evaluado.
- El rendimiento en airline es notablemente inferior al de retail (40,00 frente a 73,68), lo que indica debilidad en ese dominio.
- La desviacion entre repeticiones es apreciable (en overall, de 56,83 a 63,31), por lo que la evaluacion con una sola ejecucion puede ser poco fiable.
- Riesgo de alucinacion en acciones sobre herramientas y en la interpretacion de politicas del entorno, habitual en modelos de 4B.
- No se documentan los idiomas soportados; es probable que el rendimiento caiga fuera del ingles, pero no hay datos.
- La licencia Apache 2.0 permite uso comercial sin restricciones relevantes, pero el usuario debe asumir la responsabilidad de validar el comportamiento en produccion.
- El modelo se ha entrenado contra un simulador de usuario concreto (gpt-6.1-terra) y con temperatura 0; el comportamiento con usuarios reales o temperaturas mayores no esta caracterizado.
- El repositorio ocupa 80,5 GB por los checkpoints y logs intermedios; no se publican cuantizaciones que reduzcan el coste de despliegue.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/zisuh/EnvOpt-Qwen3-4B-Tau2
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Paper o documentacion de EnvOpt: no disponible
- Demo o espacio interactivo: no disponible
- Logs de experimentos: carpeta experiment_logs dentro del repositorio (descripcion en experiment_logs/readme.md)
- Checkpoints intermedios: carpeta checkpoints/iter_01 a checkpoints/iter_09 dentro del repositorio
