# olaverse/diacnet-2.0

## Resumen

diacnet-2.0 es un modelo de restauracion de diacriticos, marcas de tono y vocalizacion arabe (tashkeel) desarrollado por Olaverse. Se trata de un encoder-decoder a nivel de bytes (byte-level) afinado a partir de google/byt5-base, con 582 millones de parametros, que cubre 11 idiomas desde un unico checkpoint: yoruba, igbo, hausa, vietnamita, polaco, turco, portugues, espanol, frances, italiano y arabe. El problema que resuelve es la reconstruccion de marcas ausentes en texto plano, algo critico en idiomas con tonos (yoruba, igbo, hausa, vietnamita) y en arabe sin vocalizar.

Su relevancia actual radica en que unifica en un solo modelo lo que normalmente requiere pipelines separados por idioma, anade soporte de arabe con dos modos (completo y sin terminaciones de caso), incluye deteccion automatica de idioma con etiqueta `<auto>` y ofrece un helper de alineacion que garantiza que el texto de entrada nunca se modifica: solo se insertan las marcas. El modelo se distribuye bajo licencia Apache 2.0 con pesos en safetensors fp32 (2,3 GB) y esta disponible tambien via API de Olaverse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ByT5-base (encoder-decoder byte-level, 18 capas encoder + 6 decoder, d_model 1536, 12 cabezas) |
| Parametros totales | 581.653.248 (582M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Aproximadamente 300 caracteres por llamada (el helper divide textos mas largos) |
| Tipos de cuantizacion | no disponible (pesos publicados en fp32 safetensors; compatible con bf16 en GPU) |
| Idiomas soportados | yo, ig, ha, vi, pl, tr, pt, es, fr, it, ar |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fp32, 2,3 GB) |

## Arquitectura y entrenamiento

diacnet-2.0 es un modelo secuencia-a-secuencia basado en ByT5-base, lo que implica tokenizacion a nivel de byte en lugar de subpalabras. Esta eleccion es especialmente adecuada para diacriticos porque los signos combinantes Unicode y las marcas de tono se manejan sin fragmentacion ni vocabularios especificos de cada idioma. La arquitectura consta de 18 capas de encoder y 6 de decoder con dimension 1536 y 12 cabezas de atencion.

El entrenamiento parte de google/byt5-base y se afina sobre los datasets olaverse/diacnet-1.1-train y olaverse/diacbench. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO. Como innovaciones tecnicas destacables, el modelo incorpora etiquetas de idioma explicitas (`<yor>`, `<ibo>`, `<hau>`, `<vie>`, `<pol>`, `<tur>`, `<por>`, `<spa>`, `<fra>`, `<ita>`, `<ara>`, `<ara-nocase>`, `<auto>`), soporte de pistas de significado mediante `[g: word=meaning]` para desambiguar palabras cuyo marcado depende del sentido, y un helper de alineacion basado en difflib que conserva todas las letras del texto original y solo traslada las marcas del output.

## Capacidades

- Restauracion de diacriticos y marcas de tono en 11 idiomas desde un unico modelo.
- Vocalizacion completa de arabe (`<ara>`) y modo sin terminaciones de caso (`<ara-nocase>`).
- Deteccion automatica de idioma con `<auto>`, con una tasa de error a 0,0005 de la etiqueta explicita.
- Pistas de significado (`[g: word=meaning]`) que mejoran la precision en palabras ambiguas (vietnamita: 0,63 a 0,90).
- Entrada parcial: conserva las marcas ya presentes (99,9-100%) y completa el resto.
- Alineacion de salida que garantiza que el texto de entrada no cambia (cumplimiento del 100% por construccion).
- Procesamiento de textos largos mediante troceado en ventanas de aproximadamente 300 caracteres.
- Generacion de texto secuencia-a-secuencia con soporte de batching y ejecucion en bf16.

## Casos de uso

