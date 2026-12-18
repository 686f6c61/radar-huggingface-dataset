# RikkaBotan/NexteraBERTv2-base

## Resumen

NexteraBERTv2-base es un codificador bidireccional (encoder) de tipo masked language model desarrollado por RikkaBotan, con 128,8 millones de parametros. Forma parte de una familia de cuatro modelos (extratiny, tiny, small y base) disenados para procesar contexto largo con un coste computacional reducido gracias a una mezcla heterogenea de mecanismos de mezcla de tokens: liquid mixer, atencion de ventana deslizante, atencion global y un mixer de espacio de estados.

El modelo se entrena con masked language modeling sobre 173.000 millones de tokens procedentes de conjuntos de datos publicos como Ultra-FineWeb-L1, dclm-edu y UltraData-Code. Su propuesta principal es ofrecer un encoder rapido y eficiente en contexto largo que compita con BERT-base, ModernBERT o DeBERTa-v3 en tareas GLUE y de recuperacion, pero con un coste de atencion lineal en la mayoria de sus bloques.

Es relevante ahora porque los encoders de contexto largo estan volviendo a ser piezas clave en pipelines de recuperacion (RAG), clasificacion de documentos extensos y busqueda semantica, y este modelo demuestra que se puede alcanzar un rendimiento competitivo con 129M de parametros y una arquitectura hibrida no estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder hibrido: 9 bloques MultiheadLily (liquid mixer), 6 bloques de atencion de ventana deslizante (256 tokens), 3 bloques de atencion global con SSSMax, 2 bloques BGM2S (state-space bidireccional con grouped-query) |
| Parametros totales | 128.750.288 (128,8M) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (etiquetado como long-context; ventana de atencion deslizante de 256 tokens en 6 bloques) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers, custom_code) |

## Arquitectura y entrenamiento

El encoder consta de 20 bloques con una anchura de 768. Cada bloque combina un token mixer y un MLP con activacion squared-ReLU. Los token mixers se reparten en cuatro tipos: MultiheadLily (9 bloques), un mixer liquido con gating dependiente de la entrada derivado de liquid time-constant networks y coste lineal en la longitud; atencion de ventana deslizante de 256 tokens (6 bloques); atencion global con SSSMax, que escala los logits de atencion con el numero de claves para mantener la selectividad en entradas largas (3 bloques); y BGM2S, un mixer de espacio de estados bidireccional con grouped-query y coste lineal (2 bloques). Todos los bloques de atencion y BGM2S usan 12 cabezas de consulta y 6 de clave/valor. Ademas, cuatro conexiones residuales MUDD propagan las salidas de bloques tempranos a bloques posteriores.

El preentrenamiento se realizo con masked language modeling sobre 173.000 millones de tokens, utilizando los datasets openbmb/Ultra-FineWeb-L1, HuggingFaceTB/dclm-edu y openbmb/UltraData-Code. No se especifica en la informacion disponible si hubo fases adicionales de RLHF, DPO u otros ajustes de alineacion, ni el desglose exacto de tokens por dataset.

## Capacidades

- Relleno de mascaras (fill-mask) y modelado de lenguaje enmascarado en ingles.
- Representaciones contextuales bidireccionales aptas para clasificacion, regresion y emparejamiento de frases.
- Procesamiento de contexto largo con coste lineal en la mayoria de bloques, adecuado para documentos extensos.
- Capacidades multilingues: solo ingles.
- Soporte de tool calling / function calling: no disponible (es un encoder, no un modelo generativo).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales: etiquetado como long-context; no se mencionan modos de pensamiento, vision ni audio.
- Modelos derivados publicados: variantes afinadas para las tareas GLUE (CoLA, SST-2, MRPC, STS-B, QQP, MNLI, QNLI, RTE) y un modelo de embeddings de frases afinado con MS MARCO.

## Casos de uso

- Clasificacion de documentos largos: el modelo puede procesar entradas extensas gracias a su diseno long-context y a los bloques de atencion global, lo que lo hace adecuado para categorizar informes, articulos o contratos sin truncar.
- Busqueda semantica y recuperacion (RAG): la variante afinada con MS MARCO permite generar embeddings de consultas y pasajes para sistemas de recuperacion de informacion.
- Analisis de similitud y duplicados: las tareas STS-B y QQP muestran buen rendimiento en emparejamiento de frases, util para deduplicacion y clustering de textos.
- Moderacion de contenido y filtrado: la variante afinada en SST-2 y CoLA puede emplearse para detectar toxicidad, sesgo o incoherencia gramatical en textos generados.
- Inferencia de relacion entre frases (NLI): la variante MNLI/QNLI/RTE sirve para sistemas de pregunta-respuesta y verificacion de hechos.
- Extraccion de caracteristicas para modelos posteriores: el encoder puede usarse como backbone congelado o afinado en pipelines de clasificacion de bajo coste, dado su tamano de 129M y su licencia MIT.
- Procesamiento por lotes en produccion: su coste lineal en la mayoria de bloques reduce el coste por token frente a encoders con atencion cuadratica completa.

