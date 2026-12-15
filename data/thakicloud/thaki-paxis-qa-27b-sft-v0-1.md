# ThakiCloud/Thaki-Paxis-QA-27B-SFT-v0.1

## Resumen

Thaki-Paxis-QA-27B-SFT-v0.1 es un adaptador LoRA de rango 32 desarrollado por ThakiCloud sobre el modelo base Qwen/Qwen3.8-27B. Corresponde al rol de QA (Quality Assurance) dentro de un agente de programacion con tool calling disenado para corregir bugs en repositorios de codigo. El adaptador se entreno exclusivamente con supervised fine-tuning (SFT) sobre turnos de conversacion en los que el agente ejecuta tests: antes del arreglo para reproducir el bug y despues del arreglo para comprobar regresiones.

El modelo es experimental y su utilidad practica aun no esta validada: la model card indica explicitamente que no se ha medido si el adaptador desempena mejor el rol de QA que el modelo base ni si un agente que lo use resuelve mas tareas. Lo unico verificado es que la loss de validacion baja de 0,242 a 0,204 (-15,8%) sobre 22 filas retenidas de 10 tareas, y que el adaptador se carga correctamente en vLLM y PEFT. Se trata, por tanto, de un punto de partida para una version futura, no de un especialista terminado.

El adaptador pesa 1,9 GB en el repositorio y se distribuye bajo licencia Apache-2.0. El modelo base Qwen3.8-27B emplea una arquitectura hibrida que incluye proyecciones Mamba, segun se desprende de que el LoRA se aplica sobre 496 modulos lineales "incluidas las proyecciones Mamba".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rango 32, alpha 64, dropout 0,05) sobre Qwen/Qwen3.8-27B, arquitectura hibrida con proyecciones Mamba; LoRA aplicado a 496 modulos lineales |
| Parametros totales | No disponible (adaptador de 1,9 GB en el repositorio; el modelo base Qwen3.8-27B tiene 27B segun su nombre) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; la model card menciona que el servicio cuantizado NVFP4 no ha sido evaluado |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT); `adapter_model.safetensors` para vLLM y `peft-causal-lm/` para AutoModelForCausalLM + PEFT |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 con alpha 64 y dropout 0,05 aplicado sobre todas las capas lineales del modelo base Qwen3.8-27B en precision BF16, incluyendo 496 modulos entre los que se encuentran las proyecciones Mamba de la arquitectura hibrida. El entrenamiento se realizo con learning rate 1e-4 durante 3 epocas, conservando el checkpoint de la epoca 1 porque las epocas 2 y 3 empeoraron la loss de validacion. La loss se calcula unicamente sobre los turnos de QA (los turnos que ejecutan tests), mientras que el resto de turnos de la misma conversacion actuan como contexto sin contribuir a la loss. La asignacion de turnos a roles es basada en reglas, no anotada manualmente.

Los datos de entrenamiento consisten en 421 trayectorias exitosas de correccion de bugs generadas por el modelo profesor harness-hub/Qwen3.8-27B-super-adapter (Apache-2.0) sobre tareas de mutacion construidas a partir de librerias Python con licencias permisivas (MIT, BSD, Apache-2.0), sin datos propietarios ni de clientes. El adaptador de QA se entrena sobre los turnos de ejecucion de tests de las mismas trayectorias Super usadas para los roles Planner, Executor y Verifier, por lo que sus turnos posteriores al arreglo se solapan con los del Verifier y no constituye un especialista independiente. No se empleo reinforcement learning.

## Capacidades

- Ejecucion y escritura de tests dentro de un flujo de agente de correccion de bugs en Python: reproduccion del bug antes del arreglo y comprobacion de regresiones despues.
- Tool calling y function calling, segun las etiquetas del repositorio (`tool-calling`, `agent`).
- Integracion en agentes multi-paso como rol de QA dentro de un pipeline con roles Planner, Executor y Verifier.
- Generacion de texto en el contexto de conversaciones de agente.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles en la informacion proporcionada.

## Casos de uso

- Reproduccion automatica de bugs en repositorios Python: el adaptador se entrena especificamente en los turnos en los que el agente ejecuta tests para reproducir un fallo antes de aplicar el arreglo, por lo que encaja como componente de un pipeline de triaje de incidencias.
- Comprobacion de regresiones tras un parche: los turnos posteriores al arreglo, en los que el agente ejecuta la suite de tests para verificar que no se rompe nada, forman parte del entrenamiento del adaptador; es el uso mas directo del modelo.
- Agente de correccion de bugs con roles separados: el adaptador puede desplegarse junto a los adaptadores Planner, Executor y Verifier del mismo proyecto para repartir responsabilidades en un flujo multi-agente sobre tareas de mutacion.
- Integracion en pipelines de CI/CD como paso de validacion: el modelo puede invocarse via vLLM con tool calling para decidir que tests ejecutar y evaluar sus resultados dentro de un flujo automatizado de integracion.
- Evaluacion comparativa de adaptadores de rol: sirve como referencia experimental para medir el efecto de un adaptador de QA frente al modelo base en la loss de validacion y en tareas de reparacion.
- Prototipado de agentes de codigo en entornos de investigacion: al estar bajo Apache-2.0 y derivar de un modelo base permisivo, puede usarse en experimentos academicos o internos sin restricciones de licencia.

