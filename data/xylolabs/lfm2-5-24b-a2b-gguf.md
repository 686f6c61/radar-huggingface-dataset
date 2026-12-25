# Xylolabs/LFM2.5-24B-A2B-GGUF

## Resumen

LFM2.5-24B-A2B-GGUF es la version cuantizada en formato GGUF del modelo LFM2.5-24B-A2B de LiquidAI, publicada por Xylolabs. Se trata de un modelo MoE (mixture of experts) de 24.000 millones de parametros totales con solo 2.450 millones de parametros activos por token, disenado como modelo de razonamiento para agentes en dispositivo (on-device). Xylolabs aplica cuantizacion con imatrix para generar versiones Q8_0, Q6_K, Q5_K_M e IQ4_XS, manteniendo fidelidad frente al modelo original en BF16.

La relevancia de esta ficha reside en que el modelo original es un MoE de gran tamano pero coste de inferencia reducido: con 2,45 B de parametros activos, cada token de razonamiento es barato de calcular, lo que permite ejecutar un modelo de 24 B en hardware de consumo con cuantizaciones de 13,6-26,4 GB. El modelo soporta 131.072 tokens de contexto, 16 idiomas y un presupuesto de entrenamiento de 36 billones de tokens.

La cuantizacion de Xylolabs no es generica: incluye medidas de divergencia KL y acuerdo Top-1 frente a BF16 sobre WikiText-2, chat y texto retenido, lo que permite elegir el nivel de cuantizacion en funcion de la memoria disponible con datos objetivos, no solo por tamano de fichero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida: 30 bloques de convolucion corta con doble compuerta (double-gated short convolution) + 10 bloques de atencion GQA; 40 capas totales |
| Parametros totales | 23.971.587.712 (~24,0 B) |
| Parametros activos | 2,45 B |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, IQ4_XS (imatrix) |
| Idiomas soportados | 16 idiomas: ingles, arabe, chino, frances, aleman, italiano, japones, coreano, portugues, espanol, vietnamita, tailandes, indonesio, hindi, ruso y polaco |
| Licencia | LFM Open License v1.0 (lfm1.0) |
| Formato de pesos | GGUF |
| Expertos | 64 por bloque MoE, enrutamiento top-4 |
| Tamano de vocabulario | 128.000 |
| Presupuesto de entrenamiento | 36 billones de tokens |
| Parametros de generacion recomendados | temperature 0.1, top_k 50, repetition_penalty 1.05 |

## Arquitectura y entrenamiento

LFM2.5-24B-A2B combina dos tipos de bloque en una arquitectura hibrida no estandar: 30 bloques de convolucion corta con doble compuerta y 10 bloques de atencion de grupo (GQA), repartidos en 40 capas. El componente MoE utiliza 64 expertos por bloque con enrutamiento top-4, lo que explica la relacion entre los 24,0 B de parametros totales y los 2,45 B activos por token. El modelo fue entrenado con un presupuesto de 36 billones de tokens y tiene una ventana de contexto de 131.072 tokens.

La variante post-entrenada (LFM2.5-24B-A2B, frente a LFM2.5-24B-A2B-Base) esta ajustada para cargas de trabajo agenticas y de uso de herramientas. El modelo siempre razona antes de responder, es decir, emplea un modo de pensamiento que genera tokens de razonamiento antes de la respuesta final; con solo 2,45 B de parametros activos, ese coste adicional de razonamiento es reducido en terminos de computo. No se han publicado datos en la informacion disponible sobre composicion exacta del dataset, uso de RLHF, DPO u otras tecnicas de alineamiento.

Sobre la cuantizacion: Xylolabs genera los pesos GGUF con cuantizacion imatrix (matriz de importancia) a partir del modelo base `4d5edc994e`. La tabla de exactitud publicada compara cada nivel de cuantizacion frente a BF16, con metricas de divergencia KL (WikiText-2, chat, texto retenido), acuerdo Top-1 y tasa de respuestas, medidas con llama.cpp build b13270 y `-ngl 99`.

## Capacidades

- Generacion de texto en 16 idiomas, con soporte declarado para espanol.
- Razonamiento explicito: el modelo siempre piensa antes de responder (modo de razonamiento con tokens intermedios).
- Uso de herramientas (tool use / function calling) orientado a flujos agenticos.
- Ejecucion de tareas de agente y exploracion en multiples pasos, con una puntuacion declarada de 48,09 en LiveClaw frente a 38,19 de Qwen3.6-35B-A3B.
- Contexto largo de hasta 131.072 tokens, adecuado para conversaciones multi-turno extensas y documentos largos.
- Inferencia eficiente: 2,45 B de parametros activos por token; rendimiento declarado de 184 tok/s en un Apple M5 Max y hasta 21.000 tok/s de salida en una unica GPU NVIDIA B300.
- Modelo solo texto: no se declaran capacidades de vision ni audio.
- Parametros de muestreo recomendados por el autor: temperature 0.1, top_k 50, repetition_penalty 1.05.

