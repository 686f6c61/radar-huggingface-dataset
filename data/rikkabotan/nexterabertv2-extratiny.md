# RikkaBotan/NexteraBERTv2-extratiny

## Resumen

NexteraBERTv2-extratiny es un codificador bidireccional (encoder) de tipo masked language model desarrollado por RikkaBotan, diseñado para contextos largos y con un coste computacional reducido. Se trata del modelo de menor tamaño de la familia NexteraBERT v2, con 19,6 millones de parámetros y 13 bloques de ancho 256, preentrenado con modelado de lenguaje enmascarado (MLM) sobre 173.000 millones de tokens en inglés.

La arquitectura no es un transformer estándar: combina cuatro tipos de mezcladores de tokens, algunos de coste lineal en la longitud de entrada (MultiheadLily y BGM2S) y otros de atención con ventana deslizante o global. Esta hibridación permite procesar secuencias largas con un coste menor que la atención cuadrática tradicional, manteniendo la naturaleza bidireccional del codificador.

Su relevancia radica en el rendimiento por parámetro: con solo 20 millones de parámetros alcanza una media de 82,11 en GLUE, superando a BERT-mini, TinyBERT y Ettin-17M, y acercándose a modelos del doble de tamaño como BERT-small o Ettin-32M. Está publicado bajo licencia MIT, lo que facilita su uso comercial y su integración en pipelines de clasificación, extracción de características y recuperación de información.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder bidireccional híbrido NexteraBERT v2 (MultiheadLily, atención deslizante, atención global con SSSMax, BGM2S) |
| Parametros totales | 19.557.902 (19,6 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el modelo está etiquetado como long-context y usa atención deslizante de 256 tokens más atención global, pero no se especifica la longitud máxima) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería transformers, con custom_code) |

## Arquitectura y entrenamiento

El modelo consta de 13 bloques, cada uno con un mezclador de tokens y un MLP con activación squared-ReLU. Los mezcladores se distribuyen así: 6 bloques MultiheadLily (mezclador líquido con gating dependiente de la entrada, derivado de redes de tiempo constante líquido, de coste lineal en la longitud), 4 bloques de atención con ventana deslizante de 256 tokens, 2 bloques de atención global con SSSMax (Stable Scalable-Softmax, que escala los logits de atención según el número de claves para mantener la selectividad en entradas largas) y 1 bloque BGM2S (mezclador de espacio de estados bidireccional con grouped-query, de coste lineal). Todos los bloques de atención y BGM2S usan grouped-query heads con 4 cabezas de consulta y 2 de clave/valor. Además, cuatro conexiones residuales MUDD propagan las salidas de bloques anteriores a bloques posteriores.

El preentrenamiento se realizó con modelado de lenguaje enmascarado sobre 173.000 millones de tokens, empleando los datasets openbmb/Ultra-FineWeb-L1, HuggingFaceTB/dclm-edu y openbmb/UltraData-Code. No se menciona en la información disponible el uso de RLHF, DPO ni otras etapas de alineación, lo cual es coherente con un encoder preentrenado por MLM. La innovación técnica principal es la combinación de mezcladores lineales y atención selectiva para mantener el rendimiento en contextos largos con un coste computacional reducido.

## Capacidades

- Modelado de lenguaje enmascarado (fill-mask) en inglés: relleno de tokens enmascarados en texto.
- Representaciones bidireccionales de texto, adecuadas para extracción de características y embeddings.
- Clasificación de secuencias mediante fine-tuning (los modelos derivados cubren tareas GLUE).
- Similitud semántica y recuperación de información (existe una variante fine-tuned en MS MARCO para sentence embeddings).
- Procesamiento de contextos largos gracias a la combinación de atención deslizante, atención global con SSSMax y mezcladores lineales.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés.
- Capacidades especiales: no se documentan modo de razonamiento, visión ni audio.

## Casos de uso