- Normalizacion de corpus en yoruba, igbo y hausa: el modelo restaura marcas de tono en textos planos extraidos de redes sociales o transcripciones, donde la ausencia de diacriticos degrada la calidad del dataset; su tasa de error en yoruba (0,070) lo hace adecuado para pipelines de limpieza masiva.
- Vocalizacion de arabe para TTS y busqueda: con `<ara>` o `<ara-nocase>` se generan textos vocalizados que alimentan sintetizadores de voz o indexadores que requieren formas completas; el modo sin terminaciones de caso (DER 0,072) reduce el ruido cuando no se necesita precision gramatical completa.
- Correccion de acentos en espanol, frances, italiano y portugues: integrado en un editor o corrector ortografico, el modelo inserta tildes y acentos ausentes en texto tecleado sin teclado extendido, usando el helper de alineacion para no alterar las letras originales.
- Preprocesado para modelos de lenguaje y traduccion: los textos sin diacriticos en vietnamita o polaco se normalizan antes de pasar por un LLM o un traductor, mejorando la tokenizacion y reduciendo ambiguedades lexicas.
- Desambiguacion con pistas de significado: en vietnamita, donde una misma palabra sin marcas puede tener varios sentidos, se pasa `[g: word=meaning]` para que el modelo elija las marcas correctas, elevando la precision de 0,63 a 0,90.
- Enriquecimiento de registros historicos o administrativos: documentos digitalizados de arabe clasico o de lenguas africanas se vocalizan de forma consistente para archivo y consulta, con el modo `<ara>` para texto formal y `<ara-nocase>` para prosa moderna.
- Pipeline de datos multilingues con deteccion automatica: usando `<auto>` se procesan lotes heterogeneos sin etiquetar idioma, manteniendo una tasa de error practicamente identica a la etiqueta explicita.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Tasa de error yoruba (diacnet-2.0) | 0,070 (diacnet-1.1: 0,174; 2,5x menor) |
| Frases yoruba exactamente correctas | 12% (diacnet-1.1: 0,8%) |
| DER arabe clasico (`<ara>`) | 0,095 |
| DER arabe sin terminaciones de caso (`<ara-nocase>`) | 0,072 |
| Precision vietnamita con pistas de significado | 0,90 (sin pistas: 0,63) |
| Diferencia `<auto>` vs etiqueta explicita | <= 0,0005 |
| Conservacion de marcas preexistentes | 99,9-100% |
| Idiomas donde supera a diactag-2.0 | 8 de 10 (yoruba, hausa, polaco, turco, portugues, espanol, frances, italiano) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2-1,5 GB en bf16; alrededor de 2,5-3 GB en fp32.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; A100, H100, L4, T4 y RTX 4090 ofrecen margen de sobra y permiten batching amplio.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 3090 o RTX 4090; tambien funciona en CPU en fp32.
- Opciones de despliegue: transformers (AutoModelForSeq2SeqLM), text-generation-inference (etiqueta compatible), endpoints compatibles, y despliegue propio via API de Olaverse (`POST /v1/diacritize`).
- Latencia y throughput estimados: no disponible en la informacion proporcionada; la model card recomienda batching de entradas de longitud similar con `padding="longest"` y ejecucion en bf16 para maximizar throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| diacnet-2.0 | 582M | ~300 caracteres por llamada | 11 | Apache 2.0 | Restauracion de diacriticos, tonos y tashkeel; alineacion de salida |
| diacnet-1.1 | no disponible | no disponible | no disponible (sin arabe) | no disponible | Version anterior; error yoruba 0,174 frente a 0,070 de 2.0 |
| diactag-2.0 | no disponible | no disponible | 10 (sin arabe) | no disponible | Superado por diacnet-2.0 en 8 de 10 idiomas |
| google/byt5-base | ~580M | no disponible | multilingue (byte-level) | Apache 2.0 | Modelo base sin afinado para diacriticos |

## Limitaciones y advertencias

- Ventana de entrada limitada a aproximadamente 300 caracteres por llamada; los textos mas largos deben trocearse con el helper proporcionado.
- La model card no documenta sesgos especificos ni la composicion del dataset de entrenamiento, por lo que la cobertura dialectal o de registros puede ser desigual.
- Riesgo de alucinacion en palabras ambiguas sin pistas de significado: en vietnamita la precision cae a 0,63 sin `[g: word=meaning]`.
- El output crudo puede corregir erratas del texto de entrada; para evitar cambios no deseados es necesario aplicar el helper de alineacion.
- La etiqueta `<ara-nocase>` omite terminaciones de caso, lo cual puede no ser adecuado para texto formal o juridico que requiera vocalizacion completa.
- Licencia Apache 2.0 permite uso comercial, pero no se especifican restricciones adicionales de atribucion en la informacion disponible.
- No hay datos publicados de latencia, throughput ni consumo de memoria en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/olaverse/diacnet-2.0
- Modelo base: https://huggingface.co/google/byt5-base
- Version anterior: https://huggingface.co/olaverse/diacnet-1.1
- Modelo comparado: https://huggingface.co/olaverse/diactag-2.0
- Dataset de entrenamiento: https://huggingface.co/datasets/olaverse/diacnet-1.1-train
- Dataset de evaluacion: https://huggingface.co/datasets/olaverse/diacbench
- Consola de desarrollador: https://console.olaverselab.com
- Documentacion de API: https://docs.olaverselab.com/api/diacritics/
