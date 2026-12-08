# sergiopaniego/Qwen3.5-2B-GRPO-Data-Code

## Resumen

Qwen3.5-2B-GRPO-Data-Code es un ajuste fino del modelo base Qwen/Qwen3.5-2B, desarrollado por sergiopaniego, que aplica aprendizaje por refuerzo con GRPO durante 240 pasos sobre dos entornos de agente simultaneos: tareas de analisis de datos del dataset SmolDataEnvs y problemas de programacion del dataset MBPP. El modelo resultante actua como linea base "mixed-RL" frente a la que se compara una estrategia de destilacion multi-profesor (MOPD) en el ejemplo `mopd_environments` de la libreria TRL.

El modelo resuelve tareas que requieren interaccion con herramientas: dispone de la herramienta `run_python` en ambos entornos y de `submit_answer` en el entorno de analisis de datos. Con 2.213.241.664 parametros totales (aproximadamente 2,2 mil millones) y pesos en safetensors, el repositorio ocupa 4,4 GB. La licencia es Apache 2.0.

Su relevancia actual radica en que demuestra que un unico modelo de 2B entrenado con GRPO sobre tareas heterogeneas puede superar a expertos individuales entrenados por separado en el dominio de codigo (0,576 en MBPP frente a 0,548 del experto en codigo) y acercarse en analisis de datos (0,241 frente a 0,247 del experto en datos), con un coste de entrenamiento modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, segun el tag `qwen3_5`); detalles internos no disponibles |
| Parametros totales | 2.213.241.664 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B y se entrena con GRPO (Group Relative Policy Optimization) durante 240 pasos sobre dos entornos de OpenEnv combinados: el entorno `data_analysis_env`, con tareas de analisis de datos de SmolDataEnvs y las herramientas `run_python` y `submit_answer`, y el entorno `coding_env`, con problemas de MBPP y la herramienta `run_python`. La mitad de las tareas de cada paso proviene de cada entorno, de modo que el modelo ve el mismo conjunto de tareas y episodios que los dos expertos de RL entrenados por separado.

El entrenamiento se realizo con el ejemplo `mopd_environments` de TRL y se lanzo mediante trabajos de Hugging Face con el comando indicado en la model card (`--environment both --max-steps 240 --push-to-hub`). Un detalle relevante: el modelo se entreno con el modo de razonamiento desactivado (`enable_thinking=False`), por lo que no emplea etiquetas think en produccion. No se especifican en la informacion disponible el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron fases adicionales de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento orientado a tareas de agente.
- Escritura y ejecucion de codigo Python mediante la herramienta `run_python`.
- Resolucion de problemas de programacion del estilo MBPP (funciones a partir de especificaciones en lenguaje natural).
- Analisis de datos interactivo: inspeccion de datos, calculos y envio de respuesta final con `submit_answer`.
- Uso de herramientas (tool calling) en el formato definido por los entornos OpenEnv.
- Razonamiento multi-paso dentro de un episodio de agente, con un limite de turnos fijado en el entrenamiento.
- Capacidad multimodal declarada por el pipeline `image-text-to-text` del repositorio, aunque las tareas de entrenamiento son exclusivamente de texto.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Evaluacion de estrategias de RL para agentes: sirve como linea base reproducible para comparar GRPO mixto frente a destilacion multi-profesor (MOPD) en los mismos entornos y con el mismo presupuesto de pasos.
- Generacion de funciones Python a partir de enunciados: el modelo puede recibir un problema tipo MBPP, escribir la solucion y validarla ejecutandola con `run_python`, lo que encaja en pipelines de generacion y verificacion de codigo.
- Analisis de datos asistido por agente: dado un conjunto de datos tabular, el modelo puede encadenar llamadas a `run_python` para calcular estadisticas y cerrar con `submit_answer`, util para prototipos de analistas automaticos.
- Investigacion en aprendizaje por refuerzo con entornos: permite reproducir el experimento completo con el comando de entrenamiento publicado y estudiar el efecto de mezclar dominios en un unico modelo pequeno.
- Docencia y formacion tecnica: su tamano de 2B y su licencia Apache 2.0 lo hacen adecuado para demostrar flujos de RL con TRL y OpenEnv en laboratorios con recursos limitados.
- Base para ajustes posteriores: al ser un checkpoint intermedio de una receta documentada, puede servir como punto de partida para experimentos de RL en otros entornos o con otros profesores.

## Benchmarks y rendimiento

