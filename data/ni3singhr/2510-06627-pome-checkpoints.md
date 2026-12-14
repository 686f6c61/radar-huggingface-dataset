# Ni3SinghR/2510.06627-pome-checkpoints

## Resumen

POME-edited checkpoints es un conjunto de tres checkpoints derivados de `meta-math/MetaMath-Mistral-7B` mediante la aplicacion de la edicion POME descrita en el articulo arXiv:2510.06627. No se trata de un modelo entrenado desde cero ni de un fine-tuning adicional, sino de una transformacion de pesos post-hoc: se calcula la diferencia entre los pesos del modelo fine-tuneado y los del modelo preentrenado, se descompone en valores singulares en float64, se sustituyen dichos valores por una constante, se conserva la mitad superior del rango y el resultado se suma de nuevo a los pesos preentrenados. No intervienen datos ni entrenamiento.

El modelo subyacente es MetaMath-Mistral-7B, un Mistral-7B v0.1 afinado para matematicas, de modo que estos checkpoints heredan la arquitectura transformer densa de 7 mil millones de parametros y la ventana de contexto de Mistral-7B v0.1. La relevancia de la publicacion es metodologica: se trata de una reproduccion independiente de los resultados del articulo POME, con codigo, registros por problema y veredicto publicados, y con las metricas medidas sobre los conjuntos de test completos de GSM8K y MATH.

Los tres checkpoints corresponden a factores de escala alpha de 1.0, 1.5 y 2.0, con truncamiento fijo en 0.5 del rango y edicion aplicada exclusivamente a las capas `up_proj`. El checkpoint alpha 1.0 fue el valor seleccionado sobre datos de validacion y es el que sustenta el veredicto de la reproduccion; los otros dos se evaluaron a posteriori. El repositorio ocupa 86,9 GB y contiene pesos en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Mistral-7B v0.1, edicion POME sobre capas up_proj) |
| Parametros totales | 7 mil millones (heredados de MetaMath-Mistral-7B; no confirmado explicitamente en la informacion) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Mistral-7B v0.1) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base MetaMath-Mistral-7B, es decir, un transformer denso de Mistral-7B v0.1 con atencion de ventana deslizante y las innovaciones propias de esa familia. Sobre esa base, la edicion POME no anade capas ni cambia la topologia: modifica los pesos de las capas `up_proj` de la red feed-forward. El procedimiento, tal como lo describe la model card, consiste en tomar la diferencia entre pesos fine-tuneados y preentrenados, calcular su descomposicion en valores singulares en float64, reemplazar los valores singulares por una constante, conservar la mitad superior del rango (truncation 0.5) y sumar el resultado al peso preentrenado. El factor de escala alpha controla la magnitud de la edicion (1.0, 1.5 y 2.0 en los tres checkpoints publicados).

No hay entrenamiento, RLHF, DPO ni datos nuevos involucrados en la generacion de estos checkpoints. El "entrenamiento" relevante es el del modelo base MetaMath-Mistral-7B, que fue afinado sobre datos matematicos derivados de GSM8K y MATH. La innovacion tecnica destacable es precisamente la edicion de pesos libre de datos: se demuestra que es posible recuperar o mejorar parte del rendimiento del fine-tuning manipulando el espectro de la diferencia de pesos, sin reentrenar. La evaluacion se realizo con decodificacion greedy, el prompt de los autores y extraccion de respuesta mediante vLLM 0.7.3 sobre una NVIDIA L40S.

## Capacidades

- Generacion de texto y razonamiento matematico: hereda las capacidades del modelo base MetaMath-Mistral-7B, orientado a la resolucion de problemas de aritmetica y matematicas escolares y de competicion.
- Razonamiento multi-paso: el modelo base esta afinado para producir cadenas de razonamiento antes de la respuesta final, capacidad que se conserva en los checkpoints editados.
- Generacion de codigo: no disponible como capacidad destacada en la informacion proporcionada; depende de lo que conserve el modelo base.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible de forma explicita; el razonamiento multi-paso matematico es la unica capacidad documentada.
- Capacidades multilingues: no disponible; la model card no documenta idiomas.
- Capacidades especiales: no se documentan modos de pensamiento, vision ni audio. La unica particularidad es la edicion de pesos POME con tres valores de alpha.

## Casos de uso

- Investigacion sobre edicion de pesos: estos checkpoints sirven para reproducir y auditar los resultados del articulo POME, comparando el efecto de alpha 1.0, 1.5 y 2.0 sobre el rendimiento en GSM8K y MATH con los registros por problema ya publicados.
- Evaluacion de metodos libres de datos: un equipo que investigue tecnicas de merge o edicion de pesos puede usar estos checkpoints como referencia para medir cuanto rendimiento se recupera sin reentrenar, partiendo de una linea base documentada (78,09 % en GSM8K).
- Benchmarking de infraestructura de inferencia: al ser pesos safetensors de un modelo de 7B, resultan utiles para validar pipelines con vLLM u otros motores, replicando la configuracion del autor (vLLM 0.7.3, decodificacion greedy, L40S).
- Ensenanza y divulgacion: permiten ilustrar de forma practica que la diferencia entre pesos preentrenados y fine-tuneados contiene direcciones de bajo rango relevantes para la tarea, con un caso reproducible de principio a fin.
- Analisis de robustez del fine-tuning: comparar el checkpoint original con las versiones editadas permite estudiar si la edicion preserva el comportamiento en MATH (28,08 % en alpha 1.0 frente a 27,68 % del original) y como afecta a otras tareas no evaluadas.
- Punto de partida para experimentos propios: un investigador puede aplicar la misma receta POME a otros pares de modelos (preentrenado y fine-tuneado) usando el codigo publicado como plantilla, con estos checkpoints como control de referencia.

