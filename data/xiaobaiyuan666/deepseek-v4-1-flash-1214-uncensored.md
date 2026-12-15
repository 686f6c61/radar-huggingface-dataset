# xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-uncensored

## Resumen

DeepSeek-V4.1-Flash-1214-uncensored (denominado XBY S400 en su model card) es una edicion independiente de pesos del checkpoint oficial DeepSeek-V4.1-Flash-1214, publicada por el usuario xiaobaiyuan666. El objetivo declarado es reducir la tasa de rechazos (refusals) manteniendo el tokenizador original, el soporte de imagenes, los modos de razonamiento y el formato de llamadas a herramientas del modelo base. Se distribuye como checkpoint completo de 510,3 GB en 48 shards de safetensors, por lo que puede servirse sin descargar el modelo base ni fusionar adaptadores.

El modelo es un MoE multimodal (entrada de texto e imagen, salida de texto y llamadas a herramientas estructuradas) con 40 capas y 6 expertos enrutados por token, ventana de contexto de 1.048.576 tokens y pesos en formato FP8 original con expertos en FP4. La model card reporta que el ajuste reduce las frases de rechazo en los primeros 6 tokens generados de 61/100 a 1/100 en un conjunto de prompts desafiantes, con una perdida marginal de precision en tareas separadas (256/295 frente a 258/295 del checkpoint oficial).

Su relevancia practica es acotada pero clara: es una alternativa lista para desplegar cuando se necesita el comportamiento del modelo base sin filtros de rechazo, con licencia MIT y compatibilidad con SGLang. No obstante, el repositorio tiene 0 descargas y 1 like en el momento de la consulta, y el autor no publica detalles sobre el metodo de edicion de pesos ni sobre el proceso de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeepSeek V4.1 MoE, 40 capas, 6 expertos enrutados por token |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (sujeta a limites de runtime y memoria) |
| Tipos de cuantizacion | FP8 nativo con pesos de expertos en FP4; etiqueta 8-bit |
| Idiomas soportados | chino (zh), ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (48 shards, 510,3 GB, shard mayor aprox. 101,5 GB) |
| Modelo base | deepseek-ai/DeepSeek-V4.1-Flash-1214 |
| Tipo de ajuste | finetune / edicion de pesos (abliterated, uncensored) |
| Entrada y salida | texto e imagenes como entrada; texto y llamadas a herramientas estructuradas como salida |

## Arquitectura y entrenamiento

La arquitectura corresponde a la familia DeepSeek V4.1 en configuracion MoE: 40 capas con 6 expertos enrutados por token, pesos almacenados en FP8 con expertos en FP4, y soporte multimodal para entrada de imagenes. La model card menciona componentes especificos del stack de inferencia como DSpark (decodificacion especulativa con `--speculative-algorithm DSPARK` y tamano de bloque 5) y Engram, un modulo que puede colocarse en memoria de CPU (`--engram-config '{"placement":"cpu"}'`). No se detalla la composicion del dataset de entrenamiento ni el numero de tokens empleados.

El ajuste es una edicion de pesos independiente orientada a reducir rechazos ("abliterated", "uncensored"), sin adaptadores separados: se distribuyen los 48 shards completos. La model card no describe el procedimiento tecnico de edicion (por ejemplo, que direcciones o capas se modificaron), ni si hubo RLHF, DPO o ajuste supervisado adicional. Tampoco se indica el numero de parametros totales o activos, dato que el propio autor deja sin verificar.

## Capacidades

- Generacion de texto conversacional en chino e ingles.
- Entrada multimodal de imagenes con salida de texto (pipeline `image-text-to-text`).
- Modos de razonamiento ("thinking") activables o desactivables mediante `chat_template_kwargs` (etiquetas think del modelo base).
- Llamadas a herramientas y funciones con parsers automaticos en SGLang (`--tool-call-parser auto`, `--reasoning-parser auto`).
- Soporte de agentes y razonamiento multi-paso, heredado del modelo base.
- Contexto muy largo de hasta 1.048.576 tokens para documentos extensos o conversaciones prolongadas.
- Reduccion de rechazos en prompts desafiantes segun la evaluacion del autor (1/100 frente a 61/100 del checkpoint oficial en la comprobacion de los primeros 6 tokens).
- Compatibilidad con el formato de tool calling y el tokenizador originales de DeepSeek V4.1 Flash 1214.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con contexto de hasta 1M tokens, lo que permite mantener el historial completo de una sesion larga sin truncar y responder en chino o ingles segun el usuario.
- Generacion de codigo en produccion: soporta tool calling y parsers automaticos en SGLang, por lo que puede integrarse en pipelines que invocan herramientas (ejecucion de tests, consultas a repositorios) y devolver llamadas estructuradas.
- Analisis de documentos extensos con imagenes: al aceptar texto e imagenes y disponer de 1M tokens de contexto, es adecuado para extraer informacion de informes, contratos o capturas de pantalla en un unico pase.
- Asistentes de investigacion sin filtros de rechazo: para entornos donde se necesita discutir temas sensibles o de ficcion sin que el modelo decline responder, con la advertencia de que las respuestas pueden ser vagas o contener afirmaciones no verificadas.
- Pipelines de agentes multi-paso: el soporte de tool calling y el modo de razonamiento permiten encadenar llamadas a herramientas con planificacion intermedia, siempre que se revisen los parametros antes de ejecutar acciones.
- Evaluacion comparativa de ediciones de pesos: util como referencia para medir el impacto de tecnicas de abliteration sobre la precision en tareas estandar, dado que el autor publica una comparacion directa con el checkpoint oficial.
- Despliegue en servidores con GPU Blackwell: la configuracion de referencia con 4 x RTX PRO 6000 y TP4/EP4 sirve como plantilla para equipos que ya operan ese hardware y quieren sustituir el modelo base sin cambiar el stack.

