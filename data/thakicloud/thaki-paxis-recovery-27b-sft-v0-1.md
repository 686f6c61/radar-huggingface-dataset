# ThakiCloud/Thaki-Paxis-Recovery-27B-SFT-v0.1

## Resumen

Thaki-Paxis-Recovery-27B-SFT-v0.1 es un adaptador LoRA de rango 32 desarrollado por ThakiCloud sobre el modelo base Qwen/Qwen3.8-27B. Forma parte de un agente de programacion orientado a la reparacion de errores en repositorios de codigo, y cubre especificamente el rol de "Recovery": los turnos posteriores a un test fallido o un traceback en los que el agente lee el error, modifica el codigo y vuelve a ejecutar las pruebas. El adaptador se ha entrenado unicamente con supervised fine-tuning (SFT), sin refuerzo por aprendizaje (RL) en esta version.

La relevancia de esta publicacion es limitada y el propio autor la enmarca como experimental. La unica metrica verificada es una reduccion de la perdida de validacion del 5,2 % (de 0,407 a 0,386) sobre 32 filas reservadas de 5 tareas, y el propio intervalo de confianza a nivel de fila solapa con el del modelo base. No se ha medido si el adaptador realiza mejor el rol de Recovery ni si un agente que lo usa resuelve mas tareas. Se trata, por tanto, de un punto de partida para una version futura, no de un especialista acabado.

El modelo base Qwen3.8-27B emplea una arquitectura hibrida (transformer con proyecciones Mamba), y el adaptador se aplica sobre las 496 capas lineales, incluidas las proyecciones Mamba. El repositorio ocupa 1,9 GB y se distribuye bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 32, alpha 64, dropout 0,05) sobre Qwen3.8-27B, arquitectura hibrida transformer + Mamba |
| Parametros totales | No disponible (adaptador LoRA; el modelo base es de 27B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3.8-27B) |
| Tipos de cuantizacion | No disponible (el autor menciona NVFP4 como opcion no evaluada) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors y peft-causal-lm/) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 con alpha 64 y dropout 0,05 aplicado sobre todas las capas lineales del modelo base Qwen3.8-27B (496 modulos, incluidas las proyecciones Mamba de la arquitectura hibrida). Se entreno con tasa de aprendizaje 1e-4 durante 3 epocas, conservando el checkpoint de la epoca 1 por ser el de menor perdida de validacion; las epocas 2 y 3 resultaron peores que el modelo base. El modelo base se uso en BF16.

Los datos de entrenamiento son 324 trayectorias exitosas (tras filtrar las demasiado largas) que contienen un test fallido seguido de una reparacion, extraidas de las propias ejecuciones de RL anteriores de ThakiCloud sobre tareas de mutacion construidas a partir de librerias Python con licencia permisiva (MIT, BSD, Apache-2.0). Solo se usaron tareas del split de entrenamiento, con un maximo de 10 conjuntos por tarea y validacion a nivel de repositorio. La funcion de perdida se aplica unicamente a los turnos de Recovery (los posteriores a un fallo de test o traceback); el resto de turnos de la misma conversacion actuan como contexto sin perdida. La asignacion de turnos a roles es basada en reglas, no anotada manualmente. No se emplearon datos propietarios ni de clientes.

## Capacidades

- Generacion de texto y razonamiento sobre trayectorias de reparacion de errores en Python.
- Lectura e interpretacion de tracebacks y errores de test.
- Modificacion de codigo para corregir fallos detectados por pruebas.
- Ejecucion iterativa del ciclo leer error, cambiar codigo, re-ejecutar.
- Integracion en un agente de tool calling (el adaptador se enmarca en un agente de programacion con herramientas).
- Soporte de despliegue en vLLM mediante el script incluido en serve/.
- Capacidades multilingues: no disponibles (entrenado solo con trayectorias en Python).
- No se declaran capacidades de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Reparacion automatica de tests fallidos en integracion continua: el adaptador puede conectarse a un pipeline que ejecute la suite de pruebas y, ante un fallo, generar el parche de codigo y re-ejecutar. Es adecuado porque se entreno especificamente con trayectorias test fallido → reparacion.
- Agentes de codigo con bucle de autocorreccion: util como rol de Recovery dentro de un agente multi-rol (junto a otros adaptadores del mismo proyecto) para que el agente se recupere de errores en lugar de abortar.
- Analisis de tracebacks en produccion: dado un error de ejecucion en un servicio Python, el adaptador puede proponer una correccion concreta sobre el codigo que lo origino, siempre con revision humana.
- Migracion y refactorizacion asistida de librerias Python: aplicable a tareas de mutacion sobre codigo con licencia permisiva, el mismo dominio de entrenamiento.
- Entrenamiento e investigacion: sirve como punto de partida (checkpoint de la epoca 1) para versiones posteriores con RL o mas datos, segun indica el propio autor.
- Evaluacion comparativa de adaptadores LoRA sobre arquitecturas hibridas en vLLM: util para equipos que quieran medir el efecto de un adaptador de rol frente al modelo base en tareas de reparacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la perdida de validacion (log-verosimilitud negativa de los turnos de rol):

