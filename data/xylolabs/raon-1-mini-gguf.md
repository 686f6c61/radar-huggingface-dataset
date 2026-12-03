# Xylolabs/Raon-1-mini-GGUF

## Resumen

Raon-1-mini es un modelo de lenguaje de arquitectura Mixture of Experts (MoE) desarrollado originalmente por KRAFTON. Esta ficha cubre la versión cuantizada en formato GGUF publicada por Xylolabs, pensada para ejecución local con llama.cpp. El modelo base está etiquetado como MoE y soporta coreano e inglés, lo que lo sitúa como una opción interesante para aplicaciones bilingües en ese par de idiomas.

La relevancia de esta publicación radica en el trabajo de cuantización: Xylolabs ofrece ocho niveles de cuantización (desde Q8_0 hasta Q2_K) con métricas de divergencia KL y acuerdo top-1 frente a los pesos MXFP8 de referencia, además de un drafter DFlash2 para decodificación especulativa. Según los datos de la model card, las cuantizaciones de Xylolabs superan en precisión a las equivalentes publicadas por KRAFTON en todos los niveles comparados.

Un dato llamativo es la discrepancia entre el recuento de parámetros reportado en safetensors (677.776.640) y el tamaño de los ficheros GGUF (30,69 GB en Q8_0). Esa relación no es coherente con un modelo denso de ese número de parámetros, lo que sugiere que el recuento de safetensors no refleja el total real del modelo o que la arquitectura MoE introduce particularidades en el empaquetado. Se recomienda tratar el dato de parámetros con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer; detalles de capas y expertos no disponibles |
| Parametros totales | 677.776.640 (dato de safetensors; no coherente con el tamano de los GGUF, ver advertencias) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 256K segun hardware (64K en GPU de 24 GB; 256K en 48 GB o mas) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M, Q2_K |
| Idiomas soportados | coreano (ko), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); pesos base en MXFP8/BF16 |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura Mixture of Experts, según las etiquetas de la model card. No se dispone de informacion sobre el numero de capas, el numero de expertos, la dimension oculta ni el regimen de activacion de expertos. Tampoco se detalla la composicion del dataset de entrenamiento, el numero de tokens procesados ni si se aplicaron tecnicas de RLHF, DPO o similares.

La innovacion tecnica destacable de esta publicacion es el ecosistema de cuantizacion y aceleracion: incluye un drafter DFlash2 (Raon-1-mini-dflash2-Q8_0.gguf, 0,73 GB) para decodificacion especulativa, compatible con el fork de llama.cpp de KRAFTON (rama `raon-1-mini`, commit `e1647091f3f53c63c184c536d7b33b5958e60225` o posterior). Segun las mediciones del autor en una H200 con decodificacion greedy, el drafter acelera la generacion de 143,3 a 282,6 tok/s en GSM8K con Q8_0 (1,97x) y de 173,7 a 239,9 tok/s con Q4_K_M (1,38x); en chat abierto la mejora es menor (1,25x con Q8_0 y practicamente nula con Q4_K_M). Las cuantizaciones se generaron a partir de los pesos MXFP8 de referencia deconvolucionados a BF16, y las metricas KL se calculan sobre los primeros 40 fragmentos de 512 tokens de WikiText-2 y los primeros 20 de Chat y Held-out.

## Capacidades