## Benchmarks y rendimiento

Resultados en GLUE (conjuntos de validacion, puntuaciones multiplicadas por 100):

| Tarea | Metrica | Puntuacion |
|---|---|---:|
| CoLA | MCC | 67,28 |
| SST-2 | accuracy | 95,07 |
| MRPC | F1 | 94,37 |
| STS-B | Spearman | 91,65 |
| QQP | accuracy | 92,33 |
| MNLI-m | accuracy | 88,54 |
| QNLI | accuracy | 93,37 |
| RTE | accuracy | 87,00 |
| Media | | 88,70 |

Comparativa con otros encoders (parametros con embeddings incluidos):

| Modelo | Parametros | CoLA | SST-2 | MRPC | STS-B | QQP | MNLI | QNLI | RTE | Media |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BERT-mini | 11M | 33,9 | 88,3 | 83,8 | 86,4 | 89,3 | 77,2 | 85,4 | 67,1 | 76,4 |
| TinyBERT | 14M | 22,4 | 91,2 | 87,5 | 87,8 | 89,4 | 80,9 | 88,4 | 68,2 | 77,0 |
| Ettin-17M | 17M | 43,9 | 91,2 | 86,0 | 87,2 | 89,8 | 79,5 | 87,3 | 69,0 | 79,2 |
| NexteraBERTv2-extratiny | 20M | 52,2 | 90,7 | 91,8 | 88,7 | 90,5 | 81,4 | 88,4 | 73,3 | 82,1 |
| BERT-small | 29M | 44,8 | 90,1 | 83,1 | 87,6 | 90,1 | 79,2 | 88,2 | 69,3 | 79,0 |
| Ettin-32M | 32M | 57,4 | 92,0 | 89,7 | 89,5 | 91,0 | 83,4 | 90,7 | 74,7 | 83,5 |
| MiniLM-L12 | 33M | 59,1 | 93,3 | 91,2 | 89,2 | 91,5 | 85,6 | 91,9 | 74,7 | 84,6 |
| NexteraBERTv2-tiny | 34M | 56,7 | 92,3 | 93,0 | 90,3 | 91,0 | 83,5 | 90,1 | 79,1 | 84,5 |
| NexteraBERTv2-small | 62M | 61,8 | 93,3 | 93,0 | 91,3 | 91,6 | 85,9 | 91,9 | 81,9 | 86,3 |
| DistilBERT | 66M | 56,9 | 92,2 | 86,8 | 87,4 | 90,8 | 82,7 | 89,5 | 66,1 | 81,5 |
| Ettin-68M | 68M | 64,8 | 94,4 | 92,2 | 91,1 | 91,9 | 87,0 | 92,9 | 83,8 | 87,2 |
| DistilRoBERTa | 82M | 61,9 | 93,1 | 89,0 | 88,9 | 91,5 | 84,7 | 91,7 | 69,7 | 83,8 |
| BERT-base | 109M | 59,0 | 93,1 | 89,5 | 89,4 | 91,4 | 85,4 | 91,6 | 78,2 | 84,7 |
| NexteraBERTv2-base | 129M | 67,3 | 95,1 | 94,4 | 91,6 | 92,3 | 88,5 | 93,4 | 87,0 | 88,7 |
| Ettin-150M | 149M | 66,9 | 95,8 | 92,6 | 92,2 | 92,4 | 89,2 | 94,0 | 87,7 | 88,9 |
| ModernBERT-base | 149M | 65,1 | 96,0 | 92,2 | 91,8 | 92,1 | 89,1 | 93,9 | 87,4 | 88,4 |
| UltraBERT | 151M | 65,2 | 96,3 | 93,6 | 93,1 | 92,2 | 90,0 | 94,5 | 91,0 | 89,5 |
| DeBERTa-v3-base | 184M | 69,2 | 95,6 | 89,5 | 91,6 | 92,4 | 90,0 | 94,0 | 8... | ... |

