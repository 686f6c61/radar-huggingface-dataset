# prithivMLmods/SAMTok-v2-9B-GGUF

## Resumen

SAMTok-v2-9B-GGUF es la distribucion cuantizada en formato GGUF del modelo SAMTok-v2-9B, un modelo multimodal vision-lenguaje desarrollado por el Multimedia Semantic Analytics Lab de la Peking University (MSALabPKU) y publicado en diciembre de 2026. El modelo base parte de Qwen/Qwen3.5-9B y se especializa en segmentacion de imagenes a nivel de pixel mediante un enfoque de "tokens de mascara": en lugar de incorporar cabezas de segmentacion externas, se apoya en el tokenizador SAMTok-v2-Tokenizer (un codec de 0,6B construido sobre SAM 2.1 Hiera-Large con un codebook de cuantizacion vectorial residual de 2 x 2.048) para codificar prompts de punto, caja o mascara en dos tokens discretos de vocabulario y decodificar las mascaras generadas de vuelta a pixeles mediante prediccion estandar del siguiente token.

Esta version GGUF, mantenida por prithivMLmods, permite ejecutar el modelo en llama.cpp y llama-cli con un amplio abanico de cuantizaciones (desde IQ3_XS de 4,32 GB hasta BF16 de 18 GB), lo que rebaja sustancialmente los requisitos de hardware frente a los pesos completos. El modelo unifica en un solo checkpoint tareas de segmentacion referencial, segmentacion generalizada con y sin objetivo, captioning denso con grounding, comprension de regiones con prompts flexibles y VQA general, manteniendo un rendimiento en VQA de 80,7 frente al 80,8 de su base Qwen3.5-9B.

La relevancia actual reside en que demuestra que la segmentacion de pixel puede integrarse en el paradigma de prediccion de tokens de un LLM multimodal sin cabezas auxiliares, y en que su licencia Apache 2.0 y su disponibilidad en GGUF facilitan el despliegue en entornos de produccion y en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal vision-lenguaje (base Qwen3.5-9B) con tokenizador de segmentacion SAMTok-v2 (SAM 2.1 Hiera-Large, codec RVQ 2 x 2.048) |
| Parametros totales | 8.985.383.424 (aproximadamente 9B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16, IQ3_XS, IQ3_S, IQ3_M, IQ4_XS, IQ4_NL, Q3_K_S, Q3_K_M, Q3_K_L, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q4_K_XL, Q5_0, Q5_1, Q5_K_S, Q5_K_M |
| Idiomas soportados | Ingles (en), chino (zh), multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 157,4 GB con todas las variantes); pesos originales en safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo base SAMTok-v2-9B es un transformer multimodal derivado de Qwen/Qwen3.5-9B. Su innovacion principal es el acoplamiento con SAMTok-v2-Tokenizer, un codec de 0,6B construido sobre SAM 2.1 Hiera-Large que emplea un codebook de cuantizacion vectorial residual de 2 x 2.048 entradas. Este tokenizador convierte prompts visuales (punto, caja o mascara) en dos tokens discretos del vocabulario con la forma `<|mt_start|><|mt_XXXX|><|mt_YYYY|><|mt_end|>`, y permite decodificar los tokens de mascara generados por el LLM de vuelta a mascaras de segmentacion a nivel de pixel mediante prediccion estandar del siguiente token, sin cabezas de segmentacion externas.

El entrenamiento consta de una fase de mid-training sobre DenseWorld-v2 (11,2 millones de imagenes de SA-1B con captions densos con grounding de frase a mascara) y una fase de consolidacion a partir de expertos especializados por tarea mediante Multi-Expert RL y On-Policy Distillation (MOPD) usando Honey-Data-1M. Esta consolidacion permite unificar en un unico checkpoint tareas que normalmente requieren modelos separados. La model card indica explicitamente que no se emplea decodificacion especulativa (MTP). El modelo se distribuye junto a variantes de 0,8B, 2B, 4B y 27B, y requiere Transformers >= 5.6 y el paquete de inferencia SAMTok-v2.

## Capacidades

- Segmentacion referencial (referring segmentation): genera mascaras de pixel a partir de descripciones textuales.
- Segmentacion generalizada multi-objetivo y sin objetivo (GRES, MRRS).
- Captioning denso con grounding (dense grounded captioning): descripciones de imagen con frases ancladas a regiones.
- Comprension de regiones con prompts flexibles (region understanding / REGC).
- Segmentacion con prompts visuales (punto, caja o mascara) mediante tokens de mascara discretos.
- VQA general, con rendimiento practicamente identico al de su base Qwen3.5-9B.
- Generacion de texto conversacional multi-turno (pipeline image-text-to-text).
- Soporte multilingue: ingles, chino y otros idiomas.
- Compatible con llama.cpp y llama-cli para inferencia local en GGUF.
- No se documenta soporte explicito de tool calling ni de modo thinking en la informacion disponible.

## Casos de uso

