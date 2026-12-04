# strangelab/llmlingua-2-xlm-roberta-large-meetingbank-fp16-storage

## Resumen

LLMLingua-2 XLM-R Large con almacenamiento FP16 es un empaquetado nativo para Transformers del checkpoint LLMLingua-2 XLM-R Large de Microsoft, publicado por el usuario strangelab. No se trata de un modelo generativo, sino de un clasificador de tokens (token-classification) entrenado para comprimir prompts: recibe un texto de entrada y decide que tokens son prescindibles, de modo que un LLM posterior pueda procesar la version comprimida con menos coste y latencia. El modelo base es microsoft/llmlingua-2-xlm-roberta-large-meetingbank, y esta variante se limita a reducir el peso de descarga mediante almacenamiento en FP16.

La arquitectura subyacente es XLM-RoBERTa large, un transformer encoder multilingue con 558.945.282 parametros. El cambio principal de este repositorio es el formato de los pesos: la descarga pasa de 2,24 GB a 1,12 GB porque la mayoria de las matrices usan FP16, mientras que el clasificador y los tensores pequenos conservan el dtype original. El cargador estandar de LLMLingua en CPU sigue calculando en float32, por lo que la compresion resultante es practicamente identica a la del checkpoint original.

Es relevante ahora porque la compresion de prompts es una palanca directa de ahorro en pipelines RAG y de agentes con contexto largo. Este paquete permite desplegar LLMLingua-2 en CPU con la mitad de ancho de banda de descarga y sin necesidad de codigo remoto (`trust_remote_code: False`), lo que simplifica su integracion en entornos con restricciones de red o de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa large (transformer encoder) para token-classification |
| Parametros totales | 558.945.282 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (depende de la configuracion de XLM-R; no se especifica en la informacion) |
| Tipos de cuantizacion | almacenamiento FP16 en la mayoria de matrices; clasificador y tensores pequenos en dtype original; computo en float32 con el cargador CPU de LLMLingua |
| Idiomas soportados | no disponible (el checkpoint base XLM-R es multilingue; la model card no detalla la lista) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tamano del repo | 1,1 GB (descarga de pesos: 1,12 GB frente a 2,24 GB del original) |
| Pipeline | token-classification |
| Libreria | transformers (probado con 4.57.6) |
| Modelo base | microsoft/llmlingua-2-xlm-roberta-large-meetingbank |

## Arquitectura y entrenamiento

El modelo es un encoder XLM-RoBERTa large adaptado a una tarea de etiquetado de tokens: cada token del prompt recibe una prediccion sobre si debe conservarse o eliminarse. LLMLingua-2 reformula la compresion de prompts como clasificacion de tokens supervisada con datos destilados de un modelo mayor, en lugar del enfoque de perplexity usado en LLMLingua-1. El checkpoint base esta especializado en el dominio MeetingBank, segun indica su nombre.

Esta variante no reentrena ni modifica la arquitectura: solo cambia el almacenamiento de pesos a FP16 para reducir el tamano de descarga. Segun la model card, el texto comprimido coincidio con el del XLM-R original en 404 de 408 comparaciones de pasaje y tasa, en siete idiomas, sin perder ningun span de respuesta que el modelo original retuviera. Ambas pruebas se hicieron con LLMLingua 0.2.2 en CPU a tasas de compresion de 0,4 y 0,65. No se dispone de informacion sobre el numero de tokens de entrenamiento ni sobre la composicion exacta del dataset en la informacion proporcionada.

## Capacidades

- Compresion de prompts: elimina tokens redundantes de un texto conservando la informacion relevante, con una tasa de compresion configurable (por ejemplo, 0,65).
- Clasificacion de tokens a nivel de palabra/subpalabra para decidir que fragmentos mantener.
- Funcionamiento en CPU: el cargador estandar de LLMLingua calcula en float32, sin requerir GPU.
- Multilingue: el checkpoint base XLM-R es multilingue y la validacion de la model card cubre siete idiomas.
- Integracion con LLMLingua 0.2.2 mediante `PromptCompressor` con `use_llmlingua2=True`.
- No soporta generacion de texto, tool calling, razonamiento multi-paso ni capacidades de vision o audio: es exclusivamente un componente de preprocesado.

## Casos de uso

