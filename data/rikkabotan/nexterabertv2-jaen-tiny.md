# RikkaBotan/NexteraBERTv2-JaEn-tiny

## Resumen

NexteraBERTv2-JaEn-tiny es un codificador bidireccional (encoder) bilingue japones-ingles desarrollado por RikkaBotan, disenado para tareas de comprension y representacion de texto con contexto largo. Con 52,1 millones de parametros y 13 bloques, emplea una arquitectura hibrida que combina mezcladores lineales en coste (MultiheadLily y BGM2S) con atencion por ventana deslizante y atencion global con SSSMax, lo que le permite procesar secuencias largas con un coste computacional reducido.

El modelo se preentreno con modelado de lenguaje enmascarado (MLM) sobre 145,5 mil millones de tokens procedentes de datasets en japones e ingles como FineWeb2-HQ, FineWiki, Ultra-FineWeb-L1, DCLM-Edu y UltraData-Code. Pertenece a una familia de cuatro tamanos (extratiny, tiny, small y base) y cuenta con variantes afinadas para las tareas de JGLUE y un modelo de embeddings de frases entrenado sobre MS MARCO traducido.

Su relevancia actual radica en que ofrece un rendimiento competitivo en la bateria JGLUE (media de 85,98 en 11 tareas) con solo 52 millones de parametros, igualando a ModernBERT-Ja-30M (37M) y superando a LINE DistilBERT (68M) en la media agregada, todo bajo licencia MIT y con soporte nativo de contexto largo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder hibrido con 13 bloques: 6 MultiheadLily (mezclador liquido con coste lineal), 4 de atencion por ventana deslizante (256 tokens), 2 de atencion global con SSSMax y 1 BGM2S (state-space bidireccional con grouped-query), mas 4 conexiones residuales MUDD |
| Parametros totales | 52.057.102 (52,1M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Contexto largo (long-context); longitud maxima exacta no disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Japones (ja) e ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers, con custom_code) |

## Arquitectura y entrenamiento

NexteraBERT v2 es un encoder bidireccional de 13 bloques y anchura 384. Cada bloque combina un token mixer con una MLP de activacion squared-ReLU. Los token mixers son de cuatro tipos: seis bloques MultiheadLily (mezclador liquido con gating dependiente de la entrada, derivado de redes de tiempo constante liquido, con coste lineal en la longitud de entrada), cuatro bloques de atencion por ventana deslizante de 256 tokens, dos bloques de atencion global con SSSMax (Stable Scalable-Softmax, que escala los logits de atencion con el numero de claves para mantener la selectividad en entradas largas) y un bloque BGM2S (state-space bidireccional con grouped-query, tambien de coste lineal). Todos los bloques de atencion y BGM2S usan grouped-query heads con 6 cabezas de consulta y 3 de clave/valor. Cuatro conexiones skip MUDD conectan salidas de bloques anteriores con bloques posteriores.

El preentrenamiento se realizo con modelado de lenguaje enmascarado (MLM) sobre 145,5 mil millones de tokens. Los datasets citados incluyen hotchpotch/fineweb-2-edu-japanese, epfml/FineWeb2-HQ, HuggingFaceFW/finewiki, hpprc/llmjp-kaken, openbmb/Ultra-FineWeb-L1, HuggingFaceTB/dclm-edu y openbmb/UltraData-Code, lo que aporta una mezcla de texto educativo, enciclopedico y de codigo en japones e ingles. No se indica en la informacion disponible si hubo fases de RLHF o DPO (poco habitual en encoders MLM).

## Capacidades

- Relleno de mascaras (fill-mask) y modelado de lenguaje enmascarado bidireccional en japones e ingles.
- Representaciones contextuales de texto para clasificacion, regresion y similitud semantica.
- Procesamiento de contexto largo gracias a la combinacion de mezcladores lineales, atencion por ventana y atencion global con SSSMax.
- Fine-tuning supervisado para tareas de comprension del lenguaje: las variantes publicadas cubren JComQA, JCoLA, JNLI, JSICK, JSNLI, KU RTE, JSTS, Livedoor, Toxicidad, MARC-ja y WRIME.
- Generacion de embeddings de frases mediante la variante NexteraBERTv2-JaEn-tiny-msmarco-ja (MS MARCO traducido al japones).
- Capacidad multilingue limitada al par japones-ingles.
- No dispone de generacion de texto autoregresiva, tool calling, modo de razonamiento ni capacidades de vision o audio.

## Casos de uso

- Clasificacion de textos en japones e ingles: afinar el encoder con una cabeza de clasificacion para tareas como analisis de sentimiento (MARC-ja, WRIME), deteccion de toxicidad o clasificacion de noticias (Livedoor), aprovechando su rendimiento de 84,83 a 98,07 en estas tareas.
- Busqueda semantica y recuperacion de documentos: usar la variante msmarco-ja para generar embeddings de consultas y pasajes en japones, o el modelo base para representaciones contextuales en pipelines de retrieval.
- Similitud semantica y deduplicacion: calcular similitud entre pares de frases (JSTS, Spearman 85,63) para sistemas de recomendacion de contenido o agrupacion de documentos.
- Inferencia de relacion textual (NLI): clasificar pares de frases como implicacion, contradiccion o neutralidad (JNLI 88,87; JSNLI 92,26) en sistemas de verificacion de afirmaciones.
- Procesamiento de documentos largos: gracias a los bloques de coste lineal y la atencion global con SSSMax, es adecuado para tareas sobre articulos, contratos o informes extensos donde un encoder clasico truncaria el contexto.
- Filtrado de datos de entrenamiento: usar el modelo para puntuar calidad o toxicidad de corpus en japones antes de alimentar modelos generativos, dado su bajo coste de inferencia (52M de parametros, 0,4 GB de repo).
- Extraccion de caracteristicas para modelos downstream: servir como backbone congelado o afinable en pipelines de NLP que requieran un encoder ligero y bilingue con licencia permisiva.

