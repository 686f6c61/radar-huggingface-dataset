# ThakiCloud/Thaki-Paxis-Stop-27B-SFT-v0.1

## Resumen

Thaki-Paxis-Stop-27B-SFT-v0.1 es un adaptador LoRA de rango 32 entrenado por ThakiCloud sobre el modelo base Qwen/Qwen3.8-27B. Se trata del adaptador correspondiente al rol "Stop" dentro de un agente de codigo orientado a la reparacion de bugs en repositorios: su funcion es decidir cuando una tarea se considera terminada mediante una llamada a la herramienta `claim`. El adaptador se ha entrenado exclusivamente con supervised fine-tuning (SFT), sin reinforcement learning ni evaluacion a nivel de rol.

El modelo es experimental y su propia model card es explicita sobre el alcance de la evidencia: la unica metrica verificada es la perdida de validacion sobre los turnos del rol Stop, que baja de 0.420 a 0.305 (-27,3%) respecto al modelo base. No se ha medido si el adaptador desempena mejor el rol que el modelo base, ni si un agente que lo utiliza resuelve mas tareas. Ademas, todas las trayectorias de entrenamiento terminaron en exito verificado, por lo que el adaptador no ha visto ejemplos de decisiones correctas de seguir trabajando o de abandonar.

Es relevante ahora como pieza de un sistema multi-rol (Planner, Executor, Verifier y Stop) que comparte trayectorias de entrenamiento, y como ejemplo de publicacion honesta de resultados preliminares. No debe considerarse un especialista acabado ni usarse como evidencia de que un agente se detiene en el momento adecuado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 32, alpha 64, dropout 0.05) sobre modelo base hibrido Qwen3.8-27B; claves de adaptador sobre todas las capas lineales (496 modulos, incluidas proyecciones Mamba) |
| Parametros totales | No disponible (depende del modelo base Qwen3.8-27B; el repositorio del adaptador ocupa 1,9 GB) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; el servicio con NVFP4 no ha sido evaluado |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`adapter_model.safetensors`); variante `peft-causal-lm/` con claves renombradas para `AutoModelForCausalLM` + PEFT |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 con alpha 64 y dropout 0.05 aplicado sobre todas las capas lineales del modelo base Qwen3.8-27B en BF16, incluidas las proyecciones del componente Mamba de la arquitectura hibrida. El entrenamiento uso un learning rate de 1e-4 durante 3 epocas, conservando el checkpoint con mejor perdida de validacion (epoca 1, ya que la epoca 3 fue peor que el modelo base). La perdida se calcula unicamente sobre los turnos Stop, es decir, el turno que invoca `claim` y declara la tarea finalizada; el resto de turnos de la conversacion actua como contexto sin perdida. La asignacion de turnos a roles es basada en reglas, no etiquetada manualmente.

Los datos de entrenamiento son 479 trayectorias exitosas de reparacion de bugs generadas por harness-hub/Qwen3.8-27B-super-adapter (Apache-2.0) sobre tareas de mutacion construidas a partir de librerias Python con licencias permisivas (MIT, BSD, Apache-2.0), sin datos propietarios ni de clientes. La validacion se realizo sobre 29 filas reservadas de 10 tareas (media por fila 0.366 → 0.238; intervalo del 95% de la media por fila del adaptador [0.160, 0.340], remuestreado por tarea). El rol Stop se entrena sobre los turnos `claim` de las mismas trayectorias que Planner, Executor y Verifier, y sus turnos solapan con el claim final del Verifier, por lo que no es un especialista independiente.

## Capacidades

- Generacion de texto orientada a la decision de finalizacion de tareas en un agente de codigo.
- Emision de la llamada a la herramienta `claim` para declarar una tarea como terminada.
- Integracion en un pipeline de agente multi-rol junto con los adaptadores Planner, Executor y Verifier.
- Soporte de tool calling en el contexto del agente de reparacion de bugs.
- Despliegue en vLLM con `Qwen3_5ForConditionalGeneration` y en PEFT con `AutoModelForCausalLM`.
- Capacidades multilingues: no disponible.
- Capacidades de vision, audio o modo de razonamiento explicito: no disponible.

## Casos de uso

