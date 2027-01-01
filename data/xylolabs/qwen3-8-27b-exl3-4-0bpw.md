# Xylolabs/Qwen3.8-27B-EXL3-4.0bpw

## Resumen

Qwen3.8-27B-EXL3-4.0bpw es una version cuantizada en formato EXL3 (ExLlamaV3) del modelo Qwen/Qwen3.8-27B, un modelo denso de 27.000 millones de parametros desarrollado por Qwen con arquitectura nativa de vision-lenguaje. La cuantizacion la publica Xylolabs, un tercero especializado en cuantizacion, y reduce el peso a 15,25 GB (4,0 bits por peso) conservando la torre de vision y la cabeza MTP del modelo original. El resultado es un checkpoint ejecutable en una unica GPU NVIDIA de 24 GB mediante TabbyAPI, con un contexto de referencia de 32.768 tokens y una divergencia KL media de 0,0183 frente a BF16.

El modelo hereda las capacidades del Qwen3.8-27B base: generacion de texto y codigo, razonamiento con modo de pensamiento configurable por peticion, ejecucion de agentes de multiples pasos y comprension nativa de imagenes y videos. La relevancia practica ahora es que permite desplegar un modelo de 27B con vision en hardware de consumo (RTX 4090, RTX 5090) o en una GPU de servidor de gama media sin perder apenas calidad: segun la tabla de precision del autor, este fichero obtiene la mejor KL media entre todos los ficheros de hasta 16,5 GB comparados, por delante de Q4_K_M (0,0134) en GGUF pese a ocupar 1,3 GB menos.

Se distribuye bajo licencia Apache-2.0, la misma del modelo original, y esta pensado para uso con exllamav3/TabbyAPI, no con Transformers ni vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con codificador de vision; layout hibrido de 64 capas: 16 x (3 x (Gated DeltaNet -> FFN) -> 1 x (Gated Attention -> FFN)) |
| Parametros totales | 27B (metadatos del Hub para este repositorio cuantizado: 7.623.700.864 tensores almacenados) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible de forma oficial; el ejemplo de despliegue del autor usa 32.768 tokens (--max-seq-len 32768) |
| Tipos de cuantizacion | EXL3 a 4,0 bits por peso (formato ExLlamaV3); el repo incluye variante publicada a 5,0 bpw separada |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato EXL3, libreria exllamav3) |

Datos adicionales del modelo base: dimension oculta de 5120, embedding de tokens de 248.320 (con padding), 64 capas, Gated DeltaNet con 48 cabezas de atencion lineal para V y 16 para QK, dimension de cabeza de 128. La cabeza MTP (multi-token prediction) esta incluida en el checkpoint.

## Arquitectura y entrenamiento

El modelo es un lenguaje causal denso de 27.000 millones de parametros con codificador de vision nativo, entrenado en dos fases (pre-entrenamiento y post-entrenamiento). Su bloque de lenguaje usa un layout hibrido peculiar: de las 64 capas, cada grupo de cuatro intercala tres capas de Gated DeltaNet (atencion lineal, 48 cabezas para V y 16 para QK, dimension 128) con una capa de atencion enrejada tradicional, y cada capa va seguida de su FFN. Este diseno combina el coste lineal de las capas DeltaNet con la precision de la atencion plena en una de cada cuatro capas.

El modelo original se destaca por mejoras en codigo, trabajo profesional, investigacion y tareas agenticas de horizonte largo, con planificacion autonoma mas robusta y mejor aprovechamiento de la retroalimentacion del entorno. Incluye control flexible del razonamiento: el modo de pensamiento esta activo por defecto, puede desactivarse por peticion, el esfuerzo de razonamiento se ajusta con `reasoning_effort` y el contexto de razonamiento historico se conserva con `preserve_thinking`. Tambien incorpora una cabeza MTP que permite decodificacion especulativa. No se dispone de datos concretos sobre numero de tokens de entrenamiento, composicion del dataset ni si se emplearon RLHF o DPO; no disponible.

La cuantizacion EXL3 a 4,0 bpw la realiza Xylolabs, no Qwen. Segun su tabla de precision, el resultado tiene una KL media de 0,0183 respecto a BF16 (WikiText-2: 0,0133; held-out: 0,0243; chat: 0,0173) con un top-1 del 95,50 %.

## Capacidades

