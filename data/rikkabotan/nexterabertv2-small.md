# RikkaBotan/NexteraBERTv2-small

## Resumen

NexteraBERTv2-small es un codificador bidireccional (encoder) de tipo masked language model desarrollado por RikkaBotan, con 62 millones de parametros y disenado para contextos largos con coste computacional reducido. Forma parte de una familia de cuatro modelos (extratiny, tiny, small y base) que comparten una arquitectura hibrida poco convencional: en lugar de apilar atencion completa en todas las capas, combina mezcladores lineales de tipo liquid network, atencion de ventana deslizante, atencion global con SSSMax y un mezclador de espacio de estados bidireccional (BGM2S).

El modelo se entrena con modelado de lenguaje enmascarado (MLM) sobre 173.000 millones de tokens procedentes de corpus en ingles como Ultra-FineWeb-L1, DCLM-Edu y UltraData-Code. Su relevancia radica en que ofrece un rendimiento en GLUE (media de 86,34) superior al de BERT-base (109M, 84,7) y DistilBERT (66M, 81,5) con casi la mitad de parametros que el primero, manteniendo un coste lineal en la longitud de entrada para la mayoria de sus bloques.

La arquitectura esta pensada para tareas de comprension y representacion de texto en ingles: clasificacion, similitud semantica, inferencia de lenguaje natural y recuperacion de informacion, con modelos derivados ya afinados para GLUE y para embeddings de frases (MS MARCO).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder hibrido de 18 bloques: MultiheadLily (8 bloques), atencion de ventana deslizante de 256 tokens (5 bloques), atencion completa con SSSMax (3 bloques) y BGM2S (2 bloques) |
| Parametros totales | 62.001.168 (62,0M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explicita; el diseno soporta contexto largo con coste lineal en la mayoria de bloques y atencion global en 3 bloques |
| Tipos de cuantizacion | No disponible (pesos en safetensors, compatible con cuantizacion estandar de transformers/PyTorch) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers, codigo personalizado `nexterabert_v2`) |

## Arquitectura y entrenamiento

El modelo consta de 18 bloques con ancho (dimensión oculta) de 512. Cada bloque contiene un mezclador de tokens y un MLP con activacion squared-ReLU. Los mezcladores se distribuyen asi: 8 bloques usan MultiheadLily, un mezclador liquido con compuerta dependiente de la entrada derivado de redes de tiempo constante liquido (liquid time-constant networks), cuyo coste es lineal respecto a la longitud de entrada; 5 bloques emplean atencion de ventana deslizante de 256 tokens; 3 bloques usan atencion global con SSSMax (Stable Scalable-Softmax), que escala los logits de atencion segun el numero de claves para mantener la selectividad en entradas largas; y 2 bloques usan BGM2S, un mezclador de espacio de estados bidireccional con query grouping y coste lineal.

Todos los bloques de atencion y BGM2S emplean cabezas agrupadas (grouped-query): 8 cabezas de query y 4 de clave/valor. Ademas, cuatro conexiones residuales de tipo MUDD (skip connections) transfieren las salidas de bloques tempranos a bloques posteriores, lo que facilita el flujo de gradiente y la reutilizacion de representaciones.

El preentrenamiento se realizo con modelado de lenguaje enmascarado sobre 173.000 millones de tokens, combinando los datasets openbmb/Ultra-FineWeb-L1, HuggingFaceTB/dclm-edu y openbmb/UltraData-Code. No se detalla en la informacion disponible si hubo fases adicionales de ajuste (RLHF, DPO u otras), ni la composicion exacta del dataset por porcentajes.

## Capacidades

- Relleno de mascaras (fill-mask) y modelado de lenguaje enmascarado en ingles.
- Generacion de representaciones contextuales bidireccionales aptas para clasificacion, regresion y similitud semantica.
- Procesamiento de entradas largas con coste lineal en la mayoria de bloques, gracias a MultiheadLily y BGM2S, y atencion global selectiva mediante SSSMax.
- Modelos derivados afinados para las ocho tareas de GLUE (CoLA, SST-2, MRPC, STS-B, QQP, MNLI, QNLI, RTE).
- Modelo derivado de embeddings de frases afinado sobre MS MARCO para recuperacion de informacion.
- No soporta tool calling, function calling, razonamiento multi-paso ni agentes: es un encoder, no un modelo generativo.
- Capacidades multilingues limitadas al ingles.
- No dispone de modo de razonamiento (thinking mode), vision ni audio.

