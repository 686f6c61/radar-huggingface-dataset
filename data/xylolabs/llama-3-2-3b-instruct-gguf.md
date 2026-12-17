# Xylolabs/Llama-3.2-3B-Instruct-GGUF

## Resumen

Llama-3.2-3B-Instruct-GGUF es una coleccion de cuantizaciones en formato GGUF del modelo meta-llama/Llama-3.2-3B-Instruct, publicada por Xylolabs. El modelo base es un transformer autoregresivo denso de 3.212.749.888 parametros (~3,2 B) desarrollado por Meta, ajustado para instrucciones y conversacion, con una ventana de contexto de 128.000 tokens segun la documentacion oficial del modelo original.

El aporte de esta ficha no es el modelo en si, sino el proceso de cuantizacion: Xylolabs ha generado variantes calibradas con imatrix desde Q2_K hasta Q8_0, pensadas para su uso con llama.cpp y runtimes compatibles (Ollama, LM Studio, etc.). Incluye una tabla de divergencia KL y acuerdo top-1 frente a la referencia BF16, lo que permite elegir el compromiso tamano/calidad con datos medidos en lugar de estimaciones.

Es relevante ahora porque permite ejecutar un modelo instructivo de 3 B en hardware de consumo (desde portatiles con 4-8 GB de RAM hasta GPUs de 24 GB) manteniendo buena fidelidad respecto al modelo original, y porque la cuantizacion con imatrix reduce la perdida de calidad en bit depths bajos respecto a cuantizaciones sin calibracion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (familia Llama 3.2) |
| Parametros totales | 3.212.749.888 (~3,2 B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 128.000 tokens (modelo base); la model card indica hasta 32K en configuracion de 24 GB+ |
| Tipos de cuantizacion | Q2_K, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (calibradas con imatrix) |
| Idiomas soportados | no disponible en la informacion proporcionada (el modelo base oficial declara 8 idiomas) |
| Licencia | Llama 3.2 Community License |
| Formato de pesos | GGUF (llama.cpp) |
| Tamano del repo | 29,9 GB (incluye todas las variantes) |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct (revision 0cb88a4f) |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo subyacente es Llama 3.2 3B Instruct, un transformer decoder-only denso con atencion por grupos (GQA) y tokenizador BPE de la familia Llama 3. No es un modelo MoE ni hibrido. Los detalles de entrenamiento del modelo base (numero de tokens, composicion del dataset, fases de RLHF/DPO) no estan disponibles en la informacion proporcionada; corresponden a la model card de Meta, no a esta ficha.

La innovacion tecnica de esta publicacion es el proceso de cuantizacion: Xylolabs aplica calibracion con imatrix (matrices de importancia por capa) para generar los ficheros GGUF, y publica metricas de fidelidad frente a la referencia BF16 en WikiText-2 y en prosa held-out. La divergencia KL media y el acuerdo top-1 permiten cuantificar la degradacion de cada variante: Q8_0 alcanza 98,68 % de acuerdo top-1 en WikiText-2, Q4_K_M un 92,72 % y Q2_K cae a 74,29 %, lo que marca un limite practico claro para el uso de las cuantizaciones mas agresivas.

## Capacidades

- Generacion de texto conversacional e instrucciones (modelo ajustado para chat con plantilla de Llama 3).
- Razonamiento y respuesta a preguntas en formato multi-turno.
- Generacion y explicacion de codigo en lenguajes comunes.
- Operaciones matematicas basicas y de varios pasos.
- Soporte de tool calling / function calling segun las capacidades del modelo base Llama 3.2 Instruct (no verificado en esta ficha).
- Capacidades multilingues limitadas a las del modelo base; la model card de esta cuantizacion no lista idiomas.
- No dispone de vision ni audio (la variante con vision de la familia Llama 3.2 es el modelo 11B, no este 3B).
- Compatible con endpoints de inferencia (tag `endpoints_compatible`) y con el ecosistema llama.cpp.

## Casos de uso

- Asistente local en portatil: con la variante Q4_K_M (2,02 GB) el modelo cabe en equipos con 8 GB de RAM y ofrece respuestas conversacionales sin conexion, adecuado para prototipado y uso personal.
- Generacion de codigo en entornos con recursos limitados: la variante Q5_K_M (2,32 GB) mantiene un 95,61 % de acuerdo top-1 con el modelo BF16, suficiente para autocompletado y explicacion de fragmentos en IDE locales.
- Clasificacion y extraccion de informacion estructurada: el modelo puede convertir texto libre en JSON o etiquetas mediante prompting, integrándose en pipelines de preprocesado donde no se justifica un modelo mayor.
- Chatbot de atencion al cliente de baja latencia: al ser un modelo de 3 B, la latencia por token es baja en GPU de consumo, lo que permite conversaciones interactivas con contexto moderado.
- Resumen y reescritura de documentos: con ventanas de contexto amplias (hasta 32K en configuraciones de 24 GB+) puede resumir articulos o correos manteniendo coherencia.
- Evaluacion comparativa de cuantizaciones: la tabla de KL y top-1 publicada convierte este repo en una referencia practica para medir el impacto de la cuantizacion en tareas de generacion.
- Despliegue en edge o dispositivos Apple Silicon: la model card indica compatibilidad con Macs de Apple Silicon hasta 32K de contexto usando Q8_0 (3,42 GB).

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de cuantizacion (no benchmarks de tareas como MMLU o HumanEval):

| Cuantizacion | Tamano | KL WikiText-2 | Top-1 WikiText-2 | KL held-out | Top-1 held-out |
|---|---:|---:|---:|---:|---:|
| Q2_K | 1,36 GB | 0,325052 | 74,29 % | 0,491366 | 66,85 % |
| Q3_K_M | 1,69 GB | 0,059207 | 88,29 % | 0,090798 | 84,63 % |
| IQ4_XS | 1,83 GB | 0,026521 | 91,81 % | 0,041784 | 89,55 % |
| Q4_K_S | 1,93 GB | 0,022471 | 92,53 % | 0,033763 | 90,36 % |
| Q4_K_M | 2,02 GB | 0,020474 | 92,72 % | 0,031131 | 90,67 % |
| Q5_K_M | 2,32 GB | 0,007542 | 95,61 % | 0,012022 | 94,28 % |
| Q6_K | 2,64 GB | 0,003542 | 97,02 % | 0,005878 | 95,75 % |
| Q8_0 | 3,42 GB | 0,000587 | 98,68 % | 0,001137 | 98,23 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible para esta cuantizacion.

## Requisitos de hardware

- VRAM/RAM estimada segun variante: Q2_K ~1,4 GB; Q3_K_M ~1,7 GB; Q4_K_M ~2,0 GB; Q5_K_M ~2,3 GB; Q6_K ~2,6 GB; Q8_0 ~3,4 GB. A esto hay que sumar la cache KV, que crece con el contexto.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM para Q4_K_M; RTX 3060/4060 (8-12 GB) para contexto largo; A100/H100 solo si se busca throughput masivo o contexto de 128K.
- Cabe en GPU de consumo: si, en RTX 3050 8 GB o superiores con Q4_K_M; en GPUs de 24 GB (RTX 3090/4090) y Apple Silicon con Q8_0 hasta 32K de contexto, segun la model card.
- Opciones de despliegue: llama.cpp (`llama-cli -hf Xylolabs/Llama-3.2-3B-Instruct-GGUF:Q4_K_M`), Ollama, LM Studio, llama-cpp-python y servidores compatibles con GGUF. vLLM y TGI no consumen GGUF de forma nativa.
- Latencia y throughput: no disponibles en la informacion proporcionada. En GPUs de consumo se espera una generacion interactiva, pero no hay cifras medidas en la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|
| Xylolabs Llama-3.2-3B-Instruct-GGUF | 3,2 B | 128K (32K en 24 GB+) | Llama 3.2 Community | GGUF, 8 cuantizaciones |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128K | Llama 3.2 Community | safetensors (BF16) |
| Qwen2.5-3B-Instruct | ~3 B | 32K | Apache 2.0 | safetensors y GGUF de terceros |
| Phi-3.5-mini-instruct | 3,8 B | 128K | MIT | safetensors y GGUF de terceros |

La ventaja de esta publicacion frente al modelo original es el formato GGUF listo para llama.cpp con metricas de fidelidad publicadas; frente a otras cuantizaciones de terceros, la diferencia esta en la calibracion con imatrix y en la transparencia de las cifras KL/top-1.

## Limitaciones y advertencias

- Sesgos: hereda los sesgos del modelo base Llama 3.2 3B Instruct; no se documentan analisis de sesgo especificos en esta cuantizacion.
- Alucinacion: un modelo de 3 B tiene mayor tendencia a inventar hechos que modelos mayores; conviene validar salidas en tareas factuales.
- Contexto: aunque el modelo base soporta 128K, la model card de esta cuantizacion indica hasta 32K en configuraciones de 24 GB+; el uso de contextos mayores exige mas memoria para la cache KV.
- Idiomas: la cuantizacion no declara lista de idiomas; el rendimiento fuera de ingles y los idiomas oficiales del modelo base puede degradarse.
- Licencia: Llama 3.2 Community License con Acceptable Use Policy; el uso comercial esta permitido con condiciones (incluida la atribucion "Built with Llama" y restricciones de la politica de uso aceptable). Revisar `LICENSE.txt` y `USE_POLICY.md` antes de desplegar.
- Cuantizaciones bajas: Q2_K y Q3_K_M muestran una caida notable de fidelidad (74,29 % y 88,29 % de top-1 en WikiText-2); no se recomiendan para tareas sensibles a la precision.
- Produccion: al ser una cuantizacion de terceros, no hay garantia de soporte ni de actualizaciones por parte de Meta; fijar la revision del fichero GGUF en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-GGUF
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de llama.cpp: https://github.com/ggml-org/llama.cpp