- Generacion de texto en rol conversacional, con plantilla de chat y modo de pensamiento activable o desactivable por peticion (`enable_thinking` en `chat_template_kwargs`).
- Razonamiento de multiples pasos con profundidad ajustable mediante `reasoning_effort` y retencion del rastro de razonamiento con `preserve_thinking`.
- Generacion y edicion de codigo, matemáticas y trabajo profesional o de investigacion, segun las mejoras declaradas para la generacion Qwen3.8.
- Comprension nativa de imagen y video (pipeline `image-text-to-text`): diagramas tecnicos, documentos y videos de hasta una hora de duracion, segun el modelo base.
- Ejecucion de agentes: planificacion autonoma, manejo de retroalimentacion del entorno y finalizacion de tareas de horizonte largo.
- Compatibilidad amplia con harnesses y herramientas de desarrollo populares, segun la documentacion de Qwen.
- Decodificacion especulativa mediante la cabeza MTP incluida en el checkpoint.

## Casos de uso

- Analisis de documentos y diagramas tecnicos: el modelo procesa imagenes de esquemas o capturas de documentos y devuelve explicaciones o extracciones estructuradas; al ser un modelo vision-lenguaje nativo no necesita un pipeline de OCR externo.
- Revision de codigo asistida en local: con 27B densos y soporte de tool calling puede analizar repositorios y proponer parches dentro de un flujo de CI/CD sin enviar codigo a un servicio en la nube, algo relevante con licencia Apache-2.0.
- Agente automatizado de tareas largas: con modo de pensamiento configurable, esfuerzo de razonamiento ajustable y retencion del contexto de razonamiento entre turnos, es adecuado para agentes que ejecutan secuencias de acciones y consumen feedback del entorno.
- Analisis de video de larga duracion (hasta una hora segun el fabricante): resumen de reuniones grabadas, extraccion de eventos en grabaciones de camara o analisis de material formativo.
- Asistente de investigacion: sintesis de articulos con figuras y tablas, comparacion de resultados y redaccion de borradores tecnicos, aprovechando el contexto de trabajo de 32.768 tokens configurado en el ejemplo del autor.
- Despliegue en hardware de consumo o en una sola GPU de servidor: con 17,1 GiB de memoria a 32.768 tokens, cabe en una RTX 4090 de 24 GB, en una RTX 5090 o en cualquier GPU de 24-48 GB, lo que permite ofrecer asistencia conversacional privada en una estacion de trabajo.
- Atencion al cliente de multiples turnos: conversacion en castellano o multilenguaje (idiomas exactos no disponibles) con contexto amplio y modo de pensamiento desactivable para reducir latencia en produccion.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.). Si publica metricas de fidelidad de la cuantizacion frente a BF16, con divergencia KL menor mejor y top-1 (coincidencia de token predicho):

| Cuantizacion | Tamano | WikiText-2 | Held-out | Chat | Mean KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs Q6_K | 24,17 GB | 0,0013 | 0,0020 | 0,0024 | 0,0019 | 98,44 % |
| Xylolabs Q5_K_M | 19,87 GB | 0,0031 | 0,0061 | 0,0068 | 0,0053 | 97,46 % |
| Xylolabs EXL3 5,0 bpw | 18,29 GB | 0,0043 | 0,0070 | 0,0065 | 0,0059 | 97,47 % |
| Xylolabs Q4_K_M | 16,56 GB | 0,0075 | 0,0187 | 0,0142 † | 0,0134 | 96,15 % |
| Xylolabs Q4_K_S | 15,34 GB | 0,0115 | 0,0276 | 0,0174 † | 0,0188 | 95,27 % |
| Xylolabs IQ4_XS-imat | 15,31 GB | 0,0176 | 0,0327 | 0,0329 | 0,0277 | 94,18 % |
| **Xylolabs EXL3 4,0 bpw** | **15,25 GB** | **0,0133** | **0,0243** | **0,0173** | **0,0183** | **95,50 %** |
| Xylolabs Q3_K_M | 13,14 GB | 0,0245 | 0,0613 | 0,0351 † | 0,0403 | 93,25 % |

† La calibracion del texto se solapa con el texto de prueba de chat. Los ficheros GGUF sin "EXL3" se ejecutan en llama.cpp.

## Requisitos de hardware

- VRAM para inferencia: 17,1 GiB de memoria de GPU con 32.768 tokens de contexto y cache de 32.768, sin contar el overhead del servidor.
- GPU recomendadas: NVIDIA H200 (referencia del autor, 81 tokens/s de escritura); cualquier GPU con 24 GB o mas, como RTX 4090 o RTX 5090, cumple el requisito de 24 GB que indica el autor.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB o superiores.
- Despliegue: TabbyAPI (exllamav3) con `--vision true` y el commit `263a74089a418e02405573278d215287511dbe5d` indicado en la guia. No es compatible con vLLM, SGLang ni llama.cpp en este formato; para llama.cpp usar los GGUF de Xylolabs del mismo modelo.
- Latencia y throughput: 81 tokens/s de escritura en una NVIDIA H200 con 32.768 tokens de contexto. Para otras GPU, no disponible.
- Sobrecarga de preparacion: Python 3.10-3.14, git y una GPU NVIDIA; el arranque se hace con `./start.sh --update-deps` y `--model-name`.

