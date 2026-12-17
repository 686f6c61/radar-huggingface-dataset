# Xylolabs/Maxwell-V1-Flash-GGUF

## Resumen

Maxwell-V1-Flash-GGUF es la version cuantizada en formato GGUF del modelo Maxwell-V1-Flash, un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por el Maxwell Team y convertido a GGUF por Xylolabs. El modelo base cuenta con 35.000 millones de parametros totales y 3.000 millones de parametros activos por token (ambos excluyendo embeddings), con soporte para contextos de hasta 256.000 tokens, y esta disenado para razonamiento, uso agentico y tareas de contexto largo con un coste de inferencia reducido.

La relevancia de esta version GGUF radica en que permite ejecutar el modelo en llama.cpp, lo que facilita el despliegue en hardware de consumo y servidores sin GPU de gama alta. El repositorio incluye cuantizaciones desde Q8_0 hasta Q3_K_M, con datos de divergencia KL y acuerdo top-1 frente a BF16, lo que permite elegir el nivel de cuantizacion segun la memoria disponible. La licencia Apache 2.0 del modelo original se mantiene en la conversion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con Maxwell Block Sparse Attention (MBSA), Manifold-Constrained Hyper-Connections y expertos enrutados de grano fino |
| Parametros totales | 36.810.559.422 (metadatos del Hub); 35B segun la model card del modelo base (excluyendo embeddings) |
| Parametros activos | 3B por token (excluyendo embeddings) |
| Longitud de contexto | Hasta 256K tokens en el modelo base; 32K en los ejemplos de despliegue de la model card |
| Tipos de cuantizacion | Q8_0, Q6_K, Q4_K_M, IQ4_XS, Q3_K_M (los niveles Q5_K_M, Q4_K_S y Q2_K se omiten) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura MoE con un backbone mayoritariamente MoE que combina expertos enrutados de grano fino con expertos compartidos siempre activos, usando un sesgo de correccion de enrutamiento dinamico junto con una perdida de balanceo de carga ligera a nivel de secuencia. La innovacion principal es la Maxwell Block Sparse Attention (MBSA): cada grupo KV mantiene una cobertura fija de 8 bloques de prefijo y 8 bloques locales de 128 tokens, y anade hasta 16 bloques remotos seleccionados por un indexador aprendido, limitando la atencion principal a 4.096 tokens por grupo KV mientras la cache KV completa sigue disponible. El kernel MBSA es 6,7 veces mas rapido que GQA denso a 256K. Ademas, incorpora Manifold-Constrained Hyper-Connections, que usa multiples flujos residuales con agregacion aprendida dependiente de la entrada y mezcla restringida, ampliando el flujo de informacion sin evaluaciones adicionales de atencion ni feed-forward.

El preentrenamiento uso aproximadamente 26 billones (26T) de tokens de datos multilingues, con el optimizador Muon en la mayoria de las matrices de pesos ocultas. El entrenamiento comienza denso y pasa a block-sparse en una fase posterior. No se dispone de informacion detallada sobre RLHF, DPO u otras etapas de alineacion en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento de contexto largo, con ventana de hasta 256K tokens en el modelo base.
- Capacidades agenticas y de razonamiento multi-paso, segun la descripcion del modelo base.
- Capacidades multilingues, dado que el preentrenamiento uso datos multilingues (aunque no se especifican los idiomas concretos).
- Conversacional: el repositorio incluye la etiqueta "conversational" y el modelo base tiene un playground de chat.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponible.
- Modo de pensamiento (thinking): no disponible.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a su ventana de hasta 256K tokens y su naturaleza conversacional, manteniendo el historial completo de la interaccion.
- Generacion de codigo en produccion: al ser un modelo MoE con solo 3B parametros activos, puede integrarse en pipelines de CI/CD o asistentes de codigo con un coste de inferencia bajo, aunque no se confirma soporte de tool calling.
- Analisis de documentos extensos: la ventana de 256K tokens permite procesar informes, contratos o articulos largos en una sola pasada sin truncar el contexto.
- Agentes autonomos: las capacidades agenticas y de razonamiento multi-paso del modelo base lo hacen adecuado para tareas que requieren planificacion y ejecucion secuencial.
- Despliegue en hardware de consumo: la cuantizacion Q4_K_M (22,4 GB) cabe en GPUs de 24-32 GB, permitiendo ejecutar un modelo de 35B en equipos de escritorio con llama.cpp.
- Procesamiento multilingue: el preentrenamiento con 26T tokens multilingues permite tareas de traduccion, resumen y generacion en varios idiomas, aunque no se detallan cuales.
- Servidores de inferencia con memoria limitada: la cuantizacion Q3_K_M (17,8 GB) permite desplegar el modelo en GPUs de 24 GB con contexto de 32K, a costa de una mayor divergencia KL.

