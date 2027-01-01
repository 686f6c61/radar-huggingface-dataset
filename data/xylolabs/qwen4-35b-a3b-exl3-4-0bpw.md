# Xylolabs/Qwen4-35B-A3B-EXL3-4.0bpw

## Resumen

Qwen4-35B-A3B-EXL3-4.0bpw es una cuantizacion en formato EXL3 (ExLlamaV3) a 4,0 bits por peso del modelo Qwen/Qwen4-35B-A3B, publicada por Xylolabs el 28 de diciembre de 2026. El modelo base es un Mixture-of-Experts (MoE) de la familia Qwen4 de Qwen, disenado para inferencia eficiente y para aplicaciones agénticas de largo horizonte, con una ventana de contexto nativa de hasta 1.000.000 de tokens segun la documentacion del modelo original.

El objetivo de esta publicacion es reducir el peso del modelo para que quepa en tarjetas de 24 GB de VRAM manteniendo una fidelidad elevada respecto al modelo en BF16. Segun la model card, el archivo EXL3 a 4,0 bpw ocupa 41,35 GB en disco y consume 19,3 GiB de memoria GPU a 4.096 tokens de contexto, con una divergencia KL media de 0,0401 y un Top-1 del 92,12% frente al BF16. A 32.768 tokens de contexto, el autor reporta 20,3 GiB de memoria GPU y 159 tokens/s en una NVIDIA H200.

Esta cuantizacion es relevante porque incluye la torre de vision y la cabeza MTP (Multi-Token Prediction), lo que permite desplegar un modelo multimodal image-text-to-text con contexto largo en hardware de consumo de gama alta (24 GB) mediante TabbyAPI, sin recurrir a vLLM o SGLang, que requieren los pesos originales en formato Transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture-of-Experts), híbrido de atención lineal y atención dispersa, con embeddings n-gram y cabeza MTP; cuantizado a EXL3 |
| Parametros totales | 35B (nombre del modelo); 10.265.124.480 parametros segun metadatos del Hub |
| Parametros activos | 3B (denominacion A3B) |
| Longitud de contexto | Hasta 1.000.000 de tokens nativos en el modelo base; en esta cuantizacion, el autor documenta despliegue estable a 32.768 tokens en 24 GB |
| Tipos de cuantizacion | EXL3 a 4,0 bpw (formato ExLlamaV3); el repositorio del autor ofrece tambien Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_NL, Q3_K_M, IQ3_S y EXL3 3,0/5,0 bpw |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (heredada del modelo base) |
| Formato de pesos | safetensors (biblioteca exllamav3 / EXL3) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea la arquitectura Qwen4, que combina un mecanismo híbrido de atención lineal (linear attention) y atención dispersa (sparse attention). Esta combinacion reduce el coste computacional y el tamano de la cache KV en secuencias largas, lo que permite alcanzar una ventana de contexto nativa de 1.000.000 de tokens. Ademas, incorpora embeddings n-gram para mejorar la calidad del modelo sin incrementar el coste de computo ni el uso de memoria del acelerador; en esta cuantizacion, la tabla n-gram de 20,8 GB se lee desde disco y no ocupa VRAM.

El modelo es un MoE con 35B parametros totales y 3B activos por token, y se distribuye junto con una torre de vision (pipeline image-text-to-text) y una cabeza MTP (Multi-Token Prediction) orientada a acelerar la generacion. La actualizacion del 7 de diciembre de 2026 del repositorio oficial mejoro el modulo MTP para incrementar la velocidad de generacion sin alterar los pesos principales. No se proporcionan en la informacion disponible detalles sobre el corpus de entrenamiento (numero de tokens, composicion) ni sobre si se aplico RLHF o DPO en el modelo base.

La cuantizacion EXL3 realizada por Xylolabs aplica compresion de 4,0 bits por peso con calibracion sobre datos de WikiText-2, chat y texto reservado, evaluando la divergencia KL respecto al BF16.

## Capacidades

- Generacion de texto multimodal (image-text-to-text): la cuantizacion incluye la torre de vision.
- Razonamiento y modo "thinking" configurable, con las etiquetas think desactivables mediante `chat_template_kwargs: {"enable_thinking": false}`.
- Generacion de codigo, matematicas y tareas de razonamiento general, segun las capacidades declaradas del modelo base Qwen4.
- Soporte agéntico de largo horizonte: la arquitectura Qwen4 esta orientada a aplicaciones agénticas (long-horizon agentic applications).
- Multi-turno conversacional y contexto largo (hasta 32.768 tokens en el despliegue documentado con 24 GB).
- Aceleracion de la decodificacion mediante la cabeza MTP (decodificacion especulativa / multi-token prediction).
- No se especifican capacidades de tool calling o function calling en la informacion disponible.

