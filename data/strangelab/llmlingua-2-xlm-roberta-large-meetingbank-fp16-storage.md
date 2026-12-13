# strangelab/llmlingua-2-xlm-roberta-large-meetingbank-fp16-storage

## Resumen

`strangelab/llmlingua-2-xlm-roberta-large-meetingbank-fp16-storage` es un paquete nativo de Transformers del checkpoint XLM-R Large de LLMLingua-2 de Microsoft, reempaquetado por Strange Lab con almacenamiento FP16 en la mayoria de matrices de pesos. No es un modelo generativo: es un clasificador de tokens (token-classification) que actua como compresor de prompts, seleccionando que tokens de una entrada larga deben conservarse para reducir su longitud antes de enviarla a un LLM. El modelo base es `microsoft/llmlingua-2-xlm-roberta-large-meetingbank`, entrenado sobre el dataset MeetingBank para la tarea de compresion supervisada.

La relevancia practica de este reempaquetado es el tamano: la descarga de pesos baja de 2,24 GB a 1,12 GB manteniendo, segun el autor, texto comprimido identico al original en 404 de 408 pares pasaje/tasa de compresion en un panel multilingue de siete idiomas. Esto permite ejecutar la compresion de prompts en CPU de forma local, sin GPU, en aplicaciones que ya dependen del compresor XLM-R Large.

El modelo tiene 558.945.282 parametros y se distribuye bajo licencia MIT. La inferencia se realiza a traves de la libreria `llmlingua` (version 0.2.2 en las pruebas del autor), que carga los pesos y ejecuta el calculo en float32 aunque el almacenamiento sea FP16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa Large con cabeza de clasificacion de tokens (token classification para compresion de prompts) |
| Parametros totales | 558.945.282 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (depende de la configuracion de XLM-RoBERTa Large y del troceado de LLMLingua) |
| Tipos de cuantizacion | Almacenamiento FP16 en la mayoria de matrices; clasificador y tensores pequenos no matriciales conservan el dtype de origen; calculo en float32 con el cargador CPU estandar de LLMLingua |
| Idiomas soportados | no disponible como lista explicita; validado en siete idiomas en el panel de pruebas del autor (SQuAD y XQuAD) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura subyacente es XLM-RoBERTa Large, un transformer encoder multilingue, sobre el que se anade una cabeza de clasificacion de tokens. En LLMLingua-2 el modelo se entrena como clasificador binario por token (conservar o descartar) para la compresion de prompts, en lugar del enfoque generativo de la primera version. El checkpoint de origen es `microsoft/llmlingua-2-xlm-roberta-large-meetingbank`, entrenado sobre MeetingBank, segun indica el nombre del checkpoint base.

Este reempaquetado no reentrena ni modifica la logica del modelo: cambia el almacenamiento de pesos a FP16 para reducir el tamano de descarga y mantiene el clasificador y los tensores no matriciales en su dtype original. El cargador estandar de LLMLingua en CPU realiza el calculo en float32. El autor documenta que el resultado de compresion es identico al stock en 404 de 408 comparaciones de pasaje y tasa de compresion, y que no se perdio ningun span de respuesta retenido por el modelo original en ese panel. No se dispone de informacion sobre el numero de tokens de entrenamiento ni sobre el uso de RLHF o DPO, ya que se trata de un modelo de clasificacion y no generativo.

## Capacidades

- Compresion de prompts multilingue: reduce la longitud de entradas largas seleccionando tokens informativos, con tasas de compresion configurables (probadas 0.4, 0.65 y 0.35 con reserva de digitos).
- Clasificacion de tokens: salida por token que indica que fragmentos conservar.
- Ejecucion en CPU: disenado para funcionar sin GPU mediante el cargador de LLMLingua.
- Soporte de `force_reserve_digit`: opcion para preservar identificadores numericos (numeros de PR, IDs) durante la compresion.
- Integracion con la API `PromptCompressor` de la libreria `llmlingua` (`compress_prompt`).
- No genera texto, no razona, no hace tool calling ni soporta agentes por si mismo; es un componente de preprocesado.

## Casos de uso

- Reduccion de coste de tokens en produccion: insertar el compresor antes de la llamada al LLM para recortar prompts largos y bajar el gasto por token, ejecutandolo en CPU junto al servicio.
- RAG con contexto extenso: comprimir los fragmentos recuperados antes de montar el prompt final, manteniendo los spans relevantes y reduciendo la ventana consumida.
- Despliegue en entornos sin GPU: al ejecutarse en CPU con 1,12 GB de pesos, encaja en contenedores o servidores sin acelerador, a diferencia del checkpoint stock de 2,24 GB.
- Preprocesado de documentacion tecnica: comprimir notas de release, changelogs o documentacion antes de pasarlas a un modelo generativo, con la opcion de reservar digitos para no perder numeros de version o de PR.
- Aplicaciones multilingues: comprimir prompts en varios idiomas aprovechando el encoder XLM-R, validado en siete idiomas en el panel del autor.
- Sustitucion directa del compresor XLM-R Large de Microsoft en pipelines existentes: al ser un paquete nativo de Transformers compatible con la API de LLMLingua, se puede cambiar el `model_name` sin reescribir la logica de compresion.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados de forma independiente):

