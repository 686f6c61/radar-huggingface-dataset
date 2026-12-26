# Xylolabs/gemma-4-31B-GGUF

## Resumen

Xylolabs/gemma-4-31B-GGUF es una cuantizacion en formato GGUF del modelo multimodal google/gemma-4-31B, publicada por Xylolabs para su uso con llama.cpp. El repositorio incluye el modelo de lenguaje cuantizado en numerosos niveles de precision, junto con proyectores de vision cuantizados (Q8_0) y en BF16, lo que permite procesar entradas de imagen y texto con una ventana de contexto de 32K tokens documentada en la propia model card. El modelo base cuenta con 30.697.345.596 parametros segun los metadatos del Hub.

La relevancia de esta publicacion radica en que ofrece una matriz completa de cuantizaciones con mediciones objetivas de degradacion (divergencia KL y acuerdo top-1 frente a la referencia BF16 sobre WikiText-2), lo que permite a desarrolladores elegir el punto de equilibrio entre tamano de fichero (desde 7.156 GB en IQ1_S hasta 32.636 GB en Q8_0) y calidad de inferencia. Incluye ademas un fichero imatrix (gemma-4-31B.imatrix, 27.56 MB) para cuantizacion con importancia de pesos, y esta publicado bajo licencia Apache 2.0.

