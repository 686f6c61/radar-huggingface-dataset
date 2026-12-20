# Xylolabs/Maxwell-V1-Flash-GGUF

## Resumen

Maxwell-V1-Flash GGUF es la version cuantizada en formato GGUF del modelo base Maxwell-V1-Flash, un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por el Maxwell Team y convertido a GGUF por Xylolabs para su uso con llama.cpp. El modelo original cuenta con 35.000 millones de parametros totales y aproximadamente 3.000 millones de parametros activos por token (ambos excluyendo embeddings), lo que permite un coste de inferencia propio de un modelo mucho mas pequeno. Su ventana de contexto alcanza hasta 256.000 tokens.

La relevancia de esta ficha radica en que ofrece una via practica para ejecutar un modelo MoE de 35B en hardware de consumo o GPUs de gama profesional mediante cuantizacion. El repositorio incluye multiples niveles de cuantizacion (Q8_0, Q6_K, Q4_K_M, IQ4_XS y Q3_K_M) con tablas de fidelidad medidas frente a BF16, ademas de un sidecar imatrix. La arquitectura introduce innovaciones como Maxwell Block Sparse Attention (MBSA), que reduce el coste de atencion a 4.096 tokens por grupo KV incluso con 256K de contexto.

La licencia es Apache 2.0, lo que facilita su uso comercial. El modelo esta orientado a razonamiento, capacidades agenticas y contexto largo, y se distribuye como checkpoint base para generacion de texto conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con Maxwell Block Sparse Attention (MBSA) y Manifold-Constrained Hyper-Connections |
| Parametros totales | 35B (36.810.559.422 segun metadatos del Hub, excluyendo embeddings) |
| Parametros activos | 3B por token (excluyendo embeddings) |
| Longitud de contexto | Hasta 256K tokens en el modelo original; 32K recomendado en la configuracion de ejemplo de llama.cpp |
| Tipos de cuantizacion | Q8_0, Q6_K, Q4_K_M, IQ4_XS, Q3_K_M (con sidecar imatrix) |
| Idiomas soportados | No disponible (entrenado con datos multilingues, sin lista explicita) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp); modelo base en BF16 |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura MoE de grano fino con un backbone mayoritariamente MoE que combina expertos enrutados de grano fino con expertos compartidos siempre activos. El enrutamiento incorpora un sesgo de correccion dinamico y una funcion de perdida ligera de equilibrado de carga a nivel de secuencia. Una de sus innovaciones clave es Maxwell Block Sparse Attention (MBSA): cada grupo KV mantiene cobertura fija de 8 bloques de prefijo y 8 bloques locales de 128 tokens, y anade hasta 16 bloques remotos seleccionados por un indexador aprendido. Esto limita la atencion principal a 4.096 tokens por grupo KV mientras la cache KV de historial completo sigue disponible. Segun la model card, el kernel MBSA es 6,7 veces mas rapido que GQA denso a 256K. Ademas, incorpora Manifold-Constrained Hyper-Connections, que amplia el flujo de informacion mediante multiples flujos residuales con agregacion aprendida y mezcla restringida, sin incrementar las evaluaciones de atencion ni de feed-forward.

El preentrenamiento se realizo con aproximadamente 26 billones (26T) de tokens de datos multilingues. La model card no detalla la composicion exacta del dataset ni si hubo fases de RLHF o DPO. Tampoco se especifica el numero exacto de expertos ni la dimension de los mismos. La informacion disponible sobre el proceso de entrenamiento se limita a los datos citados.

## Capacidades

- Generacion de texto conversacional y de proposito general.
- Razonamiento avanzado, orientado a tareas de varios pasos.
- Capacidades agenticas y de razonamiento multi-paso, segun la descripcion del modelo original.
- Soporte de contexto largo (hasta 256K tokens en el modelo base), con atencion dispersa que reduce el coste computacional.
- Capacidad multilingue, ya que el preentrenamiento uso datos multilingues, aunque no se detalla la lista de idiomas.
- No se menciona soporte explicito de tool calling, function calling, vision, audio ni modo de razonamiento con etiquetas think en la informacion disponible.
- Compatible con endpoints y con el pipeline de text-generation de Hugging Face.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto extenso gracias a su ventana de hasta 256K tokens, manteniendo el historial completo en cache KV mientras la atencion principal se limita a bloques relevantes. La cuantizacion Q4_K_M (22,4 GB) permite desplegarlo en una GPU de 32 GB.
- Asistentes de codigo y generacion en produccion: el modelo base esta orientado a razonamiento y capacidades agenticas, por lo que puede integrarse en pipelines de generacion de codigo y revision automatizada. La version GGUF facilita su ejecucion en entornos con llama.cpp y llama-server.
- Analisis de documentos largos: con 256K de contexto, es adecuado para resumir, extraer informacion y responder preguntas sobre contratos, informes tecnicos o bases de conocimiento extensas, usando la cache KV completa.
- Agentes autonomos multi-paso: la combinacion de razonamiento y contexto largo permite encadenar pasos de planificacion y ejecucion en tareas agenticas, aunque no se documenta soporte explicito de tool calling.
- Despliegue en hardware de consumo: la cuantizacion Q3_K_M (17,8 GB) o IQ4_XS (19,9 GB) permite ejecutar el modelo en GPUs de 24 GB con offload parcial, segun la tabla de hardware de la model card.
- Prototipado e investigacion en local: al ser un GGUF compatible con llama.cpp, es util para experimentar con un MoE de 35B en estaciones de trabajo sin infraestructura de servidor, usando la build 12603 o superior de llama.cpp.
- Servicio de generacion de texto con coste reducido: al activar solo 3B parametros por token, el coste de inferencia es mucho menor que el de un modelo denso de 35B, lo que lo hace adecuado para cargas de produccion con presupuesto limitado.