- Generacion de texto conversacional en coreano e ingles.
- Razonamiento y matematicas: los benchmarks de velocidad del autor usan GSM8K, lo que indica uso previsto en tareas de razonamiento aritmetico.
- Modo thinking: la model card menciona explicitamente "thinking off" como opcion de configuracion, por lo que el modelo dispone de un modo de razonamiento extendido activable.
- Soporte de plantilla de chat con `--jinja` en llama.cpp.
- Decodificacion especulativa mediante drafter DFlash2 (hasta 7 tokens de borrador, muestreo probabilistico).
- Capacidades de tool calling y function calling: no disponibles en la informacion proporcionada.
- Capacidades de agente multi-paso: no disponibles en la informacion proporcionada.
- Vision y audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistencia conversacional bilingue coreano-ingles: el modelo esta entrenado para ambos idiomas y puede gestionar dialogos multi-turno con contexto de hasta 256K tokens en hardware de 48 GB o superior, adecuado para soporte al cliente en empresas con operaciones en Corea del Sur.
- Razonamiento matematico en local: con el drafter DFlash2 alcanza 282,6 tok/s en GSM8K sobre una H200, lo que lo hace viable para tutoria o resolucion de problemas aritmeticos en entornos con requisitos de privacidad.
- Despliegue en estaciones de trabajo con GPU consumer: la cuantizacion Q4_K_S (18,7 GB) cabe en una RTX 4090 o RTX 3090 de 24 GB manteniendo 64K de contexto, lo que permite prototipado local sin infraestructura cloud.
- Procesamiento de documentos largos: con 256K de contexto en configuraciones de 48 GB o mas (RTX 6000 Ada, H100, Mac Studio), puede resumir o extraer informacion de contratos, informes o transcripciones extensas en coreano o ingles.
- Investigacion sobre cuantizacion: la tabla de divergencia KL y acuerdo top-1 por nivel de cuantizacion convierte este repositorio en una referencia util para estudiar el impacto de la cuantizacion en modelos MoE.
- Generacion de codigo y texto tecnico en pipelines offline: integrable mediante llama-server con API compatible con endpoints, util para entornos air-gapped que no pueden enviar datos a APIs externas.
- Experimentacion con decodificacion especulativa: el par target+drafter permite medir el impacto de DFlash2 en distintos regimenes (greedy, sampling) sobre hardware de datacenter.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K en accuracy) en la informacion disponible. Los unicos datos numericos son metricas de fidelidad de cuantizacion y de velocidad de inferencia.

Fidelidad de cuantizacion (KL frente a pesos MXFP8 deconvolucionados a BF16; menor es mejor):

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 (Xylolabs) | 30,69 GB | 0,005885 | 96,87% | 0,002753 | 97,90% | 0,002143 | 97,63% |
| Q8_0 (KRAFTON) | 30,69 GB | 0,014311 | 95,16% | 0,005511 | 96,45% | 0,004831 | 96,23% |
| Q6_K (Xylolabs) | 25,84 GB | 0,011122 | 95,37% | 0,004970 | 96,51% | 0,004166 | 96,25% |
| Q6_K (KRAFTON) | 25,84 GB | 0,020077 | 93,90% | 0,008033 | 95,77% | 0,007523 | 94,90% |
| Q5_K_M (Xylolabs) | 22,18 GB | 0,020981 | 93,98% | 0,007163 | 95,96% | 0,006581 | 95,77% |
| Q4_K_M (Xylolabs) | 19,69 GB | 0,041563 | 91,79% | 0,013269 | 94,67% | 0,013405 | 93,86% |
| Q4_K_S (Xylolabs) | 18,68 GB | 0,042889 | 91,99% | 0,013977 | 94,77% | 0,013805 | 94,16% |
| IQ4_XS (Xylolabs) | 16,21 GB | 0,068845 | 89,61% | 0,022003 | 93,08% | 0,023784 | 92,20% |
| Q3_K_M (Xylolabs) | 15,34 GB | 0,119215 | 86,88% | 0,033337 | 92,12% | 0,041540 | 89,77% |
| Q2_K (Xylolabs) | 13,14 GB | 0,279278 | 79,29% | 0,087519 | 86,59% | 0,122242 | 82,98% |

Velocidad con decodificacion especulativa (una H200, greedy, thinking off, 10 prompts de 256 tokens):

