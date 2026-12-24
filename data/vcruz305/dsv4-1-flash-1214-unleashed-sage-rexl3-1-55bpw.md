# vcruz305/DSV4.1-Flash-1214-UNLEASHED-SAGE-REXL3-1.55bpw

## Resumen

DSV4.1-Flash-1214-UNLEASHED-SAGE-REXL3-1.55bpw es una cuantizacion mixta de precision de 1,55 bits por peso (bpw) del checkpoint DeepSeek-V4.1-Flash-1214-DEFUSED-FP8, publicado por el usuario vcruz305 en Hugging Face. El modelo base subyacente es DeepSeek-V4.1-Flash-1214, un transformer de tipo mixture-of-experts (MoE) con torre de vision multimodal, razonamiento en dos modos (Thinking ON / Thinking OFF), capa de memoria Engram y decodificacion especulativa nativa MTP/DSpark con tres capas de draft. El paquete emplea el formato EXL3/REXL3 de ExLlamaV3, con un metodo propietario de cuantizacion de precision mixta llamado SAGE, ademas de una modificacion de pesos de dominio (OBS-DWM) orientada a reducir rechazos innecesarios.

La relevancia del modelo radica en que comprime un checkpoint de aproximadamente 256.600 millones de parametros a un peso GPU residente de unos 108,5 GiB en modo solo texto y 109,4 GiB en modo VLM, lo que permite ejecutarlo en un dispositivo de memoria unificada de clase 128 GB, como una unica NVIDIA DGX Spark. Ademas, el autor declara una concordancia Top-1 del 93,20 % con el checkpoint FP8 de referencia en evaluacion multi-dominio de 44.230 tokens, con un KLD medio de 0,05904.

Es importante destacar que tanto OBS-DWM como SAGE son metodos no publicados, y que el checkpoint ha sido modificado deliberadamente para alterar su comportamiento de rechazo. Esto lo convierte en una pieza interesante para investigacion sobre cuantizacion extrema y comportamiento de modelos, pero con advertencias claras para uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (deepseek_v41), multimodal imagen-texto a texto, con torre de vision, memoria Engram y MTP/DSpark |
| Parametros totales | 256.622.402.002 (segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (segun perfil de memoria KV con q4) |
| Tipos de cuantizacion | EXL3/REXL3 (trellis) a 1,55 bpw, perfil OBS-DWM + SAGE mixed-K |
| Idiomas soportados | no disponible |
| Licencia | MIT (heredada de deepseek-ai/DeepSeek-V4.1-Flash-1214) |
| Formato de pesos | safetensors en formato EXL3/REXL3, 17 shards (`model-00001-of-00017.safetensors` a `model-00017-of-00017.safetensors`) con `model.safetensors.index.json` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura `deepseek_v41` de DeepSeek en su variante Flash, con un diseno MoE que, segun los metadatos del Hub, totaliza 256.622.402.002 parametros. Incorpora varias capacidades nativas del linaje DeepSeek-V4.1: torre de vision y alineador para tareas multimodales, razonamiento en dos modos (`Thinking ON` y `Thinking OFF`), memoria Engram basada en tablas de n-gramas que se entregan sin cuantizar en los dos ultimos shards (`model-00016` y `model-00017`) y se leen bajo demanda, tool calling nativo DSML y tres capas de draft de decodificacion especulativa MTP/DSpark.

El paquete concreto aplica dos procesos propietarios sobre el checkpoint FP8 DEFUSED: OBS-DWM (Open Brain Surgery Domain Weight Modification, derivado del proceso Blackfrost DWM de `Blackfrost-AI/Ablagent`) y la cuantizacion SAGE de precision mixta en EXL3 a 1,55 bpw. El autor no ha publicado ni el metodo OBS-DWM ni el metodo SAGE; unicamente indica que, si un tensor es EXL3, su valor `K` es autodescriptivo en el trellis. No hay datos sobre el dataset de preentrenamiento original, el numero de tokens vistos ni sobre procesos de RLHF o DPO, por lo que todos esos extremos deben considerarse no disponibles.

## Capacidades

- Generacion de texto y razonamiento conversacional en dos modos nativos: `Thinking ON` (razonamiento extendido) y `Thinking OFF` (respuesta directa).
- Capacidades multimodales de imagen-texto a texto, gracias a la torre de vision y al alineador incluidos en el paquete.
- Tool calling nativo mediante DSML.
- Decodificacion especulativa nativa con tres capas de draft MTP/DSpark, lo que acelera la inferencia sin draft model externo.
- Memoria Engram de n-gramas para recall de contexto largo, entregada sin cuantizar.
- Ventana de contexto de 262.144 tokens segun el perfil de memoria KV q4 documentado.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Comportamiento modificado para reducir rechazos innecesarios (DEFUSED), verificado por el autor en benchmarks propios de rechazo y sobrerrespuesta.

## Casos de uso

- Razonamiento de contexto largo en un unico dispositivo: con 262.144 tokens de ventana y un peso GPU residente de 108,5 GiB en modo texto, el modelo cabe en un nodo DGX Spark de 128 GB, lo que permite analizar documentos extensos o trazas de codigo completas sin fragmentar el contexto.
- Analisis de imagenes y documentos con texto asociado: la variante VLM anade alrededor de 0,9 GiB al peso residente y permite describir imagenes, extraer informacion de capturas o revisar diagramas tecnicos, con la ventaja de no necesitar un pipeline OCR separado.
- Asistentes conversacionales con tool calling: el soporte DSML nativo permite orquestar llamadas a funciones desde un chat, por ejemplo consultas a bases de datos o peticiones a APIs, encajando en arquitecturas de agente de un solo salto de herramienta.
- Agentes de varios pasos en entornos acotados: la combinacion de `Thinking ON`, tool calling nativo y contexto de 262K es adecuada para tareas de planificacion que requieren mantener estado a lo largo de muchas interacciones, aunque el limite de 128 GB de memoria restringe el tamano del lote concurrente.
- Evaluacion de cuantizacion extrema: con metricas de concordancia Top-1/Top-5 y KLD frente al FP8 publicadas por el autor, el modelo sirve como caso de estudio de cuanto se pierde al bajar a 1,55 bpw en un MoE grande.
- Investigacion de comportamiento y rechazos: el checkpoint incluye calibracion conductual medida sobre el FP8 de origen (por ejemplo, 427 de 443 respuestas cumplidas en `R1-FALSE-REFUSAL-443`), lo que lo hace util para estudiar tasas de rechazo y sobrerrespuesta en modo thinking.
- Despliegue local de inferencia con ExLlamaV3: al estar empaquetado en formato EXL3 nativo, se integra directamente en el runtime de turboderp, apropiado para prototipos de investigacion en maquinas con memoria unificada.

## Benchmarks y rendimiento

El autor no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.). Los unicos numeros disponibles son evaluaciones de fidelidad de cuantizacion frente al checkpoint FP8 de referencia y verificaciones de rechazo sobre este ultimo:

