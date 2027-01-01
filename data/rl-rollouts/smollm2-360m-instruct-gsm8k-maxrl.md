# rl-rollouts/SmolLM2-360M-Instruct-GSM8K-MaxRL

## Resumen

SmolLM2-360M-Instruct-GSM8K-MaxRL es el checkpoint final (paso 1500) de un ajuste por refuerzo online con el algoritmo MaxRL sobre el modelo base HuggingFaceTB/SmolLM2-360M-Instruct, especializado en el conjunto de datos GSM8K (problemas de aritmetica escolar). Lo publica el usuario rl-rollouts como material complementario del articulo *Reinforcement Learning Can Be Recovered From Its Own Rollouts* (2027), cuyo identificador de arXiv aun no esta asignado.

El modelo cuenta con 361.821.120 parametros y se distribuye en formato safetensors bajo licencia Apache 2.0, heredada del modelo base. Su relevancia es principalmente de investigacion: reproduce el punto final de un experimento de RL de una sola pasada (online) orientado a razonamiento matematico, con los rollouts de entrenamiento publicados de forma independiente en un dataset asociado. No es un modelo de proposito general, sino un artefacto experimental para estudiar la recuperacion de senal de aprendizaje a partir del propio muestreo del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autoregresivo (familia Llama, segun etiquetas del Hub); no se especifica el detalle interno |
| Parametros totales | 361.821.120 |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (exportacion `global_step_1500` de un checkpoint de verl) |

## Arquitectura y entrenamiento

El modelo parte de SmolLM2-360M-Instruct, un transformer autoregresivo de 361,8 millones de parametros de la familia Llama. Sobre ese checkpoint se aplica un ajuste por refuerzo online con el algoritmo MaxRL, ejecutado con la libreria de entrenamiento verl. El checkpoint publicado corresponde al paso 1500 de RL, que es el ultimo paso reportado en el articulo; el tamano del repositorio es de 0,7 GB, coherente con pesos en safetensors de ese numero de parametros.

No se proporcionan en la informacion disponible detalles sobre el numero de tokens de entrenamiento, la composicion del dataset de RL (salvo que el entorno es GSM8K), la existencia de fases previas de SFT o preferencias, ni innovaciones tecnicas adicionales mas alla del propio algoritmo MaxRL. El articulo se centra, segun su titulo, en mostrar que la senal de aprendizaje por refuerzo puede recuperarse a partir de los rollouts generados por el propio modelo; los rollouts de esta ejecucion se publican como dataset asociado.

## Capacidades

- Generacion de texto autoregresiva y respuesta a instrucciones, heredadas del modelo base SmolLM2-360M-Instruct.
- Razonamiento matematico sobre problemas tipo GSM8K (aritmetica de varios pasos en formato de solucion), objetivo principal del ajuste.
- Razonamiento de varios pasos en el dominio matematico, gracias al entrenamiento con recompensa sobre cadenas de razonamiento.
- Capacidades multilingues: no disponibles en la informacion proporcionada (dependen del modelo base, sin detalle en esta ficha).
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Investigacion en algoritmos de RL para LLM: usar el checkpoint como referencia final de una ejecucion MaxRL y compararla con otros metodos sobre GSM8K, reutilizando el dataset de rollouts publicado para analisis de muestra y recompensa.
- Reproduccion de experimentos: cargar los pesos con `transformers` (`AutoModelForCausalLM`, `AutoTokenizer`) para verificar el comportamiento del paso 1500 frente a checkpoints intermedios o al modelo base.
- Estudio de recuperacion de senal de aprendizaje: analizar la relacion entre la distribucion de rollouts y las mejoras en GSM8K, aprovechando que los rollouts estan disponibles publicamente.
- Evaluacion de tecnicas de decodificacion en modelos pequenos de razonamiento matematico: comparar greedy, muestreo y decodificacion especulativa sobre problemas aritmeticos de varios pasos.
- Prototipado docente de RL con recompensa: usar un modelo de 360M con licencia permisiva como ejemplo ejecutable en un solo equipo para explicar pipelines de entrenamiento con verl.
- Generacion de soluciones aritmeticas de pocos pasos en entornos con restricciones de memoria: el tamano reduce permite hacer pruebas en GPU de consumo o CPU, siempre con expectativas limitadas a tareas tipo GSM8K.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El articulo citado (*Reinforcement Learning Can Be Recovered From Its Own Rollouts*) podria incluir metricas sobre GSM8K, pero no se proporcionan numeros en los datos recibidos, por lo que no se reportan.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 0,75-1 GB de pesos (361,8M de parametros) mas la memoria de contexto y el overhead del runtime.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 0,4-0,5 GB; en 4 bits: aproximadamente 0,25-0,3 GB (estimaciones teoricas, no publicadas por el autor).
- GPU recomendadas: cualquier GPU consumer reciente (RTX 3060, RTX 4060, RTX 4090) puede ejecutar el modelo con holgura; tambien es viable en CPU.
- Cabe en GPU consumer: si, de forma holgada, en practicamente cualquier GPU con 2 GB o mas de VRAM.
- Opciones de despliegue: carga directa con `transformers` segun la model card; vLLM, llama.cpp u Ollama serian compatibles en principio con arquitectura Llama, aunque no se documenta convertibilidad a GGUF en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Uso principal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SmolLM2-360M-Instruct-GSM8K-MaxRL | 361,8M | No disponible | RL sobre GSM8K (investigacion) | Apache 2.0 | Hub de Hugging Face |
| HuggingFaceTB/SmolLM2-360M-Instruct | ~360M | No disponible en esta ficha | Modelo base instruccional general | Apache 2.0 | Hub de Hugging Face |
| Otros ajustes RL sobre GSM8K de ~360M | No disponible | No disponible | Razonamiento matematico | No disponible | No disponible |

La comparacion mas directa es con el modelo base SmolLM2-360M-Instruct, mismo tamano y licencia; el ajuste MaxRL deberia mejorar el rendimiento en GSM8K a costa de especializacion, aunque no hay metricas publicadas en la informacion disponible para cuantificar la diferencia.

## Limitaciones y advertencias

- Es un artefacto de investigacion y un checkpoint final de una ejecucion concreta: no se han publicado evaluaciones de seguridad, sesgos ni robustez.
- Riesgo de alucinacion de las cadenas de razonamiento, inherente a integrar con refuerzo sobre problemas de aritmetica; el ajuste puede sobreajustarse al formato de GSM8K.
- Capacidad muy limitada fuera del dominio matematico escolar; el rendimiento en tareas generales puede degradarse respecto al modelo base.
- Idiomas soportados no documentados en la informacion recibida.
- Longitud de contexto no documentada; conviene verificar la configuracion del tokenizador y del modelo antes de usarlo en produccion.
- Uso comercial permitido por Apache 2.0, pero sin garantias de idoneidad para produccion.
- El articulo asociado tiene autor "TBD" e identificador de arXiv pendiente, lo que impide citar metodologia verificable por el momento.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rl-rollouts/SmolLM2-360M-Instruct-GSM8K-MaxRL
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct
- Dataset de rollouts: https://huggingface.co/datasets/rl-rollouts/SmolLM2-360M-Instruct-GSM8K-MaxRL-rollouts
- Articulo citado: *Reinforcement Learning Can Be Recovered From Its Own Rollouts* (2027), arXiv ID pendiente de asignar; no disponible.
