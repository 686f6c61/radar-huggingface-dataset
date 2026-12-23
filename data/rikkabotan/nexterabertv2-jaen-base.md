# RikkaBotan/NexteraBERTv2-JaEn-base

## Resumen

NexteraBERTv2-JaEn-base es un codificador bidireccional (encoder) bilingüe japonés-inglés de 164,5 millones de parámetros, desarrollado por RikkaBotan. Está preentrenado con modelado de lenguaje enmascarado (MLM) sobre 145,5B de tokens y se distribuye como checkpoint base para ajuste fino en tareas de comprensión y clasificación de texto.

Su rasgo diferencial es la arquitectura híbrida de mezcladores de tokens: combina capas de mezcla lineal (MultiheadLily y BGM2S), atención de ventana deslizante de 256 tokens y solo tres bloques de atención global con SSSMax, lo que reduce el coste computacional en secuencias largas frente a un transformer de atención completa. El modelo forma parte de una familia de cuatro tamaños (extratiny, tiny, small y base) y cuenta con variantes ajustadas publicadas para las tareas de JGLUE y para embeddings de frases.

Es relevante ahora porque ofrece una alternativa de contexto largo y bajo coste para tareas de NLP en japonés e inglés, con licencia MIT y compatibilidad con `transformers` y endpoints de Hugging Face, lo que facilita su uso tanto en investigación como en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder híbrido de 20 bloques (MultiheadLily, atención de ventana deslizante, atención global con SSSMax y BGM2S) |
| Parámetros totales | 164.483.792 (164,5M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el modelo se describe como de contexto largo; la ventana deslizante es de 256 tokens y hay atención global) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Japonés (ja) e inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (también compatible con PyTorch) |

## Arquitectura y entrenamiento

El modelo consta de 20 bloques, cada uno con un mezclador de tokens y una MLP con activación squared-ReLU. Los mezcladores se reparten así: 9 bloques de MultiheadLily (mezclador líquido con gating dependiente de la entrada, derivado de redes de tiempo constante líquido, de coste lineal en la longitud), 6 bloques de atención de ventana deslizante de 256 tokens, 3 bloques de atención global con SSSMax (Stable Scalable-Softmax, que escala los logits de atención según el número de claves para mantener la selectividad en entradas largas) y 2 bloques de BGM2S, un mezclador de espacio de estados bidireccional con grouped-query. Todos los bloques de atención y BGM2S usan grouped-query heads (12 cabezas de consulta y 6 de clave/valor), y cuatro conexiones residuales de tipo MUDD conectan bloques tempranos con bloques posteriores. La anchura del modelo es 768.

El preentrenamiento se realizó con MLM sobre 145,5B de tokens, con un corpus compuesto por `hotchpotch/fineweb-2-edu-japanese`, `epfml/FineWeb2-HQ`, `HuggingFaceFW/finewiki`, `hpprc/llmjp-kaken`, `openbmb/Ultra-FineWeb-L1`, `HuggingFaceTB/dclm-edu` y `openbmb/UltraData-Code`. No se indica en la información disponible si hubo etapas de RLHF, DPO u otras fases de alineamiento.

## Capacidades

- Modelado de lenguaje enmascarado (pipeline `fill-mask`) en japonés e inglés.
- Representaciones bidireccionales de contexto largo, aptas para tareas de clasificación, regresión y extracción de características.
- Ajuste fino supervisado en tareas de comprensión del japonés (JGLUE: JComQA, JCoLA, JNLI, JSICK, JSNLI, KU RTE, JSTS, Livedoor, Toxicity, MARC-ja, WRIME).
- Embeddings de frases mediante la variante ajustada `NexteraBERTv2-JaEn-base-msmarco-ja`.
- Soporte de `custom_code`, lo que requiere `trust_remote_code=True` al cargar el modelo.
- Compatibilidad con endpoints de Hugging Face.
- No dispone de generación de texto autorregresiva, tool calling ni capacidades multimodales.

## Casos de uso

- Clasificación de texto en japonés: ajuste fino del checkpoint base sobre conjuntos etiquetados para tareas como análisis de sentimiento (MARC-ja, WRIME) o detección de toxicidad, aprovechando las representaciones bidireccionales y el contexto largo.
- Similitud semántica y recuperación de información: usando la variante `msmarco-ja` como modelo de embeddings para búsqueda semántica y ranking en corpus japoneses, con evaluación prevista en JMTEB.
- Procesamiento de documentos largos: la combinación de mezcladores lineales y atención global permite procesar entradas extensas con menor coste que un encoder de atención completa, útil para resúmenes de documentos o clasificación de artículos de noticias (Livedoor).
- Inferencia de relación textual (NLI): ajuste fino para tareas de inferencia de lenguaje natural (JNLI, JSNLI, JSICK) en sistemas de verificación de afirmaciones o moderación de contenido.
- Extracción de características para pipelines de NLP: uso como backbone congelado o ajustado en sistemas de etiquetado de secuencias, análisis de opiniones o filtrado de contenido en japonés e inglés.
- Evaluación comparativa de arquitecturas eficientes: el modelo sirve como referencia para investigar el rendimiento de mezcladores lineales y atención híbrida frente a transformers estándar en tareas bilingües.

