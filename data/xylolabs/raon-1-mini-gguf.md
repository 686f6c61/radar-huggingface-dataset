# Xylolabs/Raon-1-mini-GGUF

## Resumen

Raon-1-mini GGUF es la distribución cuantizada en formato GGUF del modelo base KRAFTON/Raon-1-mini, publicada por Xylolabs. El modelo original lo desarrolla KRAFTON y emplea una arquitectura de mezcla de expertos (MoE) orientada a generación de texto conversacional en coreano e inglés. Esta versión GGUF permite ejecutar el modelo en llama.cpp y en el fork específico mantenido por KRAFTON, lo que facilita su despliegue en hardware de consumo y en estaciones de trabajo con GPU únicas.

La relevancia de esta publicación reside en el empaquetado: ofrece ocho niveles de cuantización (desde Q8_0 hasta Q2_K) con métricas de divergencia KL y acuerdo top-1 publicadas para cada uno, además de un borrador de decodificación especulativa (DFlash2) que acelera la inferencia. El repositorio ocupa 162,7 GB en total, aunque cada archivo individual ronda entre 13 y 31 GB.

El dato de parámetros totales registrado en safetensors (677.776.640) no es coherente con el tamaño de los pesos cuantizados ni con la etiqueta MoE del modelo; los archivos Q8_0 de 30,69 GB implican un modelo de varios miles de millones de parámetros. Se recomienda tratar la cifra de safetensors como no fiable y consultar la model card del modelo base para el recuento real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE); detalles de capas y atención no disponibles |
| Parametros totales | No disponible de forma fiable (el dato de safetensors, 677.776.640, es inconsistente con el tamano de los pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | Hasta 256K tokens segun la tabla de hardware de la model card (64K en configuraciones de 24-32 GB de VRAM con KV en f16) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M, Q2_K; borrador DFlash2 en Q8_0 |
| Idiomas soportados | Coreano (ko) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), mas archivo imatrix |
| Tamano de los archivos | De 13,14 GB (Q2_K) a 30,69 GB (Q8_0); borrador DFlash2 de 0,73 GB; imatrix de 164,21 MB |

## Arquitectura y entrenamiento

La model card identifica el modelo como MoE, pero no detalla el numero de capas, la dimension oculta, el numero de expertos ni la estrategia de enrutamiento. Tampoco se especifican los datos de entrenamiento (numero de tokens, composicion del corpus, fases de RLHF o DPO). La unica informacion tecnica sobre el pipeline es que Xylolabs convirtio los pesos originales a GGUF y los cuantizo, y que las metricas KL se calcularon contra los pesos MXFP8 publicados desquantizados a BF16.

La innovacion tecnica destacable es el soporte de decodificacion especulativa mediante el borrador DFlash2, que se combina con el modelo objetivo Q8_0 en el fork de llama.cpp de KRAFTON (rama `raon-1-mini`, commit `e1647091f3f53c63c184c536d7b33b5958e60225` o posterior). El sistema usa el tipo de especulacion `draft-dflash` con hasta 7 tokens de borrador y muestreo probabilistico. Segun la model card, en una H200 con decodificacion greedy y modo thinking desactivado se alcanzan 282,6 tok/s en GSM8K frente a 143,3 tok/s sin borrador (aceleracion de 1,97x, longitud media aceptada de 5,22 tokens).

## Capacidades

- Generacion de texto conversacional en coreano e ingles.
- Razonamiento de varios pasos, con un modo "thinking" que la model card menciona como desactivable (se refiere a las etiquetas think del chat template).
- Uso del chat template integrado mediante la opcion `--jinja` de llama-server.
- Decodificacion especulativa con el borrador DFlash2 para reducir latencia.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Soporte de contexto largo, hasta 256K tokens en configuraciones con suficiente memoria.
- No hay evidencia en la informacion disponible de soporte de tool calling, vision, audio ni otras modalidades.

## Casos de uso

