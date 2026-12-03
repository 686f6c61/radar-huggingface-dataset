# Xylolabs/Kolibri-1.1-GGUF

## Resumen

Kolibri-1.1-GGUF es la version cuantizada en formato GGUF del modelo Kolibri-1.1 de Aleph-Alpha, publicada por Xylolabs para su uso con llama.cpp sobre CUDA, Metal o CPU. El modelo base es un transformer de tipo mezcla de expertos (MoE) con 75.112.665.344 parametros totales (segun los pesos en safetensors del modelo original) y capacidades de generacion de texto conversacional en aleman e ingles. Esta publicacion resuelve el problema practico de desplegar un modelo de gran tamano en hardware de consumo o en servidores con memoria limitada, ofreciendo ocho niveles de cuantizacion desde Q8_0 (79,95 GB) hasta Q2_K (27,54 GB).

La relevancia de esta ficha radica en dos factores. Primero, el autor aplica una estrategia de cuantizacion selectiva: mantiene en Q8_0 todas las matrices no pertenecientes a expertos (atencion, expertos compartidos, FFN densas de las capas 0 y 1, embeddings) y solo degrada un nivel los tensores de expertos enrutados de las capas intermedias, lo que produce ficheros mas pequenos que los equivalentes de Aleph-Alpha con menor divergencia KL. Segundo, el modelo requiere una version especifica de llama.cpp (compilada desde el PR #32891), ya que la rama master solo carga Kolibri-1.

El repositorio ocupa 387,7 GB e incluye una importance matrix (imatrix) de 839,47 MB calculada sobre 1,49 millones de tokens de texto aleman e ingles mas 0,46 millones de tokens de chat y ajuste en aleman. La licencia es Apache 2.0, heredada del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), segun tags del repositorio |
| Parametros totales | 75.112.665.344 (75,1 B) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens en configuracion recomendada; hasta 256K segun memoria disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M, Q2_K |
| Idiomas soportados | aleman (de), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); modelo base en safetensors/BF16 |

## Arquitectura y entrenamiento

El modelo base Kolibri-1.1 de Aleph-Alpha emplea una arquitectura de mezcla de expertos (MoE), tal como indican los tags del repositorio. La informacion disponible no detalla el numero de expertos, la proporcion de parametros activos por token ni la composicion exacta del dataset de entrenamiento del modelo original. Tampoco se especifica si se aplicaron tecnicas de RLHF o DPO durante el alineamiento.

La innovacion tecnica destacable de esta publicacion es el esquema de cuantizacion selectiva. Todos los tensores no pertenecientes a expertos enrutados (matrices de atencion, expertos compartidos, FFN densas de las capas 0 y 1 y embeddings) se mantienen en Q8_0, mientras que los tensores de expertos enrutados de las capas intermedias se degradan un unico nivel de tipo. Esto explica que los ficheros Q6_K, Q5_K_M, Q4_K_M, IQ4_XS y Q3_K_M sean cada uno mas pequenos que el fichero homonimo de Aleph-Alpha, manteniendo una divergencia KL menor. La importance matrix cubre 1,49 millones de tokens de texto aleman e ingles y 0,46 millones de tokens de chat y ajuste en aleman. El fichero Q8_0 usa el tipo Q8_0 estandar para todos los tensores y contiene los mismos datos de tensor que el Q8_0 de Aleph-Alpha (solo difiere en metadatos).

## Capacidades

- Generacion de texto conversacional en aleman e ingles, con soporte de plantillas de chat mediante `--jinja`.
- Razonamiento y respuesta a preguntas, con calidad medida frente a los pesos BF16 originales (el propio BF16 acierta 6 de 7 preguntas de un test interno citado en la model card).
- Capacidad multilingue limitada a aleman e ingles; no se documentan otros idiomas.
- Soporte de contexto largo: hasta 32K tokens en configuracion recomendada y hasta 256K en configuraciones con memoria suficiente.
- Compatibilidad con endpoints (tag `endpoints_compatible`), lo que facilita su integracion en servicios de inferencia.
- No se documentan capacidades de vision, audio, tool calling explicito ni modo de razonamiento extendido (thinking mode) en la informacion disponible.

## Casos de uso