Con 41.577 descargas registradas y actualizacion en diciembre de 2026, el repositorio esta orientado a despliegues locales y de borde donde no se dispone de GPU de datacenter, manteniendo capacidades multimodal (image-text-to-text) y soporte multilingue en ingles y coreano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base google/gemma-4-31B; esta publicacion es una cuantizacion GGUF para llama.cpp) |
| Parametros totales | 30.697.345.596 (pesos completos, metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 32K (segun la seccion de hardware de la model card) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, Q3_K_M, Q2_K (familia K-quant) e IQ4_NL, IQ4_XS, IQ3_M, IQ3_S, IQ3_XXS, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S (familia I-quant); proyectores de vision en Q8_0 y BF16 |
| Idiomas soportados | en, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

Esta publicacion no entrena un modelo nuevo: cuantiza el modelo base google/gemma-4-31B, que tiene 30.697.345.596 parametros y una modalidad de pipeline image-text-to-text (entrada de imagen y texto, salida de texto). La model card de la cuantizacion no especifica la arquitectura interna del modelo base (tipo de transformer, mecanismos de atencion, contexto nativo maximo ni composicion de los datos de entrenamiento), por lo que esos datos deben consultarse en la ficha del modelo original de Google, que no forma parte de la informacion proporcionada. Tampoco se indica si el modelo base se entreno con RLHF, DPO u otras tecnicas de alineamiento.

La innovacion propia de esta publicacion es metodologica: ofrece cuantizaciones con imatrix (fichero gemma-4-31B.imatrix de 27.56 MB) y publica metricas de fidelidad frente a BF16 mediante divergencia KL y acuerdo top-1, evaluadas con `-ngl 99 -c 512` sobre 40 chunks de WikiText-2 como referencia y 20 chunks held-out. La degradacion medida pasa de 0.0015 de KL y 98.65% de top-1 en Q8_0 a 2.2351 de KL y 41.32% de top-1 en IQ1_S, lo que acota con precision el rango de cuantizaciones utiles: hasta Q3_K_M (KL 0.0657, top-1 90.04%) el modelo mantiene calidad razonable, mientras que por debajo de IQ2_XXS (top-1 66.00%) la fidelidad se desploma. Los proyectores de vision se distribuyen en Q8_0 y BF16, lo que preserva la calidad del procesamiento visual al margen de la cuantizacion del LLM.

## Capacidades

- Generacion de texto autoregresiva y procesamiento de entradas multimodal de imagen y texto (pipeline image-text-to-text), con soporte de proyectores de vision cuantizados en Q8_0 y BF16.
- Inferencia local con llama.cpp y llama-completion; el CLI de vision es llama-mtmd-cli con el mismo selector `-hf`.
- Ventana de contexto de 32K tokens documentada para los ficheros Q3_K_M, Q5_K_M y Q8_0 en la tabla de hardware.
- Multilenguaje limitado a ingles y coreano segun los metadatos del modelo.
- Distribucion en 18 niveles de cuantizacion para ajustar tamano y calidad al hardware disponible.
- Disponibilidad de la cuantizacion imatrix para recalcular o verificar cuantizaciones con importancia de pesos.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, uso de agentes, razonamiento multi-paso, modulo de pensamiento tipo etiquetas think, audio ni otros modos especiales.

## Casos de uso

- Despliegue multimodal en estaciones de trabajo con 24 GB de VRAM: el fichero Q3_K_M (15.3 GB) permite servir entrada de imagen y texto con 32K de contexto en GPUs consumer de gama alta, manteniendo un acuerdo top-1 del 90.04% frente a BF16.
- Servidores con 48 GB o mas de memoria: el fichero Q8_0 (32.636 GB) ofrece un acuerdo top-1 del 98.65% y una divergencia KL de 0.0015, adecuado para tareas que exigen maxima fidelidad al modelo original, como evaluacion academica o reproduccion de resultados.
- Procesamiento de documentos escaneados y capturas en local: usando llama-mtmd-cli con el selector `-hf Xylolabs/gemma-4-31B-GGUF` y el fichero Q4_K_M (18.687 GB, top-1 95.10%), se puede extraer texto y describir imagenes sin enviar datos a la nube.
- Aplicaciones de borde o entornos sin GPU de datacenter: las variantes IQ3_M (14.424 GB) e IQ2_M (10.917 GB) caben en 16 GB o incluso 12 GB de VRAM con calidad todavia util (90.73% y 82.90% de acuerdo top-1, respectivamente).
- Prototipado rapido de agentes de codigo locales: la model card propone un flujo en el que se indica a un agente de codigo que ejecute el repositorio en llama.cpp siguiendo la seccion "Slowstart for humans"; el fichero Q4_K_M permite iterar con latencia razonable en consumer GPU.
- Aplicaciones en ingles y coreano: el modelo esta etiquetado para en y ko, por lo que resulta apto para asistentes, clasificadores o resumidores en esos dos idiomas, aunque no hay datos de benchmarks especificos para coreano en la informacion disponible.
- Ajuste de presupuesto de memoria en pipelines de inferencia: la tabla accuracy-by-size.csv permite elegir la cuantizacion exacta que cumple un umbral minimo de acuerdo top-1 (por ejemplo, 95% con Q4_K_M y 18.687 GB) sin sobredimensionar el despliegue.

## Benchmarks y rendimiento

Tabla de fidelidad frente a BF16 publicada por el autor (evaluacion con `-ngl 99 -c 512`, WikiText-2 40 chunks y 20 chunks held-out):

| Cuantizacion | Tamano | KL Wiki | top-1 Wiki | KL held-out | top-1 held-out |
|---|---:|---:|---:|---:|---:|
| Q8_0 | 32.636 GB | 0.0015 | 98.65% | 0.0015 | 98.84% |
| Q6_K | 25.201 GB | 0.0030 | 97.77% | 0.0031 | 98.08% |
| Q5_K_M | 21.846 GB | 0.0056 | 97.08% | 0.0065 | 96.94% |
| Q4_K_M | 18.687 GB | 0.0175 | 94.78% | 0.0179 | 95.10% |
| Q4_K_S | 17.763 GB | 0.0201 | 94.65% | 0.0217 | 94.53% |
| IQ4_NL | 17.651 GB | 0.0238 | 93.92% | 0.0311 | 93.25% |
| IQ4_XS | 16.736 GB | 0.0240 | 93.59% | 0.0304 | 93.33% |
| Q3_K_M | 15.287 GB | 0.0657 | 90.04% | 0.0750 | 90.02% |
| IQ3_M | 14.424 GB | 0.0584 | 90.73% | 0.0704 | 89.82% |
| IQ3_S | 13.761 GB | 0.0686 | 89.84% | 0.0854 | 88.28% |
| IQ3_XXS | 12.077 GB | 0.1352 | 86.58% | 0.1543 | 85.29% |
| Q2_K | 11.911 GB | 0.2261 | 82.50% | 0.2663 | 79.92% |
| IQ2_M | 10.917 GB | 0.2177 | 82.90% | 0.2617 | 80.02% |
| IQ2_S | 10.158 GB | 0.2960 | 80.29% | 0.3504 | 77.69% |
| IQ2_XS | 9.530 GB | 0.4225 | 76.37% | 0.4643 | 74.14% |
| IQ2_XXS | 8.675 GB | 0.7807 | 66.00% | 0.7292 | 66.98% |
| IQ1_M | 7.726 GB | 1.2792 | 55.70% | 1.4492 | 51.69% |
| IQ1_S | 7.156 GB | 2.2351 | 41.32% | 2.3834 | 35.61% |

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K u otros) en la informacion disponible; las metricas anteriores miden unicamente fidelidad de la cuantizacion frente al modelo BF16.

## Requisitos de hardware