## Benchmarks y rendimiento

La model card proporciona datos de precision de las cuantizaciones frente a BF16 (divergencia KL y acuerdo top-1):

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs Q8_0 | 39,26 GB | 0,063726 | 91,14% | 0,028775 | 94,28% | 0,055147 | 89,94% |
| Xylolabs Q6_K | 30,37 GB | 0,109851 | 88,08% | 0,053008 | 91,80% | 0,093705 | 86,72% |
| Xylolabs Q4_K_M | 22,35 GB | 0,419570 | 77,00% | 0,229617 | 83,10% | 0,400551 | 74,33% |
| Xylolabs IQ4_XS | 19,88 GB | 0,518119 | 74,70% | 0,268583 | 81,61% | 0,464970 | 71,35% |
| Xylolabs Q3_K_M | 17,80 GB | 0,770046 | 70,12% | 0,465470 | 77,63% | 0,815610 | 64,75% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 17,8 GB (Q3_K_M) y 39,3 GB (Q8_0) para los pesos, mas la cache KV para el contexto deseado.
- GPU recomendadas: segun la tabla de hardware de la model card, 24 GB (offload), 32 GB para Q4_K_M, 48 GB para Q6_K y 80 GB para Q8_0, todas con contexto de 32K.
- Cabe en GPU de consumo: si, en GPUs de 24 GB o mas (por ejemplo, RTX 4090) con offload parcial o cuantizaciones bajas; Q4_K_M cabe en 32 GB (por ejemplo, RTX 5090 o A6000).
- Opciones de despliegue: llama.cpp (requiere la build 12603, commit `d890413af`, del PR #32643 que anade la arquitectura Maxwell), llama-server con `--jinja -ngl 99 -c 32768`. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos suficientes en la informacion proporcionada para comparar con modelos alternativos concretos. El modelo base Maxwell-V1-Flash compite en la categoria de MoE de ~35B con ~3B activos y contexto de 256K, pero no se han proporcionado resultados de benchmarks que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no disponible; como todo modelo de lenguaje, existe riesgo inherente, pero no se documenta en la informacion proporcionada.
- Limitaciones de contexto o idioma: el modelo base soporta hasta 256K tokens, pero los ejemplos de despliegue usan 32K; los idiomas concretos no estan disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se debe conservar el aviso de licencia y el archivo NOTICE que nombra la fuente original.
- Caveats para produccion: requiere una build especifica de llama.cpp (PR #32643) que anade la arquitectura Maxwell; las cuantizaciones bajas (Q3_K_M, IQ4_XS) muestran una degradacion significativa (top-1 de 70,12% y 74,70% en WikiText-2 frente a 91,14% en Q8_0), por lo que se recomienda Q6_K o Q8_0 para aplicaciones sensibles a la precision. Los niveles Q5_K_M, Q4_K_S y Q2_K no estan disponibles.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/Maxwell-V1-Flash-GGUF
- Modelo base: https://huggingface.co/maxwell-model/Maxwell-V1-Flash
- Pagina oficial: https://maxwell-llm.ai/
- Playground: https://maxwell-llm.ai/playground
- Informe tecnico: https://github.com/maxwell-model/Maxwell-V1-Flash/blob/main/Maxwell_v1_flash_tech_report.pdf
- GitHub: https://github.com/maxwell-model/Maxwell-V1-Flash
- PR de llama.cpp: https://github.com/ggml-org/llama.cpp/pull/32643
