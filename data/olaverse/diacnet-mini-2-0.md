# olaverse/diacnet-mini-2.0

## Resumen

diacnet-mini-2.0 es un modelo encoder-decoder de nivel de byte (byte-level) desarrollado por olaverse, afinado a partir de google/byt5-small, cuyo objetivo es restaurar diacríticos, marcas de tono y vocales árabes (tashkeel) en textos que carecen de ellos. Con 299.637.760 parámetros y un tamaño de pesos de aproximadamente 1,2 GB en fp32, cubre once etiquetas de idioma: yoruba, igbo, hausa, vietnamita, polaco, turco, portugués, español, francés, italiano y árabe (con variante sin marcas de caso).

El modelo resuelve un problema concreto y frecuente en corpus digitales: la pérdida de marcas diacríticas en lenguas donde estas son fonémicas o léxicamente distintivas (yoruba, igbo, hausa, vietnamita, árabe). Frente a su predecesor diacnet-1.1, reduce la tasa de error en yoruba de 0,174 a 0,081 y añade diacritización completa del árabe. Incorpora un helper de alineación que garantiza que el texto de entrada nunca se modifica: solo se añaden las marcas, de modo que el cumplimiento de formato es del 100 % por construcción.

Es relevante ahora porque ofrece una solución ligera (300M parámetros) y de licencia Apache 2.0 para una tarea de normalización lingüística que normalmente requiere modelos mayores o pipelines ad hoc, con soporte opcional de detección automática de idioma y de pistas de significado para palabras ambiguas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ByT5-small (encoder-decoder byte-level, transformer) |
| Parametros totales | 299.637.760 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | aproximadamente 300 caracteres por llamada (el helper divide textos largos) |
| Tipos de cuantizacion | no disponible (pesos publicados en fp32 safetensors; se usa bf16 en GPU) |
| Idiomas soportados | yo, ig, ha, vi, pl, tr, pt, es, fr, it, ar (incluye `<ara-nocase>` y `<auto>`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fp32) |

## Arquitectura y entrenamiento

diacnet-mini-2.0 es un modelo ByT5-small: 12 capas de encoder y 4 de decoder, dimensión de modelo 1472 y 6 cabezas de atención. Al operar a nivel de byte, evita dependencias de tokenizador específicas por idioma y puede procesar directamente alfabetos con caracteres combinantes (marcas diacríticas, tonos, tashkeel árabe) sin fragmentación. El modelo se ha afinado sobre google/byt5-small con los datasets olaverse/diacnet-1.1-train y olaverse/diacbench.

La model card no detalla el número exacto de tokens de entrenamiento ni la composición completa del dataset, ni si se aplicaron fases de RLHF o DPO (no disponible). Sí se documentan innovaciones de uso destacables: el helper de alineación basado en difflib que preserva cada letra de la entrada y toma únicamente las marcas del output; el modo `<auto>` de detección de idioma con desviación de error de solo 0,0012 respecto a la etiqueta explícita; las pistas de significado `[g: word=meaning]` que elevan la precisión en palabras ambiguas del vietnamita de 0,53 a 0,78; y la preservación de marcas ya presentes en la entrada (99,9–100 %).

## Capacidades

- Restauración de diacríticos y marcas de tono en yoruba, igbo, hausa, vietnamita, polaco, turco, portugués, español, francés e italiano.
- Diacritización completa del árabe (tashkeel) y modo sin marcas de caso (`<ara-nocase>`).
- Detección automática de idioma mediante la etiqueta `<auto>`.
- Alineación de salida que garantiza que el texto de entrada no se altera (solo se añaden marcas).
- Preservación de marcas ya presentes en el texto de entrada y relleno de las ausentes.
- Pistas de significado para desambiguar palabras cuya diacritización depende del sentido.
- Procesamiento por fragmentos de aproximadamente 300 caracteres con helper de división.
- Generación de texto text2text (pipeline text-generation) y compatibilidad con endpoints y text-generation-inference.

## Casos de uso