- Reduccion de coste en pipelines RAG: comprimir los fragmentos recuperados antes de enviarlos al LLM generador, recortando tokens de entrada y coste por llamada sin perder los spans de respuesta relevantes.
- Atencion al cliente con contexto largo: comprimir historiales de conversacion multi-turno antes de pasarlos al modelo de respuesta, manteniendo los datos clave del cliente y reduciendo la ventana consumida.
- Agentes con memoria: condensar el estado acumulado de un agente (observaciones, resultados de herramientas) antes de cada paso, para que quepa en el contexto del LLM sin truncar informacion critica.
- Procesamiento de actas y reuniones: dado el entrenamiento en MeetingBank, es adecuado para comprimir transcripciones y resumenes de reuniones antes de tareas de extraccion o resumen.
- Despliegue en entornos sin GPU: al ejecutarse en CPU con pesos FP16, permite incorporar compresion de prompts en servidores modestos o contenedores sin acelerador.
- Reduccion de ancho de banda en despliegues distribuidos: la descarga de 1,12 GB frente a 2,24 GB facilita el empaquetado en imagenes Docker y el arranque en frio en entornos con red limitada.
- Preprocesado en pipelines de evaluacion: comprimir conjuntos de prompts de forma reproducible (SQuAD, XQuAD) para medir el impacto de la compresion en la calidad de respuesta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica aportada es la comparacion de fidelidad con el checkpoint original: coincidencia en 404 de 408 comparaciones de pasaje y tasa en siete idiomas, con tasas de 0,4 y 0,65, sin perdida de spans de respuesta respecto al modelo original.

## Requisitos de hardware

- VRAM: no requiere GPU; el flujo documentado usa `device_map="cpu"`.
- Memoria RAM: el repo pesa 1,1 GB y los pesos se cargan en float32 para el computo, por lo que conviene reservar en torno a 2-3 GB de RAM para el proceso.
- GPU recomendadas: no aplica para el flujo documentado; cualquier GPU con suficiente memoria podria alojar el modelo, pero no se documenta ese escenario.
- Cabe en cualquier equipo de consumo: el modelo esta pensado para CPU.
- Opciones de despliegue: libreria `llmlingua` 0.2.2 con `transformers` 4.57.6 y `sentencepiece`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| strangelab/llmlingua-2-xlm-roberta-large-meetingbank-fp16-storage | 558.945.282 | no disponible | Compresion de prompts (token-classification) | MIT | Hugging Face, 26 descargas |
| microsoft/llmlingua-2-xlm-roberta-large-meetingbank | mismo checkpoint base | no disponible | Compresion de prompts | MIT (segun el modelo base) | Hugging Face |
| LLMLingua-1 (basado en perplexity) | no disponible | no disponible | Compresion de prompts sin entrenamiento supervisado | MIT | Repositorio de Microsoft |

La diferencia practica frente al checkpoint de Microsoft es el tamano de descarga (1,12 GB frente a 2,24 GB) con una fidelidad de compresion casi identica segun la model card. Frente a LLMLingua-1, LLMLingua-2 sustituye la seleccion por perplexity por un clasificador supervisado, lo que segun el paper reduce la latencia de compresion.

## Limitaciones y advertencias

- No es un LLM: no genera texto ni responde preguntas; solo etiqueta tokens para comprimir prompts.
- La validacion de fidelidad se limita a 408 comparaciones en siete idiomas y dos tasas de compresion; no cubre todos los dominios ni tasas.
- El checkpoint base esta especializado en MeetingBank; su comportamiento en otros dominios (codigo, textos tecnicos, conversaciones) no esta documentado.
- La lista de idiomas soportados no se detalla en la model card, aunque el modelo base XLM-R es multilingue.
- Riesgo de eliminar informacion relevante si se usan tasas de compresion agresivas; la model card solo valida 0,4 y 0,65.
- El computo en float32 con el cargador CPU implica que el ahorro de FP16 afecta al almacenamiento y a la descarga, no necesariamente a la memoria en tiempo de ejecucion.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones del checkpoint base de Microsoft.
- Repositorio con muy poca traccion (26 descargas, 0 likes) y sin mantenimiento documentado; no hay garantias de soporte.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/strangelab/llmlingua-2-xlm-roberta-large-meetingbank-fp16-storage
- Checkpoint base: https://huggingface.co/microsoft/llmlingua-2-xlm-roberta-large-meetingbank/tree/ebaba9b0e874dadd3003ffcff828e4397e568089
- Paper de LLMLingua-2: https://arxiv.org/abs/2403.12968
- SQuAD: https://rajpurkar.github.io/SQuAD-explorer/
- XQuAD: https://github.com/google-deepmind/xquad