## Comparativa con modelos similares

| Modelo | Tamano en disco | Cuantizacion | Mean KL frente a BF16 | Top-1 | Formato | Licencia |
|---|---:|---|---:|---:|---|---|
| **Xylolabs Qwen3.8-27B EXL3 4,0 bpw** | 15,25 GB | EXL3 | 0,0183 | 95,50 % | safetensors (exllamav3) | Apache-2.0 |
| Xylolabs Qwen3.8-27B EXL3 5,0 bpw | 18,29 GB | EXL3 | 0,0059 | 97,47 % | safetensors (exllamav3) | Apache-2.0 |
| Xylolabs Qwen3.8-27B GGUF Q4_K_M | 16,56 GB | GGUF 4-bit | 0,0134 | 96,15 % | GGUF (llama.cpp) | Apache-2.0 |
| Xylolabs Qwen3.8-27B GGUF IQ4_XS-imat | 15,31 GB | GGUF 4-bit | 0,0277 | 94,18 % | GGUF (llama.cpp) | Apache-2.0 |

Frente a los GGUF del mismo modelo: EXL3 4,0 bpw ocupa menos (15,25 GB) y obtiene mejor KL media que Q4_K_M (0,0134 frente a 0,0183, siendo mejor el valor mas bajo) y que IQ4_XS-imat (0,0277), aunque Q4_K_M tiene mejor top-1. Frente a EXL3 5,0 bpw, este fichero sacrifica precisión (0,0183 frente a 0,0059) a cambio de 3,04 GB menos de disco. No hay datos publicados en esta ficha para comparar con otros modelos de 27B de terceros; el autor enlaza un fichero BENCHMARKS.md con ficheros de otros fabricantes, no disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la model card del cuantizador; al heredar los pesos de Qwen3.8-27B, los sesgos del modelo base se trasladan.
- Riesgo de alucinacion: no hay evaluacion publicada para esta cuantizacion; en entornos agenticos y de vision conviene validar las salidas.
- Limitaciones de contexto o idioma: los idiomas soportados no se detallan; el ejemplo oficial fija 32.768 tokens, aunque el servicio en la nube de Qwen anuncia 1M de contexto por defecto, no verificado en este checkpoint.
- Restricciones de licencia: Apache-2.0 permite uso comercial y modificaciones, con las atribuciones habituales; revisar el fichero NOTICE del repositorio.
- Compatibilidad: el fichero solo funciona con exllamav3/TabbyAPI; cargarlo en Transformers, vLLM o SGLang probablemente falle porque las capas estan en formato EXL3.
- Advertencia de entorno: la guia exige un commit concreto de tabbyAPI y `--vision true` para habilitar el codificador de vision; sin esa bandera el modelo pierde soporte de imagen.
- Degradacion por cuantizacion: es una cuantizacion de 4 bits; en tareas sensibles a tokens exactos (codigo largo, matematicas finas) se recomienda comparar con la variante de 5,0 bpw o con Q6_K antes de desplegar.
- El modo de pensamiento esta activo por defecto; si no se desactiva con `enable_thinking: false`, aumenta el coste en latencia y tokens.
- El modelo base advertia que el servicio alojado de Qwen Cloud "proximamente" ofreceria contexto de 1M y herramientas integradas; si se necesita esa capacidad, no esta disponible en este checkpoint local.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.8-27B-EXL3-4.0bpw
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Variante EXL3 5,0 bpw: https://huggingface.co/Xylolabs/Qwen3.8-27B-EXL3-5.0bpw
- Variante GGUF: https://huggingface.co/Xylolabs/Qwen3.8-27B-GGUF
- Guia de ejecucion en el Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/qwen3.8-27b-exl3-4.0bpw/
- Repositorio TabbyAPI: https://github.com/theroyallab/tabbyAPI
- Repositorio de herramientas de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Fichero de benchmarks de terceros: BENCHMARKS.md (dentro del repositorio)
- CSV de precision por tamano: accuracy-by-size.csv (dentro del repositorio)
- Aviso de licencia: NOTICE (dentro del repositorio)
- Pagina del modelo base en Qwen Cloud: https://www.qwencloud.com/models/qwen3.8-27b