- VRAM estimada segun la tabla de hardware de la model card: 24 GB para Q3_K_M (15.3 GB de fichero, 32K de contexto), 32 GB para Q5_K_M (21.8 GB, 32K) y 48 GB para Q8_0 (32.6 GB, 32K).
- Opciones por debajo de 24 GB: IQ3_XXS (12.077 GB), Q2_K (11.911 GB), IQ2_M (10.917 GB), IQ2_S (10.158 GB), IQ2_XS (9.530 GB) e IQ2_XXS (8.675 GB); las variantes IQ1_M (7.726 GB) e IQ1_S (7.156 GB) reducen mucho el tamano pero degradan drásticamente la calidad (top-1 por debajo del 56%).
- GPU recomendadas: no se especifican modelos concretos en la informacion disponible; por capacidad de memoria, Q8_0 encaja en GPU de 48 GB o superiores (A100 80GB, H100, RTX 6000 Ada de 48 GB), Q5_K_M en GPU de 32 GB o mas (A100 40GB, H100), y Q3_K_M en consumer GPU de 24 GB (RTX 3090, RTX 4090).
- Funciona en consumer GPU: si, con las cuantizaciones de Q3_K_M hacia abajo en tarjetas de 24 GB, y con IQ3_M, IQ2_M o IQ2_S en tarjetas de 16 GB, a cambio de una perdida proporcional de fidelidad.
- Opciones de despliegue: llama.cpp mediante llama-completion (texto) y llama-mtmd-cli (multimodal), con selector `-hf Xylolabs/gemma-4-31B-GGUF:<cuantizacion>`. Tambien se citan endpoints compatibles segun los metadatos del repo; no se documentan configuraciones especificas para vLLM, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Aspecto | Xylolabs/gemma-4-31B-GGUF (Q4_K_M) | google/gemma-4-31B (BF16) | Otras cuantizaciones GGUF de gemma-4-31B de terceros |
|---|---|---|---|
| Parametros | 30.697.345.596 | 30.697.345.596 | 30.697.345.596 |
| Contexto | 32K documentado | no disponible en esta ficha | no disponible |
| Tamano de fichero | 18.687 GB | varios superiores a 60 GB en BF16 | no disponible |
| Calidad | top-1 95.10% (held-out) frente a BF16 | referencia | no disponible |
| Licencia | Apache 2.0 | no indicada en la informacion | no disponible |
| Disponibilidad | Hub y llama.cpp, con imatrix y metricas KL/top-1 por cuantizacion | Hub | no disponible |

El principal diferencial frente a otras cuantizaciones GGUF de terceros es la publicacion sistematica de metricas de fidelidad por tamano (accuracy-by-size.csv) y de una matriz de hardware recomendada por cantidad de memoria, en lugar de ofrecer solo ficheros sin evaluacion comparativa. No se dispone de datos para construir una comparativa numérica con modelos de otros autores.

## Limitaciones y advertencias

- Las cuantizaciones por debajo de Q3_K_M pierden calidad de forma acusada: IQ2_XXS baja al 66.00% de acuerdo top-1, IQ1_M al 55.70% e IQ1_S al 41.32%, por lo que no son recomendables para tareas que dependan de la precision del modelo.
- Las metricas de fidelidad se calculan sobre WikiText-2 (ingles) y no cubren coreano ni tareas multimodales; la degradacion en esos dominios puede no ser identica.
- El modelo solo esta etiquetado para ingles y coreano; su comportamiento en castellano u otros idiomas no esta documentado.
- La cuantizacion no elimina los sesgos, errores ni alucinaciones del modelo base google/gemma-4-31B, cuyas limitaciones especificas no se detallan en la informacion proporcionada.
- La model card de la cuantizacion no documenta soporte de tool calling, agentes ni razonamiento multi-paso; las aplicaciones que requieran estas capacidades deben verificarse contra el modelo base.
- Aunque la licencia es Apache 2.0, el NOTICE incluye atribuciones a Jiyong Youn (hletrd) y Xylolabs Inc.; conviene revisar los ficheros LICENSE y NOTICE antes de distribuir los pesos en un producto.
- El proyecto de llama.cpp recomendado en la model card debe compilarse con soporte multimodal para usar llama-mtmd-cli; una instalacion sin esa opcion solo permitira inferencia de texto.
- El repositorio ocupa 274.2 GB; descargar el conjunto completo no es necesario, basta con el fichero de cuantizacion elegido y los proyectores de vision.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-31B-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-31B
- Guia de ejecucion de Model Zoo: https://modelzoo.xylolabs.com/m/gemma-4-31b-gguf/
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- BENCHMARKS.md: https://huggingface.co/Xylolabs/gemma-4-31B-GGUF/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/gemma-4-31B-GGUF/blob/main/accuracy-by-size.csv
- Fichero imatrix: https://huggingface.co/Xylolabs/gemma-4-31B-GGUF/blob/main/gemma-4-31B.imatrix
- Repositorio Xylolabs tensix-bfp-gptq (referenciado en los logos de la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
