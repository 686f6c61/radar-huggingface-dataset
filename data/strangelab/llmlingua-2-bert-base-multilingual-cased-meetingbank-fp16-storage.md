# strangelab/llmlingua-2-bert-base-multilingual-cased-meetingbank-fp16-storage

## Resumen

LLMLingua-2 multilingual BERT con almacenamiento FP16 es un paquete nativo de Transformers del checkpoint LLMLingua-2 de Microsoft (variante BERT base multilingue entrenada sobre MeetingBank), publicado por el usuario strangelab. No es un modelo generativo: es un clasificador de tokens (token-classification) que actua como compresor de prompts, prediciendo que tokens de un texto de entrada pueden eliminarse sin perder informacion semantica relevante. Se integra en la libreria LLMLingua mediante la clase `PromptCompressor` con `use_llmlingua2=True`.

La aportacion concreta de esta publicacion es el almacenamiento de los pesos en FP16: el fichero de pesos pasa de 709,39 MB a 354,71 MB, manteniendo la inferencia en float32 cuando se usa el cargador estandar de LLMLingua en CPU. El modelo base tiene 177.341.186 parametros y arquitectura BERT base multilingue (12 capas, hidden size 768, 12 cabezas de atencion), con licencia Apache 2.0.

Su relevancia practica es doble: reduce el coste de almacenamiento y distribucion del compresor de prompts, y permite comprimir contexto antes de enviarlo a un LLM grande, lo que disminuye tokens de entrada y latencia en pipelines RAG o de atencion al cliente. El autor reporta paridad funcional con el checkpoint original en pruebas controladas sobre SQuAD y XQuAD.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT base multilingue (transformer encoder, token classification) |
| Parametros totales | 177.341.186 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (limitada por BERT base, tipicamente 512 tokens) |
| Tipos de cuantizacion | FP16 en almacenamiento de pesos; computo en float32 con el cargador estandar |
| Idiomas soportados | multilingue (modelo base BERT multilingual cased); lista explicita no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 0,4 GB; fichero de pesos de 354,71 MB) |

## Arquitectura y entrenamiento

El modelo es un BERT base multilingue (cased) adaptado a clasificacion de tokens para la tarea de compresion de prompts de LLMLingua-2. La innovacion de LLMLingua-2 frente a la primera version es formular la compresion como una tarea de clasificacion token a token supervisada con destilacion desde un LLM grande, en lugar de usar perplejidad de un modelo causal. El checkpoint concreto fue entrenado sobre MeetingBank, un corpus de transcripciones de reuniones, segun indica el nombre del modelo base.

Esta publicacion no reentrena el modelo: solo cambia el formato de almacenamiento de los pesos a FP16. El autor indica que el cargador CPU estandar de LLMLingua calcula en float32, por lo que la inferencia no se ejecuta en media precision salvo que se configure explicitamente. No se dispone de informacion sobre el numero exacto de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO; el paper de LLMLingua-2 (arXiv:2403.12968) es la referencia para esos detalles.

## Capacidades

- Compresion de prompts: elimina tokens redundantes de un texto de entrada segun una tasa objetivo (`rate`), devolviendo el prompt comprimido.
- Clasificacion de tokens a nivel de palabra/subpalabra para decidir que conservar.
- Funcionamiento multilingue: el autor reporta pruebas en espanol, aleman, chino, arabe, hindi y ruso ademas de ingles.
- Integracion directa con la libreria LLMLingua (`PromptCompressor`), sin necesidad de codigo personalizado.
- Ejecucion en CPU: pensado para desplegarse sin GPU, con `device_map="cpu"`.
- Preservacion de estructura en entradas tipo JSON: el autor reporta que una sonda JSON produjo resultados identicos entre el modelo compacto y el original, mientras que el compresor de texto generico no preservo los campos.
- No genera texto, no razona, no hace tool calling ni soporta agentes: es exclusivamente un compresor.

## Casos de uso