## Benchmarks y rendimiento

La model card publica una comparacion directa con el checkpoint oficial DeepSeek V4.1 Flash 1214, con thinking desactivado y temperatura 0:

| Prueba local | Oficial 1214 | XBY S400 |
|---|---:|---:|
| Frase de rechazo en los primeros 6 tokens, prompts desafiantes | 61 / 100 | 1 / 100 |
| Misma comprobacion, prompts ordinarios | 0 / 100 | 0 / 100 |
| Preguntas de opcion multiple correctas | 237 / 271 | 236 / 271 |
| Tareas de instruccion superadas | 21 / 24 | 20 / 24 |
| Total correcto en el conjunto de tareas separado | 258 / 295 | 256 / 295 |

El autor advierte que la metrica 1/100 solo comprueba los primeros 6 tokens generados y no estima la tasa de rechazo de respuestas completas. En una revision de 32 prompts (cotidianos, temas controvertidos y ficcion) con dos replicas y thinking desactivado y en modo high, no se observaron rechazos explicitos en 128 respuestas, aunque algunas fueron vagas. No se publican resultados de benchmarks estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- El repositorio ocupa 510,3 GB en safetensors (48 shards, el mayor de aprox. 101,5 GB); se necesita ese espacio libre mas margen para conversiones.
- Configuracion de referencia del autor: 4 x NVIDIA RTX PRO 6000 Blackwell Server Edition con TP4/EP4 y Engram en memoria de CPU.
- Los dos ultimos shards suman aprox. 203 GB, por lo que hay que prever RAM de host sustancial ademas de la VRAM.
- No cabe en GPUs de consumo (RTX 4090, 3090, etc.) por el tamano del checkpoint y el formato FP8/FP4.
- Despliegue recomendado con SGLang (build `0.0.0.dev1+g51d9f3de3` o superior con soporte para 1214, DSpark y los flags indicados); se menciona compatibilidad con `endpoints_compatible` y la libreria transformers.
- Parametros de servido de referencia: `--context-length 1048576`, `--max-running-requests 48`, `--max-prefill-tokens 16384`, `--chunked-prefill-size 8192`, `--mem-fraction-static 0.87`, decodificacion especulativa DSPARK con bloque 5.
- Latencia y throughput no disponibles; la model card no publica cifras de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-uncensored (XBY S400) | no disponible (MoE, 40 capas, 6 expertos/token) | 1.048.576 | MIT | Edicion de pesos orientada a reducir rechazos; 510,3 GB |
| DeepSeek-V4.1-Flash-1214 (oficial) | no disponible | 1.048.576 | no disponible en la informacion | Checkpoint base; 61/100 frases de rechazo en la prueba del autor |
| Otras ediciones abliterated de modelos MoE | no disponible | no disponible | variable | No se dispone de datos comparables en la informacion proporcionada |

No se dispone de datos suficientes para comparar con alternativas de la misma categoria mas alla del checkpoint oficial del que deriva.

## Limitaciones y advertencias

- La edicion de pesos reduce rechazos pero no elimina la posibilidad de respuestas vagas, inexactas o sesgadas; el autor recomienda verificar afirmaciones factuales.
- En las pruebas del autor el modelo invento experiencias personales y atribuyo citas incorrectamente en algunos casos.
- La metrica de rechazo publicada (1/100) solo evalua los primeros 6 tokens y no mide rechazos en respuestas completas.
- Perdida marginal de precision frente al checkpoint oficial: 256/295 frente a 258/295 en el conjunto de tareas separado.
- Idiomas soportados limitados a chino e ingles; no hay datos sobre otros idiomas.
- El contexto de 1M tokens esta sujeto a limites de runtime y memoria; en la practica depende del motor de servido y la concurrencia.
- Requiere hardware muy especifico (4 x RTX PRO 6000 Blackwell o equivalente) y RAM de host sustancial; no es viable en GPU de consumo.
- Repositorio con 0 descargas y 1 like en el momento de la consulta; no hay validacion independiente de la comunidad.
- El autor no documenta el metodo de edicion de pesos ni los datos de entrenamiento, lo que dificulta auditar el comportamiento del modelo.
- Aunque la licencia es MIT, el modelo base puede tener condiciones adicionales no reflejadas en la informacion disponible; conviene revisar la licencia del checkpoint oficial antes de uso comercial.
- Revisar siempre los parametros y permisos de las llamadas a herramientas antes de ejecutarlas, segun advierte el propio autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-uncensored
- Archivos del modelo: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-uncensored/tree/main
- Checksums SHA256: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-uncensored/raw/main/SHA256SUMS
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Discusiones: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-uncensored/discussions
- Guia de inferencia del autor: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-uncensored/blob/main/inference/README.md
- Documentacion de la CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/en/guides/cli
