# olaverse/diacnet-2.0

## Resumen

diacnet-2.0 es un modelo de restauración de diacríticos, marcas de tono y vocales árabes (tashkeel) desarrollado por olaverse. Se trata de un encoder-decoder a nivel de byte fine-tuneado desde google/byt5-base, con 582 millones de parámetros y pesos en safetensors de 2,3 GB en fp32. Resuelve un problema concreto: textos escritos sin acentos ni marcas diacríticas (frecuente en yoruba, igbo, hausa, vietnamita o árabe) que resultan ambiguos o difíciles de leer para hablantes nativos y para sistemas downstream.

El modelo cubre 11 idiomas con una única arquitectura: yoruba, igbo, hausa, vietnamita, polaco, turco, portugués, español, francés, italiano y árabe (con dos modos, con y sin terminaciones de caso). Frente a su predecesor diacnet-1.1, reduce la tasa de error en yoruba de 0,174 a 0,070, y añade soporte de árabe completo con DER de 0,095 en árabe clásico. Es relevante ahora porque unifica en un solo checkpoint lo que antes requería modelos separados por idioma, con licencia Apache 2.0 y despliegue compatible con transformers y text-generation-inference.

La innovación práctica más destacable es el helper de alineación: el modelo nunca modifica las letras del texto de entrada, solo añade las marcas, garantizando un 100% de cumplimiento de la salida por construcción. Además, admite etiqueta de idioma opcional (`<auto>`), pistas de significado mediante `[g: palabra=significado]` y entrada parcial ya marcada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ByT5-base: encoder-decoder a nivel de byte, 18 capas de encoder + 6 de decoder, d_model 1536, 12 cabezas |
| Parametros totales | 581.653.248 (582M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | aproximadamente 300 caracteres por llamada; el helper divide textos más largos |
| Tipos de cuantizacion | no disponible de forma explícita; pesos en fp32 safetensors, inferencia en bf16 recomendada en GPU |
| Idiomas soportados | yo, ig, ha, vi, pl, tr, pt, es, fr, it, ar |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fp32), 2,3 GB; repositorio de 3,5 GB |

## Arquitectura y entrenamiento

diacnet-2.0 es un transformer encoder-decoder a nivel de byte basado en ByT5-base. El encoder tiene 18 capas y el decoder 6, con dimensión de modelo 1536 y 12 cabezas de atención. Al operar a nivel de byte en lugar de tokens subword, el modelo puede procesar cualquier sistema de escritura y añadir marcas combinantes (Unicode) sin depender de un vocabulario específico por idioma. La entrada sigue el formato `<tag> [g: palabra=significado] texto`, donde la etiqueta selecciona el idioma o activa la detección automática.

El modelo se ha fine-tuneado desde google/byt5-base sobre los datasets olaverse/diacnet-1.1-train y olaverse/diacbench. La model card no detalla el número exacto de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO; esos datos no están disponibles. La innovación técnica principal es el helper de alineación basado en difflib: compara la secuencia de letras de entrada y salida y solo transfiere las marcas a las letras que se mantienen, de modo que letras cambiadas, eliminadas o añadidas caen de vuelta al texto fuente. Esto garantiza que el texto original nunca se altere. El modelo también conserva las marcas ya presentes en la entrada (99,9-100%) y rellena el resto.

## Capacidades

- Restauración de diacríticos y marcas de tono en 11 idiomas desde un único checkpoint.
- Diacritización completa de árabe (`<ara>`) y modo sin terminaciones de caso (`<ara-nocase>`).
- Detección automática de idioma mediante la etiqueta `<auto>`, con una tasa de error a 0,0005 de la etiqueta explícita.
- Pistas de significado con `[g: palabra=significado]` para palabras cuya marcación depende del contexto (mejora la precisión en vietnamita de 0,63 a 0,90 en palabras ambiguas).
- Entrada parcial: conserva las marcas ya presentes y completa las ausentes.
- Salida alineada que nunca modifica las letras del texto original.
- La salida cruda (sin alineación) corrige además erratas tipográficas.
- Procesamiento por lotes de entradas de longitud similar con padding="longest".
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo thinking.

## Casos de uso

- Normalización de corpus lingüísticos: restaurar marcas de tono en textos yoruba, igbo o hausa recolectados de redes sociales o webs sin diacríticos, para entrenar modelos de traducción o TTS con datos correctamente marcados.
- Preprocesado para TTS y ASR: en vietnamita y yoruba, las marcas de tono son fonémicas; diacnet-2.0 puede insertarlas antes de sintetizar voz para evitar pronunciaciones erróneas.
- Publicación editorial multilingüe: restaurar acentos en textos en español, francés, portugués o italiano que se hayan escrito sin tildes por limitaciones de teclado o pipelines heredados, manteniendo intactas las letras originales gracias a la alineación.
- Procesamiento de árabe para búsqueda y NLP: aplicar `<ara-nocase>` para diacritizar texto clásico o religioso y mejorar la recuperación léxica y la desambiguación en motores de búsqueda.
- Enriquecimiento de datos para entrenamiento: usar el modelo como anotador automático de diacríticos en grandes volúmenes de texto, con la garantía de que la salida alineada no introduce cambios de letras.
- Corrección de erratas en pipelines de ingesta: usar la salida cruda (sin alineación) para corregir typos además de restaurar marcas en textos de baja calidad.
- Localización de interfaces y contenidos: restaurar diacríticos en cadenas de UI o documentación traducida automáticamente en los 11 idiomas soportados antes de publicarlas.
- Integración vía API sin GPU: llamar al endpoint `POST /v1/diacritize` de Olaverse para aplicaciones que no dispongan de infraestructura de inferencia propia.