## Casos de uso

- Clasificacion de texto en produccion: el modelo puede afinarse para tareas de analisis de sentimiento, deteccion de spam o moderacion de contenido con un coste de inferencia muy bajo (62M de parametros), lo que permite desplegarlo en CPU o en GPUs de gama baja.
- Busqueda semantica y recuperacion de informacion: el derivado NexteraBERTv2-small-msmarco puede usarse como bi-encoder para indexar y recuperar documentos en ingles, aprovechando su coste lineal en entradas largas para manejar pasajes extensos.
- Similitud y deduplicacion de documentos: las representaciones bidireccionales del modelo permiten calcular embeddings de frases y detectar duplicados o documentos casi identicos en corpus grandes, con un throughput superior al de encoders de atencion completa.
- Inferencia de lenguaje natural (NLI) y evaluacion de coherencia: el modelo afinado en MNLI/RTE sirve para verificar si una afirmacion se deduce de un contexto, util en sistemas de verificacion de hechos o control de calidad de resumenes.
- Extraccion de caracteristicas para pipelines de NLP: al ser un encoder estandar compatible con transformers, puede integrarse como capa base en arquitecturas de clasificacion de tokens (NER, etiquetado POS) o como componente de un sistema de reranking.
- Procesamiento de documentos largos en ingles: gracias a la combinacion de mezcladores lineales y atencion global selectiva, es adecuado para tareas de comprension sobre contratos, articulos o informes extensos donde un BERT clasico se quedaria sin contexto o dispararia el coste cuadratico.
- Filtrado y curacion de datasets: el modelo puede puntuar la calidad o relevancia de textos en ingles dentro de pipelines de preparacion de datos, clasificando fragmentos por dominio o calidad con bajo coste computacional.

## Benchmarks y rendimiento

Resultados en GLUE (conjuntos de validacion, puntuaciones multiplicadas por 100; un seed de ajuste fino por tarea, longitud maxima 128):

| Tarea | Metrica | Puntuacion |
|---|---|---:|
| CoLA | MCC | 61,75 |
| SST-2 | accuracy | 93,35 |
| MRPC | F1 | 92,96 |
| STS-B | Spearman | 91,27 |
| QQP | accuracy | 91,64 |
| MNLI-m | accuracy | 85,93 |
| QNLI | accuracy | 91,91 |
| RTE | accuracy | 81,95 |
| Media | | 86,34 |

Comparativa GLUE con otros encoders (ordenados por numero de parametros, embeddings incluidos):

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
| DeBERTa-v3-base | 184M | 69,2 | 95,6 | 89,5 | 91,6 | 92,4 | no disponible | no disponible | no disponible | no disponible |

Ademas, la model card incluye graficas de GLUE y MTEB(eng, v2) frente al computo de preentrenamiento estimado, y una grafica de throughput de encoders de tamano base por longitud de entrada medida en una NVIDIA H200 NVL (los valores numericos concretos de esas graficas no estan disponibles en el texto).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,25 GB en FP32 (62M de parametros x 4 bytes), unos 0,13 GB en FP16/BF16 y alrededor de 0,07 GB en cuantizacion de 8 bits. El repositorio ocupa 0,5 GB en disco.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo cabe holgadamente en tarjetas con 4 GB o menos (GTX 1650, RTX 3050, RTX 4060, etc.). En entornos de servidor puede ejecutarse en A100, H100 o H200, aunque el modelo es demasiado pequeno para aprovechar su capacidad; la model card reporta mediciones de throughput en una NVIDIA H200 NVL para los modelos de tamano base de la familia.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer actual e incluso en CPU.
- Opciones de despliegue: transformers (libreria nativa, requiere `trust_remote_code=True` por el codigo personalizado `nexterabert_v2`), vLLM y TGI no estan orientados a encoders de fill-mask, por lo que el despliegue tipico es con transformers, ONNX Runtime o TorchScript; llama.cpp y Ollama no soportan este tipo de arquitectura personalizada de forma nativa.
- Latencia y throughput estimados: no se publican cifras numericas concretas en la informacion disponible; la model card incluye una grafica de throughput por longitud de entrada para modelos de tamano base en H200 NVL, pero los valores no estan transcritos en el texto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GLUE (media) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| NexteraBERTv2-small | 62M | Largo (coste lineal en mayoria de bloques; valor exacto no disponible) | 86,3 | MIT | Hugging Face |
| DistilBERT | 66M | 512 tokens | 81,5 | Apache 2.0 | Hugging Face |
| Ettin-68M | 68M | No disponible | 87,2 | MIT | Hugging Face |
| BERT-base | 109M | 512 tokens | 84,7 | Apache 2.0 | Hugging Face |
| MiniLM-L12 | 33M | 512 tokens | 84,6 | MIT | Hugging Face |