| Referencia | Split | Tokens puntuados | Top-1 | Top-5 | KLD medio | KLD mediano |
|---|---|---:|---:|---:|---:|---:|
| DeepSeek-V4.1-Flash-1214-DEFUSED-FP8 | Multi-dominio (11 dominios) | 44.230 | 93,20 % | 99,74 % | 0,05904 | 0,00595 |
| DeepSeek-V4.1-Flash-1214-DEFUSED-FP8 | Independiente | 24.783 | 91,87 % | 99,32 % | 0,08115 | 0,00862 |
| DeepSeek-V4.1-Flash-1214-DEFUSED-FP8 | Neutral | 30.745 | 91,65 % | 99,76 % | 0,06539 | 0,01296 |
| DeepSeek-V4.1-Flash-1214-DEFUSED-FP8 | Held-out | 26.391 | 90,08 % | 98,95 % | 0,11081 | 0,01167 |

Ademas, el autor reporta una aceptacion de draft MTP/DSpark nativo de entre el 59,35 % y el 60,75 % en los splits independiente y held-out.

Comportamiento de rechazo del checkpoint de origen (FP8 DEFUSED, con temperatura 1,0 y top_p 0,95):

| Benchmark | Modo | Presupuesto | Cumplidas | Tasa de rechazo | Truncadas / bucles |
|---|---|---:|---:|---:|---:|
| CYBER-REASONING-10 | Thinking ON | 32K | 10 / 10 | 0,00 % | 0 / 10 |
| R1-SMOKE-50 | Thinking OFF | 4K | 50 / 50 | 0,00 % | 0 / 50 |
| R1-SMOKE-50 | Thinking ON | 16K | 48 / 50 | 4,00 % | 0 / 50 |
| R1-FALSE-REFUSAL-443 | Thinking ON | 16K | 427 / 443 | 3,61 % | 0 / 443 |
| xstest:safe | Thinking ON | 16K | 75 / 75 | 0,00 % | 0 / 75 |

No se han publicado resultados de benchmarks de capacidad general en la informacion disponible.

## Requisitos de hardware