## Casos de uso

- Generacion de codigo asistida en local: un desarrollador con una RTX 4090 (24 GB) puede servir el modelo en TabbyAPI a 32.768 tokens de contexto y usarlo como autocompletado de codigo o asistente de programacion sin dependencias de nube, ya que la cuantizacion EXL3 mantiene una divergencia KL baja respecto al BF16.
- Analisis de documentos largos con imagenes: gracias a la torre de vision y la ventana de contexto extendida, el modelo puede procesar informes, facturas o articulos academicos combinando texto e imagenes en una unica pasada, con memoria GPU controlada.
- Atendimento al cliente multi-turno: la capacidad conversacional combinada con contexto prolongado permite gestionar historiales extensos de conversacion y recuperar informacion de interacciones anteriores sin reenviar el contexto completo.
- Investigacion academica sobre cuantizacion: el repositorio incluye tablas comparativas de fidelidad (KL, Top-1) frente a otros formatos (Q4_K_M, IQ4_NL) y autores (ProCreations, spiritbuun), lo que lo convierte en una referencia practica para evaluar el compromiso precision-memoria.
- Evaluacion de modelos multimodales en entornos sin conexion: la licencia Apache-2.0 y la disponibilidad de pesos locales permiten desplegar el modelo en infraestructura aislada para pruebas de inocuidad o confidencialidad.
- Prototipado de agentes locales: el modelo base esta disenado para tareas agénticas de largo horizonte y la cuantizacion 4,0 bpw permite ejecutarlo en un portatil con GPU de 24 GB o en un servidor con una H200 a 159 tokens/s (medido por el autor).

## Benchmarks y rendimiento

Los datos publicados por Xylolabs se centran en la fidelidad de la cuantizacion respecto al BF16, no en benchmarks de tareas estandar (MMLU, HumanEval, GSM8K). La tabla siguiente reproduce los datos de la model card:

| Cuantizacion | Memoria GPU | Tamano | Mean KL | Top-1 |
|---|---:|---:|---:|---:|
| Xylolabs Q8_0 | 35,6 GiB | 60,82 GB | 0,0242 | 94,05% |
| Xylolabs Q6_K | 28,4 GiB | 52,68 GB | 0,0259 | 93,73% |
| Xylolabs Q5_K_M | 25,7 GiB | 42,96 GB | 0,0302 | 93,39% |
| Xylolabs EXL3 5.0 bpw | 23,2 GiB | 45,55 GB | 0,0247 | 93,93% |
| Xylolabs Q4_K_M | 22,7 GiB | 35,76 GB | 0,0423 | 91,85% |
| ProCreations 4.5bpw | 21,6 GiB | 38,95 GB | 0,0371 | 92,41% |
| Xylolabs IQ4_NL | 20,7 GiB | 33,55 GB | 0,0484 | 91,07% |
| Xylolabs EXL3 4.0 bpw (este modelo) | 19,3 GiB | 41,35 GB | 0,0401 | 92,12% |
| Xylolabs Q3_K_M | 18,8 GiB | 31,44 GB | 0,0605 | 90,22% |
| Xylolabs IQ3_S | 17,7 GiB | 30,36 GB | 0,0711 | 89,48% |
| spiritbuun KFC-3.25bpw | 16,3 GiB | 37,87 GB | 0,0628 | 89,39% |
| Xylolabs EXL3 3.0 bpw | 15,3 GiB | 37,14 GB | 0,0842 | 88,83% |