| Target | Prompts | Tok/s sin drafter | Tok/s con drafter | Longitud media aceptada | Aceleracion |
|---|---|---:|---:|---:|---:|
| Q8_0 | GSM8K | 143,3 | 282,6 | 5,22 | 1,97x |
| Q8_0 | chat abierto | 147,1 | 183,5 | 3,06 | 1,25x |
| Q4_K_M | GSM8K | 173,7 | 239,9 | 4,35 | 1,38x |
| Q4_K_M | chat abierto | 173,8 | 173,1 | 3,16 | 1,00x |

## Requisitos de hardware

- VRAM estimada: 13,1 GB (Q2_K) hasta 30,7 GB (Q8_0), mas el drafter DFlash2 (0,73 GB) si se usa decodificacion especulativa.
- GPU consumer: RTX 4090 o RTX 3090 (24 GB) con Q4_K_S (18,7 GB) y 64K de contexto; RTX 5090 (32 GB) con Q6_K (25,8 GB) y 64K de contexto.
- GPU profesional: RTX 6000 Ada (48 GB), H100 (80 GB), H200 (141 GB), B200 (192 GB) y B300 (288 GB) con Q8_0 y 256K de contexto.
- Memoria unificada: DGX Spark (128 GB), Mac Studio M5 Max (128 GB), Mac Studio M5 Ultra (256 GB y 512 GB) con Q8_0 y 256K de contexto.
- Opciones de despliegue: exclusivamente llama.cpp mediante el fork de KRAFTON (rama `raon-1-mini`). No se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Throughput medido: 143,3 tok/s (Q8_0 sin drafter) y 282,6 tok/s (Q8_0 con drafter en GSM8K) sobre una H200; 173,7 tok/s (Q4_K_M sin drafter) sobre la misma GPU.
- Contexto KV en f16 segun la tabla del autor; no se documentan otras precisiones de cache KV.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria ni datos de rendimiento de calidad que permitan una comparacion significativa. Se puede senalar que existe una version de cuantizaciones GGUF publicada por el propio KRAFTON para el mismo modelo base, y que las metricas KL y top-1 de Xylolabs son superiores a las de KRAFTON en todos los niveles comparados (Q8_0, Q6_K, Q5_K_M, Q4_K_M e IQ4_XS), segun los datos de la model card.

## Limitaciones y advertencias

- Discrepancia en el recuento de parametros: 677.776.640 frente a un fichero Q8_0 de 30,69 GB. El dato de safetensors no es coherente con el tamano de las cuantizaciones y debe verificarse antes de dimensionar infraestructura.
- Requiere un fork especifico de llama.cpp (rama `raon-1-mini` de KRAFTON, commit `e1647091f3f53c63c184c536d7b33b5958e60225` o posterior). No funciona con llama.cpp upstream ni con otras herramientas de inferencia sin adaptacion.
- Idiomas limitados a coreano e ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- El modelo base es de KRAFTON y esta etiquetado como MoE; no se detalla la composicion del dataset de entrenamiento, por lo que no se pueden evaluar sesgos conocidos.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como todo modelo generativo, requiere validacion en produccion.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar el fichero LICENSE del repositorio y la licencia del modelo base KRAFTON/Raon-1-mini.
- El modo thinking y el soporte de tool calling no estan documentados con detalle; verificar su comportamiento antes de disenar agentes.
- Las metricas de velocidad proceden de una unica configuracion (H200, greedy, 10 prompts); el rendimiento en otros hardware y regimenes de muestreo puede diferir.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Raon-1-mini-GGUF
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-mini
- Fork de llama.cpp de KRAFTON (rama raon-1-mini): https://github.com/krafton-ai/llama.cpp/tree/raon-1-mini
- Commit minimo requerido: https://github.com/krafton-ai/llama.cpp/commit/e1647091f3f53c63c184c536d7b33b5958e60225
- Licencia: https://huggingface.co/Xylolabs/Raon-1-mini-GGUF/blob/main/LICENSE
- Repositorio de herramientas de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