- Segmentacion interactiva en herramientas de edicion de imagen: el usuario indica un punto o dibuja una caja y el modelo devuelve la mascara del objeto, gracias al tokenizador SAMTok-v2 que codifica el prompt visual en dos tokens y decodifica la mascara a pixeles.
- Anotacion automatica de datasets de vision: genera mascaras y captions densos con grounding sobre lotes de imagenes, reduciendo el coste de etiquetado manual en proyectos de segmentacion.
- Analisis de imagenes medicas o de teledeteccion: la segmentacion referencial permite aislar regiones descritas en lenguaje natural (por ejemplo, "la zona inundada al norte del rio") sin entrenar un modelo especifico por dominio.
- Moderacion de contenido visual: combinado con VQA, puede describir y localizar regiones concretas de una imagen para revisar cumplimiento de politicas.
- Asistentes de accesibilidad: genera descripciones densas con regiones ancladas que permiten a usuarios con discapacidad visual comprender la disposicion espacial de una escena.
- Robotica y navegacion: la segmentacion con prompts de punto o caja sirve para identificar objetos concretos en el flujo de camara antes de tareas de manipulacion o planificacion.
- Pipelines de e-commerce: extraccion de la mascara del producto y generacion de captions con grounding para fichas de catalogo automatizadas.
- Despliegue local en estaciones de trabajo: las cuantizaciones Q4_K_M (5,7 GB) e IQ4_XS (5,28 GB) permiten ejecutar el modelo en GPU de consumo para prototipos y demos.

## Benchmarks y rendimiento

Resultados reportados en la model card para SAMTok-v2-9B:

| Benchmark | Resultado |
|---|---|
| Referring segmentation (RES) | 79,2 |
| Referring segmentation robusta (Re-RES) | 85,8 |
| Generalized referring segmentation (GRES) | 80,5 |
| Multi-target / no-target segmentation (MRRS) | 82,3 |
| Dense grounded captioning (DGC) | 64,8 |
| Region understanding con prompts flexibles (REGC) | 64,9 |
| VQA general | 80,7 |
| VQA general (base Qwen3.5-9B, referencia) | 80,8 |

No se han publicado en la informacion disponible resultados comparativos frente a otros modelos de segmentacion en estos mismos benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,3-4,5 GB en IQ3_XS/IQ3_S, 5,3-5,7 GB en IQ4_XS/Q4_K_M, 6,3-6,9 GB en Q5 y Q4_K_XL, y 18 GB en BF16 (mas overhead de contexto y del tokenizador SAMTok-v2 de 0,6B).
- GPU recomendadas: RTX 4090 (24 GB) o RTX 3090 para BF16 y cuantizaciones altas; RTX 4060 Ti 16 GB, RTX 4070 o superiores para Q4/Q5; A100 y H100 para despliegues de mayor throughput o batching.
- Cabe en GPU de consumo: si, en la mayoria de cuantizaciones de 3 a 5 bits; BF16 requiere 24 GB o mas.
- Opciones de despliegue: llama.cpp y llama-cli (soporte nativo GGUF), Transformers >= 5.6 con el paquete de inferencia SAMTok-v2 para los pesos originales, y text-generation-inference segun los tags del repo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque de segmentacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SAMTok-v2-9B (este modelo) | 9B | No disponible | Tokens de mascara via tokenizador SAMTok-v2 (sin cabezas externas) | Apache 2.0 | GGUF y safetensors |
| SAMTok-v2-27B | 27B | No disponible | Mismo enfoque, mayor escala | Apache 2.0 | Familia SAMTok-v2 |
| SAMTok-v2-4B | 4B | No disponible | Mismo enfoque, menor escala | Apache 2.0 | Familia SAMTok-v2 |
| Qwen3.5-9B (base) | 9B | No disponible | Sin capacidad de segmentacion | No disponible en la informacion | Safetensors |

Las variantes de 0,8B, 2B, 4B y 27B de la familia SAMTok-v2 comparten arquitectura y licencia, por lo que la eleccion entre ellas depende principalmente de los requisitos de VRAM y de la precision necesaria. No se dispone de datos comparativos de rendimiento entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinacion en captions densos y VQA, inherente a los modelos generativos; las mascaras generadas pueden no corresponder exactamente al objeto descrito.
- La segmentacion depende del tokenizador SAMTok-v2-Tokenizer; un fallo en el codec afecta directamente a la calidad de las mascaras.
- Cobertura idiomatica documentada limitada a ingles, chino y multilingue generico; el rendimiento en castellano no esta cuantificado.
- Longitud de contexto no documentada, lo que dificulta planificar conversaciones o imagenes de alta resolucion en produccion.
- No se documenta soporte de tool calling ni de modo thinking, lo que limita su uso en pipelines de agentes que dependan de esas capacidades.
- Aunque la licencia es Apache 2.0 y permite uso comercial, conviene verificar las condiciones del modelo base Qwen3.5-9B y del tokenizador SAMTok-v2 antes de desplegar en produccion.
- El repo GGUF ocupa 157,4 GB por incluir todas las variantes; descargar solo el archivo de cuantizacion necesario.
- La model card advierte que no se emplea decodificacion especulativa (MTP), por lo que la latencia puede ser mayor que en modelos con esa optimizacion.
- Las cuantizaciones de 3 bits (IQ3_XS, IQ3_S, IQ3_M) degradan la calidad de las mascaras y los captions; para produccion se recomienda Q4_K_M o superior.

## Enlaces

- Repositorio GGUF: https://huggingface.co/prithivMLmods/SAMTok-v2-9B-GGUF
- Modelo base: https://huggingface.co/MSALabPKU/SAMTok-v2-9B
- Dataset DenseWorld-v2: https://huggingface.co/datasets/MSALabPKU/DenseWorld-v2
- Dataset Honey-Data-1M: https://huggingface.co/datasets/Open-Bee/Honey-Data-1M
- Modelo base de partida: https://huggingface.co/Qwen/Qwen3.5-9B
