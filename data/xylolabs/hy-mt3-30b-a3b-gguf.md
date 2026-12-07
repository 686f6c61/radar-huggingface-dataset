# Xylolabs/Hy-MT3-30B-A3B-GGUF

## Resumen

Hy-MT3-30B-A3B-GGUF es la versión cuantizada en formato GGUF del modelo de traducción automática tencent/Hy-MT3-30B-A3B, publicada por Xylolabs. Se trata de un modelo de arquitectura Mixture of Experts (MoE) con 30.064.725.888 parámetros totales, diseñado específicamente para tareas de traducción multilingüe y empaquetado para su ejecución con llama.cpp sobre CUDA, Metal o CPU. La relevancia de esta ficha radica en que permite desplegar un modelo de traducción de 30B en hardware de consumo mediante cuantización agresiva, manteniendo una calidad medible en términos de divergencia KL y chrF++.

El modelo base, desarrollado por Tencent, cubre más de 90 idiomas según la lista de etiquetas de idioma declarada, e incluye pares de traducción de alta y baja resource como chino, inglés, español, árabe, hindi, birmano, jemer, tibetano, yidis o cebuano. La versión de Xylolabs ofrece ocho niveles de cuantización (desde Q2_K hasta Q8_0) más una importance matrix, con métricas de degradación publicadas para cada nivel, lo que facilita elegir el compromiso entre tamaño y fidelidad.

Esta ficha documenta la variante GGUF, no el modelo original en safetensors. La licencia Apache 2.0 se mantiene desde el modelo base, lo que permite uso comercial. El pipeline declarado es translation y la librería es gguf, con compatibilidad con endpoints.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer; etiqueta moe en model card |
| Parametros totales | 30.064.725.888 |
| Parametros activos | no disponible (la model card no detalla el reparto de expertos activos) |
| Longitud de contexto | no disponible en la informacion proporcionada; el ejemplo de llama-server usa -c 8192 |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M, Q2_K |
| Idiomas soportados | Más de 90 idiomas, entre ellos zh, en, es, de, fr, it, pt, ru, ar, hi, ja, ko, vi, th, tr, fa, ur, bn, ta, te, mr, gu, pa, or, as, si, km, my, bo, mn, yue, kk, ug, he, el, cy, ro, ca, hu, gl, sd, bg, eu, sr, af, hr, lb, kn, sk, mt, ml, sl, eo, sa, sq, yi, lo, mk, hy, jv, be, ka, su, lt, az, ceb, lv, uz, war, et, ky, sw, fi, tk, am, sv, tg, so, da, tt, mg, nb, ba, ht, nn, ku, is, ckb, ga, ps, gd, ne |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La model card identifica el modelo como MoE y lo etiqueta con moe, pero no detalla el número de expertos, el reparto de parámetros activos por token ni la composición del dataset de entrenamiento. El modelo base es tencent/Hy-MT3-30B-A3B, del que esta publicación es una cuantización (base_model_relation: quantized). No se dispone de información sobre número de tokens de entrenamiento, uso de RLHF o DPO, ni innovaciones técnicas específicas más allá de la propia arquitectura MoE.

La contribución técnica de esta publicación es el proceso de cuantización: Xylolabs ha generado ocho niveles GGUF con una importance matrix (Hy-MT3-30B-A3B.imatrix, 240,99 MB) y ha publicado métricas de divergencia KL (WikiText-2, chat y held-out) y chrF++ para cada nivel, lo que permite evaluar la degradación de forma objetiva. El token EOS de fin de turno es 120025, dato relevante para integraciones con llama.cpp.

## Capacidades

- Traducción automática multilingüe entre más de 90 idiomas, incluyendo pares de baja resource (birmano, jemer, tibetano, yidis, cebuano, etc.).
- Generación de texto conversacional (etiqueta conversational en la model card).
- Instrucciones de traducción con formato directo: el ejemplo de la model card pide traducir al coreano sin explicaciones adicionales, lo que sugiere capacidad de seguir instrucciones de estilo.
- Ejecución en llama.cpp con soporte CUDA, Metal y CPU.
- Compatibilidad con endpoints (etiqueta endpoints_compatible).
- No se documentan en la información disponible capacidades de tool calling, agentes, visión, audio ni modo thinking.

## Casos de uso

