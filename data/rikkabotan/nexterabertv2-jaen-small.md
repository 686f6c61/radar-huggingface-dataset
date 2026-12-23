# RikkaBotan/NexteraBERTv2-JaEn-small

## Resumen

NexteraBERTv2-JaEn-small es un codificador bidireccional (encoder) bilingue japones-ingles de 85,8 millones de parametros desarrollado por RikkaBotan. Emplea una arquitectura hibrida denominada NexteraBERT v2 que combina mezcladores lineales en coste (MultiheadLily y BGM2S), atencion de ventana deslizante de 256 tokens y atencion global con SSSMax, disenada para procesar contextos largos con un coste computacional reducido. Se entreno con modelado de lenguaje enmascarado (MLM) sobre 145.500 millones de tokens procedentes de corpus japoneses e ingleses de alta calidad.

El modelo forma parte de una familia de cuatro tamanos (extratiny, tiny, small y base) y se distribuye con licencia MIT, lo que permite uso comercial sin restricciones. Su relevancia actual reside en que ofrece una alternativa ligera y de codigo abierto a ModernBERT-Ja y LINE DistilBERT para tareas de comprension del lenguaje en japones, con resultados competitivos en el benchmark JGLUE (media de 88,00 en 11 tareas) y un ecosistema de variantes ya ajustadas para tareas especificas como JComQA, JCoLA, JNLI, JSICK, JSNLI, KU RTE, JSTS, Livedoor, toxicidad, MARC-ja y WRIME.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NexteraBERT v2 (encoder hibrido: MultiheadLily, atencion de ventana deslizante, atencion global con SSSMax y BGM2S) |
| Parametros totales | 85.823.504 (85,8 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (disena para contexto largo; ventana deslizante de 256 tokens en 5 bloques) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Japones (ja) e ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (con codigo personalizado `custom_code`) |

## Arquitectura y entrenamiento

El modelo consta de 18 bloques, cada uno con un mezclador de tokens y una MLP con activacion squared-ReLU. Los mezcladores se distribuyen asi: 8 bloques MultiheadLily (mezclador liquido con compuerta dependiente de la entrada, derivado de redes de tiempo constante liquido, con coste lineal en la longitud de entrada), 5 bloques de atencion de ventana deslizante de 256 tokens, 3 bloques de atencion global con SSSMax (Stable Scalable-Softmax, que escala los logits de atencion segun el numero de claves para mantener la selectividad en entradas largas) y 2 bloques BGM2S (mezclador de espacio de estados bidireccional con grouped-query). Todos los bloques de atencion y BGM2S usan cabezas grouped-query con 8 cabezas de consulta y 4 de clave/valor. Ademas, cuatro conexiones residuales MUDD propagan las salidas de bloques tempranos a bloques posteriores.

El preentrenamiento se realizo con modelado de lenguaje enmascarado (MLM) sobre 145.500 millones de tokens. Los conjuntos de datos utilizados incluyen hotchpotch/fineweb-2-edu-japanese, epfml/FineWeb2-HQ, HuggingFaceFW/finewiki, hpprc/llmjp-kaken, openbmb/Ultra-FineWeb-L1, HuggingFaceTB/dclm-edu y openbmb/UltraData-Code. No se especifica en la informacion disponible si se aplicaron tecnicas de RLHF o DPO, algo esperable en un encoder MLM.

## Capacidades

- Generacion de representaciones contextuales bidireccionales para texto en japones e ingles.
- Relleno de mascaras (fill-mask / masked language modeling).
- Comprension lectora y respuesta a preguntas (via variantes ajustadas como JComQA).
- Inferencia de lenguaje natural (JNLI, JSNLI, JSICK).
- Analisis de similitud semantica y recuperacion (JSTS, modelo de embeddings MS MARCO).
- Clasificacion de texto: analisis de sentimiento (WRIME), toxicidad, clasificacion de temas (Livedoor, MARC-ja).
- Aceptabilidad gramatical (JCoLA) y reconocimiento de implicacion textual (KU RTE).
- Procesamiento de contexto largo gracias a la combinacion de mezcladores lineales y atencion global selectiva.
- No soporta tool calling, agentes ni razonamiento multi-paso, al ser un encoder y no un modelo generativo.

## Casos de uso

- Clasificacion de documentos japoneses a gran escala: el modelo puede procesar articulos, resenas o tickets y asignarles categorias (temas, toxicidad, sentimiento) con un coste de inferencia bajo gracias a sus 85,8 M de parametros y mezcladores lineales, adecuado para pipelines de moderacion de contenido en produccion.
- Busqueda semantica y recuperacion de informacion en japones: la variante NexteraBERTv2-JaEn-small-msmarco-ja permite generar embeddings de frases y documentos para motores de busqueda vectorial, con soporte de contexto largo que reduce la necesidad de trocear documentos extensos.
- Respuesta a preguntas extractiva sobre corpus japoneses: ajustando el encoder (o usando la variante jcomqa) se puede construir un sistema de QA sobre documentacion tecnica o legal, aprovechando la ventana de contexto extendida para incluir varios parrafos de evidencia.
- Analisis de sentimiento y emociones en redes sociales: la variante ajustada en WRIME permite clasificar opiniones de usuarios japoneses en tiempo real, con latencia baja al caber en CPU o GPU consumer.
- Deteccion de toxicidad en foros y comentarios: la variante toxicity ofrece una precision del 91,01% en el benchmark JGLUE, util para sistemas de moderacion automatizada que requieren alto rendimiento y bajo coste.
- Clasificacion de noticias y documentos empresariales: la variante Livedoor (98,32% de precision) permite enrutar noticias o contratos hacia departamentos o categorias concretas en flujos de trabajo documentales.
- Generacion de embeddings para sistemas RAG bilingues japones-ingles: el modelo puede indexar documentos en ambos idiomas y servir como recuperador en arquitecturas de generacion aumentada por recuperacion, aprovechando su naturaleza bilingue.

## Benchmarks y rendimiento

Resultados en JGLUE (conjuntos de test), media de cinco modelos por tarea (validacion cruzada de 5 folds; 5 semillas para JSICK y WRIME):

| Tarea | Metrica | Puntuacion |
|---|---|---:|
| JComQA | accuracy | 83,38 ± 1,25 |
| JCoLA | accuracy | 81,93 ± 1,20 |
| JNLI | accuracy | 90,69 ± 0,86 |
| JSICK | accuracy | 90,46 ± 0,41 |
| JSNLI | accuracy | 93,09 ± 0,35 |
| KU RTE | accuracy | 62,82 ± 3,49 |
| JSTS | Spearman | 87,36 ± 0,42 |
| Livedoor | accuracy | 98,32 ± 0,19 |
| Toxicity | accuracy | 91,01 ± 1,64 |
| MARC-ja | accuracy | 96,20 ± 0,20 |
| WRIME | accuracy | 92,69 ± 0,45 |
| **Media (11 tareas)** | | **88,00 ± 0,40** |

Comparativa con otros encoders (ordenados por numero de parametros, incluidas embeddings):

| Modelo | Parametros | JComQA | JCoLA | JNLI | JSICK | JSNLI | KU RTE | JSTS | Livedoor | Toxicity | MARC-ja | WRIME | Media |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| NexteraBERTv2-JaEn-extratiny | 31M | 75,07 | 79,57 | 87,16 | 88,73 | 91,53 | 60,24 | 84,06 | 97,77 | 86,97 | 95,54 | 90,01 | 85,15 |
| ModernBERT-Ja-30M | 37M | 80,95 | 78,85 | 88,69 | 84,39 | 91,79 | 61,13 | 85,94 | 97,20 | 89,33 | 95,87 | 91,61 | 85,98 |
| NexteraBERTv2-JaEn-tiny | 52M | 79,02 | 80,61 | 88,87 | 89,49 | 92,26 | 60,00 | 85,63 | 98,07 | 84,83 | 96,00 | 90,98 | 85,98 |
| LINE DistilBERT | 68M | 76,39 | 81,04 | 87,49 | 83,66 | 91,42 | 60,24 | 84,57 | 97,26 | 91,46 | 95,91 | 92,16 | 85,60 |
| ModernBERT-Ja-70M | 70M | 85,65 | 80,26 | 90,33 | 85,01 | 92,73 | 60,08 | … | … | … | … | … | … |
| **NexteraBERTv2-JaEn-small** | **85,8M** | **83,38** | **81,93** | **90,69** | **90,46** | **93,09** | **62,82** | **87,36** | **98,32** | **91,01** | **96,20** | **92,69** | **88,00** |

La model card incluye ademas graficas de JGLUE y JMTEB frente al coste de preentrenamiento estimado. Los datos de ModernBERT-Ja-70M estan parcialmente truncados en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 85,8 M de parametros, en precision completa (fp32) ocupa aproximadamente 0,34 GB; en fp16/bf16, unos 0,17 GB; en cuantizacion de 8 bits, unos 0,09 GB. El tamano del repositorio es de 0,7 GB.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente. Funciona en CPU sin problemas para inferencia por lotes moderados.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer (GTX 1050, RTX 2060, RTX 3060, RTX 4090, etc.) e incluso en Raspberry Pi o CPUs modernas.
- Opciones de despliegue: transformers con `trust_remote_code=True` (requiere codigo personalizado `custom_code`), exportacion a ONNX, y potencialmente llama.cpp/Ollama si se convierte a GGUF (no confirmado en la informacion disponible). No se menciona soporte nativo de vLLM o TGI.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | JGLUE medio | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| **NexteraBERTv2-JaEn-small** | 85,8M | No disponible (disena para contexto largo) | 88,00 | MIT | Hugging Face |
| ModernBERT-Ja-70M | 70M | No disponible | No disponible (datos parciales) | No disponible en la informacion | Hugging Face (sbintuitions) |
| LINE DistilBERT | 68M | No disponible | 85,60 | No disponible en la informacion | Hugging Face |
| NexteraBERTv2-JaEn-tiny | 52M | No disponible | 85,98 | MIT | Hugging Face |
| ModernBERT-Ja-30M | 37M | No disponible | 85,98 | No disponible en la informacion | Hugging Face (sbintuitions) |

El modelo small supera a los encoders de tamano similar en la media de JGLUE (88,00 frente a 85,98 de ModernBERT-Ja-30M, 85,98 de NexteraBERTv2-JaEn-tiny y 85,60 de LINE DistilBERT), con mejoras destacadas en JSTS (87,36), JSICK (90,46) y KU RTE (62,82).

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible. Al entrenarse con corpus web (FineWeb, FineWiki, DCLM), es probable que herede sesgos de esos datos.
- Riesgo de alucinacion: al ser un encoder MLM y no un modelo generativo, el riesgo de alucinacion se limita a las tareas de fill-mask, donde puede producir sustituciones plausibles pero incorrectas.
- Limitaciones de contexto o idioma: solo soporta japones e ingles; no se especifica la longitud maxima de contexto efectiva, aunque la arquitectura esta disenada para contexto largo. El rendimiento en otros idiomas no esta garantizado.
- Restricciones de licencia: licencia MIT, permite uso comercial, modificacion y redistribucion sin restricciones significativas, siempre que se incluya el aviso de copyright.
- Caveats para produccion: requiere `trust_remote_code=True` en transformers debido a la arquitectura personalizada (`custom_code`), lo que implica ejecutar codigo del autor. No se han publicado datos de latencia ni throughput. La puntuacion de KU RTE (62,82 ± 3,49) tiene un intervalo de confianza amplio, lo que sugiere variabilidad en esa tarea. El numero de descargas (202) y likes (1) es bajo, lo que indica una adopcion limitada y poca validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-small
- Variante extratiny: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-extratiny
- Variante tiny: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-tiny
- Variante base: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-base
- Modelos ajustados JGLUE: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-small-jcomqa, https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-small-jcola, https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-small-jnli, https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-small-jsick, https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-small-jsnli, https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-small-kurte, https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-small-jsts, https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-small-livedoor, https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-small-toxicity, https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-small-marc_ja, https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-small-wrime
- Modelo de embeddings MS MARCO: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-small-msmarco-ja
- Modelo de referencia para el protocolo de evaluacion: https://huggingface.co/sbintuitions/modernbert-ja-130m
- Conjuntos de datos: https://huggingface.co/datasets/hotchpotch/fineweb-2-edu-japanese, https://huggingface.co/datasets/epfml/FineWeb2-HQ, https://huggingface.co/datasets/HuggingFaceFW/finewiki, https://huggingface.co/datasets/hpprc/llmjp-kaken, https://huggingface.co/datasets/openbmb/Ultra-FineWeb-L1, https://huggingface.co/datasets/HuggingFaceTB/dclm-edu, https://huggingface.co/datasets/openbmb/UltraData-Code
