# Xylolabs/granite-vision-5.0-4b-GGUF

## Resumen

Granite Vision 5.0 4B es un modelo multimodal de tipo image-text-to-text desarrollado por IBM, publicado originalmente bajo el identificador `ibm-granite/granite-vision-5.0-4b`. Esta ficha concreta corresponde a la cuantización GGUF realizada por Xylolabs, que permite ejecutar el modelo en llama.cpp con un proyector visual en BF16 o Q8_0. El modelo base cuenta con 3.402.836.480 parámetros (aproximadamente 3,4 mil millones), lo que lo sitúa en la gama compacta de modelos visión-lenguaje.

La relevancia de esta versión GGUF radica en que reduce el peso del modelo a entre 0,85 GB y 3,62 GB según la cuantización, conservando el proyector visual en BF16. Esto permite desplegar un modelo multimodal en GPUs de consumo como la RTX 4090 o incluso en equipos con menos VRAM usando cuantizaciones agresivas (IQ1, IQ2), manteniendo una ventana de contexto de 32K según la tabla de hardware del autor.

La licencia Apache-2.0 y la compatibilidad con endpoints facilitan su integración en producción. El modelo está pensado para tareas de descripción de imágenes, respuesta a preguntas visuales y conversación multimodal, con soporte declarado para doce idiomas en la model card del modelo base (en, de, es, fr, ja, pt, ar, cs, it, ko, nl, zh).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); no se detalla la arquitectura interna en la informacion disponible |
| Parametros totales | 3.402.836.480 (~3,4 B) |
| Parametros activos | No aplica (no es MoE, segun la informacion disponible) |
| Longitud de contexto | 32K (segun tabla de hardware del autor) |
| Tipos de cuantizacion | Q2_K, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0, IQ4_NL, IQ3_M, IQ3_S, IQ3_XXS, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S; proyector visual en BF16 y Q8_0 |
| Idiomas soportados | en, de, es, fr, ja, pt, ar, cs, it, ko, nl, zh (segun model card del modelo base) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); proyector visual en GGUF BF16 y Q8_0 |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base `ibm-granite/granite-vision-5.0-4b` mas alla de su naturaleza multimodal image-text-to-text. El repositorio GGUF incluye un proyector visual (mmproj) separado en BF16 o Q8_0, lo que indica una arquitectura tipica de vision-lenguaje con un codificador de imagen conectado mediante un proyector a un modelo de lenguaje. El texto del modelo de lenguaje en BF16 no se incluye en este repositorio, solo las versiones cuantizadas.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada. La model card del repositorio GGUF se centra en el proceso de cuantizacion y en las metricas de fidelidad respecto al modelo BF16, no en el entrenamiento del modelo base. Los tags del repositorio incluyen referencias a varios papers (arxiv:1911.10683, arxiv:2603.11243, arxiv:2502.09927, arxiv:2603.27064, arxiv:2402.03300, arxiv:2203.12555, arxiv:2406.04334), pero no se detalla su contenido en la informacion disponible.

La innovacion tecnica destacable de esta ficha es el proceso de cuantizacion con imatrix (segun los tags) y la publicacion de metricas de divergencia KL y acuerdo top-1 frente al modelo BF16 en WikiText-2, chat y texto reservado, lo que permite evaluar la perdida de calidad por cuantizacion.

## Capacidades

- Generacion de texto y conversacion multimodal: el pipeline image-text-to-text permite responder preguntas sobre imagenes y mantener dialogos multi-turno.
- Descripcion de imagenes: tarea principal soportada, ejemplificada en la model card con el comando `llama-mtmd-cli ... --image page.png -p "Describe this image."`.
- Procesamiento de documentos visuales: el ejemplo usa `page.png`, lo que sugiere uso en comprension de paginas escaneadas o capturas.
- Soporte multilingue: doce idiomas declarados en la model card del modelo base (en, de, es, fr, ja, pt, ar, cs, it, ko, nl, zh).
- Compatibilidad con endpoints: el tag `endpoints_compatible` indica que puede servirse mediante infraestructura de endpoints compatible.
- Ejecucion local via llama.cpp: requiere build b12531 o superior.
- No se dispone de informacion sobre tool calling, function calling, modo thinking, audio ni agentes multi-paso en la informacion proporcionada.

## Casos de uso

- Descripcion automatica de imagenes en pipelines de accesibilidad: el modelo puede generar texto alternativo para imagenes usando el proyector visual BF16 y una cuantizacion Q5_K_M o superior, con una perdida de fidelidad baja (KL de 0,010159 en WikiText-2 para Q5_K_M).
- Extraccion de informacion de documentos escaneados: el ejemplo de la model card con `page.png` sugiere su uso para responder preguntas sobre paginas de documentos; con 32K de contexto puede procesar documentos extensos en una sola pasada.
- Asistente visual en local para equipos con GPU de consumo: con Q4_K_M (2,1 GB) y el proyector BF16 (1,914 GB) cabe en GPUs de 8-12 GB de VRAM, permitiendo despliegues en estaciones de trabajo sin conexion.
- Moderacion de contenido visual: el modelo puede clasificar y describir imagenes en un pipeline de revision; la cuantizacion Q8_0 (3,62 GB) ofrece un 97,882% de acuerdo top-1 con BF16 en WikiText-2, adecuado cuando se prioriza fidelidad.
- Prototipado rapido de aplicaciones multimodal: la licencia Apache-2.0 y el formato GGUF permiten integrar el modelo en demos con llama.cpp sin coste de licencia.
- Procesamiento multilingue de imagenes: con soporte para doce idiomas, puede describir imagenes y responder preguntas en castellano, aleman, frances, japones, etc., en aplicaciones de atencion al cliente o documentacion tecnica.
- Despliegue en entornos con memoria limitada: las cuantizaciones IQ1_S (0,845 GB) e IQ2_XXS (1,015 GB) permiten ejecutar el modelo en hardware muy restringido, a costa de una calidad notablemente inferior (KL de 0,440010 en texto reservado para Q2_K).