Resultados publicados en la model card. La recompensa media por dominio se calcula con intervalo bootstrap del 95 % sobre tareas, evaluando todos los modelos en el mismo trabajo con `evaluate.py`: 61 tareas de SmolDataEnvs `eval_verified` (16 ejecuciones cada una, proporcion de respuestas correctas) y 257 problemas del test `sanitized` de MBPP (2 ejecuciones cada uno, proporcion de tests ocultos superados). Ninguno de los conjuntos se uso para entrenamiento.

| Modelo | Analisis de datos | MBPP |
|---|---|---|
| Qwen3.5-2B (base) | 0,191 [0,130; 0,256] | 0,387 [0,342; 0,432] |
| Experto en datos | 0,247 [0,173; 0,322] | 0,512 [0,464; 0,560] |
| Experto en codigo | 0,201 [0,136; 0,273] | 0,548 [0,498; 0,600] |
| GRPO en ambos entornos (este modelo) | 0,241 [0,169; 0,315] | 0,576 [0,527; 0,622] |
| MOPD con ambos expertos como profesores | 0,253 [0,178; 0,333] | 0,575 [0,524; 0,624] |
| MOPD con Qwen3.5-9B como profesor | 0,323 [0,227; 0,421] | 0,687 [0,641; 0,732] |

## Requisitos de hardware

- VRAM estimada para inferencia en precision nativa (bf16/fp16): en torno a 4,5-5 GB solo para pesos, mas el coste de la cache KV y del contexto.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 2,5-3 GB; en 4 bits, aproximadamente 1,5-2 GB (estimaciones a partir del numero de parametros, no publicadas por el autor).
- GPU recomendadas: una RTX 4090 (24 GB) o RTX 3090 (24 GB) cubren con holgura la inferencia en bf16; una RTX 4060 Ti de 16 GB o una RTX 4070 de 12 GB son suficientes en bf16 y en cuantizaciones de 8 y 4 bits. Para entrenamiento con GRPO, la model card sugiere el flavor `a100-large` en Hugging Face Jobs con un tiempo limite de 16 horas.
- Despliegue: la model card recomienda vLLM con la opcion `--language-model-only`, ya que las tareas son solo de texto. Tambien es compatible con transformers al ser la libreria declarada; no se confirma soporte de llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Analisis de datos | MBPP | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.5-2B-GRPO-Data-Code (este) | 2,21 B | no disponible | 0,241 | 0,576 | Apache 2.0 | Hugging Face |
| Qwen3.5-2B (base) | no disponible | no disponible | 0,191 | 0,387 | no disponible | Hugging Face |
| Experto en datos (GRPO) | no disponible | no disponible | 0,247 | 0,512 | no disponible | no disponible |
| Experto en codigo (GRPO) | no disponible | no disponible | 0,201 | 0,548 | no disponible | no disponible |
| MOPD con Qwen3.5-9B como profesor | no disponible | no disponible | 0,323 | 0,687 | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenado con el modo de razonamiento desactivado (`enable_thinking=False`); no debe esperarse que genere cadenas de razonamiento explicitas.
- El alcance esta acotado a dos entornos concretos (analisis de datos con SmolDataEnvs y codigo con MBPP) y a un limite de turnos fijado en el entrenamiento; fuera de ese formato el rendimiento puede degradarse.
- El modelo declara el pipeline `image-text-to-text`, pero las tareas de entrenamiento son solo de texto; no hay evidencia publicada de calidad en tareas multimodales.
- No se han publicado evaluaciones de sesgos, alucinacion ni robustez; al ser un modelo de 2B, el riesgo de alucinacion en codigo y en calculos es relevante y conviene validar las salidas ejecutandolas.
- Idiomas soportados no documentados; no se garantiza un comportamiento correcto en castellano.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion independiente de la comunidad.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-2B puede tener sus propias condiciones que conviene revisar antes de produccion.
- Las cifras de benchmark proceden de un unico trabajo de evaluacion del autor, con intervalos de confianza amplios en el dominio de analisis de datos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sergiopaniego/Qwen3.5-2B-GRPO-Data-Code
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset SmolDataEnvs: https://huggingface.co/datasets/FineEnvs/SmolDataEnvs
- Dataset MBPP: https://huggingface.co/datasets/google-research-datasets/mbpp
- Ejemplo de TRL `mopd_environments`: https://github.com/huggingface/trl/tree/main/examples/mopd_environments
- Script de evaluacion: https://github.com/huggingface/trl/tree/main/examples/mopd_environments/evaluate.py
