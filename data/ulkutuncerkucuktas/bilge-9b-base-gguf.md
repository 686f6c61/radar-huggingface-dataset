# UlkuTuncerKucuktas/Bilge-9B-base-GGUF

## Resumen

Bilge-9B-base-GGUF es la version cuantizada en formato GGUF del modelo Bilge-9B-base, desarrollado por TÜBİTAK BİLGEM (el instituto de investigacion tecnologica dependiente del gobierno turco). El modelo base es un transformer denso de 9.031.693.312 parametros orientado a generacion de texto, con especial enfasis en turco e ingles. Esta publicacion concreta la firma UlkuTuncerKucuktas como cuantizador no oficial y ofrece el modelo en ocho niveles de cuantizacion, desde BF16 hasta Q2_K, listos para su uso con llama.cpp y compatible con endpoints de Hugging Face.

La relevancia de esta ficha reside en que permite ejecutar un modelo de 9B parametros en hardware consumer con perdidas de rendimiento acotadas: el archivo Q4_K_M ocupa 5,53 GB y requiere unos 7,76 GB de VRAM, manteniendo puntuaciones de benchmark muy cercanas a las del modelo original en BF16. El modelo esta pensado para tareas de generacion de texto y razonamiento basico, no es un modelo instruct y no incluye fine-tuning por instrucciones, por lo que su uso principal es como base para fine-tuning o para generacion de texto pura.

La licencia es la Bilge Community License 1.0, una licencia propia del proyecto que conviene revisar antes de cualquier uso comercial. La model card no documenta la longitud de contexto, la composicion del dataset de entrenamiento ni detalles de la arquitectura mas alla de lo inferible del tamano y el formato.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (detalles no disponibles) |
| Parametros totales | 9.031.693.312 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q3_K_M, Q2_K (GGUF) |
| Idiomas soportados | turco (tr), ingles (en) |
| Licencia | bilge-community-1.0 (Bilge Community License 1.0) |
| Formato de pesos | GGUF (y safetensors en el modelo base) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base en la documentacion proporcionada. Por el numero de parametros (9.031.693.312) y el pipeline declarado (text-generation), se trata de un transformer denso de aproximadamente 9B parametros. El autor de la cuantizacion no documenta el numero de capas, dimensiones ocultas, tipo de atencion ni si se emplearon tecnicas como GQA o RoPE.

Tampoco se especifica el volumen de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF, DPO o SFT. El sufijo "base" en el nombre indica que no es un modelo ajustado por instrucciones. Los unicos datos de evaluacion publicados son los de la propia model card, medidos sobre los ficheros de benchmark del proyecto BİLGEM (ARC-Challenge-TR, GSM8K-TR, HellaSwag-TR y PIQA-TR), lo que sugiere un entrenamiento con presencia significativa de turco.

La innovacion tecnica destacable de esta publicacion es la propia cuantizacion: se ofrecen ocho variantes GGUF con metricas de memoria y velocidad medidas en una GPU H200, lo que permite elegir el compromiso entre calidad y recursos de forma informada.

## Capacidades

- Generacion de texto autoregresiva en turco e ingles.
- Razonamiento basico y respuesta a preguntas de opcion multiple (evaluado en ARC-Challenge-TR y HellaSwag-TR).
- Razonamiento matematico elemental (evaluado en GSM8K-TR).
- Razonamiento de sentido comun (evaluado en PIQA-TR).
- Modelo base: no incluye ajuste por instrucciones, por lo que no sigue ordenes de forma fiable sin fine-tuning adicional.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso explicito.
- No se documenta capacidad de vision, audio ni modo de razonamiento extendido (etiquetas think).
- Compatible con llama.cpp y con endpoints de Hugging Face (tag endpoints_compatible).

## Casos de uso

- Fine-tuning para turco: al ser un modelo base de 9B con buen rendimiento en benchmarks en turco, sirve como punto de partida para ajustar tareas concretas (clasificacion, extraccion, resumen) mediante SFT o LoRA sobre la version Q8_0 o BF16.
- Generacion de texto en produccion con recursos limitados: la variante Q4_K_M (5,53 GB) permite desplegar generacion de texto en una unica GPU consumer manteniendo puntuaciones cercanas al BF16, adecuada para completado de texto y redaccion asistida.
- Prototipado e investigacion en local: las variantes Q3_K_M y Q2_K caben en GPUs de gama media y permiten experimentar con el modelo sin acceso a hardware de datacenter, a costa de una perdida notable de calidad en GSM8K-TR en el caso de Q2_K.
- Evaluacion comparativa de cuantizaciones: la tabla de la model card ofrece datos de memoria y throughput por cuantizacion en H200, util para estudios de compromiso calidad/recursos en pipelines de investigacion.
- Generacion de texto offline o en el borde: el formato GGUF con llama.cpp permite ejecucion en entornos sin conexion y en CPU, adecuado para aplicaciones de escritorio o dispositivos con GPU integrada.
- Base para modelos especializados en turco: dado el enfasis del proyecto en turco, puede emplearse como base para modelos de dominio (legal, sanitario, educativo) que requieran un buen punto de partida en ese idioma.