- Reduccion de coste en pipelines RAG: comprimir los fragmentos recuperados antes de insertarlos en el prompt del LLM generativo, recortando tokens de entrada y por tanto coste por llamada.
- Atencion al cliente automatizada: comprimir el historial de conversacion multi-turno para mantener el contexto relevante dentro de la ventana del modelo principal y reducir latencia.
- Procesamiento de transcripciones de reuniones: el checkpoint esta entrenado sobre MeetingBank, por lo que es adecuado para condensar actas y notas de reunion antes de resumirlas con un LLM.
- Preprocesado en entornos sin GPU: al ejecutarse en CPU, encaja en servicios de backend modestos o funciones serverless donde no hay acelerador disponible.
- Compresion de prompts multilingue: util en productos con usuarios en varios idiomas, dado el soporte del BERT multilingue y las pruebas reportadas en seis idiomas.
- Reduccion de almacenamiento en despliegues edge: el paquete FP16 ocupa la mitad que el original (354,71 MB frente a 709,39 MB), lo que facilita distribuirlo en contenedores o dispositivos con disco limitado.
- Normalizacion de entradas JSON antes de enviarlas a un LLM: el autor reporta preservacion de campos en una sonda JSON, util para pipelines con payloads estructurados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor unicamente reporta pruebas de paridad funcional entre el modelo compacto y el original:

| Prueba | Coincidencias | Total |
|---|---|---|
| SQuAD (pasajes y tasas) | 192 | 192 |
| XQuAD (es, de, zh, ar, hi, ru) | 215 | 216 |
| Sonda JSON | identico al original | — |

Condiciones: LLMLingua 0.2.2, CPU, tasas de compresion 0,4 y 0,65.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo esta pensado para CPU (`device_map="cpu"`).
- Memoria RAM: el fichero de pesos ocupa 354,71 MB; con el computo en float32 el consumo en memoria es mayor, del orden de varios cientos de MB.
- GPU recomendadas: no aplica para el caso de uso previsto; puede ejecutarse en GPU si se configura, pero el autor no documenta ese escenario.
- Cabe en cualquier equipo consumer: si, dado el tamano del modelo y su ejecucion en CPU.
- Despliegue: libreria LLMLingua 0.2.2 con Transformers 4.57.6; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no es un modelo generativo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| strangelab/llmlingua-2-bert-base-multilingual-cased-meetingbank-fp16-storage | 177,3 M | no disponible | Compresion de prompts (FP16 storage) | Apache 2.0 | Hugging Face, 20 descargas |
| microsoft/llmlingua-2-bert-base-multilingual-cased-meetingbank | 177,3 M | no disponible | Compresion de prompts | Apache 2.0 | Hugging Face (modelo base) |
| LLMLingua-2 (otros checkpoints de Microsoft) | no disponible | no disponible | Compresion de prompts | Apache 2.0 | Hugging Face |

La diferencia principal frente al checkpoint original es el tamano de almacenamiento (354,71 MB frente a 709,39 MB) y la paridad funcional reportada. No se dispone de datos de rendimiento comparativo con otros compresores de prompts en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no puede usarse para texto, codigo, matematicas ni razonamiento; solo comprime.
- La inferencia se realiza en float32 con el cargador estandar, por lo que el beneficio FP16 es de almacenamiento, no de velocidad ni de memoria en ejecucion.
- El autor reporta una discrepancia en 1 de 216 comparaciones de XQuAD; la paridad no es absoluta.
- Modelo base entrenado sobre MeetingBank: puede rendir peor en dominios muy alejados de reuniones y texto conversacional.
- Lista de idiomas soportados no documentada explicitamente; el soporte multilingue se infiere del BERT base y de las pruebas del autor.
- Longitud de contexto no documentada; al derivar de BERT base, probablemente limitada a 512 tokens, lo que restringe prompts muy largos.
- Riesgo de perdida de informacion al comprimir: la tasa de compresion debe validarse por caso de uso; no se recomienda aplicarla sin evaluacion en tareas sensibles.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los terminos del modelo base de Microsoft y del paper original.
- Publicacion con muy poca traccion (20 descargas, 0 likes) y sin mantenimiento documentado; conviene fijar la version en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/strangelab/llmlingua-2-bert-base-multilingual-cased-meetingbank-fp16-storage
- Checkpoint base: https://huggingface.co/microsoft/llmlingua-2-bert-base-multilingual-cased-meetingbank/tree/5f0c82792b7ea14c6484e015b6a072009496b7f2
- Paper LLMLingua-2: https://arxiv.org/abs/2403.12968
- SQuAD: https://rajpurkar.github.io/SQuAD-explorer/
- XQuAD: https://github.com/google-deepmind/xquad
