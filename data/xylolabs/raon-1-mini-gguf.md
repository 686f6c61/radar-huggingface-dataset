# Xylolabs/Raon-1-mini-GGUF

## Resumen

Raon-1-mini-GGUF es la version cuantizada en formato GGUF del modelo KRAFTON/Raon-1-mini, publicada por Xylolabs para su uso con llama.cpp y el ecosistema llama-cpp. Se trata de un modelo de generacion de texto con arquitectura MoE (mixture of experts), orientado a conversacion y despliegue local, segun las etiquetas de la model card.

El modelo base lo desarrolla KRAFTON y Xylolabs se encarga de la conversion a GGUF y de la cuantizacion en multiples niveles (Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M y Q2_K), acompanadas de una tabla de fidelidad (KL divergence y top-1 agreement frente a los pesos MXFP8 de referencia). Los pesos requieren un fork especifico de llama.cpp de KRAFTON (rama `raon-1-mini`, commit `e1647091` o posterior).

Su relevancia radica en que permite ejecutar un modelo MoE con soporte de contexto largo (hasta 256K segun la tabla de hardware para Q8_0 y 64K para Q4_K_S/Q6_K) en GPUs de consumo o de gama profesional, con opciones de decodificacion especulativa mediante el drafter DFlash2 de KRAFTON. El repo ocupa 162,7 GB en total y la descarga mas popular, el archivo Q8_0, pesa 30,69 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), segun etiquetas de la model card; detalles internos no disponibles |
| Parametros totales | no disponible (el recuento de parametros no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 256K con Q8_0 (48 GB de VRAM); 64K con Q4_K_S (24 GB) y Q6_K (32 GB), segun la tabla de hardware del autor |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M, Q2_K (tamano de 30,69 GB a 13,14 GB) |
| Idiomas soportados | coreano (ko) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (libreria gguf, compatible con llama-cpp) |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo tiene arquitectura MoE, pero no se detallan el numero de expertos, la dimension del modelo, el numero de capas ni la ventana de atencion. Los pesos base son KRAFTON/Raon-1-mini, publicado en Hugging Face, y Xylolabs realizo la conversion a GGUF y la cuantizacion, no un reentrenamiento. Por tanto, no hay datos propios de Xylolabs sobre dataset de entrenamiento; para el modelo base, los datos de entrenamiento, numero de tokens, composicion del corpus y si hubo RLHF/DPO no estan disponibles en la informacion proporcionada.

Como innovaciones tecnicas del repositorio, destacan la tabla de fidelidad de cuantizacion (KL divergence y top-1 agreement frente a los pesos MXFP8 de referencia de KRAFTON, evaluada en WikiText-2, Chat y Held-out) y el soporte de decodificacion especulativa mediante el drafter DFlash2 de KRAFTON (`Raon-1-mini-dflash2-Q8_0.gguf`, con `--spec-type draft-dflash`, `--spec-draft-n-max 7` y muestreo probabilistico). El repositorio tambien incluye un sidecar `Raon-1-mini.imatrix` de 164,21 MB.

## Capacidades

- Generacion de texto conversacional, con tag `conversational` y plantilla Jinja (`--jinja`).
- Soporte de moe: solo se activan los expertos necesarios por token, lo que reduce el coste computacional respecto a un modelo denso del mismo total de parametros.
- Multilingue limitado a coreano e ingles.
- Compatible con llama-server y, por extension, con herramientas del ecosistema llama.cpp.
- Decodificacion especulativa con el drafter DFlash2 para mejorar el throughput.
- Integracion con endpoints compatibles (tag `endpoints_compatible`).
- No se especifican capacidades de vision, audio, tool calling ni razonamiento multi-paso en la informacion disponible.

## Casos de uso

- Despliegue local de un asistente conversacional en coreano e ingles: el modelo puede ejecutarse con llama-server usando `-c 32768` y la cuantizacion Q8_0 en una GPU de 48 GB, ofreciendo respuestas multilingues en hardware de workstation.
- Atencion al cliente automatizada en mercados coreanos: el soporte de coreano e ingles cubre usuarios bilingues, y el contexto de hasta 64K-256K permite mantener historiales largos de conversacion multi-turno.
- Generacion de texto en entornos con recursos limitados: la cuantizacion Q4_K_S (18,68 GB) cabe en una GPU de 24 GB y el Q2_K (13,14 GB) permite ejecucion en GPU de consumo, con la consiguiente perdida de fidelidad (top-1 del 82,98% en Held-out).
- Integracion en herramientas basadas en llama.cpp: los archivos GGUF se cargan directamente en `llama-server`, lo que facilita montar una API compatible con OpenAI para aplicaciones internas.
- Aceleracion de inferencia con decodificacion especulativa: usando el drafter DFlash2 junto al Q8_0 se reduce la latencia en generacion autoregresiva, adecuado para aplicaciones interactivas.
- Evaluacion de fidelidad de cuantizacion en investigacion: la tabla de KL y top-1 proporcionada permite comparar cuantizaciones y rivales (archivo BENCHMARKS.md) para elegir el mejor compromiso tamano/calidad.
- Conversaciones con contexto muy largo: la configuracion de 48 GB y Q8_0 soporta 256K de contexto, util para analisis de documentos extensos en ingles o coreano.

## Benchmarks y rendimiento

Los unicos datos de evaluacion publicados en la informacion proporcionada corresponden a la fidelidad de cuantizacion frente a los pesos MXFP8 de referencia (KL divergence y top-1 agreement). El autor indica que KL y top-1 se calculan con los primeros 40 chunks de 512 tokens para WikiText-2 y los primeros 20 para Chat y Held-out.

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs Q8_0 | 30,69 GB | 0,005885 | 96,87% | 0,002753 | 97,90% | 0,002143 | 97,63% |
| Xylolabs Q6_K | 25,84 GB | 0,011122 | 95,37% | 0,004970 | 96,51% | 0,004166 | 96,25% |
| Xylolabs Q5_K_M | 22,18 GB | 0,020981 | 93,98% | 0,007163 | 95,96% | 0,006581 | 95,77% |
| Xylolabs Q4_K_M | 19,69 GB | 0,041563 | 91,79% | 0,013269 | 94,67% | 0,013405 | 93,86% |
| Xylolabs Q4_K_S | 18,68 GB | 0,042889 | 91,99% | 0,013977 | 94,77% | 0,013805 | 94,16% |
| Xylolabs IQ4_XS | 16,21 GB | 0,068845 | 89,61% | 0,022003 | 93,08% | 0,023784 | 92,20% |
| Xylolabs Q3_K_M | 15,34 GB | 0,119215 | 86,88% | 0,033337 | 92,12% | 0,041540 | 89,77% |
| Xylolabs Q2_K | 13,14 GB | 0,279278 | 79,29% | 0,087519 | 86,59% | 0,122242 | 82,98% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada por cuantizacion: Q8_0 30,69 GB (recomendado 48 GB para contexto de 256K), Q6_K 25,84 GB (32 GB), Q4_K_S 18,68 GB (24 GB para 64K de contexto), Q2_K 13,14 GB.
- GPU recomendadas segun el autor: 48 GB para Q8_0 (p. ej. A6000/RTX A6000), 32 GB para Q6_K, 24 GB para Q4_K_S.
- Cabe en GPU de consumo: si, con Q4_K_S (18,68 GB) o inferiores en tarjetas de 24 GB como la RTX 4090; Q2_K (13,14 GB) en tarjetas de 16 GB.
- Opciones de despliegue: llama-server y llama.cpp (requiere el fork de KRAFTON, rama `raon-1-mini`, commit `e1647091` o posterior, compilado con `-DGGML_CUDA=ON`); en el ejemplo oficial se usa `-ngl 99 -c 32768 --jinja`. No se mencionan otras opciones como vLLM, TGI u Ollama.
- Decodificacion especulativa: con el drafter DFlash2 (`Raon-1-mini-dflash2-Q8_0.gguf`) y los parametros `--spec-type draft-dflash --spec-draft-n-max 7 --spec-draft-sampling probabilistic -ngl 99 -ngld 99 -fa on`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. La model card menciona que el archivo `BENCHMARKS.md` incluye comparacion con "rivals", pero no se detallan sus nombres ni resultados.

## Limitaciones y advertencias

- Recuento de parametros sin verificar: no debe inferirse el tamano ni la VRAM a partir de el.
- Contexto e idioma: solo se declaran coreano e ingles; no hay soporte documentado para castellano ni otras lenguas.
- Fidelidad de cuantizacion: las cuantizaciones bajas pierden calidad notablemente (Q2_K baja a 79,29% de top-1 en WikiText-2 y 82,98% en Held-out); Q3_K_M y Q2_K no son recomendables para produccion sensible a la precision.
- Requiere un fork especifico de llama.cpp (rama `raon-1-mini`, commit `e1647091` o posterior); no funciona con builds estandar de llama.cpp sin ese cambio.
- Licencia Apache 2.0: permite uso comercial, pero debe conservarse el aviso de licencia; el modelo base es de KRAFTON y la cuantizacion es de Xylolabs.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- Sesgos conocidos: no documentados.
- La decodificacion especulativa solo se indica con el drafter DFlash2 y el objetivo Q8_0; no se documenta su comportamiento con otros niveles de cuantizacion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Raon-1-mini-GGUF
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-mini
- Fork de llama.cpp de KRAFTON: https://github.com/krafton-ai/llama.cpp/tree/raon-1-mini
- llama.cpp (upstream): https://github.com/ggml-org/llama.cpp
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/raon-1-mini-gguf/
- Repositorio de Xylolabs con assets (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md (relativo en el repo): https://huggingface.co/Xylolabs/Raon-1-mini-GGUF/blob/main/BENCHMARKS.md