## Benchmarks y rendimiento

Resultados en JGLUE (conjuntos de test), media de cinco modelos con validación cruzada de 5 folds (5 semillas en JSICK y WRIME), con intervalos de confianza del 95 %:

| Tarea | Métrica | Puntuación |
|---|---|---:|
| JComQA | accuracy | 88,33 ± 0,71 |
| JCoLA | accuracy | 84,77 ± 1,13 |
| JNLI | accuracy | 92,03 ± 0,43 |
| JSICK | accuracy | 91,24 ± 0,31 |
| JSNLI | accuracy | 94,15 ± 0,27 |
| KU RTE | accuracy | 66,53 ± 2,27 |
| JSTS | Spearman | 89,11 ± 0,06 |
| Livedoor | accuracy | 98,48 ± 0,35 |
| Toxicity | accuracy | 91,35 ± 1,17 |
| MARC-ja | accuracy | 96,18 ± 0,14 |
| WRIME | accuracy | 93,95 ± 0,21 |
| **Media (11 tareas)** | | **89,65 ± 0,27** |

Comparativa con otros encoders japoneses (parámetros incluyendo embeddings):

| Modelo | Params | Media JGLUE |
|---|---:|---:|
| NexteraBERTv2-JaEn-extratiny | 31M | 85,15 ± 0,33 |
| ModernBERT-Ja-30M | 37M | 85,98 |
| NexteraBERTv2-JaEn-tiny | 52M | 85,98 ± 0,26 |
| LINE DistilBERT | 68M | 85,60 |
| ModernBERT-Ja-70M | 70M | No disponible (tabla truncada en la información proporcionada) |

No se han publicado resultados de benchmarks de JMTEB en la información disponible (la model card menciona una gráfica de JMTEB frente a cómputo de preentrenamiento, pero sin valores numéricos).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,7 GB en FP16/BF16 (164,5M parámetros); alrededor de 0,35 GB en cuantización de 8 bits y 0,2 GB en 4 bits, aunque no se publican cuantizaciones oficiales.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para inferencia en FP16; RTX 3060, RTX 4090, A100 o H100 son suficientes con margen amplio.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna, incluso en CPU para lotes pequeños.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (requerido por `custom_code`), endpoints de Hugging Face; no se confirma soporte de vLLM, llama.cpp, Ollama o TGI para esta arquitectura personalizada.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Media JGLUE | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| NexteraBERTv2-JaEn-base | 164,5M | Contexto largo (valor exacto no disponible) | 89,65 ± 0,27 | MIT | Hugging Face |
| NexteraBERTv2-JaEn-tiny | 52M | Contexto largo (valor exacto no disponible) | 85,98 ± 0,26 | MIT | Hugging Face |
| ModernBERT-Ja-30M | 37M | No disponible | 85,98 | No disponible | Hugging Face |
| LINE DistilBERT | 68M | No disponible | 85,60 | No disponible | Hugging Face |

La comparativa con ModernBERT-Ja-70M y otros encoders de tamaño similar no está completa en la información disponible.

## Limitaciones y advertencias

- Es un checkpoint base preentrenado con MLM: no está ajustado para tareas concretas y requiere fine-tuning para uso en producción.
- Riesgo de alucinación y sesgos: no se documentan análisis específicos de sesgos en la información disponible; al ser un modelo MLM, no genera texto libre, pero sus representaciones pueden heredar sesgos de los corpus de preentrenamiento.
- Cobertura lingüística limitada a japonés e inglés; el rendimiento en otros idiomas no está garantizado.
- La longitud máxima de contexto no se especifica numéricamente; aunque se anuncia contexto largo, conviene validar el comportamiento real en secuencias muy extensas.
- Requiere `trust_remote_code=True` por el código personalizado (`nexterabert_v2`), lo que implica ejecutar código del autor; revisar el repositorio antes de desplegar.
- Licencia MIT: permite uso comercial sin restricciones significativas, pero no se ofrece garantía alguna sobre el modelo.
- Los intervalos de confianza de JGLUE cubren la variación entre folds o semillas, no el error de muestreo del conjunto de test.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-base
- Variantes de la familia: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-extratiny, https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-tiny, https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-small
- Modelos ajustados JGLUE: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-base-jcomqa, https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-base-jcola, https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-base-jnli, https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-base-jsick, https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-base-jsnli, https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-base-kurte, https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-base-jsts, https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-base-livedoor, https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-base-toxicity, https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-base-marc_ja, https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-base-wrime
- Modelo de embeddings de frases: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-base-msmarco-ja
- Referencia de protocolo de evaluación: https://huggingface.co/sbintuitions/modernbert-ja-130m