## Casos de uso

- Agentes de codigo en local: el modelo soporta uso de herramientas y razonamiento multi-paso, por lo que puede ejecutar ciclos de lectura de ficheros, edicion y verificacion mediante un agente como el descrito en la propia model card, con los pesos GGUF servidos por llama.cpp en la maquina del desarrollador.
- Asistentes privados en dispositivo (on-device): con 2,45 B de parametros activos y cuantizaciones de 13,6-18,85 GB, el modelo puede ejecutarse integramente en un portatil o estacion de trabajo sin enviar datos a la nube, lo que resulta adecuado para procesar informacion confidencial.
- Atencion al cliente multi-turno: la ventana de 131.072 tokens permite mantener historiales largos de conversacion y contexto documental sin trocear, en cualquiera de los 16 idiomas soportados.
- Procesamiento de documentos largos y extraccion estructurada: el contexto de 131k tokens y el modo de razonamiento previo permiten analizar contratos, informes o expedientes completos y responder con justificacion intermedia.
- Automatizacion de flujos con llamadas a API: el soporte de tool calling permitiria orquestar consultas a bases de datos, busquedas o servicios internos desde un servidor de inferencia compatible con la API de OpenAI (el repo esta marcado como `endpoints_compatible`).
- Despliegue en entornos con VRAM limitada: la version IQ4_XS, de 13,64 GB, esta pensada explicitamente por el autor para configuraciones con restricciones de memoria, con un acuerdo Top-1 del 87,34% frente a BF16.
- Evaluacion y fine-tuning posterior: la existencia de la variante Base (LFM2.5-24B-A2B-Base) permite partir de pesos pre-entrenados, y los pesos GGUF cuantizados sirven para pruebas de rendimiento antes de invertir en el despliegue en precision completa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El unico dato de evaluacion declarado es la comparativa agentica: 48,09 en LiveClaw frente a 38,19 de Qwen3.6-35B-A3B.

Si se publican metricas de fidelidad de la cuantizacion frente a BF16, medidas con llama.cpp b13270 y `-ngl 99`:

| Cuantizacion | Fichero | Tamano | WikiText-2 KL | Chat KL | Held-out KL | Media KL | Top-1 | Respuestas |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | `LFM2.5-24B-A2B-Q8_0.gguf` | 26,45 GB | 0,03218 | 0,03625 | 0,02887 | 0,03243 | 93,05% | 4/7 |
| Q6_K | `LFM2.5-24B-A2B-Q6_K.gguf` | 20,89 GB | 0,03872 | 0,04406 | 0,03721 | 0,04000 | 92,30% | 4/7 |
| Q5_K_M | `LFM2.5-24B-A2B-Q5_K_M.gguf` | 18,85 GB | 0,04968 | 0,05351 | 0,04416 | 0,04911 | 91,25% | 4/7 |
| IQ4_XS | `LFM2.5-24B-A2B-IQ4_XS.gguf` | 13,64 GB | 0,10086 | 0,10328 | 0,09447 | 0,09953 | 87,34% | 4/7 |

Lectura de los datos: entre Q8_0 y Q5_K_M la perdida de acuerdo Top-1 es de menos de dos puntos porcentuales (93,05% a 91,25%), mientras que IQ4_XS cae hasta el 87,34% y multiplica por tres la KL media respecto a Q5_K_M. La tasa de respuestas es 4/7 en todos los niveles.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin contar caché KV ni overhead): Q8_0 ~26,45 GB; Q6_K ~20,89 GB; Q5_K_M ~18,85 GB; IQ4_XS ~13,64 GB. El repositorio completo ocupa 79,8 GB.
- GPU de datacenter: el fabricante declara hasta 21.000 tok/s de salida en una unica NVIDIA B300. Una A100 o H100 de 80 GB permite cargar Q8_0 con holgura; una H100 de 40 GB queda por debajo de Q8_0 pero admite Q6_K y Q5_K_M.
- GPU de consumo: Q5_K_M (18,85 GB) no cabe en una RTX 4090 de 24 GB junto con caché KV de 131k tokens sin cuantizar el KV, pero si en placas con 24 GB o mas si se limita la ventana o se cuantiza la caché. IQ4_XS (13,64 GB) es la opcion marcada por el autor para equipos con memoria limitada y cabe en GPUs de 16-24 GB.
- CPU y Apple Silicon: el fabricante declara 184 tok/s en un Apple M5 Max; los pesos GGUF permiten ejecucion en CPU o con descarga parcial a GPU con llama.cpp.
- Opciones de despliegue: llama.cpp (comando de ejemplo del autor: `llama-cli -hf Xylolabs/LFM2.5-24B-A2B-GGUF:Q5_K_M -p "Hello"`), y cualquier runtime compatible con GGUF. El repo esta etiquetado como `endpoints_compatible`. No se confirman en la informacion disponible integraciones de vLLM, TGI ni Ollama.
- Latencia y throughput: no se han publicado cifras de latencia (TTFT) en la informacion disponible; solo los dos datos de throughput citados arriba.
- Recomendacion practica: usar `-ngl 99` para descargar todas las capas a GPU, tal como se hizo en las mediciones de fidelidad.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM2.5-24B-A2B (esta ficha, GGUF de Xylolabs) | 24,0 B / 2,45 B | 131.072 | 48,09 en LiveClaw; 184 tok/s en M5 Max; hasta 21k tok/s en B300 | LFM Open License v1.0 | Hugging Face, GGUF (Q8_0 a IQ4_XS) |
| Qwen3.6-35B-A3B | ~35 B totales / ~3 B activos (segun la comparativa del autor, "~50% mas de parametros totales y activos") | no disponible | 38,19 en LiveClaw | no disponible | no disponible |
| LFM2.5-24B-A2B-Base | 24 B / 2 B activos | no disponible en esta ficha | modelo base pre-entrenado para fine-tuning | LFM Open License v1.0 | Hugging Face |
| LFM2.5-230M | 230 M | no disponible | no disponible | LFM Open License v1.0 | Hugging Face |

