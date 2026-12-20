# Xylolabs/Qwen3.5-9B-GGUF

## Resumen

Xylolabs/Qwen3.5-9B-GGUF es una coleccion de pesos cuantizados en formato GGUF del modelo base Qwen/Qwen3.5-9B, publicada por Xylolabs para su uso con llama.cpp. El modelo base es un transformer de aproximadamente 8.953.803.264 parametros (unos 8,95 mil millones) orientado a generacion de texto conversacional, con soporte declarado de ingles y coreano y licencia Apache 2.0.

La relevancia de esta ficha reside en que Xylolabs no se limita a convertir los pesos: publica una matriz de cuantizaciones que va desde Q8_0 (9,515 GB) hasta IQ1_S (2,743 GB), con metricas de divergencia KL y acuerdo top-1 frente a los pesos de referencia en BF16, tanto sobre WikiText-2 como sobre un conjunto held-out. Esa granularidad permite elegir el compromiso entre tamano y fidelidad con datos medidos, no estimados.

El repositorio incluye ademas un modulo de prediccion multi-token y ficheros mmproj para entrada multimodal, y la model card indica que el modelo cabe en GPU de 12 GB o superiores y en Apple Silicon con contextos de hasta 256K usando Q4_K_M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3.5-9B; detalles internos no disponibles) |
| Parametros totales | 8.953.803.264 (~8,95 B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 256K segun la model card (con Q4_K_M) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_NL, IQ4_XS, Q3_K_M, IQ3_M, IQ3_S, IQ3_XXS, Q2_K, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S; mmproj en Q8_0 y BF16 |
| Idiomas soportados | Ingles (en), coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen3.5-9B es un transformer de ~8,95 mil millones de parametros. La informacion disponible no detalla el numero de capas, dimensiones de atencion, mecanismo de atencion ni la composicion del dataset de entrenamiento del modelo original; la model card de Xylolabs remite a la model card de Qwen para la documentacion de la familia y la cita.

En el proceso de cuantizacion, Xylolabs emplea cuantizacion con matriz de importancia (etiqueta `imatrix` en el repositorio) y publica metricas de fidelidad frente a los pesos BF16 de referencia. Los ficheros GGUF incluyen un modulo de prediccion multi-token (multi-token prediction), lo que sugiere decodificacion especulativa integrada en el propio modelo. Se distribuyen tambien ficheros de proyeccion multimodal (`mmproj-Qwen3.5-9B-Q8_0.gguf` de 0,62 GB y `mmproj-Qwen3.5-9B-BF16.gguf`) para uso con `llama-mtmd-cli`.

## Capacidades

- Generacion de texto conversacional en ingles y coreano.
- Razonamiento y generacion de codigo: capacidad esperable del modelo base Qwen3.5-9B, aunque la model card no publica evaluaciones especificas.
- Entrada multimodal mediante los ficheros mmproj y `llama-mtmd-cli`.
- Prediccion multi-token incluida en los ficheros GGUF.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Soporte de plantillas de chat mediante `--jinja` en `llama-cli`.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo de razonamiento explicito (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue local en estaciones de trabajo con GPU de 12 GB: usando Q4_K_M (5,580 GB) mas el mmproj Q8_0 (0,62 GB) el modelo cabe en tarjetas como RTX 3060 12 GB o RTX 4070, permitiendo inferencia privada sin conexion a servicios externos.
- Inferencia en Apple Silicon: la model card indica compatibilidad con Macs de silicio de Apple hasta 256K de contexto, lo que habilita asistentes locales sobre documentos largos en portatiles con memoria unificada.
- Procesamiento de documentos extensos: con ventana de hasta 256K tokens se pueden resumir o consultar contratos, informes o bases de codigo completas en una sola pasada, evitando fragmentacion y perdida de contexto entre trozos.
- Atencion al cliente automatizada en ingles y coreano: el modelo soporta conversaciones multi-turno con contexto largo, adecuado para entornos bilingues donde se requiera baja latencia y control de datos.
- Generacion de codigo asistida en local: los ficheros GGUF se integran en flujos de desarrollo mediante llama.cpp, y el modulo de prediccion multi-token reduce la latencia en generaciones largas de codigo.
- Evaluacion de compromiso precision/tamano en investigacion: la tabla de KL y top-1 por cuantizacion permite seleccionar el formato optimo para un presupuesto de memoria concreto, por ejemplo IQ4_XS (5,167 GB, 93,098% top-1 en WikiText-2) frente a Q4_K_M (5,580 GB, 94,603%).
- Prototipado de aplicaciones multimodales: los ficheros mmproj permiten alimentar imagenes junto con texto usando `llama-mtmd-cli` sin salir del ecosistema llama.cpp.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de cuantizacion frente a los pesos BF16 de referencia (KL divergence y acuerdo top-1), no benchmarks de tareas como MMLU o HumanEval.

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Q8_0 | 9,515 GB | 0,001223 | 98,441% | 0,000973 | 98,529% |
| Q6_K | 7,353 GB | 0,004740 | 97,304% | 0,002953 | 97,451% |
| Q5_K_M | 6,461 GB | 0,007396 | 96,363% | 0,005525 | 96,363% |
| Q4_K_M | 5,580 GB | 0,015133 | 94,603% | 0,014435 | 95,069% |
| IQ4_NL | 5,369 GB | 0,023495 | 93,093% | 0,022397 | 92,892% |
| Q4_K_S | 5,352 GB | 0,019286 | 93,534% | 0,019709 | 93,647% |
| IQ4_XS | 5,167 GB | 0,024019 | 93,098% | 0,022466 | 92,843% |
| Q3_K_M | 4,624 GB | 0,078510 | 87,858% | 0,081734 | 87,412% |
| IQ3_M | 4,415 GB | 0,078458 | 88,034% | 0,074766 | 88,020% |
| IQ3_S | 4,371 GB | 0,076383 | 87,779% | 0,076484 | 87,892% |
| IQ3_XXS | 3,938 GB | 0,115587 | 84,770% | 0,124171 | 84,941% |
| Q2_K | 3,827 GB | 0,190871 | 80,201% | 0,216730 | 79,843% |
| IQ2_M | 3,607 GB | 0,211201 | 79,525% | 0,227132 | 79,490% |
| IQ2_S | 3,428 GB | 0,295163 | 75,922% | 0,316992 | 75,637% |
| IQ2_XS | 3,285 GB | 0,331195 | 74,294% | 0,370119 | 73,392% |
| IQ2_XXS | 3,102 GB | 0,467896 | 70,152% | 0,532009 | 68,951% |
| IQ1_M | 2,877 GB | 0,895060 | 59,260% | 0,985890 | 58,667% |
| IQ1_S | 2,743 GB | 1,270193 | 52,907% | 1,470507 | 49,265% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: de 2,7 GB (IQ1_S) a 9,5 GB (Q8_0) solo para los pesos; el fichero recomendado Q4_K_M ocupa 5,580 GB.
- GPU recomendadas: la model card indica que cabe en GPU de 12 GB o superiores. Para Q4_K_M con contexto largo se recomienda al menos 12 GB (RTX 3060 12 GB, RTX 4070, RTX 4070 Ti Super, RTX 4080, A10, L4). Para Q8_0 y contextos muy largos, GPU de 16-24 GB (RTX 4090, A5000, L40S, A100).
- GPU de consumo: si, cabe en tarjetas consumer de 12 GB o mas con Q4_K_M o formatos inferiores; en tarjetas de 8 GB solo caben cuantizaciones de 4 bits o menores con contexto reducido.
- Apple Silicon: compatible segun la model card, hasta 256K de contexto.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-mtmd-cli` para multimodal), y por extension del formato GGUF, servidores compatibles como Ollama o llama.cpp server. vLLM y TGI no trabajan con GGUF de forma nativa.
- Version de llama.cpp: la model card exige una build concreta o posterior (commit `cd959bae99ff4bed22bef2604f45241c09bbb8c8`).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de tareas para comparar el rendimiento del modelo con alternativas. La comparativa se limita a caracteristicas del repositorio.

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-9B-GGUF | ~8,95 B | Hasta 256K (segun model card) | GGUF | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-9B (base) | ~8,95 B | No disponible | Pesos originales (BF16) | Apache 2.0 | Hugging Face |
| Alternativas GGUF de otros cuantizadores | ~8,95 B | Depende de la build de llama.cpp | GGUF | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; el modelo base es de Qwen y no se documentan sesgos especificos en esta ficha.
- Riesgo de alucinacion: no se publican evaluaciones de veracidad; como todo modelo de ~9 B, debe validarse en dominios sensibles.
- Idiomas: solo se declaran ingles y coreano. El rendimiento en castellano no esta documentado y no debe asumirse.
- Cuantizaciones agresivas: por debajo de Q3 el acuerdo top-1 cae por debajo del 88%, y en IQ1_S baja al 52,907% en WikiText-2, lo que implica degradacion severa de calidad. No se recomienda IQ1/IQ2 para produccion.
- Licencia: Apache 2.0, permisiva para uso comercial, con obligacion de conservar avisos de licencia y copyright.
- Version de llama.cpp: los ficheros requieren una build concreta o posterior; versiones antiguas pueden no cargar el modulo de prediccion multi-token.
- Contexto de 256K: la cifra procede de la model card y depende de la cuantizacion y de la memoria disponible; no se detalla el metodo de extension de contexto ni su calidad efectiva.
- Multimodal: requiere ficheros mmproj adicionales y `llama-mtmd-cli`; no funciona con `llama-cli` estandar.
- Repositorio de 86,6 GB: incluye todas las cuantizaciones; descargar solo el fichero necesario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-9B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Guia de ejecucion de Xylolabs Model Zoo: https://modelzoo.xylolabs.com/m/qwen3.5-9b-gguf/
- llama.cpp (build referenciada): https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Benchmarks completos del repositorio: https://huggingface.co/Xylolabs/Qwen3.5-9B-GGUF/blob/main/BENCHMARKS.md