- Asistente conversacional en coreano e ingles: el modelo esta entrenado para ambos idiomas y su formato GGUF permite desplegarlo en servidores locales con llama-server y el chat template activado.
- Razonamiento matematico interactivo: los benchmarks de velocidad con GSM8K y el modo thinking sugieren uso en resolucion de problemas paso a paso, con la decodificacion especulativa reduciendo la latencia percibida.
- Despliegue en estaciones de trabajo con una sola GPU: con Q4_K_S (18,7 GB) cabe en una RTX 4090 o RTX 3090 de 24 GB y mantiene 64K de contexto con KV en f16, lo que permite asistentes de codigo o documentacion con contexto amplio.
- Procesamiento de documentos largos: en configuraciones de 48 GB o mas (Q8_0 con 256K de contexto) se pueden analizar contratos, informes o transcripciones extensas en una sola pasada.
- Inferencia en hardware Apple Silicon: la tabla de la model card incluye Mac Studio M5 Max y M5 Ultra con memoria unificada de 128 a 512 GB, adecuados para desarrollo local y prototipado sin GPU dedicada.
- Servicio de inferencia de alto rendimiento: en una H200, el modelo Q8_0 con borrador DFlash2 alcanza 282,6 tok/s en GSM8K, suficiente para atender varias peticiones concurrentes en un entorno de produccion interno.
- Evaluacion comparativa de cuantizaciones: las metricas KL y top-1 publicadas por archivo permiten elegir el nivel de compresion segun la tolerancia a perdida de calidad, util en equipos que calibran despliegues.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card solo incluye metricas de fidelidad de cuantizacion (divergencia KL y acuerdo top-1 frente a los pesos MXFP8 desquantizados a BF16) y de velocidad de inferencia.

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | 30,69 GB | 0,005885 | 96,87% | 0,002753 | 97,90% | 0,002143 | 97,63% |
| Q6_K | 25,84 GB | 0,011122 | 95,37% | 0,004970 | 96,51% | 0,004166 | 96,25% |
| Q5_K_M | 22,18 GB | 0,020981 | 93,98% | 0,007163 | 95,96% | 0,006581 | 95,77% |
| Q4_K_M | 19,69 GB | 0,041563 | 91,79% | 0,013269 | 94,67% | 0,013405 | 93,86% |
| Q4_K_S | 18,68 GB | 0,042889 | 91,99% | 0,013977 | 94,77% | 0,013805 | 94,16% |
| IQ4_XS | 16,21 GB | 0,068845 | 89,61% | 0,022003 | 93,08% | 0,023784 | 92,20% |
| Q3_K_M | 15,34 GB | 0,119215 | 86,88% | 0,033337 | 92,12% | 0,041540 | 89,77% |
| Q2_K | 13,14 GB | 0,279278 | 79,29% | 0,087519 | 86,59% | 0,122242 | 82,98% |

Rendimiento de decodificacion especulativa (una H200, greedy, thinking desactivado, 10 prompts de 256 tokens nuevos):

| Objetivo | Prompts | Sin borrador (tok/s) | Con borrador (tok/s) | Longitud aceptada media | Aceleracion |
|---|---|---:|---:|---:|---:|
| Q8_0 | GSM8K | 143,3 | 282,6 | 5,22 | 1,97x |
| Q8_0 | Chat abierto | 147,1 | 183,5 | 3,06 | 1,25x |
| Q4_K_M | GSM8K | 173,7 | 239,9 | 4,35 | 1,38x |
| Q4_K_M | Chat abierto | 173,8 | 173,1 | 3,16 | 1,00x |

## Requisitos de hardware

- VRAM estimada: de 13,14 GB (Q2_K) a 30,69 GB (Q8_0); sumar memoria para el KV cache segun la longitud de contexto.
- GPU de consumo: RTX 4090 o RTX 3090 (24 GB) con Q4_K_S y 64K de contexto; RTX 5090 (32 GB) con Q6_K y 64K.
- GPU profesionales: RTX 6000 Ada o dos GPU de 24 GB (48 GB) con Q8_0 y 256K; H100, RTX PRO 6000 Blackwell, H200, B200 y B300 con Q8_0 y 256K.
- Memoria unificada: DGX Spark (128 GB), Mac Studio M5 Max (128 GB) y M5 Ultra (256-512 GB) con Q8_0 y 256K.
- Despliegue: obligatorio el fork de llama.cpp de KRAFTON (rama `raon-1-mini`), compilado con soporte CUDA (`-DGGML_CUDA=ON`) para NVIDIA; se usa `llama-server` con `--jinja`, `-ngl 99` y `-c` segun el contexto deseado.
- Throughput: 143-174 tok/s sin borrador en H200; hasta 282,6 tok/s con DFlash2 en GSM8K. La model card no publica latencias para GPU de consumo.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de modelos alternativos de la misma categoria ni resultados de benchmarks que permitan una comparacion de rendimiento con otros modelos MoE de tamano similar.

## Limitaciones y advertencias

- El recuento de parametros de safetensors (677.776.640) contradice el tamano de los pesos GGUF; no debe usarse para estimar requisitos de memoria ni comparaciones.
- La model card no documenta la composicion del dataset de entrenamiento, los sesgos conocidos ni el riesgo de alucinacion; se debe evaluar empiricamente antes de usar en produccion.
- Soporte limitado a coreano e ingles; el rendimiento en castellano u otros idiomas no esta verificado.
- Requiere un fork especifico de llama.cpp (rama `raon-1-mini`); no funciona con versiones estandar ni con otros runtimes sin adaptacion.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base puede tener condiciones adicionales que conviene revisar en KRAFTON/Raon-1-mini.
- Q2_K y Q3_K_M muestran perdidas notables de fidelidad (top-1 del 79,29% y 86,88% en WikiText-2); no se recomiendan para tareas sensibles a la precision.
- El modo thinking debe gestionarse explicitamente en el chat template; desactivarlo cambia el comportamiento de razonamiento.
- El repositorio ocupa 162,7 GB en total; descargar solo el archivo necesario para el hardware objetivo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/Raon-1-mini-GGUF
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-mini
- Licencia: https://huggingface.co/Xylolabs/Raon-1-mini-GGUF/blob/main/LICENSE
- Fork de llama.cpp de KRAFTON: https://github.com/krafton-ai/llama.cpp/tree/raon-1-mini
- Benchmarks completos: https://huggingface.co/Xylolabs/Raon-1-mini-GGUF/blob/main/BENCHMARKS.md