| Metrica | Modelo base | Adaptador | Variacion |
|---|---|---|---|
| Perdida de validacion (media por fila) | 0,390 | 0,370 | -5,2 % |
| Perdida de validacion (agregada) | 0,407 | 0,386 | -5,2 % |

La medicion se realizo sobre 32 filas reservadas de 5 tareas, con un intervalo del 95 % para la media por fila del adaptador de [0,299, 0,415], que solapa con el del modelo base. No es una puntuacion de rendimiento. No se ha evaluado si el adaptador resuelve mas tareas ni su rendimiento con cuantizacion NVFP4.

## Requisitos de hardware

- El adaptador en si ocupa 1,9 GB en disco; el requisito real de VRAM lo determina el modelo base Qwen3.8-27B.
- VRAM estimada para inferencia con el modelo base en BF16: aproximadamente 54 GB solo para pesos, mas memoria para KV cache y activaciones; se recomienda un minimo de 80 GB.
- GPU recomendadas: A100 80 GB, H100 80 GB o superiores para BF16 sin cuantizar. No se dispone de datos para configuraciones con cuantizacion.
- Cabe en GPU de consumo (RTX 4090 de 24 GB) solo con cuantizacion agresiva del modelo base; no evaluado por el autor.
- Opciones de despliegue: vLLM (soportado y verificado, con script en serve/), PEFT con AutoModelForCausalLM (carpeta peft-causal-lm/). No se mencionan llama.cpp, Ollama ni TGI.
- Advertencia de despliegue: con el layout de claves incorrecto, vLLM omite el adaptador silenciosamente y se ejecuta el modelo base. Usar adapter_model.safetensors con Qwen3_5ForConditionalGeneration o peft-causal-lm/ con AutoModelForCausalLM.
- Latencia y throughput: no disponibles. El autor advierte que con LoRA sobre esta arquitectura hibrida en vLLM se han observado salidas distintas bajo peticiones concurrentes frente a secuenciales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en reparacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Thaki-Paxis-Recovery-27B-SFT-v0.1 | Adaptador LoRA sobre 27B | No disponible | Perdida de validacion 0,386 (no medida en tareas) | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.8-27B (modelo base) | 27B | No disponible | Perdida de validacion 0,407 | Apache-2.0 | Hugging Face |
| harness-hub/Qwen3.8-27B-super-adapter | Adaptador LoRA sobre 27B | No disponible | No disponible | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks que permitan comparar el rendimiento en tareas de reparacion con alternativas como DeepSeek-Coder o Codestral; la comparativa se limita a los modelos del mismo ecosistema.

## Limitaciones y advertencias

- Entrenado exclusivamente con trayectorias de reparacion de bugs en Python; no se garantiza nada para otros lenguajes, tareas de horizonte largo, calidad de chat ni seguridad.
- La mejora medida es pequena e incierta: la perdida de validacion cae un 5 % y el intervalo a nivel de fila solapa con el del modelo base; las epocas 2 y 3 fueron peores que el modelo base.
- No se ha medido si el adaptador realiza mejor el rol de Recovery ni si un agente que lo usa resuelve mas tareas.
- La cuantizacion NVFP4 para servicio no esta evaluada.
- Riesgo de alucinacion no cuantificado; al ser un adaptador de codigo, las correcciones propuestas deben revisarse antes de aplicarse en produccion.
- El profesor (HF Super) se entreno con conjuntos de tareas de agente publicos; parte de las trayectorias provienen de checkpoints intermedios, algunos posteriormente descartados por degradacion.
- Con LoRA sobre esta arquitectura hibrida en vLLM se han observado diferencias de salida entre peticiones concurrentes y secuenciales.
- Un layout de claves incorrecto hace que vLLM omita el adaptador sin avisar.
- Licencia Apache-2.0 permite uso comercial, pero el autor no reclama ninguna garantia de calidad ni de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/ThakiCloud/Thaki-Paxis-Recovery-27B-SFT-v0.1
- Modelo base Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Adaptador profesor harness-hub/Qwen3.8-27B-super-adapter: https://huggingface.co/harness-hub/Qwen3.8-27B-super-adapter