- Traducción de documentación técnica: el modelo puede traducir manuales y guías entre los más de 90 idiomas soportados; la variante Q4_K_M (18,99 GB) ofrece un equilibrio razonable entre tamaño y calidad (chrF++ 43,82) para pipelines de documentación continua.
- Localización de productos para mercados de baja resource: idiomas como birmano, jemer, tibetano o cebuano están cubiertos explícitamente, lo que permite localizar interfaces y textos de marketing donde otros modelos comerciales no llegan.
- Traducción por lotes en servidores sin GPU dedicada: la variante Q2_K (12,10 GB) o Q3_K_M (15,33 GB) puede ejecutarse en CPU con llama.cpp, adecuada para volúmenes moderados donde el coste de GPU no está justificado.
- Atención al cliente multilingüe: integrado en un servidor llama-server con contexto de 8192 tokens (según el ejemplo de la model card), puede gestionar conversaciones multi-turno traduciendo mensajes entrantes y salientes en tiempo real.
- Subtitulado y transcripción multilingüe: combinado con un modelo de reconocimiento de voz, el modelo traduce segmentos cortos con temperatura 0 (como en el ejemplo de llama-completion), lo que reduce la variabilidad en la salida.
- Investigación en traducción automática: la publicación de métricas KL y chrF++ por cuantización permite estudiar el impacto de la compresión en modelos MoE de traducción, útil para trabajos académicos sobre eficiencia.

## Benchmarks y rendimiento

La model card publica métricas de fidelidad de cuantización (divergencia KL y chrF++) para cada archivo GGUF. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, BLEU, etc.) en la información disponible.

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | chrF++ |
|---|---:|---:|---:|---:|---:|
| Q8_0 | 31,99 GB | 0,036847 | 0,026604 | 0,077424 | 43,80 |
| Q6_K | 25,11 GB | 0,043942 | 0,032400 | 0,068222 | 44,00 |
| Q5_K_M | 21,96 GB | 0,048884 | 0,035770 | 0,099190 | 43,71 |
| Q4_K_M | 18,99 GB | 0,071132 | 0,046551 | 0,102384 | 43,82 |
| Q4_K_S | 17,92 GB | 0,077875 | 0,049720 | 0,103388 | 43,88 |
| IQ4_XS | 16,91 GB | 0,081084 | 0,048743 | 0,122981 | 43,80 |
| Q3_K_M | 15,33 GB | 0,130692 | 0,076324 | 0,168438 | 43,83 |
| Q2_K | 12,10 GB | 0,302520 | 0,177591 | 0,344441 | 43,33 |

El chrF++ se mantiene estable (43,3-44,0) hasta Q3_K_M, con una caída apreciable solo en Q2_K. La divergencia KL crece de forma marcada por debajo de Q4_K_S.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamaño del archivo más overhead de contexto. Q8_0 requiere ~32 GB; Q4_K_M ~19 GB; Q2_K ~12 GB.
- GPU recomendadas: A100 40/80 GB o H100 para Q8_0 y Q6_K; RTX 4090 (24 GB) para Q5_K_M, Q4_K_M, Q4_K_S e IQ4_XS; RTX 3090 (24 GB) para los mismos niveles; GPUs de 16 GB (RTX 4080, 4070 Ti Super) para Q3_K_M e IQ4_XS con contexto reducido.
- Cabe en GPU de consumo: sí, desde Q4_K_M en adelante en GPUs de 24 GB; Q3_K_M y Q2_K en GPUs de 12-16 GB.
- Opciones de despliegue: llama.cpp (llama-server, llama-completion) con compilación CUDA, Metal o CPU. Requiere la versión 5a09582d80600fb5b0a8966e870061bddc8a3732 o posterior.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparativos con otros modelos de traducción en la información proporcionada, por lo que la comparación se limita a características estructurales.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Hy-MT3-30B-A3B-GGUF (esta ficha) | 30,06B (MoE) | no disponible | Apache 2.0 | GGUF |
| tencent/Hy-MT3-30B-A3B (base) | 30,06B (MoE) | no disponible | Apache 2.0 | safetensors |
| Alternativas de traducción de 7B-13B | no disponible | no disponible | no disponible | no disponible |

No se han identificado en la información disponible modelos comparables de la misma categoría (traducción multilingüe MoE de ~30B) con datos verificables.

## Limitaciones y advertencias

- La model card no detalla sesgos conocidos del modelo base; al ser un modelo de traducción, puede heredar sesgos de los corpus de entrenamiento, no documentados aquí.
- Riesgo de alucinación: no cuantificado en la información disponible; en tareas de traducción, el riesgo se manifiesta como adiciones, omisiones o reescrituras no solicitadas.
- La cuantización Q2_K presenta una degradación notable (KL held-out 0,344 frente a 0,077 en Q8_0); no se recomienda para producción.
- El contexto máximo no está documentado; el ejemplo de la model card usa 8192 tokens, pero no se confirma que sea el límite del modelo.
- Aunque la licencia es Apache 2.0, conviene revisar el archivo NOTICE del repositorio para obligaciones de atribución.
- El modelo está pensado para traducción; su uso como modelo generalista de razonamiento o código no está validado.
- Requiere una versión concreta de llama.cpp (5a09582d80600fb5b0a8966e870061bddc8a3732 o posterior); versiones anteriores pueden no cargar correctamente los pesos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Hy-MT3-30B-A3B-GGUF
- Modelo base: https://huggingface.co/tencent/Hy-MT3-30B-A3B
- Benchmarks completos: https://huggingface.co/Xylolabs/Hy-MT3-30B-A3B-GGUF/blob/main/BENCHMARKS.md
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio de Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
