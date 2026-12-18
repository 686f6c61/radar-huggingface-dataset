# RikkaBotan/NexteraBERTv2-tiny

## Resumen

NexteraBERTv2-tiny es un codificador bidireccional (encoder) de tipo masked language model desarrollado por RikkaBotan, disenado para contexto largo y con un enfoque en eficiencia computacional. Con 34,2 millones de parametros, 13 bloques y una anchura de 384, se entrena mediante masked language modeling sobre 173.000 millones de tokens en ingles, empleando una mezcla de datasets como Ultra-FineWeb-L1, dclm-edu y UltraData-Code.

Su relevancia reside en la arquitectura hibrida de mezcladores de tokens: seis bloques usan MultiheadLily (un mixer liquido con coste lineal en la longitud de entrada), cuatro bloques usan atencion de ventana deslizante de 256 tokens, dos bloques usan atencion completa con SSSMax (Stable Scalable-Softmax) y un bloque usa BGM2S, un mixer de espacio de estados bidireccional con grouped-query. Esta combinacion permite manejar entradas largas con coste subcuadratico en la mayoria de capas, algo poco comun en encoders de este tamano.

El modelo forma parte de una familia de cuatro variantes (extratiny, tiny, small y base) y se distribuye bajo licencia MIT, con modelos derivados afinados para tareas GLUE y para embeddings de frases (MS MARCO). Su objetivo es ofrecer una alternativa ligera y rapida a encoders como MiniLM, DistilBERT o Ettin en tareas de comprension y recuperacion en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder hibrido (MultiheadLily, sliding-window attention, full attention con SSSMax, BGM2S) |
| Parametros totales | 34.190.350 (34,2 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (soporta contexto largo; ventana deslizante de 256 tokens en 4 bloques) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers, custom_code) |

## Arquitectura y entrenamiento

El modelo consta de 13 bloques, cada uno con un mezclador de tokens y un MLP con activacion squared-ReLU. Los mezcladores se reparten asi: 6 bloques MultiheadLily (gating liquido dependiente de la entrada, derivado de liquid time-constant networks, con coste lineal en la longitud de entrada), 4 bloques de atencion de ventana deslizante de 256 tokens, 2 bloques de atencion completa con SSSMax (que escala los logits de atencion segun el numero de claves para mantener la selectividad en entradas largas) y 1 bloque BGM2S (mixer de espacio de estados bidireccional con grouped-query, tambien de coste lineal). Todos los bloques de atencion y BGM2S usan grouped-query heads con 6 cabezas de query y 3 de key/value. Ademas, cuatro conexiones skip MUDD pasan las salidas de bloques anteriores a bloques posteriores.

El preentrenamiento se realiza con masked language modeling sobre 173.000 millones de tokens, usando los datasets openbmb/Ultra-FineWeb-L1, HuggingFaceTB/dclm-edu y openbmb/UltraData-Code. No se menciona en la informacion disponible el uso de RLHF, DPO ni otras tecnicas de alineacion, lo cual es coherente con un encoder de tipo MLM.

## Capacidades

- Relleno de mascaras (fill-mask) y modelado de lenguaje enmascarado en ingles.
- Representaciones bidireccionales de texto para tareas de comprension (GLUE) y embeddings de frases (variante afinada en MS MARCO).
- Manejo de entradas largas con coste lineal en la mayoria de capas gracias a MultiheadLily y BGM2S.
- Atencion selectiva en contextos largos mediante SSSMax en los bloques de atencion completa.
- No soporta generacion autoregresiva, tool calling, agentes ni capacidades multimodales (vision, audio) segun la informacion disponible.
- No se indica soporte multilingue: solo ingles.

## Casos de uso

- Clasificacion de texto en produccion: el modelo puede afinarse para tareas como analisis de sentimiento (SST-2, 92,32 de accuracy) o deteccion de similitud semantica (STS-B, 90,31 de Spearman) y desplegarse en servicios de bajo coste gracias a sus 34,2 M de parametros.
- Recuperacion de informacion y busqueda semantica: la variante afinada en MS MARCO permite generar embeddings de frases para motores de busqueda o sistemas RAG, con un coste de inferencia reducido frente a encoders de mayor tamano.
- Moderacion de contenido y filtrado: su capacidad de fill-mask y representaciones bidireccionales permite clasificar comentarios o textos en categorias de toxicidad o spam con latencia baja en CPU o GPU consumer.
- Procesamiento de documentos largos: la combinacion de mezcladores lineales y atencion selectiva SSSMax lo hace adecuado para tareas de comprension sobre entradas extensas donde encoders clasicos cuadraticos resultarian costosos.
- Deduplicacion y agrupamiento de textos: los embeddings generados por la variante MS MARCO permiten agrupar documentos similares en pipelines de limpieza de datos o analisis de duplicados.
- Clasificacion de codigo o texto tecnico: el preentrenamiento incluye UltraData-Code, por lo que puede afinarse para tareas de etiquetado de fragmentos de codigo o documentacion tecnica en ingles.
- Sistemas de bajo consumo en edge: al ser un modelo de 34,2 M de parametros y repo de 0,3 GB, puede ejecutarse en dispositivos con recursos limitados para tareas de inferencia enmascarada o extraccion de caracteristicas.

## Benchmarks y rendimiento

Resultados de GLUE (conjuntos de validacion), multiplicados por 100, con un seed de afinamiento por tarea y longitud maxima de 128:

| Tarea | Metrica | Puntuacion |
|---|---|---|
| CoLA | MCC | 56,69 |
| SST-2 | accuracy | 92,32 |
| MRPC | F1 | 93,03 |
| STS-B | Spearman | 90,31 |
| QQP | accuracy | 91,04 |
| MNLI-m | accuracy | 83,49 |
| QNLI | accuracy | 90,08 |
| RTE | accuracy | 79,06 |
| Media | | 84,50 |

Comparativa con otros encoders (parametros incluyendo embeddings):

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
| DeBERTa-v3-base | 184M | 69,2 | 95,6 | 89,5 | 91,6 | 92,4 | 90,0 | 94,0 | 83,8 | no disponible |

La model card tambien incluye graficas de GLUE y MTEB frente al coste computacional de preentrenamiento, y de throughput de encoders de tamano base por longitud de entrada en una NVIDIA H200 NVL, pero no se proporcionan los valores numericos de esas graficas.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 0,3 GB en safetensors; con 34,2 M de parametros, la inferencia en fp32 requiere aproximadamente 0,14 GB de pesos, y en fp16/bf16 alrededor de 0,07 GB, mas el overhead de activaciones (dependiente de la longitud de secuencia).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es mas que suficiente; tambien puede ejecutarse en CPU para lotes pequenos.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1-2 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: transformers (libreria indicada, con custom_code), y previsiblemente ONNX Runtime o TorchScript para optimizacion; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no se proporcionan valores numericos concretos para este modelo; la model card incluye una grafica de throughput de encoders de tamano base por longitud de entrada en H200 NVL, pero sin cifras extraidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GLUE medio | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| NexteraBERTv2-tiny | 34M | Contexto largo (no especificado) | 84,5 | MIT | Hugging Face |
| MiniLM-L12 | 33M | 512 tokens (tipico) | 84,6 | MIT/Apache (segun variante) | Hugging Face |
| Ettin-32M | 32M | No disponible | 83,5 | MIT | Hugging Face |
| BERT-small | 29M | 512 tokens | 79,0 | Apache 2.0 | Hugging Face |
| DistilBERT | 66M | 512 tokens | 81,5 | Apache 2.0 | Hugging Face |

NexteraBERTv2-tiny iguala practicamente a MiniLM-L12 en GLUE medio (84,5 frente a 84,6) con un parametro mas, y supera claramente a BERT-small, TinyBERT y DistilBERT. Su principal diferenciador frente a estos es la arquitectura hibrida orientada a contexto largo con coste lineal en la mayoria de capas.

## Limitaciones y advertencias

- Solo soporta ingles; no hay evidencia de capacidades multilingues.
- Es un modelo de tipo encoder/MLM: no genera texto autoregresivamente ni soporta tool calling o agentes.
- Riesgo de alucinacion: al ser un modelo de fill-mask, las predicciones de tokens enmascarados pueden ser incorrectas o sesgadas segun el contexto; no debe usarse como fuente de hechos sin verificacion.
- Los resultados de GLUE provienen de un unico seed de afinamiento por tarea, con hiperparametros elegidos de una rejilla; la varianza entre ejecuciones no se reporta.
- La longitud maxima de contexto no se especifica numericamente en la informacion disponible, aunque la arquitectura esta disenada para entradas largas.
- Licencia MIT: permite uso comercial con atribucion, pero el codigo custom (nexterabert_v2) debe revisarse por si impone condiciones adicionales.
- El modelo tiene solo 2 descargas y 0 likes en el Hub en el momento de la consulta, lo que indica una adopcion muy limitada y poca validacion por parte de la comunidad.
- No se dispone de datos sobre cuantizacion, latencia ni throughput especificos para este modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RikkaBotan/NexteraBERTv2-tiny
- Variante extratiny: https://huggingface.co/RikkaBotan/NexteraBERTv2-extratiny
- Variante small: https://huggingface.co/RikkaBotan/NexteraBERTv2-small
- Variante base: https://huggingface.co/RikkaBotan/NexteraBERTv2-base
- Modelo afinado CoLA: https://huggingface.co/RikkaBotan/NexteraBERTv2-tiny-cola
- Modelo afinado SST-2: https://huggingface.co/RikkaBotan/NexteraBERTv2-tiny-sst2
- Modelo afinado MRPC: https://huggingface.co/RikkaBotan/NexteraBERTv2-tiny-mrpc
- Modelo afinado STS-B: https://huggingface.co/RikkaBotan/NexteraBERTv2-tiny-stsb
- Modelo afinado QQP: https://huggingface.co/RikkaBotan/NexteraBERTv2-tiny-qqp
- Modelo afinado MNLI: https://huggingface.co/RikkaBotan/NexteraBERTv2-tiny-mnli
- Modelo afinado QNLI: https://huggingface.co/RikkaBotan/NexteraBERTv2-tiny-qnli
- Modelo afinado RTE: https://huggingface.co/RikkaBotan/NexteraBERTv2-tiny-rte
- Modelo de embeddings MS MARCO: https://huggingface.co/RikkaBotan/NexteraBERTv2-tiny-msmarco
- Dataset Ultra-FineWeb-L1: https://huggingface.co/datasets/openbmb/Ultra-FineWeb-L1
- Dataset dclm-edu: https://huggingface.co/datasets/HuggingFaceTB/dclm-edu
- Dataset UltraData-Code: https://huggingface.co/datasets/openbmb/UltraData-Code
