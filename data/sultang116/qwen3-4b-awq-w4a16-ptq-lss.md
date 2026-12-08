# Sultang116/Qwen3-4B-AWQ-W4A16-PTQ-LSS

## Resumen

Qwen3-4B-AWQ-W4A16-PTQ-LSS es un checkpoint cuantizado del modelo Qwen/Qwen3-4B, publicado por el usuario Sultang116. Se trata de una cuantizacion weight-only de 4 bits (W4A16) mediante el algoritmo AWQ, generada con las herramientas llm-compressor 0.14.0.1 y compressed-tensors 0.19.0. El resultado es un modelo de 4.022.468.096 parametros (practicamente identico al original, ya que la cuantizacion no elimina parametros) almacenado en un repositorio de 2,7 GB, lo que supone una reduccion sustancial frente a los aproximadamente 8 GB del checkpoint en bfloat16.

El proposito declarado por el autor es estrictamente de investigacion: medir como la cuantizacion post-entrenamiento weight-only (RTN, GPTQ y AWQ a 8 y 4 bits) altera el comportamiento de modelos de lenguaje empleados en simulacion social, concretamente en tareas de prediccion de respuestas a encuestas y de efectos de tratamiento, comparando siempre contra el modelo base en bfloat16. No es un modelo afinado ni evaluado para otros usos.

La relevancia actual del checkpoint es doble. Por un lado, ofrece una receta reproducible y documentada (recipe.yaml, agent30_build.json, hashes SHA-256 por fichero y un fingerprint global ckpt_sha) de una cuantizacion AWQ sobre un modelo pequeno y de licencia permisiva como Qwen3-4B. Por otro, cuantifica el coste en calidad de forma explicita: la perplejidad de tokens en WikiText-2 sube de 13,645 a 15,043, un incremento del 10,24 por ciento. Esa transparencia en la medicion de la degradacion es poco habitual en checkpoints cuantizados publicados en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-4B); pesos cuantizados con compressed-tensors en formato pack-quantized |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen3-4B) |
| Tipos de cuantizacion | AWQ W4A16: pesos int4, grupo de 128, simetrico, observer memoryless_minmax; activaciones en bfloat16; lm_head excluido y mantenido en bfloat16 |
| Idiomas soportados | no disponible (los del modelo base Qwen3-4B; la calibracion se hizo con C4 en ingles) |
| Licencia | Apache-2.0 (heredada de Qwen/Qwen3-4B) |
| Formato de pesos | safetensors con compresion compressed-tensors (pack-quantized); compatible con vLLM |

## Arquitectura y entrenamiento

El checkpoint no entrena desde cero: parte de la revision 1cfa9a7208912126459214e8b04321603b3df60c de Qwen/Qwen3-4B y aplica una cuantizacion AWQ weight-only. La configuracion concreta es de 4 bits enteros por peso, agrupados en bloques de 128 con estrategia de grupo y simetria, usando el observer memoryless_minmax para determinar los rangos. Las activaciones permanecen en bfloat16 (A16), de modo que solo se comprime el almacenamiento y el ancho de banda de pesos, no las operaciones de activacion. La capa lm_head queda excluida de la cuantizacion y se conserva en bfloat16.

El proceso AWQ emplea duo_scaling activado y una rejilla de busqueda de n_grid igual a 20, con los mapeos de suavizado por defecto: input_layernorm hacia q/k/v, v_proj hacia o_proj, post_attention_layernorm hacia gate/up y up_proj hacia down_proj. La calibracion se realizo con 128 secuencias de 2048 tokens extraidas de C4 en ingles (allenai/c4, fichero en/c4-train.00000-of-01024.json.gz), usando ventanas aleatorias de 2048 tokens al estilo del cargador de C4 del paper de GPTQ. La model card documenta ademas un cambio en memoria durante la calibracion en AWQModifier._run_samples, que conserva solo output[0] sin alterar los valores devueltos, registrado en agent30_build.json. El checkpoint se verifico cargando y generando con vLLM 0.25.0 usando el kernel Marlin.

## Capacidades

- Generacion de texto autoregresiva, heredada del modelo base Qwen3-4B.
- Razonamiento y matematicas basicas propias de un modelo de 4B parametros (sin evaluacion especifica en este checkpoint).
- Generacion de codigo, sujeta a la degradacion introducida por la cuantizacion de 4 bits.
- Soporte de tool calling y function calling: no documentado en la model card de este checkpoint; depende del modelo base.
- Soporte de agentes y razonamiento multi-paso: no documentado en este checkpoint.
- Capacidades multilingues: no documentadas; la calibracion se hizo exclusivamente con texto en ingles, lo que puede sesgar la calidad fuera de ese idioma.
- Capacidades especiales (modo thinking, vision, audio): no disponibles en la informacion proporcionada.
- Inferencia eficiente en vLLM con kernel Marlin, que es la unica ruta de ejecucion verificada por el autor.

