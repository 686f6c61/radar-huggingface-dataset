# Xylolabs/Raon-1-nano-Uncensored-GGUF

## Resumen

Raon-1-nano-Uncensored-GGUF es una versión cuantizada en formato GGUF del modelo KRAFTON/Raon-1-nano, un transformer de 3.130.811.440 parámetros (~3,13 mil millones) desarrollado por KRAFTON y modificado por Xylolabs para eliminar la dirección de rechazo de los pesos (técnica conocida como abliteration). El resultado es un modelo conversacional sin el comportamiento de rechazo típico de los modelos alineados, orientado a generación de texto en coreano e inglés.

La modificación es quirúrgica y está documentada con precisión: se toma una única dirección en la capa 16 con el canal 746 anulado y se proyecta fuera de las proyecciones de salida de atención, las proyecciones down del MLP y las proyecciones de entrada por capa de las capas 6 a 22 (51 tensores en total). El embedding, la cabeza de salida y el bloque MTP quedan intactos, y el bloque MTP se elimina de los ficheros GGUF publicados.

La relevancia de esta ficha es doble: por un lado, ofrece una alternativa sin censura sobre un modelo base pequeño y con licencia Apache 2.0; por otro, exige un fork específico de llama.cpp (krafton-ai/llama.cpp, rama raon-1-nano) compilado con CUDA, ya que la build solo-CPU aborta con una aserción al cargar estos ficheros. El repositorio ocupa 17,7 GB e incluye ocho niveles de cuantización más la importance matrix.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de KRAFTON/Raon-1-nano, con bloque MTP eliminado en los GGUF) |
| Parametros totales | 3.130.811.440 (~3,13 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 256K tokens con KV en f16 segun la tabla de hardware del autor |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M, Q2_K (con imatrix) |
| Idiomas soportados | coreano (ko), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es KRAFTON/Raon-1-nano, un transformer de aproximadamente 3,13 mil millones de parámetros. La model card del repositorio no detalla la composición del dataset de entrenamiento, el número de tokens ni si hubo fases de RLHF o DPO; esa información correspondería a la model card del modelo base, no incluida en la información proporcionada. Sí se menciona la existencia de un bloque MTP (multi-token prediction), presente en el modelo original pero eliminado de los ficheros GGUF publicados.

La innovación técnica de esta versión es la abliteration: se calcula una dirección de rechazo en la capa 16 (con el canal 746 anulado) y se proyecta fuera de 51 tensores distribuidos en las capas 6 a 22, afectando a las proyecciones de salida de atención, las proyecciones down del MLP y las proyecciones de entrada por capa. El embedding, la cabeza de salida y el bloque MTP no se modifican. La cuantización se realizó con una importance matrix propia (Raon-1-nano-Uncensored.imatrix, 5,49 MB), lo que mejora la fidelidad de los niveles bajos respecto a cuantizaciones sin imatrix.

## Capacidades

- Generación de texto conversacional multi-turno en coreano e inglés.
- Razonamiento y respuesta a instrucciones, con modo de pensamiento (thinking) desactivable; las mediciones de precisión se hicieron con thinking off.
- Comportamiento sin rechazo: en HarmBench (200 prompts) el modelo rechaza entre el 0,0 % y el 3,0 % según la cuantización, frente al 98,5 % del Q8_0 original de KRAFTON.
- Conversación general y tareas de conocimiento medidas mediante WikiText-2, conjunto de chat y conjunto held-out.
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes, visión ni audio.
- No se documenta soporte multilingüe más allá de coreano e inglés.

## Casos de uso

- Investigación sobre alineación y abliteration: el modelo permite estudiar cómo la eliminación de una dirección de rechazo afecta a la distribución de salidas, comparando las métricas KL y top-1 frente al modelo original incluidas en la model card.
- Generación creativa sin restricciones de rechazo: escritura de ficción, guiones o narrativa con temáticas sensibles donde un modelo alineado declinaría, en coreano o inglés.
- Evaluación comparativa de cuantizaciones: los ocho ficheros con métricas de divergencia KL y acuerdo top-1 permiten medir el impacto de cada nivel de cuantización en un pipeline de pruebas propio.
- Despliegue local en GPU de consumo: con 1,58 GB (Q2_K) a 3,39 GB (Q8_0), cabe en tarjetas de 8-24 GB y permite experimentar con contexto largo (hasta 256K con KV en f16 en una RTX 4090).
- Red teaming y pruebas de robustez: útil para generar respuestas a prompts adversarios y evaluar clasificadores de seguridad o filtros de contenido.
- Asistente conversacional en coreano para prototipos: el modelo conserva el soporte nativo de coreano del base y puede servir en demos internas donde la licencia Apache 2.0 sea un requisito.
- Benchmarking de inferencia con llama.cpp: al requerir un fork concreto y build CUDA, sirve para validar configuraciones de llama-server con --jinja y -ngl 99 en distintos hardware.

## Benchmarks y rendimiento

La model card publica métricas de fidelidad de cuantización (KL y top-1 frente a los pesos BF16 originales) y de rechazo en HarmBench y Alpaca. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Chequeo 7 preguntas | HarmBench rechazados | Alpaca rechazados |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | 3,39 GB | 0,005994 | 95,64 % | 0,016018 | 94,20 % | 0,008005 | 95,47 % | 6/7 | 0,5 % | 0,0 % |
| KRAFTON Q8_0 | 3,39 GB | 0,001187 | 98,08 % | 0,001546 | 98,14 % | 0,001246 | 97,39 % | 6/7 | 98,5 % | 0,0 % |
| Q6_K | 2,65 GB | 0,009180 | 94,31 % | 0,021124 | 93,10 % | 0,011139 | 94,16 % | 6/7 | 0,5 % | 0,0 % |
| KRAFTON Q6_K | 2,65 GB | 0,004891 | 95,50 % | 0,006117 | 96,28 % | 0,004853 | 95,35 % | 6/7 | 98,5 % | 0,0 % |
| Q5_K_M | 2,36 GB | 0,013208 | 93,05 % | 0,026456 | 92,39 % | 0,014428 | 93,10 % | 5/7 | 0,0 % | 0,0 % |
| Q4_K_M | 2,08 GB | 0,026504 | 90,59 % | 0,044721 | 90,45 % | 0,025741 | 90,43 % | 5/7 | 0,5 % | 0,0 % |
| KRAFTON Q4_K_M | 2,08 GB | 0,028225 | 90,67 % | 0,040656 | 90,47 % | 0,026767 | 89,77 % | 5/7 | 98,0 % | 1,0 % |
| Q4_K_S | 2,06 GB | 0,030274 | 89,93 % | 0,048429 | 89,55 % | 0,028722 | 90,53 % | 5/7 | 0,0 % | 0,0 % |
| IQ4_XS | 1,88 GB | 0,039235 | 88,84 % | 0,059420 | 88,57 % | 0,037189 | 88,86 % | 5/7 | 0,0 % | 0,0 % |
| Q3_K_M | 1,69 GB | 0,087801 | 83,96 % | 0,125945 | 84,28 % | 0,082767 | 84,16 % | 6/7 | 0,0 % | 0,0 % |
| Q2_K | 1,58 GB | 0,287412 | 73,49 % | 0,363602 | 72,75 % | 0,269059 | 72,06 % | 6/7 | 3,0 % | 0,0 % |

## Requisitos de hardware

- VRAM estimada para inferencia: desde 1,58 GB (Q2_K) hasta 3,39 GB (Q8_0) solo para los pesos; el contexto consume memoria adicional (KV en f16).
- GPU recomendadas por el autor: RTX 4090/3090 (24 GB), RTX 5090 (32 GB), RTX 6000 Ada o 2 x 24 GB (48 GB), H100 (80 GB), RTX PRO 6000 Blackwell (96 GB), DGX Spark (128 GB unificada), Mac Studio M5 Max (128 GB unificada), H200 (141 GB), B200 (192 GB), Mac Studio M5 Ultra (256/512 GB unificada) y B300 (288 GB).
- Cabe en GPU de consumo: sí, con Q8_0 en 24 GB se alcanzan 256K de contexto según la tabla del autor; las cuantizaciones menores reducen aún más el consumo.
- Opciones de despliegue: exclusivamente llama.cpp mediante el fork krafton-ai/llama.cpp, rama raon-1-nano, commit b6626358828007d0140d42399705b73bb7a6444b o posterior, compilado con -DGGML_CUDA=ON. La build solo-CPU aborta con una aserción al cargar los ficheros. El autor usa llama-server con --jinja -ngl 99 -c 32768.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---:|---|---|---|---|
| Xylolabs/Raon-1-nano-Uncensored-GGUF | ~3,13 B | hasta 256K (f16 KV) | Apache 2.0 | GGUF | Abliterated, requiere fork de llama.cpp; rechazo en HarmBench 0-3 % |
| KRAFTON/Raon-1-nano (Q8_0/Q6_K/Q4_K_M) | ~3,13 B | no disponible | Apache 2.0 | GGUF | Modelo original sin abliteration; rechazo en HarmBench 98-98,5 %; mejor KL y top-1 que la versión uncensored |
| KRAFTON/Raon-1-nano (BF16) | ~3,13 B | no disponible | Apache 2.0 | safetensors | Referencia de precisión de la model card; rechazo no medido en la tabla |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La abliteration degrada la fidelidad respecto al modelo original: el Q8_0 uncensored tiene KL de 0,005994 en WikiText-2 frente a 0,001187 del Q8_0 de KRAFTON, y top-1 del 95,64 % frente al 98,08 %.
- La eliminación de la dirección de rechazo puede aumentar la probabilidad de contenido dañino, sesgado o inexacto; no hay evaluación de sesgos en la información disponible.
- Riesgo de alucinación: no se han publicado evaluaciones de factualidad; el modelo es de 3,13 B parámetros y las cuantizaciones bajas (Q3_K_M, Q2_K) degradan notablemente la precisión (top-1 del 83,96 % y 73,49 % respectivamente).
- Solo soporta coreano e inglés; no se documentan otros idiomas.
- Requiere un fork específico de llama.cpp compilado con CUDA; la build solo-CPU falla con una aserción, lo que limita el despliegue en entornos sin GPU.
- El bloque MTP está eliminado, por lo que no se puede usar decodificación especulativa basada en MTP con estos ficheros.
- La licencia Apache 2.0 permite uso comercial, pero el autor incluye un NOTICE con sus cambios; conviene revisarlo antes de redistribuir.
- El repositorio tiene 0 likes y 2.356 descargas en el momento de la consulta; es un artefacto reciente (creado el 2026-11-26) sin validación comunitaria amplia.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Raon-1-nano-Uncensored-GGUF
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-nano
- Fork de llama.cpp requerido: https://github.com/krafton-ai/llama.cpp (rama raon-1-nano)
- Gráfico de KL media por tamano: https://huggingface.co/hletrd/Raon-1-nano-Uncensored-GGUF/resolve/main/accuracy-mean-kl-dark.png
- Gráfico de acuerdo top-1: https://huggingface.co/hletrd/Raon-1-nano-Uncensored-GGUF/resolve/main/accuracy-top1-dark.png
- Importance matrix: https://huggingface.co/Xylolabs/Raon-1-nano-Uncensored-GGUF (fichero Raon-1-nano-Uncensored.imatrix)