## Benchmarks y rendimiento

La model card proporciona metricas de fidelidad de cuantizacion (divergencia KL media y acuerdo top-1 frente a BF16) en WikiText-2, chat y texto reservado. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Reservado KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q2_K | 1,371 GB | 0,272738 | 75,980% | 0,312677 | 79,824% | 0,440010 | 68,088% |
| Q3_K_M | 1,726 GB | 0,111102 | 83,975% | 0,097082 | 88,627% | 0,133012 | 81,510% |
| IQ4_XS | 1,895 GB | 0,040492 | 90,441% | 0,033502 | 92,775% | 0,046115 | 89,775% |
| Q4_K_S | 1,998 GB | 0,036030 | 90,760% | 0,029389 | 93,471% | 0,037883 | 89,990% |
| Q4_K_M | 2,100 GB | 0,031483 | 91,676% | 0,024903 | 93,931% | 0,031373 | 90,843% |
| Q5_K_M | 2,437 GB | 0,010159 | 95,225% | 0,008486 | 96,588% | 0,010164 | 94,333% |
| Q6_K | 2,796 GB | 0,006735 | 96,064% | 0,005162 | 97,363% | 0,005487 | 96,098% |
| Q8_0 | 3,620 GB | 0,002621 | 97,882% | 0,001736 | 98,245% | 0,001809 | 97,824% |

El autor indica que Q8_0 es identico tensor a tensor al Q8_0 de ibm-granite. Las cuantizaciones IQ4_NL, IQ3_M, IQ3_S, IQ3_XXS, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M e IQ1_S figuran como pendientes de publicacion de metricas.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 1,0 GB (IQ1_S) y 3,6 GB (Q8_0) para el modelo de texto, mas 1,914 GB del proyector visual BF16 (o Q8_0). En total, desde aproximadamente 2,9 GB (IQ1_S + proyector Q8_0) hasta 5,5 GB (Q8_0 + proyector BF16).
- GPU recomendadas segun el autor: RTX 4090 / RTX 3090 (24 GB) con Q8_0 y contexto 32K; RTX 5090 (32 GB); RTX 6000 Ada o 2 x 24 GB (48 GB); H100 (80 GB); RTX PRO 6000 Blackwell (96 GB); DGX Spark (128 GB unificada); Mac Studio M5 Max (128 GB unificada); B200 (192 GB); Mac Studio M5 Ultra (256 GB y 512 GB); B300 (288 GB).
- Cabe en GPU de consumo: si, con cuantizaciones Q4_K_M (2,1 GB) o inferiores y el proyector, en GPUs de 8 GB o mas; las cuantizaciones IQ1/IQ2 permiten ir por debajo de 4 GB totales.
- Opciones de despliegue: llama.cpp mediante `llama-mtmd-cli` (build b12531 o superior); el tag `llama-cpp` y el formato GGUF son los soportados oficialmente en esta ficha. No se mencionan vLLM, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de tareas para comparar con alternativas de la misma categoria en la informacion proporcionada. La model card menciona "rivals" en BENCHMARKS.md, pero no se incluye su contenido. Se indica "no disponible" para la comparativa de rendimiento.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---:|---|---|---|
| Granite Vision 5.0 4B (esta ficha, GGUF) | ~3,4 B | 32K | Apache-2.0 | GGUF |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La cuantizacion introduce perdida de calidad: incluso Q8_0 presenta un acuerdo top-1 del 97,882% en WikiText-2, y Q2_K baja al 68,088% en texto reservado, lo que puede degradar tareas de razonamiento o vision.
- Las cuantizaciones por debajo de 4,5 bits por peso (IQ3, IQ2, IQ1) estan marcadas por el autor como "for memory-limited use", es decir, sacrifican calidad de forma significativa.
- No se dispone de informacion sobre sesgos conocidos del modelo base en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; es un riesgo inherente a los modelos de lenguaje y vision-lenguaje.
- El repositorio no incluye el modelo de texto en BF16, solo las versiones cuantizadas; para comparaciones exactas con el original hay que acudir a `ibm-granite/granite-vision-5.0-4b`.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda revisar los terminos del modelo base de IBM por si hubiera condiciones adicionales no reflejadas en esta ficha.
- La lista de idiomas proviene de la model card del modelo base; no se ha verificado el rendimiento por idioma en la informacion disponible.
- Requiere llama.cpp build b12531 o superior; versiones anteriores pueden no cargar el proyector visual correctamente.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/granite-vision-5.0-4b-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-vision-5.0-4b
- Repositorio del proyecto Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Comparativa completa de cuantizaciones: https://huggingface.co/Xylolabs/granite-vision-5.0-4b-GGUF/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/granite-vision-5.0-4b-GGUF/blob/main/LICENSE
- Papers referenciados en los tags (sin detalle en la informacion disponible): arxiv:1911.10683, arxiv:2603.11243, arxiv:2502.09927, arxiv:2603.27064, arxiv:2402.03300, arxiv:2203.12555, arxiv:2406.04334
