# ThakiCloud/Thaki-Paxis-Planner-27B-SFT-v0.1

## Resumen

Thaki-Paxis-Planner-27B-SFT-v0.1 es un adaptador LoRA de rango 32 entrenado por ThakiCloud sobre el modelo base Qwen/Qwen3.8-27B. Forma parte de un agente de codigo con soporte de tool calling disenado para corregir bugs en repositorios de codigo, y representa el rol concreto de Planner dentro de una arquitectura de cuatro roles (Planner, Executor, Verifier y Recovery). El adaptador se ha entrenado exclusivamente con supervisión (SFT), sin refuerzo ni evaluacion a nivel de rol.

El modelo resuelve un problema acotado: predecir los turnos de planificacion de una trayectoria de reparacion de bugs, es decir, las fases previas a la primera edicion de fichero (lectura del repositorio, formulacion del plan y primeras comprobaciones). Su relevancia actual es limitada y experimental: el autor declara explicitamente que no se ha medido si el adaptador mejora el desempeno del rol frente al modelo base ni si un agente que lo usa resuelve mas tareas. Lo unico verificado es una reduccion de la perdida de validacion del 11,1 % (de 0,323 a 0,287) sobre 29 filas retenidas de 10 tareas.

El adaptador hereda la arquitectura hibrida del modelo base Qwen3.8-27B, con proyecciones Mamba entre las capas lineales sobre las que se aplica el LoRA (496 modulos). El repositorio ocupa 1,9 GB y se distribuye bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 32, alpha 64, dropout 0,05) sobre Qwen3.8-27B, arquitectura hibrida con proyecciones Mamba |
| Parametros totales | No disponible (adaptador LoRA; el modelo base no declara cifra en la informacion proporcionada) |
| Parametros activos | No disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el autor menciona servicio NVFP4 no evaluado) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors y peft-causal-lm/), compatible con PEFT y vLLM |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.8-27B en BF16 mediante LoRA en todas las capas lineales, incluidas las proyecciones Mamba de la arquitectura hibrida, con 496 modulos afectados, rango 32, alpha 64, dropout 0,05 y tasa de aprendizaje 1e-4. El entrenamiento consistio en 3 epocas tomando la mejor perdida de validacion (epoca 1). La perdida se calcula unicamente sobre los turnos del Planner: los turnos anteriores a la primera edicion de fichero (lectura del repositorio, formacion del plan y primeras comprobaciones). El resto de turnos de la misma conversacion se usan como contexto sin perdida. La asignacion de turnos a roles es basada en reglas, no anotada manualmente.

Los datos de entrenamiento son 479 trayectorias exitosas de reparacion de bugs generadas por harness-hub/Qwen3.8-27B-super-adapter (Apache-2.0) sobre tareas de mutacion construidas a partir de librerias Python con licencias permisivas (MIT, BSD, Apache-2.0). No se usaron datos propietarios ni de clientes. Los cuatro roles del agente (Planner, Executor, Verifier, Recovery) se entrenan a partir de las mismas trayectorias, por lo que sus datos se solapan y los adaptadores no son especialistas independientes. La validacion se midio sobre 29 filas retenidas de 10 tareas, con una media por fila de 0,128 a 0,109 y un intervalo del 95 % para la media del adaptador de [0,049, 0,186], remuestreado por tarea.

## Capacidades

- Generacion de texto orientada a la planificacion de tareas de reparacion de bugs en Python: lectura del repositorio, formulacion de un plan y ejecucion de las primeras comprobaciones.
- Soporte de tool calling: el adaptador esta etiquetado como agent y tool-calling y se integra en flujos de agente con llamadas a herramientas.
- Razonamiento multi-paso: forma parte de un agente de cuatro roles que encadena planificacion, ejecucion, verificacion y recuperacion.
- Integracion con vLLM y PEFT: se sirve mediante script de despliegue incluido en serve/ y cliente de ejemplo.
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio, thinking mode): no disponible.
- Razonamiento general, matematicas y generacion de codigo fuera del contexto de reparacion: no se declaran ni se evaluan.

## Casos de uso