## Casos de uso

- Estudio de cuantizacion post-entrenamiento: el caso de uso declarado. Sirve para comparar, junto a las variantes RTN, GPTQ y AWQ a 8 y 4 bits, como cambia el comportamiento del modelo en tareas de simulacion social frente al base en bfloat16.
- Prediccion de respuestas a encuestas: el checkpoint se genero especificamente para medir si la cuantizacion altera la distribucion de respuestas generadas en encuestas sinteticas, comparando agregados contra el modelo sin cuantizar.
- Estimacion de efectos de tratamiento: dentro del mismo estudio, permite evaluar si un LLM cuantizado reproduce efectos causales estimados con el modelo completo en escenarios de simulacion.
- Despliegue con restricciones de memoria: con 2,7 GB de pesos, cabe en GPUs de consumo con 8 GB o mas, lo que permite servir un modelo de 4B en hardware modesto mediante vLLM.
- Prototipado de pipelines de generacion de texto: util para validar integraciones con vLLM y el kernel Marlin antes de pasar a un checkpoint de mayor calidad.
- Reproduccion de la receta AWQ: recipe.yaml y agent30_build.json permiten replicar la cuantizacion sobre otras revisiones o modelos, como referencia metodologica.
- Verificacion de integridad en entornos de investigacion: los hashes SHA-256 por fichero y el ckpt_sha permiten comprobar que el checkpoint descargado es identico al publicado.

## Benchmarks y rendimiento

El unico dato de calidad publicado es la perplejidad de tokens en WikiText-2 raw test, con ventanas no solapadas de 2048 tokens, siguiendo la metodologia de los papers de GPTQ y AWQ.

| Modelo | Perplejidad de tokens | Incremento |
|---|---|---|
| Qwen3-4B (bf16) | 13,645 | — |
| Qwen3-4B-AWQ-W4A16-PTQ-LSS | 15,043 | +10,24 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,7 GB solo para pesos; con cache KV y overhead de vLLM, el consumo real sera mayor y dependera de la longitud de contexto y del tamano de lote.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para uso basico; A100 o H100 para lotes grandes y contextos largos.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas (por ejemplo, RTX 3060 Ti, RTX 4060, RTX 4070), siempre que el contexto y el lote se mantengan moderados.
- Opciones de despliegue: vLLM es la unica ruta verificada por el autor (vLLM 0.25.0, kernel Marlin). El formato compressed-tensors pack-quantized no es directamente compatible con llama.cpp u Ollama sin conversion previa.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-AWQ-W4A16-PTQ-LSS | 4,02 B | no disponible | AWQ W4A16 | Apache-2.0 | Hugging Face, vLLM |
| Qwen/Qwen3-4B (bf16) | 4,02 B | no disponible | ninguna | Apache-2.0 | Hugging Face |
| Variantes GPTQ o AWQ de Qwen3-4B de otros autores | 4,02 B | no disponible | GPTQ o AWQ int4 | Apache-2.0 | Hugging Face |

La comparativa cuantitativa con alternativas concretas no esta disponible en la informacion proporcionada; el checkpoint solo se compara contra su propio modelo base en el benchmark de perplejidad.

## Limitaciones y advertencias

- Degradacion medible de calidad: la perplejidad en WikiText-2 aumenta un 10,24 por ciento respecto al modelo en bfloat16, lo que puede traducirse en peor coherencia y mayor tasa de error en tareas generativas.
- Checkpoint de investigacion: el autor declara explicitamente que no esta afinado ni evaluado para usos distintos de la simulacion social; no debe asumirse calidad en produccion.
- Calibracion solo en ingles: el conjunto de calibracion es C4 en ingles, lo que puede degradar de forma desigual el rendimiento en castellano u otros idiomas.
- Sesgos: no documentados en la model card; hereda los del modelo base Qwen3-4B, no evaluados aqui.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; previsiblemente igual o superior al del modelo base por la cuantizacion de 4 bits.
- Limitaciones de contexto e idioma: no documentadas en este checkpoint; dependen del modelo base.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el autor no garantiza idoneidad para produccion y el aviso de uso previsto limita la responsabilidad.
- Compatibilidad de despliegue limitada: solo verificada con vLLM 0.25.0 y kernel Marlin; otras herramientas requieren conversion.
- Popularidad nula: cero descargas y cero likes en el momento de la consulta, sin validacion independiente por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sultang116/Qwen3-4B-AWQ-W4A16-PTQ-LSS
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Codigo del estudio (anonimo): https://anonymous.4open.science/r/ptq-lss-6112
- Dataset de calibracion: https://huggingface.co/datasets/allenai/c4
