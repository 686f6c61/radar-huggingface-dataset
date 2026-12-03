# TensorFold/Qwen3.8-27B-TFQ-Pro

## Resumen

Qwen3.8-27B-TFQ-Pro es una cuantizacion del modelo Qwen/Qwen3.8-27B publicada por TensorFold bajo el esquema propietario TFQ3 (TensorFold Quantization 3), en su variante "Pro". El repositorio esta etiquetado con `qwen3_5`, `apple-silicon` y `metal`, lo que indica que el objetivo del artefacto es la inferencia optimizada en hardware de Apple (chips de la serie M) mediante el backend Metal, y no en GPUs NVIDIA. La licencia declarada es Apache 2.0, heredada del modelo base.

El dato mas relevante para cualquier evaluacion es que el checkpoint esta retirado: la propia model card indica que los pesos se han retirado temporalmente por un problema detectado y que se publicara un reemplazo verificado. El repositorio figura con un tamano de 0.0 GB, lo que es coherente con la ausencia de pesos. Cualquier descarga o prueba de rendimiento es, por tanto, imposible en el momento de redactar esta ficha.

La ficha se limita a documentar lo que el autor declara y a marcar como "no disponible" todo aquello que no aparece en la informacion proporcionada: no hay datos sobre el numero de parametros activos, la longitud de contexto, los idiomas soportados, los niveles de cuantizacion ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el modelo base Qwen3.8-27B no esta descrito en la informacion proporcionada) |
| Parametros totales | No disponible (el identificador sugiere 27B, sin confirmacion en la model card) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | TFQ3 en variante Pro (esquema propietario de TensorFold); numero de bits y granularidad no disponibles |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (repositorio de 0.0 GB; pesos retirados) |

## Arquitectura y entrenamiento

No hay informacion en la model card sobre la arquitectura del modelo base ni sobre el proceso de cuantizacion mas alla de la etiqueta TFQ3-Pro. El autor no documenta el numero de bits por peso, el esquema de agrupacion (group size), el tratamiento de las capas de atencion o de las embeddings, ni si se aplica calibracion con datos. Tampoco se indica si la cuantizacion preserva el modo de razonamiento del modelo original.

Los tags `apple-silicon` y `metal` sugieren que el checkpoint se genera y valida para ejecucion en chips M de Apple, probablemente con kernels especificos para el backend Metal. No se especifica que runtime lo consume (llama.cpp, MLX u otro). No hay informacion sobre datos de entrenamiento, numero de tokens, RLHF/DPO ni innovaciones tecnicas del modelo base.

## Capacidades

- Generacion de texto y conversacion: el pipeline declarado es `text-generation` y el tag `conversational` aparece en los metadatos de Hugging Face.
- Razonamiento y codigo: no confirmado en la informacion proporcionada; dependeria de las capacidades del modelo base Qwen3.8-27B, que no se documentan aqui.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (el campo de idiomas figura como no disponible).
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Ejecucion en Apple Silicon: es la unica capacidad diferencial documentada, derivada de los tags del repositorio.

## Casos de uso

- Despliegue local en Mac con chip de la serie M: el artefacto esta pensado para ejecutar un modelo de ~27B en memoria unificada de Apple mediante Metal, lo que permite prototipar sin GPU dedicada. La viabilidad real depende de que se repongan los pesos.
- Evaluacion de esquemas de cuantizacion: util para comparar TFQ3-Pro frente a GGUF o MLX en la misma maquina, midiendo perplejidad y velocidad, una vez disponible el checkpoint.
- Desarrollo offline en portatil: un modelo de este tamano cuantizado permite trabajar sin conexion en tareas de generacion de texto y conversacion, sujeto a la RAM unificada disponible.
- Pruebas de regresion de pipelines de inferencia: sirve como caso de prueba para verificar que un runtime Metal concreto carga y ejecuta correctamente un checkpoint cuantizado no estandar.
- Generacion de texto conversacional en aplicaciones de escritorio para macOS: integrable en apps nativas que ya usan Metal, si el rendimiento y la calidad tras la cuantizacion son aceptables.
- Investigacion sobre degradacion por cuantizacion agresiva: permite medir la perdida de calidad en tareas de razonamiento y codigo respecto al modelo base sin cuantizar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM unificada: no disponible. Para un modelo de ~27B, la huella depende del numero de bits de TFQ3-Pro, que el autor no documenta; no se puede estimar sin ese dato.
- GPU recomendadas: no disponible. El repositorio esta orientado a Apple Silicon (tags `apple-silicon`, `metal`), no a A100, H100 ni RTX 4090.
- Compatibilidad con GPU de consumo: no confirmada. La orientacion declarada es hardware Apple, no CUDA.
- Opciones de despliegue: no disponible. No se especifica si el formato es compatible con llama.cpp, Ollama, MLX, vLLM o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Estado |
|---|---|---|---|---|---|
| TensorFold/Qwen3.8-27B-TFQ-Pro | No disponible (~27B por nombre) | No disponible | TFQ3-Pro (propietario) | Apache 2.0 | Pesos retirados |
| Qwen/Qwen3.8-27B (base) | No disponible (~27B por nombre) | No disponible | No disponible | No disponible en esta ficha | Referencia del autor |
| Cuantizaciones GGUF de modelos ~27B | ~27B | Depende del modelo base | GGUF (estandar, ampliamente soportado) | Segun modelo base | Disponibles habitualmente |
| Cuantizaciones MLX para Apple Silicon | ~27B | Depende del modelo base | MLX | Segun modelo base | Disponibles habitualmente |

La comparacion cuantitativa con alternativas no es posible: no hay datos de rendimiento, contexto ni calidad para este checkpoint, y las alternativas citadas no se han verificado en la informacion proporcionada.

## Limitaciones y advertencias

- Checkpoint retirado: la model card indica que los pesos se han retirado por un problema detectado y que se publicara un reemplazo. El repositorio marca 0.0 GB. No es descargable ni evaluable.
- Esquema de cuantizacion propietario: TFQ3-Pro no es un formato estandar; sin documentacion tecnica no se puede auditar la perdida de calidad ni la reproducibilidad.
- Sin datos de evaluacion: no hay benchmarks, ni comparacion con el modelo base, ni mediciones de perplejidad.
- Soporte de plataforma limitado: la orientacion a Apple Silicon y Metal excluye el despliegue en GPUs NVIDIA sin confirmacion explicita.
- Idiomas no declarados: no se puede garantizar cobertura multilingue ni el comportamiento en castellano.
- Riesgo de alucinacion y sesgos: no documentados por el autor; deben asumirse los del modelo base, que tampoco se describen.
- Uso comercial: la licencia Apache 2.0 del artefacto no exime de verificar las condiciones del modelo base Qwen/Qwen3.8-27B, que no se detallan en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/TensorFold/Qwen3.8-27B-TFQ-Pro
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Licencia del repositorio: https://huggingface.co/TensorFold/Qwen3.8-27B-TFQ-Pro/blob/main/LICENSE