Frente a DistilBERT y BERT-base, NexteraBERTv2-small obtiene una media GLUE superior con menos parametros que BERT-base y un contexto disenado para entradas largas. Ettin-68M queda ligeramente por encima en la media GLUE (87,2 frente a 86,3) con un tamano muy similar, aunque no se dispone de datos de contexto largo para comparar en ese eje. MiniLM-L12 es mas pequeno (33M) pero rinde por debajo (84,6).

## Limitaciones y advertencias

- Solo soporta ingles; no se ha entrenado ni evaluado en otros idiomas.
- Es un encoder de fill-mask, no un modelo generativo: no puede usarse para generacion de texto abierta, chat, razonamiento multi-paso ni agentes.
- La longitud maxima de contexto no se especifica de forma explicita en la informacion disponible; aunque la arquitectura esta disenada para contexto largo, conviene validar el comportamiento real en entradas muy extensas antes de usarlo en produccion.
- Requiere `trust_remote_code=True` en transformers por el codigo personalizado `nexterabert_v2`, lo que implica ejecutar codigo del autor del modelo; conviene auditar dicho codigo antes de desplegarlo.
- Los resultados de GLUE se obtuvieron con un unico seed de ajuste fino por tarea y longitud maxima de 128, por lo que la varianza entre ejecuciones no esta caracterizada.
- Riesgo de alucinacion: al ser un encoder de relleno de mascaras, las predicciones de tokens enmascarados pueden ser plausibles pero incorrectas; no debe usarse como fuente de hechos sin verificacion.
- Sesgos conocidos: no se documentan analisis de sesgos en la informacion disponible; al entrenarse sobre corpus web en ingles (Ultra-FineWeb-L1, DCLM-Edu, UltraData-Code) es previsible que herede sesgos de dichas fuentes.
- La licencia MIT permite uso comercial sin restricciones, pero no se ofrece garantia alguna sobre el rendimiento en dominios especificos.
- El modelo tiene muy poca traccion en el Hub (2 descargas, 0 likes en el momento de la consulta), lo que reduce la probabilidad de encontrar soporte de la comunidad o correcciones de errores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RikkaBotan/NexteraBERTv2-small
- NexteraBERTv2-extratiny: https://huggingface.co/RikkaBotan/NexteraBERTv2-extratiny
- NexteraBERTv2-tiny: https://huggingface.co/RikkaBotan/NexteraBERTv2-tiny
- NexteraBERTv2-base: https://huggingface.co/RikkaBotan/NexteraBERTv2-base
- Modelos afinados en GLUE:
  - https://huggingface.co/RikkaBotan/NexteraBERTv2-small-cola
  - https://huggingface.co/RikkaBotan/NexteraBERTv2-small-sst2
  - https://huggingface.co/RikkaBotan/NexteraBERTv2-small-mrpc
  - https://huggingface.co/RikkaBotan/NexteraBERTv2-small-stsb
  - https://huggingface.co/RikkaBotan/NexteraBERTv2-small-qqp
  - https://huggingface.co/RikkaBotan/NexteraBERTv2-small-mnli
  - https://huggingface.co/RikkaBotan/NexteraBERTv2-small-qnli
  - https://huggingface.co/RikkaBotan/NexteraBERTv2-small-rte
- Modelo de embeddings de frases (MS MARCO): https://huggingface.co/RikkaBotan/NexteraBERTv2-small-msmarco
- Datasets de preentrenamiento:
  - https://huggingface.co/datasets/openbmb/Ultra-FineWeb-L1
  - https://huggingface.co/datasets/HuggingFaceTB/dclm-edu
  - https://huggingface.co/datasets/openbmb/UltraData-Code