## Benchmarks y rendimiento

Los datos disponibles en la model card son tasas de error (DER, diacritic error rate) sobre los conjuntos de evaluación del autor:

| Idioma / comparación | diacnet-2.0 | Referencia |
|---|---|---|
| Yoruba (vs diacnet-1.1) | 0,070 | 0,174 |
| Yoruba, frases exactamente correctas | 12% | 1,1: 0,8% |
| Árabe clásico (`<ara>`) | 0,095 | no disponible |
| Árabe sin terminaciones de caso (`<ara-nocase>`) | 0,072 | no disponible |
| `<auto>` vs etiqueta explícita | diferencia ≤ 0,0005 | no aplica |
| Vietnamita, palabras ambiguas con pistas | 0,90 de precisión | 0,63 sin pistas |
| Conservación de marcas ya presentes | 99,9-100% | no aplica |

La model card indica que diacnet-2.0 es el diacritizador de Olaverse más preciso en 8 de 10 idiomas frente a diactag-2.0 (yoruba, hausa, polaco, turco, portugués, español, francés e italiano), pero no se publican los valores numéricos de esa comparación. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: con 582M parámetros, en bf16 requiere aproximadamente 1,2 GB de pesos; en fp32, unos 2,3 GB. Sumando activaciones y caché, cabe holgadamente en GPUs de 8 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 8 GB, RTX 4060, RTX 4090) es suficiente; para lotes grandes o alto throughput, A100 o H100 ofrecen margen sobrado.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con 6-8 GB de VRAM, e incluso en CPU con fp32 (la model card indica float32 en CPU).
- Opciones de despliegue: transformers (AutoModelForSeq2SeqLM), text-generation-inference (tag tgi), endpoints compatibles; no se documenta soporte explícito de llama.cpp, Ollama o vLLM en la información disponible.
- Latencia y throughput: no disponibles de forma numérica; la model card recomienda batching de entradas de longitud similar con padding="longest" y bf16 en GPU para mejorar el rendimiento.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| diacnet-2.0 | 582M | 11 (yo, ig, ha, vi, pl, tr, pt, es, fr, it, ar) | ByT5 byte-level, multiidioma, alineación de salida | Apache 2.0 | Hugging Face + API |
| diacnet-1.1 | no disponible | subconjunto (yoruba destacado) | ByT5 byte-level, predecesor | no disponible | Hugging Face |
| diactag-2.0 | no disponible | 10 idiomas según la comparación | diacritizador Olaverse alternativo | no disponible | Hugging Face |

diacnet-2.0 supera a diacnet-1.1 en yoruba (DER 0,070 frente a 0,174) y a diactag-2.0 en 8 de 10 idiomas según la model card, aunque sin cifras detalladas para esta última comparación. No se dispone de datos de benchmarks frente a diacritizadores de terceros (por ejemplo, modelos específicos de árabe o vietnamita) en la información proporcionada.

## Limitaciones y advertencias

- Ventana de entrada limitada a unos 300 caracteres por llamada; textos más largos requieren el helper de troceado, lo que puede introducir inconsistencias en los límites entre fragmentos.
- La model card no documenta sesgos lingüísticos, dialectales ni de dominio; el rendimiento puede degradarse en variedades no representadas en el entrenamiento.
- Riesgo de alucinación: aunque la alineación impide cambiar letras, el modelo puede asignar marcas incorrectas en palabras ambiguas o poco frecuentes; la salida cruda puede además corregir erratas de forma no deseada.
- La salida cruda (sin alineación) modifica el texto original, incluyendo corrección de typos; para producción que exija fidelidad al texto fuente debe usarse siempre la alineación.
- El rendimiento en árabe se reporta en árabe clásico; no hay datos sobre árabe dialectal.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni documenta evaluación independiente.
- El modelo no es un generador de texto general pese a la etiqueta text-generation; su función es la restauración de marcas, y usarlo para otras tareas no está soportado.
- No se documentan requisitos de atribución adicionales más allá de la licencia Apache 2.0.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/olaverse/diacnet-2.0
- Modelo base: https://huggingface.co/google/byt5-base
- Predecesor diacnet-1.1: https://huggingface.co/olaverse/diacnet-1.1
- Diacritizador alternativo diactag-2.0: https://huggingface.co/olaverse/diactag-2.0
- Dataset de entrenamiento: https://huggingface.co/datasets/olaverse/diacnet-1.1-train
- Benchmark del autor: https://huggingface.co/datasets/olaverse/diacbench
- Consola de desarrollador de Olaverse: https://console.olaverselab.com
- Documentación de la API de diacríticos: https://docs.olaverselab.com/api/diacritics/