## Benchmarks y rendimiento

Resultados en JGLUE (conjuntos de test), media de cinco modelos por tarea (validacion cruzada de 5 folds o 5 semillas):

| Tarea | Metrica | Puntuacion |
|---|---|---:|
| JComQA | accuracy | 79,02 ± 0,36 |
| JCoLA | accuracy | 80,61 ± 0,62 |
| JNLI | accuracy | 88,87 ± 0,51 |
| JSICK | accuracy | 89,49 ± 0,42 |
| JSNLI | accuracy | 92,26 ± 0,18 |
| KU RTE | accuracy | 60,00 ± 1,98 |
| JSTS | Spearman | 85,63 ± 0,30 |
| Livedoor | accuracy | 98,07 ± 0,30 |
| Toxicity | accuracy | 84,83 ± 1,64 |
| MARC-ja | accuracy | 96,00 ± 0,30 |
| WRIME | accuracy | 90,98 ± 0,26 |
| **Media (11 tareas)** | | **85,98 ± 0,26** |

Comparativa publicada por el autor (ordenada por numero de parametros, embeddings incluidos):

| Modelo | Parametros | Media JGLUE |
|---|---:|---:|
| NexteraBERTv2-JaEn-extratiny | 31M | 85,15 ± 0,33 |
| ModernBERT-Ja-30M | 37M | 85,98 |
| **NexteraBERTv2-JaEn-tiny** | **52M** | **85,98 ± 0,26** |
| LINE DistilBERT | 68M | 85,60 |
| ModernBERT-Ja-70M | 70M | (dato truncado en la informacion disponible) |

No se han publicado resultados de JMTEB en la informacion disponible (la model card menciona un grafico de JMTEB frente a computo de preentrenamiento, pero sin cifras).

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 0,21 GB solo de pesos; con overhead de activaciones y contexto largo, del orden de 1-2 GB.
- En fp16/bf16: aproximadamente 0,11 GB de pesos.
- Cabe holgadamente en cualquier GPU consumer, incluidas GTX 1060, RTX 2060, RTX 3060, RTX 4090, e incluso en CPU para lotes pequenos.
- GPU recomendadas para fine-tuning: RTX 3090, RTX 4090, A100 o H100 si se busca throughput alto; para ajuste con contexto largo, A100/H100 por memoria de activaciones.
- Opciones de despliegue: transformers con custom_code (requiere confiar en codigo remoto), exportacion a ONNX no documentada; compatible con endpoints de Hugging Face (tag endpoints_compatible).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Media JGLUE | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| NexteraBERTv2-JaEn-tiny | 52M | Largo (no especificado) | 85,98 | MIT | Hugging Face |
| ModernBERT-Ja-30M | 37M | No disponible | 85,98 | No disponible | Hugging Face |
| LINE DistilBERT | 68M | No disponible | 85,60 | No disponible | Hugging Face |
| NexteraBERTv2-JaEn-extratiny | 31M | Largo (no especificado) | 85,15 | MIT | Hugging Face |

ModernBERT-Ja-30M iguala la media con menos parametros, pero NexteraBERTv2-JaEn-tiny supera a LINE DistilBERT (68M) con 16M menos de parametros y ofrece licencia MIT explicita.

## Limitaciones y advertencias

- Es un encoder MLM: no genera texto de forma autoregresiva ni soporta chat, tool calling ni razonamiento multi-paso.
- Solo cubre japones e ingles; el rendimiento en otros idiomas no esta garantizado.
- Riesgo de alucinacion no aplica en el sentido generativo, pero las predicciones de fill-mask pueden ser incorrectas o sesgadas segun el corpus de preentrenamiento.
- Los sesgos de los datasets de preentrenamiento (web, educativo, codigo) pueden reflejarse en tareas sensibles como toxicidad o sentimiento.
- La licencia MIT permite uso comercial, pero el modelo requiere custom_code, por lo que hay que confiar en el codigo remoto del repositorio al cargarlo con transformers.
- Las cifras de JGLUE tienen intervalos de confianza del 95% que cubren variacion entre folds/semillas, no el error de muestreo del conjunto de test.
- La longitud maxima de contexto no esta especificada en la informacion disponible; conviene validar el comportamiento real en secuencias muy largas antes de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-tiny
- Variante extratiny: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-extratiny
- Variante small: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-small
- Variante base: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-base
- Modelo de embeddings MS MARCO: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-tiny-msmarco-ja
- Referencia de protocolo de evaluacion: https://huggingface.co/sbintuitions/modernbert-ja-130m
- Datasets: https://huggingface.co/datasets/hotchpotch/fineweb-2-edu-japanese, https://huggingface.co/datasets/epfml/FineWeb2-HQ, https://huggingface.co/datasets/HuggingFaceFW/finewiki, https://huggingface.co/datasets/hpprc/llmjp-kaken, https://huggingface.co/datasets/openbmb/Ultra-FineWeb-L1, https://huggingface.co/datasets/HuggingFaceTB/dclm-edu, https://huggingface.co/datasets/openbmb/UltraData-Code
