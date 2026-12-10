# sergiopaniego/Qwen3.5-2B-MOPD-Data-Code

## Resumen

Qwen3.5-2B-MOPD-Data-Code es un ajuste fino del modelo base Qwen/Qwen3.5-2B publicado por el usuario sergiopaniego. Se trata de un modelo de 2.213.241.664 parametros (aproximadamente 2,2 mil millones) entrenado mediante destilacion on-policy multi-profesor (MOPD, multi-teacher on-policy distillation) a partir de dos expertos de aprendizaje por refuerzo: un experto en analisis de datos y un experto en codigo. El objetivo es fusionar en un unico agente compacto las habilidades especializadas de ambos profesores, evitando tener que desplegar dos modelos separados.

La relevancia del modelo reside en su enfoque metodologico: en lugar de entrenar un unico modelo con RL sobre ambas tareas, se entrena un experto por entorno (OpenEnv) y despues se destila cada episodio con el profesor correspondiente a su dominio. El estudiante ejecuta episodios completos de agente en ambos entornos y el profesor del entorno puntua cada token generado. La mitad de las filas de entrenamiento pertenecen a cada dominio (56 pasos de 32 filas).

El modelo esta pensado para tareas de agente con uso de herramientas (tool calling) en entornos de analisis de datos y generacion de codigo. Se sirve como modelo de lenguaje puro (los entornos de entrenamiento son solo texto) y fue entrenado con el modo de razonamiento desactivado (enable_thinking=False). La licencia es Apache 2.0 y los pesos estan en formato safetensors, con un tamano de repositorio de 4,4 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, segun el campo qwen3_5 del repo) |
| Parametros totales | 2.213.241.664 (aprox. 2,2 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3.5-2B |
| Pipeline | image-text-to-text (segun metadatos; el autor indica que se sirva como modelo de lenguaje) |
| Tamano del repositorio | 4,4 GB |
| Descargas | 39 |
| Likes | 0 |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B, un transformer de aproximadamente 2,2 mil millones de parametros. Sobre esa base se aplica destilacion on-policy multi-profesor (MOPD): se dispone de dos profesores especializados entrenados con GRPO, uno en analisis de datos (sergiopaniego/Qwen3.5-2B-GRPO-Data) y otro en codigo (sergiopaniego/Qwen3.5-2B-GRPO-Code). Durante el entrenamiento, el estudiante ejecuta episodios completos de agente en cada entorno y el profesor del entorno correspondiente puntua cada token que el estudiante ha escrito, de modo que la senal de recompensa es densa a nivel de token y especifica del dominio.

El conjunto de entrenamiento se compone a partes iguales de filas de ambos dominios (56 pasos de 32 filas, es decir, 1.792 filas en total). El entrenamiento se realizo con el ejemplo de TRL `mopd_environments`, que entrena un experto de RL por entorno de OpenEnv y los fusiona en un unico agente mediante MOPD. El modelo se entreno con el modo de razonamiento desactivado (enable_thinking=False) y los prompts, herramientas y limite de turnos empleados estan en los scripts del ejemplo. No se especifican en la informacion disponible el numero total de tokens de entrenamiento, la composicion del dataset mas alla del reparto por dominio, ni si hubo fases adicionales de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en el contexto de tareas de agente.
- Generacion de codigo, evaluada en el conjunto MBPP sanitized.
- Analisis de datos, evaluado en las tareas de SmolDataEnvs eval_verified.
- Uso de herramientas (tool calling) y ejecucion de episodios de agente multi-turno, ya que el entrenamiento se realiza sobre entornos OpenEnv con prompts y herramientas definidos.
- Razonamiento multi-paso dentro de episodios de agente, con un limite de turnos fijado en los scripts de entrenamiento.
- Capacidades multilingues: no disponible.
- Capacidades especiales: no se documentan vision, audio ni modo de razonamiento (de hecho, se entrena con thinking desactivado).

## Casos de uso

- Agente de analisis de datos: el modelo puede ejecutar episodios completos sobre entornos tipo SmolDataEnvs, interpretando la tarea, llamando a las herramientas disponibles y produciendo respuestas verificables; es adecuado porque fue destilado especificamente con el profesor de analisis de datos sobre ese tipo de tareas.
- Generacion de codigo en pipelines automatizados: entrenado sobre MBPP sanitized, puede integrarse en flujos que reciben un enunciado, generan codigo y lo validan contra tests ocultos, por lo que encaja en tareas de sintesis de funciones con verificacion automatica.
- Agente de codigo con tool calling: al haberse entrenado sobre entornos OpenEnv con herramientas, puede emplearse en asistentes que editan ficheros, ejecutan comandos o consultan APIs dentro de un bucle de varios turnos.
- Asistente unico para tareas mixtas de datos y codigo: al fusionar ambos expertos en un solo modelo de 2,2 mil millones de parametros, permite desplegar un unico agente que cubre analisis de datos y programacion, simplificando la infraestructura frente a mantener dos modelos especializados.
- Destilacion y experimentacion metodologica: sirve como referencia reproducible para investigar MOPD con TRL y OpenEnv, ya que el autor publica el comando de entrenamiento y los scripts de evaluacion.
- Despliegue en entornos con recursos limitados: con 2,2 mil millones de parametros y pesos safetensors de 4,4 GB, es candidato para servir con vLLM en una sola GPU y para prototipos de agentes en produccion con presupuesto de hardware ajustado.
- Evaluacion comparativa de tecnicas de RL: util como linea base para comparar GRPO multi-entorno frente a MOPD multi-profesor en tareas de codigo y datos.

## Benchmarks y rendimiento

Resultados publicados en la model card. La recompensa media por dominio se mide con intervalo bootstrap del 95 % sobre tareas, evaluando todos los modelos en el mismo job con `evaluate.py`. Para analisis de datos se usan las 61 tareas de SmolDataEnvs eval_verified (16 ejecuciones cada una, proporcion de respuestas correctas); para codigo, los 257 problemas de MBPP sanitized test (2 ejecuciones cada uno, proporcion de tests ocultos superados). Ninguno de los conjuntos se usa para entrenamiento.

| Modelo | Analisis de datos | MBPP |
|---|---|---|
| Qwen3.5-2B (base) | 0,191 [0,130; 0,256] | 0,387 [0,342; 0,432] |
| Experto en datos | 0,247 [0,173; 0,322] | 0,512 [0,464; 0,560] |
| Experto en codigo | 0,201 [0,136; 0,273] | 0,548 [0,498; 0,600] |
| GRPO en ambos entornos | 0,241 [0,169; 0,315] | 0,576 [0,527; 0,622] |
| MOPD con ambos expertos como profesores (este modelo) | 0,253 [0,178; 0,333] | 0,575 [0,524; 0,624] |
| MOPD con Qwen3.5-9B como profesor | 0,323 [0,227; 0,421] | 0,687 [0,641; 0,732] |

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en safetensors ocupan 4,4 GB en el repositorio; en precision completa (bf16/fp16) el modelo de 2,2 mil millones de parametros requiere del orden de 4,5 GB solo para pesos, mas memoria para cache KV y overhead del runtime. Con cuantizacion de 8 bits o 4 bits el requisito de pesos baja aproximadamente a 2,2 GB y 1,1 GB respectivamente (estimacion a partir del numero de parametros; no se publican cuantizaciones oficiales).
- GPU recomendadas: el autor sugiere servir con vLLM usando la opcion `--language-model-only`; el entrenamiento de referencia se ejecuto en un job con flavor h200, aunque para inferencia de un modelo de este tamano bastan GPUs menores.
- Cabe en GPU de consumo: si, por el tamano de parametros es apto para GPUs de consumo con suficiente VRAM (por ejemplo, RTX 4090 de 24 GB en bf16, o GPUs de 8-16 GB con cuantizacion), aunque no se publican mediciones concretas.
- Opciones de despliegue: vLLM (comando documentado por el autor), y en general runtimes compatibles con transformers y safetensors; no se documentan ficheros GGUF ni integraciones con llama.cpp u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Analisis de datos | MBPP | Licencia |
|---|---|---|---|---|---|
| Qwen3.5-2B-MOPD-Data-Code (este) | 2,2 mil millones | no disponible | 0,253 | 0,575 | Apache 2.0 |
| Qwen3.5-2B (base) | 2,2 mil millones | no disponible | 0,191 | 0,387 | no disponible en la informacion |
| Qwen3.5-2B-GRPO-Data (experto en datos) | 2,2 mil millones | no disponible | 0,247 | 0,512 | no disponible en la informacion |
| Qwen3.5-2B-GRPO-Code (experto en codigo) | 2,2 mil millones | no disponible | 0,201 | 0,548 | no disponible en la informacion |
| MOPD con Qwen3.5-9B como profesor | no disponible (profesor de 9B) | no disponible | 0,323 | 0,687 | no disponible en la informacion |

## Limitaciones y advertencias

- El modelo se entreno con el modo de razonamiento desactivado (enable_thinking=False); no debe esperarse buen rendimiento en tareas que requieran cadenas de razonamiento largas.
- Los entornos de entrenamiento son solo texto; aunque los metadatos declaren el pipeline image-text-to-text, el autor indica explicitamente que se sirva como modelo de lenguaje, por lo que las capacidades de vision no estan validadas.
- El conjunto de entrenamiento es reducido (1.792 filas, 56 pasos de 32 filas), lo que limita la generalizacion fuera de los dominios y entornos cubiertos.
- El rendimiento en analisis de datos (0,253) y en MBPP (0,575) queda por debajo de la variante destilada con un profesor de 9B (0,323 y 0,687), y los intervalos de confianza se solapan con los de GRPO en ambos entornos, por lo que la mejora frente a esa linea base no es concluyente.
- Riesgo de alucinacion y sesgos: no se documentan evaluaciones de sesgo ni de tasas de alucinacion en la informacion disponible.
- Idiomas soportados: no disponible; no hay garantias documentadas de rendimiento multilingue.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda verificar las condiciones del modelo base Qwen/Qwen3.5-2B, cuyos terminos no se detallan en la informacion proporcionada.
- El modelo depende de los prompts, herramientas y limite de turnos definidos en los scripts del ejemplo de TRL; usarlo con otras configuraciones de agente puede degradar el rendimiento.
- No se publican cuantizaciones oficiales (GGUF, AWQ, GPTQ) ni resultados de latencia/throughput en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sergiopaniego/Qwen3.5-2B-MOPD-Data-Code
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Experto en datos: https://huggingface.co/sergiopaniego/Qwen3.5-2B-GRPO-Data
- Experto en codigo: https://huggingface.co/sergiopaniego/Qwen3.5-2B-GRPO-Code
- Ejemplo de entrenamiento MOPD en TRL: https://github.com/huggingface/trl/tree/main/examples/mopd_environments
- Script de evaluacion: https://github.com/huggingface/trl/tree/main/examples/mopd_environments/evaluate.py