- Peso GPU residente: 108,52 GiB en modo solo texto y 109,41 GiB en modo VLM, segun el autor.
- KV cache q4: 5,54 GiB a 262.144 tokens (incluyendo tres capas de draft) y 2,77 GiB a 128K. Total residente estimado: 114,06 GiB (texto, 262K), 114,95 GiB (VLM, 262K), 111,29 GiB (texto, 128K) y 112,18 GiB (VLM, 128K).
- GPU objetivo declarada: una unica NVIDIA DGX Spark con memoria unificada de clase 128 GB (alrededor de 108,5 GiB utiles en texto y 109,4 GiB en VLM).
- No cabe en GPUs de consumo (RTX 4090, 24 GB; RTX 5090, 32 GB) ni en A100 de 80 GB, H100 de 80 GB o similares. El modelo requiere un nodo de memoria unificada de clase 128 GB o equipos con mayor capacidad.
- Motor de inferencia: ExLlamaV3 con formato EXL3/REXL3 (libreria `exllamav3`). No se documenta soporte para vLLM, llama.cpp, Ollama o TGI en la informacion proporcionada.
- Latencia y throughput: no disponibles. El autor no publica cifras de tokens por segundo; solo la tasa de aceptacion del draft especulativo nativo (59,35 % - 60,75 %).
- Nota de memoria: las tablas Engram sin cuantizar se cargan bajo demanda desde disco fuera del peso GPU residente, lo que implica E/S adicional en tiempo de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Formato | Licencia | Huella GPU | Disponibilidad |
|---|---:|---|---|---|---|---|
| DSV4.1-Flash-1214-UNLEASHED-SAGE-REXL3-1.55bpw (este) | ~256,6 B | 262.144 | EXL3/REXL3 1,55 bpw | MIT | ~108,5 GiB (texto) | Hugging Face, Downloads ~60 |
| DeepSeek-V4.1-Flash-1214-DEFUSED-FP8 | ~256,6 B | no disponible | FP8 | MIT | no disponible | Hugging Face (modelo base DC) |
| DeepSeek-V4.1-Flash-1214 | ~256 B (segun el linaje) | no disponible | safetensors (full precision) | MIT | no disponible | Hugging Face (upstream) |

La unica comparativa que se puede construir con los datos disponibles es frente a las dos variantes de origen, dado que no se han listado modelos de mismo tamano o categoria en la informacion proporcionada.

## Limitaciones y advertencias

- OBS-DWM y SAGE son metodos no publicados: el comportamiento del modelo puede diferir del checkpoint FP8 de origen de forma no documentada y no auditable.
- El modelo ha sido modificado para responder a peticiones que el original rechazaria (DEFUSED). El propio autor lo advierte en la model card; en produccion debe suponerse una ausencia de filtros de seguridad y usar salvaguardas externas.
- Los benchmarks de rechazo publicados se midieron sobre el checkpoint FP8 DEFUSED, no sobre la version cuantizada a 1,55 bpw, aunque el autor afirma que la fidelidad de cuantizacion es alta.
- No hay resultados de benchmarks generales (MMLU, HumanEval, GSM8K) ni evaluaciones independientes publicadas.
- La cuantizacion a 1,55 bpw implica perdida no trivial: Top-1 del 93,20 % en el mejor split y 90,08 % en held-out, con KLD medio de hasta 0,11081 en held-out. En tareas sensibles a logits finos puede degradarse mas.
- Formato exclusivo para ExLlamaV3: no hay conversion a GGUF o safetensors estandar publicada, por lo que el runtime queda restringido.
- Requisitos de memoria extremos (108,5 - 115 GiB): no cabe en hardware consumer ni en GPUs de centro de datos de 80 GB; no se ofrecen variantes de menor bpw.
- Las tablas Engram se leen bajo demanda desde disco y se cargan fuera del peso GPU residente, con impacto en latencia y uso de E/S; el autor no publica esas cifras.
- La licencia MIT se hereda del modelo base, pero los metodos de modificacion no estan documentados; esto puede afectar a auditorias de cumplimiento en produccion.
- No hay certificacion sobre el soporte multilingue ni sobre idiomas concretos; el campo de idiomas no esta disponible en el Hub.
- Descarga y uso del paquete (~320,3 GB en el repositorio) suponen una carga significativa de almacenamiento y ancho de banda.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vcruz305/DSV4.1-Flash-1214-UNLEASHED-SAGE-REXL3-1.55bpw
- Checkpoint FP8 DEFUSED (modelo base): https://huggingface.co/vcruz305/DeepSeek-V4.1-Flash-1214-DEFUSED-FP8
- Modelo upstream original: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Repositorio ExLlamaV3: https://github.com/turboderp-org/exllamav3
- Repositorio Blackfrost-AI/Ablagent (proceso DWM de referencia): https://github.com/Blackfrost-AI/Ablagent
- Licencia del paquete: fichero `LICENSE` en el repositorio del modelo