| Metrica | Valor |
|---|---|
| Descarga de pesos (GB) | 1,12 |
| Descarga de pesos de referencia, stock (GB) | 2,24 |
| Pares pasaje/tasa con texto comprimido identico al stock | 404 / 408 |
| Tasas de compresion probadas | 0,4 y 0,65 |
| IDs de PR presentes, tasa 0,4 por defecto | 72 / 96 |
| IDs de PR presentes, tasa 0,4 con `force_reserve_digit` | 90 / 96 |
| IDs de PR presentes, tasa 0,35 con `force_reserve_digit` | 86 / 96 |
| Tokens de entrada originales (cl100k_base) | 2.030 |
| Tokens de salida, tasa 0,4 por defecto | 879 |
| Tokens de salida, tasa 0,4 con reserva de digitos | 903 |
| Tokens de salida, tasa 0,35 con reserva de digitos | 813 |

El panel multilingue cubre SQuAD y XQuAD en siete idiomas. En la prueba de identificadores se usaron 96 numeros de PR de las notas de release de uv 0.13.15 a 0.13.8, en tres grupos de 32 lineas. La prueba de IDs solo comprueba la presencia del numero como palabra separada, no que la descripcion permanezca asociada al ID correcto.

## Requisitos de hardware

- VRAM: no requiere GPU; el calculo se hace en CPU en float32.
- Memoria RAM: no especificada por el autor; como referencia, el checkpoint stock ocupa 2,24 GB en disco y este 1,12 GB, por lo que la huella en memoria es del orden de unos pocos GB incluyendo el runtime de PyTorch.
- GPU: opcional; el ejemplo del autor usa `device_map="cpu"`.
- Cabe en cualquier equipo consumer: si, al ejecutarse en CPU.
- Despliegue: libreria `llmlingua` 0.2.2 con `transformers` 4.57.6 y `sentencepiece`; no se documentan integraciones con vLLM, TGI u Ollama (no es un modelo generativo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Almacenamiento | Funcion | Licencia |
|---|---|---|---|---|
| strangelab/llmlingua-2-xlm-roberta-large-meetingbank-fp16-storage | 558.945.282 | FP16, 1,12 GB | Compresion de prompts (XLM-R Large) | MIT |
| microsoft/llmlingua-2-xlm-roberta-large-meetingbank | 558.945.282 | dtype original, 2,24 GB | Compresion de prompts (XLM-R Large) | MIT |
| LLMLingua-2 variante mBERT | no disponible en la informacion | no disponible | Compresion de prompts multilingue | MIT |
| LLMLingua (v1, generativo) | no disponible en la informacion | no disponible | Compresion de prompts | MIT |

La comparacion directa disponible es con el checkpoint stock de Microsoft, del que este paquete es una version con almacenamiento FP16 y misma funcionalidad declarada. No se aportan datos de comparacion con otras variantes de LLMLingua-2 en la informacion disponible.

## Limitaciones y advertencias

- No es un modelo generativo: no responde preguntas ni produce texto; solo selecciona tokens para comprimir.
- La prueba de IDs no verifica que la descripcion quede asociada al numero correcto, solo la presencia del numero como palabra separada.
- Con `rate=1.0` ambos checkpoints unieron oraciones adyacentes en 3 fronteras de chunk en una prueba de 250 oraciones; si se necesita el texto original, hay que evitar la compresion.
- La identidad de texto comprimido con el stock se valido en 404 de 408 pares, no en el 100 %; existen diferencias en 4 casos.
- Los resultados de benchmarks son declarados por el autor y estan marcados como no verificados.
- No se documentan sesgos especificos; al derivar de XLM-R entrenado sobre MeetingBank, puede heredar sesgos del corpus de origen.
- La licencia MIT permite uso comercial, pero conviene revisar las condiciones del modelo base de Microsoft.
- El rendimiento en idiomas distintos de los siete probados no esta documentado.
- Depende de versiones concretas de `llmlingua` (0.2.2) y `transformers` (4.57.6); cambios de version pueden alterar el comportamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/strangelab/llmlingua-2-xlm-roberta-large-meetingbank-fp16-storage
- Checkpoint base: https://huggingface.co/microsoft/llmlingua-2-xlm-roberta-large-meetingbank/tree/ebaba9b0e874dadd3003ffcff828e4397e568089
- Paper LLMLingua-2: https://arxiv.org/abs/2403.12968
- SQuAD: https://rajpurkar.github.io/SQuAD-explorer/
- XQuAD: https://github.com/google-deepmind/xquad
- Notas de release de uv 0.13.15: https://github.com/astral-sh/uv/releases/tag/0.13.15
- Informe de chunking upstream: https://github.com/microsoft/LLMLingua/issues/270
- Mediciones y limitaciones del autor: https://huggingface.co/strangelab/llmlingua-2-xlm-roberta-large-meetingbank-fp16-storage/blob/6a772a1653b9e01a846831bd32734682dc7628ef/README.md