- Planificacion de reparacion de bugs en repositorios Python: el adaptador genera el plan de accion (que ficheros leer, que comprobaciones ejecutar) antes de la primera edicion, que es exactamente el tramo sobre el que se entreno.
- Orquestacion de agentes de codigo con multiples roles: se puede desplegar como el rol Planner de un agente compuesto junto a los adaptadores Executor, Verifier y Recovery, siempre que se acepte que su desempeno no esta medido.
- Prototipado de pipelines de tool calling en vLLM: el repositorio incluye serve/serve_vllm.sh y serve/example_client.py, lo que permite levantar el adaptador y probar el bucle de llamadas a herramientas.
- Investigacion sobre SFT de roles en agentes: sirve como punto de partida reproducible (479 trayectorias, perdida de validacion de 0,323 a 0,287) para comparar estrategias de entrenamiento por rol.
- Evaluacion de infraestructura de despliegue: util para validar la carga correcta del adaptador en vLLM y PEFT, dado que el autor advierte que con un layout de claves incorrecto vLLM omite el adaptador silenciosamente.
- Generacion de datos sinteticos de planificacion: puede emplearse para producir borradores de planes sobre tareas de mutacion en librerias permisivas, con revision humana posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento es la perdida de validacion (log-verosimilitud negativa de los turnos del rol):

| Metrica | Modelo base | Adaptador | Variacion |
|---|---|---|---|
| Perdida de validacion (media global) | 0,323 | 0,287 | -11,1 % |
| Perdida de validacion (media por fila) | 0,128 | 0,109 | -14,8 % |

El autor indica expresamente que estos valores no constituyen una puntuacion de desempeno y que no se ha medido si el adaptador ejecuta mejor el rol Planner ni si un agente que lo usa resuelve mas tareas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma especifica para el adaptador; el modelo base Qwen3.8-27B en BF16 requiere aproximadamente 54 GB de VRAM solo para pesos, mas cache KV y overhead.
- GPU recomendadas: A100 80 GB o H100 80 GB para servir el modelo base en BF16 con el adaptador; no se documentan configuraciones con cuantizacion.
- GPU de consumo: el modelo base de 27B en BF16 no cabe en GPU de consumo de 24 GB; se requeriria cuantizacion, que el autor no ha evaluado (NVFP4 marcado como no evaluado).
- Opciones de despliegue: vLLM (soportado explicitamente, con script en serve/) y PEFT con AutoModelForCausalLM (variante peft-causal-lm/). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor advierte que con LoRA sobre esta arquitectura hibrida en vLLM se han observado salidas bajo peticiones concurrentes distintas de las secuenciales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Estado |
|---|---|---|---|---|---|
| Thaki-Paxis-Planner-27B-SFT-v0.1 | Adaptador LoRA sobre 27B | No disponible | Planificacion de agente de reparacion de bugs (SFT) | Apache-2.0 | Experimental, sin evaluacion de rol |
| Qwen/Qwen3.8-27B (base) | 27B (no confirmado en la informacion) | No disponible | Modelo generalista | Apache-2.0 | Disponible |
| harness-hub/Qwen3.8-27B-super-adapter | Adaptador sobre 27B | No disponible | Agente general (profesor de las trayectorias) | Apache-2.0 | Disponible |

No se dispone de datos de rendimiento comparables entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El autor declara que no se ha medido si el adaptador ejecuta mejor el rol Planner que el modelo base ni si un agente que lo usa resuelve mas tareas; la perdida de validacion no es una puntuacion de desempeno.
- Entrenado exclusivamente con trayectorias de reparacion de bugs en Python; no se declara nada para otros lenguajes, tareas de horizonte largo, calidad de chat ni seguridad.
- El profesor (HF Super) se entreno con conjuntos de tareas de agente publicos, lo que puede introducir sesgos de distribucion en los datos.
- Los cuatro roles comparten trayectorias de entrenamiento, por lo que los adaptadores no son especialistas independientes y sus datos se solapan.
- Riesgo de alucinacion y sesgos: no documentados por el autor; al ser un modelo experimental sin evaluacion de rol, no hay garantias.
- La validacion se apoya en solo 29 filas retenidas de 10 tareas, con un intervalo amplio ([0,049, 0,186]), por lo que la evidencia estadistica es debil.
- Con un layout de claves incorrecto, vLLM omite el adaptador silenciosamente y se ejecuta el modelo base sin aviso.
- Se han observado salidas divergentes entre peticiones concurrentes y secuenciales con LoRA sobre esta arquitectura hibrida en vLLM.
- El servicio con cuantizacion NVFP4 no se ha evaluado.
- Licencia Apache-2.0: permite uso comercial, pero el autor no ofrece garantias de calidad ni de seguridad para produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThakiCloud/Thaki-Paxis-Planner-27B-SFT-v0.1
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Adaptador profesor: https://huggingface.co/harness-hub/Qwen3.8-27B-super-adapter