Nota: la comparativa agentica con Qwen3.6-35B-A3B es la unica que aporta la documentacion del autor; no se dispone de datos de contexto, licencia ni formato de pesos del modelo comparado en la informacion proporcionada. La familia LFM2.5 cubre desde 230 M hasta 24 B-A2B.

## Limitaciones y advertencias

- Modelo solo texto: no se declaran capacidades de vision, audio ni multimodalidad.
- Riesgo de alucinacion: es un modelo orientado a razonamiento y agentes; no se aportan datos de evaluacion de factualidad ni de tasas de error en contextos largos. En tareas con herramientas conviene validar las salidas antes de ejecutar acciones.
- Contexto de 131.072 tokens: la ventana es grande, pero no se publican resultados de evaluacion en la longitud maxima (por ejemplo, RULER o tareas de recuperacion) en la informacion disponible. El coste de memoria de la cache KV a esa longitud puede ser el cuello de botella real en GPU de consumo.
- Cuantizacion: IQ4_XS baja el acuerdo Top-1 al 87,34% y la KL media a 0,09953, tres veces peor que Q5_K_M. No es recomendable para tareas sensibles a la precision si hay memoria para Q5_K_M o superior.
- Licencia LFM Open License v1.0 (lfm1.0): es una licencia "other" con terminos propios, no Apache 2.0 ni MIT. No se detallan en la informacion disponible las restricciones concretas de uso comercial ni los umbrales de facturacion; es imprescindible revisar el fichero LICENSE antes de un despliegue en produccion.
- Idiomas: se listan 16 idiomas, pero no se aportan metricas por idioma; el soporte de espanol esta declarado pero sin evaluacion publicada en la informacion disponible.
- Parametros de muestreo: el autor recomienda temperature 0.1, top_k 50 y repetition_penalty 1.05; usar valores por defecto distintos puede degradar la calidad del modo de razonamiento.
- Reproducibilidad: los pesos cuantizados son una derivacion de terceros (Xylolabs) de un checkpoint concreto (`4d5edc994e`) del modelo de LiquidAI; conviene fijar la revision del repositorio en despliegues reproducibles.
- Se mencionan etiquetas think en la descripcion de la model card del modelo base, pero la model card de esta cuantizacion no detalla su comportamiento ni la plantilla de chat exacta.

## Enlaces

- Repositorio Hugging Face (esta cuantizacion): https://huggingface.co/Xylolabs/LFM2.5-24B-A2B-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-24B-A2B
- Variante base para fine-tuning: https://huggingface.co/LiquidAI/LFM2.5-24B-A2B-Base
- Modelo de la misma familia: https://huggingface.co/LiquidAI/LFM2.5-230M
- Blog del anuncio: https://www.liquid.ai/blog/lfm2-5-24b-a2b
- Documentacion de Liquid AI: https://docs.liquid.ai/lfm/getting-started/welcome
- Playground: https://playground.liquid.ai/
- Discord de Liquid AI: https://discord.com/invite/liquid-ai
- Paper referenciado (arXiv 2511.23404): https://arxiv.org/abs/2511.23404
- Repositorio de herramientas de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Tabla completa de benchmarks de la cuantizacion: https://huggingface.co/Xylolabs/LFM2.5-24B-A2B-GGUF/blob/main/BENCHMARKS.md
- Datos de exactitud por tamano: https://huggingface.co/Xylolabs/LFM2.5-24B-A2B-GGUF/blob/main/accuracy-by-size.csv
- Licencia: https://huggingface.co/Xylolabs/LFM2.5-24B-A2B-GGUF/blob/main/LICENSE