## Benchmarks y rendimiento

Resultados en porcentaje sobre los ficheros de benchmark de BİLGEM. ARC-Challenge-TR con 25 ejemplos resueltos, GSM8K-TR con 5, HellaSwag-TR con 10 y PIQA-TR sin ejemplos. Memoria y velocidad medidas en una GPU H200 con 512 tokens de lectura y 128 de escritura.

| Variante | Tamano (GB) | ARC-Challenge-TR | GSM8K-TR | HellaSwag-TR | PIQA-TR | VRAM (GB) | Tokens/s prompt | Tokens/s generados |
|---|---|---|---|---|---|---|---|---|
| Original (transformers) | 18,06 | 52,47 | 61,41 | 68,15 | 73,18 | 19,15 | 11098 | 26 |
| BF16 | 18,07 | 52,65 | 61,64 | 67,50 | 73,23 | 19,45 | 13582 | 166 |
| Q8_0 | 9,60 | 52,56 | 60,96 | 67,05 | 72,96 | 11,54 | 8405 | 194 |
| Q6_K | 7,42 | 52,99 | 58,61 | 67,63 | 73,45 | 9,49 | 6898 | 204 |
| Q5_K_M | 6,44 | 53,16 | 58,53 | 67,31 | 73,39 | 8,60 | 7390 | 206 |
| Q4_K_M | 5,53 | 51,71 | 56,48 | 67,05 | 73,56 | 7,76 | 7776 | 215 |
| Q3_K_M | 4,51 | 50,94 | 54,21 | 66,99 | 72,85 | 6,82 | 6816 | 224 |
| Q2_K | 3,57 | 48,04 | 36,09 | 62,36 | 71,27 | 5,94 | 5213 | 254 |

## Requisitos de hardware

- VRAM estimada para inferencia segun la tabla del autor: 19,45 GB (BF16), 11,54 GB (Q8_0), 9,49 GB (Q6_K), 8,60 GB (Q5_K_M), 7,76 GB (Q4_K_M), 6,82 GB (Q3_K_M) y 5,94 GB (Q2_K).
- GPU de datacenter recomendadas: H200 (mediciones publicadas), A100 40/80 GB o H100 para BF16 y Q8_0.
- GPU consumer: Q4_K_M (7,76 GB) y Q3_K_M (6,82 GB) caben en tarjetas de 8 GB o mas, como RTX 3060 Ti, RTX 4060 Ti, RTX 3070 o RTX 4070; Q2_K (5,94 GB) cabe en tarjetas de 6-8 GB. BF16 y Q8_0 requieren 12-20 GB y quedan fuera de la mayoria de GPUs consumer.
- Opciones de despliegue: llama.cpp (ejemplo oficial con llama_cpp), Ollama, y cualquier runtime compatible con GGUF; el modelo base puede servirse con transformers, vLLM o TGI.
- Latencia y throughput: en H200, entre 5.213 y 13.582 tokens/s de prompt y entre 166 y 254 tokens/s generados segun variante. No hay mediciones publicadas para GPU consumer.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparables de otros modelos en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. A modo orientativo estructural:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Bilge-9B-base-GGUF | 9,03B | no disponible | bilge-community-1.0 | GGUF en HF |
| Modelos comparables de 7-9B | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo base sin ajuste por instrucciones: no sigue ordenes de forma fiable; para uso conversacional requiere fine-tuning previo.
- La cuantizacion Q2_K degrada gravemente GSM8K-TR (36,09 frente a 61,41 del original) y de forma notable ARC-Challenge-TR (48,04 frente a 52,47); no se recomienda para tareas de razonamiento matematico.
- No se documenta la longitud de contexto, lo que impide garantizar ventanas largas en produccion.
- Cobertura linguistica limitada a turco e ingles; el rendimiento en castellano no esta evaluado.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones de factualidad.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.
- La licencia bilge-community-1.0 es una licencia propia; es imprescindible revisar sus terminos (enlace LICENSE del repo) antes de cualquier uso comercial.
- Esta publicacion no es una release oficial de Bilge ni de TÜBİTAK BİLGEM; el cuantizador es un tercero.
- Sin descargas ni likes en el momento de la consulta, lo que limita la validacion comunitaria del artefacto.
- El repositorio ocupa 55,2 GB, lo que exige espacio de almacenamiento considerable si se descargan todas las variantes.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/UlkuTuncerKucuktas/Bilge-9B-base-GGUF
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia del proyecto Bilge: https://bilge.gov.tr/license