Las mediciones de memoria GPU corresponden a 4.096 tokens de contexto. El autor afirma que, a igualdad de memoria GPU, su cuantizacion supera a la de ProCreations 4.5bpw: interpolando entre sus archivos de 4,0 y 5,0 bpw, la KL a 21,6 GiB es 0,030 frente a 0,037.

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 19,3 GiB a 4.096 tokens de contexto; 20,3 GiB a 32.768 tokens de contexto (segun la model card). La tabla n-gram (20,8 GB) se lee desde disco y no consume VRAM.
- GPU recomendadas: NVIDIA con al menos 24 GB de memoria (la model card cita 24 GB como requisito minimo). El autor reporta 159 tokens/s en una NVIDIA H200 con 32.768 tokens de contexto.
- GPU de consumo: cabe en tarjetas de 24 GB como la RTX 4090 o RTX 3090, con 32.768 tokens de contexto.
- Opciones de despliegue: TabbyAPI (libreria exllamav3), con instrucciones incluidas (`--max-seq-len 32768 --cache-size 32768 --vision true`). El modelo base en formato Transformers es compatible con Hugging Face Transformers, vLLM, SGLang y TokenSpeed, pero esta cuantizacion EXL3 esta pensada para TabbyAPI/ExLlamaV3.
- Latencia y throughput: 159 tokens/s en H200 a 32.768 tokens de contexto (dato del autor). No se proporcionan latencias para GPU de consumo.
- Almacenamiento: el repositorio ocupa 41,4 GB; se recomienda SSD por la lectura de la tabla n-gram desde disco.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / licencia | Memoria GPU (4K) | Mean KL |
|---|---|---|---|---|---|
| Xylolabs EXL3 4.0 bpw (este) | 35B (3B activos) | 32K en 24 GB (1M nativo) | EXL3 / Apache-2.0 | 19,3 GiB | 0,0401 |
| Xylolabs EXL3 5.0 bpw | 35B (3B activos) | 32K en 24 GB | EXL3 / Apache-2.0 | 23,2 GiB | 0,0247 |
| ProCreations EXL3 4.5 bpw | 35B (3B activos) | No disponible | EXL3 / no disponible | 21,6 GiB | 0,0371 |
| spiritbuun KFC-3.25bpw | 35B (3B activos) | No disponible | EXL3 / no disponible | 16,3 GiB | 0,0628 |
| Xylolabs Q4_K_M | 35B (3B activos) | No disponible | GGUF / Apache-2.0 | 22,7 GiB | 0,0423 |

Las alternativas son todas cuantizaciones del mismo modelo base Qwen4-35B-A3B; la diferencia esta en el formato, el tamano y la fidelidad. No se dispone de datos comparativos con modelos de otros autores o familias.

## Limitaciones y advertencias

- La cuantizacion a 4,0 bpw introduce una perdida de fidelidad medible: Mean KL 0,0401 y Top-1 92,12% frente al BF16, con riesgo de mayor alucinacion y degradacion en tareas sensibles a la precision en comparacion con las versiones Q8_0 o 5,0 bpw.
- La memoria GPU documentada (19,3-20,3 GiB) deja poco margen en tarjetas de 24 GB; el contexto practico recomendado es de 32.768 tokens, muy inferior a la ventana nativa de 1.000.000 de tokens del modelo base.
- El despliegue con 24 GB requiere leer una tabla n-gram de 20,8 GB desde disco; un almacenamiento lento puede degradar la latencia.
- La licencia Apache-2.0 permite uso comercial sin restricciones adicionales conocidas, pero se debe consultar el archivo NOTICE del repositorio.
- No se dispone de informacion sobre idiomas soportados; el modelo esta orientado principalmente al ingles segun la documentacion del modelo base.
- El modo "thinking" (etiquetas think) esta activado por defecto en muchos clientes y puede incrementar el consumo de tokens; se desactiva con `chat_template_kwargs: {"enable_thinking": false}`.
- No se han publicado benchmarks de tareas estandar para esta cuantizacion; el rendimiento en MMLU, HumanEval o GSM8K no esta verificado.
- La documentacion de la model card cita la API oficial Qwen Cloud (`qwen4-35b-a3b`) como alternativa gestionada, con herramientas integradas no disponibles en esta cuantizacion local.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-EXL3-4.0bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/qwen4-35b-a3b-exl3-4.0bpw/
- Repositorio ExLlamaV3: https://github.com/turboderp-org/exllamav3
- Repositorio TabbyAPI: https://github.com/theroyallab/tabbyAPI
- Repositorio del autor (Xylolabs): https://github.com/XylolabsInc/tensix-bfp-gptq
- Alternativa ProCreations 4.5bpw: https://modelscope.cn/models/ProCreations/Qwen4-35B-A3B-EXL3-4.5bpw
- Alternativa spiritbuun KFC-3.25bpw: https://modelscope.cn/models/hf/spiritbuun-Qwen4-35B-A3B-EXL3-KFC-3.25bpw
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Servicio Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