- Normalización de corpus lingüísticos: restaurar diacríticos en textos yoruba, igbo o hausa recolectados de redes sociales para entrenar modelos de traducción o ASR con datos correctamente marcados.
- Publicación editorial en vietnamita: añadir tonos a textos escritos sin ellos antes de su publicación, usando pistas de significado para palabras ambiguas y elevando la precisión de 0,53 a 0,78.
- Procesamiento de árabe clásico: diacritizar textos religiosos o literarios con el modo `<ara>` o `<ara-nocase>` según se requieran marcas de caso, con tasas de error de 0,110 y 0,082 respectivamente.
- Enriquecimiento de bases de datos multilingües: pasar lotes de registros por el modelo con `<auto>` para añadir marcas sin necesidad de etiquetar el idioma manualmente, con desviación mínima respecto a la etiqueta explícita.
- Preprocesado para TTS: restaurar tonos y diacríticos en la entrada de sistemas de síntesis de voz en yoruba o vietnamita, donde la ausencia de marcas degrada la pronunciación.
- Integración en pipelines de corrección: usar la salida alineada para añadir marcas sin modificar el texto original, apto para sistemas que exigen inmutabilidad del contenido fuente.
- Servicio API sin GPU: desplegar mediante el endpoint `POST /v1/diacritize` de Olaverse para aplicaciones que no dispongan de infraestructura de aceleración.

## Benchmarks y rendimiento

| Benchmark / metrica | diacnet-mini-2.0 | Referencia |
|---|---|---|
| Tasa de error yoruba (DER) | 0,081 | diacnet-1.1: 0,174 |
| Oraciones yoruba exactas | 9 % | diacnet-1.1: 0,8 % |
| DER arabe clasico (`<ara>`) | 0,110 | no disponible |
| DER arabe sin marcas de caso (`<ara-nocase>`) | 0,082 | no disponible |
| Precision palabras ambiguas vietnamita (con pistas) | 0,78 | sin pistas: 0,53 |
| Desviacion `<auto>` vs etiqueta explicita | 0,0012 | no disponible |
| Preservacion de marcas existentes | 99,9–100 % | no disponible |
| Comparacion con diactag-2.0 | Mejor en polaco, portugués, español, francés e italiano; igual en hausa | diactag-2.0 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 2,4 GB en fp32; alrededor de 1,2 GB en bf16 para los pesos, más memoria de activaciones para batches.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; A100, H100 o RTX 4090 sobredimensionadas para este modelo.
- Cabe en GPU de consumo: sí, en GTX 1650, RTX 3060, RTX 4060 y superiores.
- Opciones de despliegue: transformers (AutoModelForSeq2SeqLM), text-generation-inference, endpoints compatibles y la API de Olaverse sin GPU.
- Latencia y throughput: no disponibles en la información proporcionada; la model card recomienda batching de entradas de longitud similar con padding="longest" y ejecución en bf16 sobre GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| diacnet-mini-2.0 | 300M | ~300 caracteres por llamada | 11 | Apache 2.0 | Byte-level, alineación de salida, árabe incluido |
| diacnet-1.1 | no disponible | no disponible | no disponible | no disponible | Predecesor; DER yoruba 0,174 |
| diactag-2.0 | no disponible | no disponible | no disponible | no disponible | Superado en 5 de 10 idiomas por diacnet-mini-2.0 |
| google/byt5-small | ~300M | no disponible | multilingüe (byte-level) | Apache 2.0 | Modelo base sin afinado para diacritización |

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos; al operar sobre corpus de entrenamiento multilingüe, puede heredar sesgos de esos datos.
- Riesgo de alucinación: la salida cruda puede corregir erratas y alterar el texto; se recomienda usar el helper de alineación para garantizar inmutabilidad.
- Longitud de contexto limitada a unos 300 caracteres por llamada; textos más largos requieren fragmentación manual.
- Cobertura limitada a los once idiomas etiquetados; el rendimiento en otras lenguas no está garantizado.
- La precisión en palabras ambiguas del vietnamita depende de las pistas de significado; sin ellas baja a 0,53.
- Licencia Apache 2.0 permite uso comercial, pero no se documentan garantías de calidad en dominios específicos.
- No se han publicado resultados de benchmarks estándar, lo que dificulta la comparación con modelos de propósito general.

## Enlaces

- Hugging Face: https://huggingface.co/olaverse/diacnet-mini-2.0
- Modelo base: https://huggingface.co/google/byt5-small
- Predecesor: https://huggingface.co/olaverse/diacnet-1.1
- Modelo comparable: https://huggingface.co/olaverse/diactag-2.0
- Dataset de entrenamiento: https://huggingface.co/datasets/olaverse/diacnet-1.1-train
- Dataset de evaluación: https://huggingface.co/datasets/olaverse/diacbench
- Consola de desarrollador: https://console.olaverselab.com
- Documentación de API: https://docs.olaverselab.com/api/diacritics/
