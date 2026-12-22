# OraSim/ora_libero_codec

## Resumen

OraSim/ora_libero_codec es un codec de acciones para robótica desarrollado por OraSim, publicado en Hugging Face bajo la librería LeRobot. Se trata de un autoencoder transformer pequeño (25.253.932 parámetros) con un cuantizador escalar finito (FSQ) que tokeniza trayectorias de acción del benchmark LIBERO: convierte 10 acciones de 7 dimensiones (delta del efector final y pinza) en 10 tokens sobre un vocabulario de 4.096 códigos.

El modelo no es una política de control por sí mismo, sino el componente de tokenización de acciones que acompaña a la política OraSim/ora_libero. Su relevancia radica en que permite aplicar técnicas de modelado de lenguaje a datos de robótica: discretizando acciones continuas en tokens, se pueden entrenar políticas autorregresivas o adaptadores LoRA sobre representaciones discretas. El codec es necesario para reentrenar o aplicar LoRA sobre LIBERO, ya que los pesos ya están incluidos en el checkpoint de la política.

El repositorio ocupa 0,1 GB y se distribuye en formato safetensors con licencia Apache 2.0. La model card reporta errores de reconstrucción de posición de 1,5 mm (p50), 3,1 mm (p90) y 5,3 mm (p99), error de rotación p90 de 0,37° y una tasa de fallo de pinza del 0,02%.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Autoencoder transformer con cuantizador escalar finito (FSQ), tipo `ora_fsq` de LeRobot |
| Parametros totales | 25.253.932 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa chunks de 10 acciones / 10 tokens) |
| Tipos de cuantizacion | FSQ con vocabulario de 4.096 codigos (2.838 usados en entrenamiento) |
| Idiomas soportados | no disponible (modelo de acciones, no de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El codec es un autoencoder transformer con cuantizador escalar finito (FSQ) que mapea chunks de 10 acciones LIBERO de 7 dimensiones a 10 tokens discretos sobre un vocabulario de 4.096 códigos. La cuantización FSQ evita el colapso de códigos típico de los VQ-VAE con codebook aprendido, y en este caso el codec utiliza 2.838 de los 4.096 códigos disponibles.

El entrenamiento se realizó con el comando `python -m ora_ft.train_codec --chunk 10 --tokens 10` desde el repositorio OraSim en GitHub. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO (no aplicables a un codec de acciones). La métrica clave de calidad es la reconstrucción: al reproducir las acciones a través del codec, 93 de 100 demostraciones de LIBERO-Goal siguen teniendo éxito, frente a 94 con las acciones originales y 63 con el codec publicado por Ora.

## Capacidades

- Tokenización y detokenización de acciones robóticas de 7 dimensiones (delta del efector final y pinza) en chunks de 10 pasos.
- Compresión de acciones continuas a 10 tokens discretos con vocabulario de 4.096 códigos.
- Reconstrucción de alta fidelidad: error de posición p50 de 1,5 mm, p90 de 3,1 mm y p99 de 5,3 mm; error de rotación p90 de 0,37°; fallo de pinza del 0,02%.
- Integración con el ecosistema LeRobot mediante el tipo de política `ora`.
- Soporte para fine-tuning adicional sobre LIBERO y para carga de adaptadores LoRA.
- No soporta generación de texto, visión, audio ni tool calling: es un componente específico de tokenización de acciones.

## Casos de uso

- Fine-tuning de políticas robóticas sobre LIBERO: el codec permite reentrenar la política OraSim/ora_libero sobre nuevas demostraciones del benchmark, tokenizando las acciones de entrenamiento con el mismo esquema FSQ.
- Carga de adaptadores LoRA: al ser el codec el componente que define el espacio de tokens de acción, es imprescindible para aplicar adaptadores LoRA entrenados sobre la política base.
- Investigación en políticas autorregresivas de robótica: al discretizar acciones en tokens, se pueden aplicar técnicas de modelado de lenguaje (predicción de siguiente token) a control robótico.
- Evaluación de fidelidad de reconstrucción: el codec sirve para medir cuánto se degrada el éxito de una tarea al pasar las acciones por el cuantizador (93/100 frente a 94/100 en LIBERO-Goal).
- Compresión de datasets de demostraciones: reducir trayectorias continuas a secuencias de tokens discretos para almacenamiento o entrenamiento más eficiente.
- Reproducción de experimentos de OraSim: el codec es necesario para replicar los resultados publicados del sistema OraSim en LIBERO.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Error de posicion p50 | 1,5 mm |
| Error de posicion p90 | 3,1 mm |
| Error de posicion p99 | 5,3 mm |
| Error de rotacion p90 | 0,37° |
| Fallo de pinza | 0,02% |
| Codigos usados | 2.838 de 4.096 |
| Exito en LIBERO-Goal (acciones reconstruidas) | 93/100 |
| Exito en LIBERO-Goal (acciones originales) | 94/100 |
| Exito en LIBERO-Goal (codec de Ora) | 63/100 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ya que el modelo no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (25,3 M de parámetros, ~101 MB de pesos), y ~50 MB en fp16.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; también funciona en CPU.
- Cabe en cualquier GPU consumer y en CPU.
- Opciones de despliegue: LeRobot (`lerobot-train` con `--policy.type=ora --policy.action_codec=OraSim/ora_libero_codec`), y carga directa de safetensors con PyTorch.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo, la inferencia es de milisegundos en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OraSim/ora_libero_codec | 25,3 M | chunks de 10 acciones | 93/100 exito LIBERO-Goal | Apache 2.0 | Hugging Face |
| Codec de Ora (referencia en model card) | no disponible | no disponible | 63/100 exito LIBERO-Goal | no disponible | no disponible |
| Otros codecs de acciones LeRobot (FSQ/VQ) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para una comparativa más detallada con alternativas concretas.

## Limitaciones y advertencias

- Es un codec de acciones, no un modelo de lenguaje: no genera texto, no tiene capacidades multilingües ni de visión.
- El error de reconstrucción implica una pérdida de fidelidad (1,5 mm p50, 5,3 mm p99): puede afectar a tareas que requieran precisión sub-milimétrica.
- El éxito en LIBERO-Goal cae de 94/100 a 93/100 al pasar por el codec, una degradación pequeña pero no nula.
- Está especializado en el formato de acciones de LIBERO (7-D, chunks de 10): no es directamente transferible a otros robots o espacios de acción sin reentrenamiento.
- La model card no detalla el dataset de entrenamiento ni posibles sesgos; al ser un modelo entrenado sobre demostraciones de LIBERO, hereda la distribución de esas tareas.
- Aunque la licencia es Apache 2.0 (permite uso comercial), el uso en producción fuera del benchmark LIBERO requeriría validación adicional.
- No se han publicado resultados de benchmarks estándar de modelos de lenguaje, por lo que no es comparable con LLM.

## Enlaces

- Hugging Face: https://huggingface.co/OraSim/ora_libero_codec
- Política asociada: https://huggingface.co/OraSim/ora_libero
- Repositorio GitHub de OraSim: https://github.com/yunbeiz/OraSim