- Agente de reparacion de bugs en Python: el adaptador se usaria como rol Stop en un pipeline donde Planner, Executor y Verifier proponen y validan cambios, y Stop decide cuando invocar `claim` para cerrar la tarea. Es adecuado porque se entreno especificamente sobre turnos de finalizacion de trayectorias exitosas.
- Investigacion sobre deteccion de finalizacion prematura: sirve como punto de partida para estudiar el fallo de "falsa finalizacion" (declarar terminada una tarea que no lo esta), dado que la model card advierte de ese riesgo.
- Experimentacion con LoRA sobre arquitecturas hibridas en vLLM: el repositorio incluye script de servicio y cliente de ejemplo, util para validar el despliegue de adaptadores sobre Qwen3.8-27B.
- Evaluacion de sistemas multi-rol: permite montar un agente completo con los adaptadores Planner, Executor, Verifier y Stop y comparar el comportamiento del rol Stop frente al modelo base.
- Prototipado de agentes de CI/CD para reparacion automatica: en un entorno controlado, el rol Stop podria integrarse en un pipeline que cierra issues tras la verificacion de un parche, siempre con supervision humana.
- Benchmarking de perdida de validacion en tareas de agente: util para reproducir la metodologia de evaluacion por rol descrita en la model card (29 filas de 10 tareas, remuestreo por tarea).

## Benchmarks y rendimiento

| Metrica | Modelo base | Adaptador |
|---|---|---|
| Perdida de validacion (NLL de turnos del rol), media por fila | 0.366 | 0.238 |
| Perdida de validacion (NLL), agregada | 0.420 | 0.305 (-27,3%) |
| Intervalo del 95% de la media por fila del adaptador | No disponible | [0.160, 0.340] |
| Desempeno del rol Stop frente al base | No medido | No medido |
| Resolucion de tareas por un agente con el adaptador | No medido | No medido |
| Servicio cuantizado (NVFP4) | No evaluado | No evaluado |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende del modelo base Qwen3.8-27B y de la cuantizacion elegida.
- GPU recomendadas: no disponible; la model card solo indica que la carga del adaptador en vLLM y PEFT se verifico en GPU.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: vLLM (script `serve/serve_vllm.sh` y cliente de ejemplo `serve/example_client.py`) y PEFT con `AutoModelForCausalLM` usando la variante `peft-causal-lm/`.
- Latencia y throughput: no disponibles. Se advierte de que, con LoRA sobre esta arquitectura hibrida en vLLM, se han observado salidas bajo peticiones concurrentes distintas de las secuenciales.
- Advertencia de despliegue: con un layout de claves incorrecto, vLLM omite el adaptador silenciosamente y se ejecuta el modelo base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Thaki-Paxis-Stop-27B-SFT-v0.1 | Adaptador LoRA r32 sobre Qwen3.8-27B | No disponible | Rol Stop de agente de codigo (SFT) | Apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen3.8-27B | 27B (nominal) | No disponible | Modelo base generalista | Apache-2.0 | Hugging Face |
| harness-hub/Qwen3.8-27B-super-adapter | Adaptador sobre Qwen3.8-27B | No disponible | Profesor generador de trayectorias de agente | Apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento comparables entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado unicamente con trayectorias de reparacion de bugs en Python; no se garantiza nada para otros lenguajes, tareas de horizonte largo, calidad de chat ni seguridad.
- La evidencia sobre el rol Stop es debil: solo 29 filas de validacion de 10 tareas y los intervalos por fila del modelo base y del adaptador se solapan.
- Todas las trayectorias de entrenamiento terminaron en exito verificado, por lo que el adaptador no ha visto ejemplos de decisiones correctas de seguir trabajando o de abandonar; una perdida menor puede significar que aprendio a decir "terminado" con mas facilidad, lo que constituye el fallo de falsa finalizacion.
- No es un especialista independiente: sus turnos solapan con el claim final del Verifier y comparte trayectorias con los demas roles.
- El profesor (HF Super) se entreno con conjuntos de tareas de agente publicos.
- Con LoRA sobre esta arquitectura hibrida en vLLM se han observado salidas bajo peticiones concurrentes distintas de las secuenciales.
- Un layout de claves incorrecto provoca que vLLM omita el adaptador sin avisar y se ejecute el modelo base.
- No se ha evaluado el servicio cuantizado en NVFP4.
- Licencia Apache-2.0, derivada de Qwen3.8-27B (Apache-2.0); consultar el fichero `NOTICE` para atribuciones.
- No debe usarse como evidencia de que un agente se detiene en el momento adecuado.

## Enlaces

- Hugging Face: https://huggingface.co/ThakiCloud/Thaki-Paxis-Stop-27B-SFT-v0.1
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Profesor generador de trayectorias: https://huggingface.co/harness-hub/Qwen3.8-27B-super-adapter