## Benchmarks y rendimiento

| Checkpoint | Alpha | GSM8K (test completo, 1.319 problemas) | MATH (test completo, 5.000 problemas) |
|---|---|---|---|
| Checkpoint original publicado | ninguno | 78,09 % | 27,68 % |
| `alpha_1_0` | 1.0 | 77,26 % | 28,08 % |
| `alpha_1_5` | 1.5 | 78,70 % | no ejecutado |
| `alpha_2_0` | 2.0 | 78,77 % | no ejecutado |

Condiciones de evaluacion: prompt de los autores, decodificacion greedy, extraccion de respuesta mediante vLLM 0.7.3 sobre una NVIDIA L40S. Alpha 1.0 se selecciono sobre los primeros 300 problemas del split de entrenamiento de GSM8K como datos de validacion; los valores 1.5 y 2.0 se evaluaron despues y no se usaron para elegir el valor. No se han publicado otros benchmarks (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada. Para un transformer denso de 7B en precision completa (fp16/bf16) se requiere del orden de 14-16 GB de VRAM solo para pesos, mas cache KV; en cuantizacion de 8 bits o 4 bits el requisito baja sustancialmente, aunque los checkpoints publicados solo estan en safetensors sin cuantizar.
- GPU recomendadas: el autor evaluo sobre una NVIDIA L40S (48 GB). Cualquier GPU con al menos 16-24 GB de VRAM deberia poder cargar el modelo en bf16, aunque la informacion no lo confirma.
- Cabe en GPU de consumo: probablemente si en tarjetas con 24 GB o mas (RTX 3090, RTX 4090) en bf16, y en tarjetas de 16 GB con cuantizacion; no confirmado en la informacion.
- Opciones de despliegue: vLLM 0.7.3 es el motor documentado por el autor. No se mencionan llama.cpp, Ollama ni TGI, aunque al ser safetensors de un modelo Mistral-7B son compatibles con las herramientas habituales previa conversion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K | MATH | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| POME alpha 1.0 (este repo) | 7B | no disponible | 77,26 % | 28,08 % | MIT | safetensors en HF |
| MetaMath-Mistral-7B (base) | 7B | no disponible | 78,09 % | 27,68 % | MIT (segun este repo) | safetensors en HF |
| Mistral-7B v0.1 (preentrenado) | 7B | no disponible | no disponible | no disponible | Apache 2.0 (no confirmado en esta informacion) | safetensors en HF |

La comparativa se limita al modelo base y al preentrenado del que deriva, ya que la informacion proporcionada no incluye datos de otros modelos matematicos comparables. Los valores de GSM8K y MATH del modelo base y de los checkpoints editados proceden de la misma evaluacion del autor, por lo que son directamente comparables entre si.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion proporcionada; al heredar el modelo base, arrastra los sesgos de Mistral-7B v0.1 y de los datos matematicos de MetaMath.
- Riesgo de alucinacion: no evaluado en la informacion; el modelo base esta afinado para matematicas y puede producir razonamientos plausibles con resultados incorrectos, especialmente fuera de GSM8K y MATH.
- Limitaciones de contexto e idioma: la model card no documenta la ventana de contexto ni los idiomas soportados; se asume la del modelo base, sin confirmacion.
- Restricciones de licencia: el repo declara licencia MIT, pero conviene verificar la licencia del modelo base MetaMath-Mistral-7B y de Mistral-7B v0.1 antes de uso comercial, ya que la informacion proporcionada no aclara la cadena completa de licencias.
- Caveat de produccion: los checkpoints alpha 1.5 y 2.0 solo se evaluaron en GSM8K, no en MATH; no hay garantia de que su comportamiento se generalice mas alla de esa metrica.
- Caveat de evaluacion: los resultados proceden de una unica configuracion (prompt de los autores, greedy, vLLM 0.7.3, L40S) y de una reproduccion independiente con cero descargas y cero likes en el momento de la consulta, por lo que la validacion externa es practicamente nula.
- Naturaleza del artefacto: no es un modelo nuevo ni un fine-tuning; es una edicion de pesos. No debe presentarse como un modelo con capacidades adicionales respecto al base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Ni3SinghR/2510.06627-pome-checkpoints
- Space con la reproduccion completa (codigo, registros por problema, logs y veredicto): https://huggingface.co/spaces/Ni3SinghR/2510.06627-pome
- Articulo POME: arXiv:2510.06627
- Modelo base: https://huggingface.co/meta-math/MetaMath-Mistral-7B
- Modelo preentrenado de referencia: https://huggingface.co/mistralai/Mistral-7B-v0.1