Nota: los datos de DeBERTa-v3-base en la tabla original estan parcialmente truncados en la informacion disponible. Ademas, la model card menciona graficas de GLUE frente a computo de preentrenamiento, MTEB(eng, v2) tras la etapa MS MARCO y throughput de encoders base por longitud de entrada en una NVIDIA H200 NVL, pero no se proporcionan los valores numericos de esas graficas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia orientativa para un modelo de 129M de parametros en fp32, el peso ocupa aproximadamente 0,5 GB; en fp16/bf16, unos 0,26 GB, mas el coste de activaciones que depende de la longitud de entrada.
- GPU recomendadas: no disponibles en la informacion proporcionada. El throughput se midio en una NVIDIA H200 NVL, pero no se detallan otras GPU.
- Cabe en GPU de consumo: si, por el tamano del modelo (129M) es previsible que quepa en GPU de consumo, aunque no se aportan mediciones concretas.
- Opciones de despliegue: libreria transformers con custom_code; no se mencionan vLLM, llama.cpp, Ollama ni TGI. El modelo esta marcado como endpoints_compatible.
- Latencia y throughput estimados: no disponibles numericamente; solo se referencia una grafica de throughput por longitud de entrada en H200 NVL sin valores.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GLUE (media) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| NexteraBERTv2-base | 129M | long-context (no disponible) | 88,7 | MIT | Hugging Face |
| BERT-base | 109M | 512 tokens | 84,7 | Apache 2.0 | Hugging Face |
| ModernBERT-base | 149M | no disponible en la informacion | 88,4 | Apache 2.0 | Hugging Face |
| Ettin-150M | 149M | no disponible en la informacion | 88,9 | MIT | Hugging Face |
| UltraBERT | 151M | no disponible en la informacion | 89,5 | no disponible | Hugging Face |
| DeBERTa-v3-base | 184M | 512 tokens | no disponible (truncado) | MIT | Hugging Face |

NexteraBERTv2-base obtiene una media GLUE de 88,7 con 129M de parametros, superando a BERT-base (84,7) y ModernBERT-base (88,4), y quedando ligeramente por debajo de Ettin-150M (88,9) y UltraBERT (89,5), ambos con mas parametros.

## Limitaciones y advertencias

- Solo soporta ingles; no se ha entrenado ni evaluado en castellano ni en otros idiomas.
- Es un encoder de masked language modeling, no un modelo generativo: no sirve para generacion de texto abierta, chat ni tool calling.
- La longitud maxima de contexto no esta especificada en la informacion disponible; aunque se etiqueta como long-context, no se indica el limite exacto.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero como modelo MLM puede producir predicciones plausibles pero incorrectas en tareas de relleno de mascaras.
- Sesgos conocidos: no se documentan en la informacion disponible; al entrenarse con datos web (Ultra-FineWeb-L1, dclm-edu) es previsible que herede sesgos de esos corpus.
- Restricciones de licencia: MIT, permite uso comercial con atribucion; no se indican restricciones adicionales.
- Caveats para produccion: el modelo requiere custom_code en transformers, lo que puede complicar el despliegue en entornos con versiones estrictas de la libreria; los resultados GLUE se obtuvieron con una sola semilla de afinado por tarea, por lo que la varianza no esta caracterizada.
- El numero de descargas (4) y likes (0) indica un modelo muy reciente y poco adoptado, con escasa validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RikkaBotan/NexteraBERTv2-base
- NexteraBERTv2-extratiny: https://huggingface.co/RikkaBotan/NexteraBERTv2-extratiny
- NexteraBERTv2-tiny: https://huggingface.co/RikkaBotan/NexteraBERTv2-tiny
- NexteraBERTv2-small: https://huggingface.co/RikkaBotan/NexteraBERTv2-small
- Variantes GLUE: NexteraBERTv2-base-cola, NexteraBERTv2-base-sst2, NexteraBERTv2-base-mrpc, NexteraBERTv2-base-stsb, NexteraBERTv2-base-qqp, NexteraBERTv2-base-mnli, NexteraBERTv2-base-qnli, NexteraBERTv2-base-rte (bajo https://huggingface.co/RikkaBotan/)
- Modelo de embeddings MS MARCO: https://huggingface.co/RikkaBotan/NexteraBERTv2-base-msmarco
- Datasets: https://huggingface.co/datasets/openbmb/Ultra-FineWeb-L1, https://huggingface.co/datasets/HuggingFaceTB/dclm-edu, https://huggingface.co/datasets/openbmb/UltraData-Code