- Clasificación de texto en producción: el modelo puede fine-tunearse para tareas como análisis de sentimiento o detección de spam; su tamaño de 19,6 M permite desplegarlo en CPU con latencia baja y su media GLUE de 82,11 lo hace competitivo frente a BERT-mini o TinyBERT.
- Extracción de características para sistemas de búsqueda: los embeddings bidireccionales del encoder pueden alimentar índices vectoriales; la variante MS MARCO demuestra su viabilidad en recuperación de documentos.
- Rellenado de texto (fill-mask) en herramientas de edición asistida: el pipeline nativo del modelo permite sugerir tokens enmascarados en corrección ortográfica o autocompletado.
- Procesamiento de documentos largos: la combinación de atención deslizante de 256 tokens, atención global con SSSMax y mezcladores lineales permite clasificar o etiquetar documentos extensos sin truncar agresivamente.
- Filtrado y deduplicación de datasets: el modelo puede puntuar pares de textos para detectar duplicados o contenido de baja calidad en pipelines de curación de datos, aprovechando su coste lineal en secuencias largas.
- Clasificación de consultas en motores de búsqueda: con la variante fine-tuned en MS MARCO, puede puntuar la relevancia de documentos respecto a consultas en un sistema de ranking.
- Análisis de código: el preentrenamiento incluyó openbmb/UltraData-Code, por lo que el encoder puede usarse para clasificación o etiquetado de fragmentos de código tras fine-tuning.

## Benchmarks y rendimiento

Resultados en GLUE (conjuntos de validación, puntuaciones multiplicadas por 100):

| Tarea | Metrica | Puntuacion |
|---|---|---:|
| CoLA | MCC | 52,17 |
| SST-2 | accuracy | 90,71 |
| MRPC | F1 | 91,77 |
| STS-B | Spearman | 88,67 |
| QQP | accuracy | 90,49 |
| MNLI-m | accuracy | 81,41 |
| QNLI | accuracy | 88,38 |
| RTE | accuracy | 73,29 |
| **Media** | | **82,11** |

Comparativa con otros encoders (parámetros con embeddings incluidos):

| Modelo | Parametros | CoLA | SST-2 | MRPC | STS-B | QQP | MNLI | QNLI | RTE | Media |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BERT-mini | 11M | 33,9 | 88,3 | 83,8 | 86,4 | 89,3 | 77,2 | 85,4 | 67,1 | 76,4 |
| TinyBERT | 14M | 22,4 | 91,2 | 87,5 | 87,8 | 89,4 | 80,9 | 88,4 | 68,2 | 77,0 |
| Ettin-17M | 17M | 43,9 | 91,2 | 86,0 | 87,2 | 89,8 | 79,5 | 87,3 | 69,0 | 79,2 |
| **NexteraBERTv2-extratiny** | **20M** | **52,2** | **90,7** | **91,8** | **88,7** | **90,5** | **81,4** | **88,4** | **73,3** | **82,1** |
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

Notas metodológicas del autor: un único seed de fine-tuning por tarea, hiperparámetros elegidos por tarea de una rejilla (learning rate 3e-5 a 1e-4, weight decay 0,1 o 0,01), longitud máxima 128. MRPC, STS-B y RTE parten del encoder ajustado en MNLI. Los datos de MTEB(eng, v2) y de throughput por longitud de entrada del modelo base se muestran solo como gráficas en la model card, sin valores numéricos tabulados.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 40 MB en fp32 (19,6 M de parámetros × 4 bytes), unos 20 MB en fp16/bf16 y unos 10 MB en int8. El tamaño del repositorio en el Hub es de 0,2 GB.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; el modelo está pensado para inferencia en CPU o en GPUs de gama baja.
- Cabe holgadamente en cualquier GPU de consumo (RTX 3060, RTX 4090, etc.) y en CPU.
- Opciones de despliegue: transformers (librería declarada, con custom_code), y en principio cualquier runtime compatible con safetensors; no se documentan integraciones específicas con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no se proporcionan cifras para el modelo extratiny. La model card incluye una gráfica de throughput de encoders de tamaño base por longitud de entrada medida en una NVIDIA H200 NVL, pero sin valores numéricos tabulados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GLUE medio | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| BERT-mini | 11M | No disponible | 76,4 | No disponible | Hugging Face |
| TinyBERT | 14M | No disponible | 77,0 | No disponible | Hugging Face |
| Ettin-17M | 17M | No disponible | 79,2 | No disponible | Hugging Face |
| **NexteraBERTv2-extratiny** | **20M** | No disponible (long-context) | **82,1** | **MIT** | Hugging Face |
| BERT-small | 29M | No disponible | 79,0 | No disponible | Hugging Face |
| Ettin-32M | 32M | No disponible | 83,5 | No disponible | Hugging Face |
| MiniLM-L12 | 33M | No disponible | 84,6 | No disponible | Hugging Face |