- Asistente conversacional en aleman e ingles: el modelo gestiona dialogos multi-turno con contexto de hasta 32K tokens, adecuado para atencion al cliente en mercados germanoparlantes donde se requiere fluidez nativa en aleman.
- Despliegue en estaciones de trabajo con GPU de consumo: el fichero Q4_K_M (45,48 GB) con `--n-cpu-moe 50` permite ejecutar el modelo en una RTX 4090 o RTX 3090 de 24 GB manteniendo los pesos de expertos en RAM del sistema, lo que habilita prototipado local sin infraestructura de servidor.
- Servicio de inferencia en un unico acelerador de gama alta: con una H100 de 80 GB se puede cargar Q6_K (61,72 GB) con contexto de 256K, util para procesamiento de documentos largos en aleman e ingles.
- Generacion de contenido editorial en aleman: redaccion y reescritura de textos con coherencia a lo largo de contextos extensos, aprovechando la ventana de 256K en configuraciones con memoria suficiente.
- Analisis de conversaciones y resumenes: el modelo puede procesar historiales de chat largos y producir resumenes, gracias a su ventana de contexto y a la cuantizacion de alta calidad (Q8_0 con top-1 del 93,78% en chat frente a BF16).
- Investigacion sobre cuantizacion: el repositorio incluye la imatrix y datos de divergencia KL por nivel, lo que lo convierte en un banco de pruebas para estudiar el impacto de la cuantizacion selectiva en modelos MoE.
- Despliegue en hardware unificado (Mac Studio, DGX Spark): los ficheros Q8_0 (79,95 GB) caben en sistemas con 128 GB de memoria unificada, permitiendo ejecutar la version de maxima calidad en equipos de escritorio de gama alta.

## Benchmarks y rendimiento

La model card proporciona datos de divergencia KL y acuerdo top-1 frente a los pesos BF16 originales. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | Aleman KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | 79,95 GB | 0,033185 | 93,09% | 0,027771 | 93,78% | 0,033388 | 92,47% | 0,022904 | 93,71% |
| Q6_K | 61,72 GB | 0,037349 | 92,38% | 0,029260 | 93,84% | 0,033871 | 92,59% | 0,023578 | 92,86% |
| Aleph-Alpha Q6_K | 61,77 GB | 0,041711 | 92,30% | 0,034005 | 93,00% | 0,041386 | 91,37% | 0,026896 | 92,88% |
| Q5_K_M | 53,36 GB | 0,038642 | 92,38% | 0,035284 | 93,35% | 0,036133 | 92,55% | 0,024266 | 93,12% |
| Aleph-Alpha Q5_K_M | 53,39 GB | 0,046073 | 91,46% | 0,039300 | 92,82% | 0,045570 | 91,08% | 0,033021 | 92,23% |
| Q4_K_M | 45,48 GB | 0,042334 | 91,57% | 0,039790 | 92,90% | 0,042232 | 91,39% | 0,029751 | 92,49% |
| Aleph-Alpha Q4_K_M | 45,51 GB | 0,064062 | 89,65% | 0,052845 | 90,84% | 0,068250 | 89,02% | 0,045315 | 90,31% |
| Q4_K_S | 42,75 GB | 0,043994 | 91,62% | 0,039677 | 92,53% | 0,042005 | 91,45% | 0,033432 | 92,02% |
| Aleph-Alpha Q4_0 | 42,63 GB | 0,085190 | 87,91% | 0,072731 | 89,57% | 0,080003 | 88,23% | 0,061661 | 89,37% |
| IQ4_XS | 40,14 GB | 0,050141 | 90,99% | 0,039278 | 92,88% | 0,045060 | 91,08% | 0,037808 | 91,72% |
| Aleph-Alpha IQ4_XS | 40,18 GB | 0,073855 | 88,88% | 0,055233 | 90,65% | 0,064848 | 88,92% | 0,053831 | 90,10% |
| Q3_K_M | 35,96 GB | 0,060112 | 89,98% | 0,047926 | 91,47% | 0,055180 | 89,82% | 0,046146 | 90,92% |
| Aleph-Alpha Q3_K_M | 35,98 GB | 0,091098 | 87,41% | 0,077950 | 89,06% | 0,097822 | 86,31% | 0,074412 | 87,75% |
| Q2_K | 27,54 GB | 0,109661 | 85,93% | 0,082128 | 87,53% | 0,100483 | 86,69% | 0,089554 | 85,96% |