## Benchmarks y rendimiento

| Metrica | Modelo base | Adaptador | Variacion |
|---|---|---|---|
| Loss de validacion (NLL de turnos de rol) | 0,242 | 0,204 | -15,8% |
| Media por fila de loss de validacion | 0,212 | 0,169 | No disponible el porcentaje exacto |
| Intervalo de confianza al 95% de la media por fila del adaptador | No disponible | [0,109; 0,218] | No aplica |

La evaluacion se realizo sobre 22 filas retenidas de 10 tareas, con remuestreo por tarea. La model card advierte que la loss de validacion mide como de bien predice el adaptador los turnos de QA de trayectorias correctas conocidas y no es una puntuacion de rendimiento. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El adaptador ocupa 1,9 GB en disco, pero requiere cargar el modelo base Qwen3.8-27B en BF16, lo que implica del orden de 54 GB de VRAM solo para los pesos en precision completa (estimacion basada en 27B parametros a 2 bytes por parametro, no confirmada en la model card).
- GPU recomendadas: no disponible. La model card indica que la carga y aplicacion del adaptador se verifico en GPU, sin especificar el modelo.
- Compatibilidad con GPU de consumo: no disponible. Con cuantizacion del modelo base a 4 bits seria posible en GPUs de 24 GB, pero no hay datos publicados al respecto.
- Opciones de despliegue: vLLM (script `serve/serve_vllm.sh` incluido en el repositorio) y PEFT con `AutoModelForCausalLM` (carpeta `peft-causal-lm/`). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card advierte de que, con LoRA sobre esta arquitectura hibrida en vLLM, se han observado salidas bajo peticiones concurrentes que difieren de las secuenciales.
- Nota critica de despliegue: con un layout de claves incorrecto, vLLM omite el adaptador silenciosamente y se ejecuta el modelo base. Para vLLM deben usarse las claves `...model.language_model.layers...` de `adapter_model.safetensors`; para PEFT, las claves sin `language_model` de `peft-causal-lm/`.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|---|
| Thaki-Paxis-QA-27B-SFT-v0.1 | LoRA sobre Qwen3.8-27B | Adaptador de 1,9 GB; base de 27B | No disponible | Apache-2.0 | Experimental, sin evaluacion de rol |
| Qwen/Qwen3.8-27B | Modelo base | 27B | No disponible | Apache-2.0 | Publicado |
| harness-hub/Qwen3.8-27B-super-adapter | Adaptador profesor sobre Qwen3.8-27B | No disponible | No disponible | Apache-2.0 | Usado para generar las trayectorias de entrenamiento |

No se dispone de datos de rendimiento comparativos entre estos modelos en la informacion proporcionada. La unica comparacion cuantitativa disponible es la loss de validacion del adaptador frente al modelo base (0,204 frente a 0,242).

## Limitaciones y advertencias

- El adaptador se entreno unicamente con trayectorias de reparacion de bugs en Python; no se afirma nada sobre otros lenguajes, tareas de horizonte largo, calidad de chat ni seguridad.
- No se ha medido si el adaptador desempena mejor el rol de QA que el modelo base ni si un agente que lo use resuelve mas tareas. La evidencia es escasa: 22 filas de validacion de 10 tareas y los intervalos por fila del modelo base y del adaptador se solapan.
- No se ha medido si el adaptador escribe o ejecuta mejores tests ni si detecta mas regresiones.
- El profesor (harness-hub/Qwen3.8-27B-super-adapter) se entreno con conjuntos de tareas de agente publicos.
- El adaptador de QA se entrena sobre las mismas trayectorias Super que los roles Planner, Executor y Verifier, y sus turnos posteriores al arreglo se solapan con los del Verifier; no es un especialista independiente.
- El servicio cuantizado NVFP4 no ha sido evaluado.
- Con LoRA sobre esta arquitectura hibrida en vLLM se han observado salidas bajo peticiones concurrentes distintas de las secuenciales.
- Riesgo de carga silenciosa del modelo base si el layout de claves del adaptador no es el correcto en vLLM.
- Las epocas 2 y 3 empeoraron la loss de validacion; se conservo el checkpoint de la epoca 1.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no evaluado en la informacion proporcionada.
- Restricciones de licencia: Apache-2.0, sin restricciones conocidas para uso comercial; el modelo deriva de Qwen3.8-27B (Apache-2.0) y las trayectorias se generaron con harness-hub/Qwen3.8-27B-super-adapter (Apache-2.0). Consultar el archivo `NOTICE` del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/ThakiCloud/Thaki-Paxis-QA-27B-SFT-v0.1
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Adaptador profesor: https://huggingface.co/harness-hub/Qwen3.8-27B-super-adapter