El modelo destaca en su rango de tamaño: supera a BERT-mini, TinyBERT y Ettin-17M en GLUE medio y se sitúa por encima de BERT-small (29M) y en la misma franja que Ettin-32M (32M), con la mitad de parámetros. Frente a MiniLM-L12 (33M, 84,6), queda 2,5 puntos por debajo, pero con un 40 % menos de parámetros.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la model card; al estar entrenado principalmente con datos web y educativos en inglés, es esperable que herede sesgos de esas fuentes.
- Riesgo de alucinación: al ser un encoder de modelado de lenguaje enmascarado, no genera texto libre; el riesgo se limita a predicciones incorrectas en fill-mask o clasificación.
- Limitaciones de contexto o idioma: solo soporta inglés; la longitud máxima de contexto no está especificada, aunque el modelo está etiquetado como long-context y combina ventana deslizante de 256 tokens con atención global.
- Restricciones de licencia: licencia MIT, que permite uso comercial, modificación y redistribución con atribución.
- Caveats para producción: el modelo requiere custom_code en transformers, lo que puede complicar la portabilidad a otros runtimes; el recuento de descargas (2) y likes (0) es muy bajo, por lo que no hay evidencia de uso en producción; los resultados GLUE provienen de un único seed de fine-tuning por tarea, lo que introduce incertidumbre en las comparativas; no se han publicado datos de benchmarks más allá de GLUE y las gráficas de MTEB y throughput.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RikkaBotan/NexteraBERTv2-extratiny
- NexteraBERTv2-tiny: https://huggingface.co/RikkaBotan/NexteraBERTv2-tiny
- NexteraBERTv2-small: https://huggingface.co/RikkaBotan/NexteraBERTv2-small
- NexteraBERTv2-base: https://huggingface.co/RikkaBotan/NexteraBERTv2-base
- Variantes GLUE: https://huggingface.co/RikkaBotan/NexteraBERTv2-extratiny-cola, https://huggingface.co/RikkaBotan/NexteraBERTv2-extratiny-sst2, https://huggingface.co/RikkaBotan/NexteraBERTv2-extratiny-mrpc, https://huggingface.co/RikkaBotan/NexteraBERTv2-extratiny-stsb, https://huggingface.co/RikkaBotan/NexteraBERTv2-extratiny-qqp, https://huggingface.co/RikkaBotan/NexteraBERTv2-extratiny-mnli, https://huggingface.co/RikkaBotan/NexteraBERTv2-extratiny-qnli, https://huggingface.co/RikkaBotan/NexteraBERTv2-extratiny-rte
- Variante de sentence embeddings (MS MARCO): https://huggingface.co/RikkaBotan/NexteraBERTv2-extratiny-msmarco
- Datasets de preentrenamiento: https://huggingface.co/datasets/openbmb/Ultra-FineWeb-L1, https://huggingface.co/datasets/HuggingFaceTB/dclm-edu, https://huggingface.co/datasets/openbmb/UltraData-Code