En todos los niveles comparables, la cuantizacion de Xylolabs presenta menor divergencia KL y mayor acuerdo top-1 que el fichero equivalente de Aleph-Alpha.

## Requisitos de hardware

- VRAM estimada: desde 27,54 GB (Q2_K) hasta 79,95 GB (Q8_0) para cargar el fichero completo en memoria.
- Offload parcial: con `--n-cpu-moe 50` el Q4_K_M (45,48 GB) funciona en GPU de 24 GB (RTX 4090, RTX 3090) y 32 GB (RTX 5090), manteniendo los expertos en RAM del sistema, con contexto de 32K y KV en f16.
- GPU de 48 GB (RTX 6000 Ada o 2 x 24 GB): Q3_K_M (35,96 GB) con contexto de 256K.
- GPU de 80 GB (H100): Q6_K (61,72 GB) con contexto de 256K.
- GPU de 96 GB (RTX PRO 6000 Blackwell GDDR7): Q8_0 (79,95 GB) con contexto de 256K.
- Memoria unificada de 128 GB (DGX Spark, Mac Studio M5 Max): Q8_0 con contexto de 256K.
- GPU de 141 GB (H200), 192 GB (B200) y 288 GB (B300): Q8_0 con contexto de 256K.
- Memoria unificada de 256 GB (Mac Studio M5 Ultra): Q8_0 con contexto de 256K.
- Opciones de despliegue: llama.cpp (obligatorio compilar desde el PR #32891), con `llama-server` y `--jinja`. No se documenta soporte para vLLM, TGI u Ollama en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Kolibri-1.1-GGUF (Xylolabs) | 75,1 B (MoE) | 32K recomendado; hasta 256K | Apache 2.0 | GGUF | Cuantizacion selectiva con menor KL que el original |
| Aleph-Alpha Kolibri-1.1 (Q6_K) | 75,1 B (MoE) | no disponible | Apache 2.0 | GGUF | Mismo tamano (61,77 GB), mayor KL (0,041711 frente a 0,037349) |
| Aleph-Alpha Kolibri-1.1 (Q4_K_M) | 75,1 B (MoE) | no disponible | Apache 2.0 | GGUF | Mismo tamano (45,51 GB), mayor KL (0,064062 frente a 0,042334) |
| Aleph-Alpha Kolibri-1.1 (BF16) | 75,1 B (MoE) | no disponible | Apache 2.0 | safetensors | Referencia de calidad; requiere ~150 GB en BF16 |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- Requiere una compilacion especifica de llama.cpp (PR #32891); la rama master solo carga Kolibri-1, por lo que una actualizacion no controlada puede romper el despliegue.
- Idiomas limitados a aleman e ingles; el rendimiento en castellano no esta documentado y probablemente sea deficiente.
- Riesgo de alucinacion inherente a los modelos de lenguaje; la model card cita un fallo del propio BF16 en un test de razonamiento (responde que Sally tiene 2 hermanas cuando la respuesta correcta es otra), lo que indica margen de error incluso en precision completa.
- La cuantizacion Q2_K presenta una degradacion notable (KL de 0,109661 en WikiText-2 y top-1 del 85,93%), por lo que no es recomendable para produccion.
- El repositorio ocupa 387,7 GB; descargar todos los ficheros requiere espacio de almacenamiento considerable.
- Los ficheros Q6_K, Q5_K_M y Q8_0 estan divididos en dos partes; es necesario iniciar la carga por la primera parte.
- No se documentan sesgos especificos, pero al estar entrenado principalmente en aleman e ingles puede reflejar sesgos culturales de esos corpus.
- La licencia Apache 2.0 permite uso comercial, pero se deben respetar los terminos de la model card original de Aleph-Alpha y el fichero NOTICE que acredita el modelo fuente.
- No hay datos publicados de throughput ni latencia, lo que dificulta planificar capacidad en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Kolibri-1.1-GGUF
- Modelo base: https://huggingface.co/Aleph-Alpha/Kolibri-1.1
- Pull request de llama.cpp necesario: https://github.com/ggml-org/llama.cpp/pull/32891
- Repositorio de Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Imagen de divergencia KL: https://huggingface.co/Xylolabs/Kolibri-1.1-GGUF/resolve/main/accuracy-mean-kl-dark.png
- Imagen de acuerdo top-1: https://huggingface.co/Xylolabs/Kolibri-1.1-GGUF/resolve/main/accuracy-top1-dark.png