## Benchmarks y rendimiento

La model card proporciona tablas de fidelidad de cuantizacion frente a BF16 (KL y top-1) en WikiText-2, Chat y un conjunto held-out. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | 39,26 GB | 0,063726 | 91,14% | 0,028775 | 94,28% | 0,055147 | 89,94% |
| Q6_K | 30,37 GB | 0,109851 | 88,08% | 0,053008 | 91,80% | 0,093705 | 86,72% |
| Q4_K_M | 22,35 GB | 0,419570 | 77,00% | 0,229617 | 83,10% | 0,400551 | 74,33% |
| IQ4_XS | 19,88 GB | 0,518119 | 74,70% | 0,268583 | 81,61% | 0,464970 | 71,35% |
| Q3_K_M | 17,80 GB | 0,770046 | 70,12% | 0,465470 | 77,63% | 0,815610 | 64,75% |

## Requisitos de hardware

- VRAM estimada para inferencia: entre 17,8 GB (Q3_K_M) y 39,3 GB (Q8_0) solo para los pesos; hay que anadir la cache KV para el contexto deseado.
- GPU recomendadas segun la model card: 24 GB con offload parcial para contexto de 32K; 32 GB para Q4_K_M; 48 GB para Q6_K; 80 GB para Q8_0, todos con contexto de 32K.
- Cabe en GPU de consumo: si, en GPUs de 24 GB (por ejemplo, RTX 3090 o RTX 4090) usando cuantizaciones Q3_K_M o IQ4_XS con offload parcial, o Q4_K_M en GPUs de 32 GB.
- Opciones de despliegue: llama.cpp (requiere build 12603 o superior, commit d890413af, del pull request #32643 que anade la arquitectura Maxwell); llama-server con `--jinja -ngl 99 -c 32768`. No se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles. La model card solo indica que el kernel MBSA es 6,7 veces mas rapido que GQA denso a 256K en el modelo base.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. Como referencia estructural, el modelo pertenece a la categoria de MoE de ~35B con ~3B activos y contexto de 256K, pero no se dispone de cifras de rendimiento ni de comparativas publicadas en la documentacion facilitada.

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Maxwell-V1-Flash GGUF | 35B | 3B | 256K (32K en ejemplo) | Apache 2.0 | GGUF en Hugging Face |
| Alternativas | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al entrenarse con 26T tokens multilingues de origen no detallado, es previsible que herede sesgos de esos datos.
- Riesgo de alucinacion: no se cuantifica; como modelo generativo de texto, existe riesgo de afirmaciones incorrectas, especialmente en contexto largo.
- Limitaciones de contexto o idioma: la lista de idiomas soportados no esta disponible. El ejemplo de llama.cpp usa 32K de contexto, aunque el modelo base soporta hasta 256K; el uso de contextos mayores requiere mas memoria para la cache KV.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar el archivo NOTICE que acredita la fuente original y las condiciones del modelo base.
- Caveats para produccion: requiere una build especifica de llama.cpp (build 12603 o superior, PR #32643) que anade la arquitectura Maxwell; sin ella el modelo no carga. Las cuantizaciones bajas (Q3_K_M, IQ4_XS) degradan notablemente la fidelidad (top-1 de 64,75% a 70,12% en held-out), por lo que para produccion se recomienda Q6_K o Q8_0 si el hardware lo permite. No se documenta soporte explicito de tool calling ni de modo de razonamiento.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/Maxwell-V1-Flash-GGUF
- Modelo base: https://huggingface.co/maxwell-model/Maxwell-V1-Flash
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/maxwell-v1-flash-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Pull request de la arquitectura Maxwell: https://github.com/ggml-org/llama.cpp/pull/32643
- Web oficial de Maxwell: https://maxwell-llm.ai/
- Playground: https://maxwell-llm.ai/playground
- Informe tecnico: https://github.com/maxwell-model/Maxwell-V1-Flash/blob/main/Maxwell_v1_flash_tech_report.pdf
- GitHub del modelo: https://github.com/maxwell-model/Maxwell-V1-Flash
- Repositorio de herramientas de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
