# yhavinga/gemma-4-31b-translate-en-nl-GGUF

## Resumen

`gemma-4-31b-translate-en-nl-GGUF` es la version cuantizada en formato GGUF del modelo `yhavinga/gemma-4-31b-translate-en-nl`, un traductor unidireccional ingles→neerlandes derivado de `google/gemma-4-31B` mediante ajuste fino completo sobre los 30.697.345.596 parametros del modelo base. El autor, `yhavinga`, publica cuatro cuantizaciones (`Q4_K_M`, `Q5_K_M`, `Q6_K` y `Q8_0`) calibradas con matriz de importancia (imatrix) para su uso en `llama.cpp` y LM Studio, con el objetivo de ofrecer traduccion idiomatica de documentos y parrafos multiples en local.

El modelo resuelve un problema concreto: la traduccion automatica ingles→neerlandes que sufre calcos sintacticos del ingles o un registro burocratico simplificado, preservando al mismo tiempo hechos, nombres, cifras, saltos de parrafo, encabezados Markdown y bloques de codigo. La relevancia actual radica en que permite ejecutar un traductor de 30,7B parametros en GPUs de consumo (24 GB de VRAM con `Q4_K_M`) mediante cuantizacion GGUF, manteniendo una fidelidad logit casi identica al modelo `BF16` original.

La arquitectura subyacente es la de Gemma 4 (transformer denso, segun el modelo base `google/gemma-4-31B`), con soporte de doble modo de razonamiento integrado en la plantilla de chat `chat_template.jinja` incrustada en los metadatos GGUF: modo B (`--reasoning on`, plan estructurado de traduccion antes de traducir) y modo A (`--reasoning off`, traduccion directa sin razonamiento).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Gemma 4, modelo base `google/gemma-4-31B`) |
| Parametros totales | 30.697.345.596 (~30,7B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | `Q4_K_M`, `Q5_K_M`, `Q6_K`, `Q8_0` (las tres primeras con imatrix) |
| Idiomas soportados | Ingles (`en`) y neerlandes (`nl`) |
| Licencia | Apache 2.0 (con enlace a la licencia de Gemma 4) |
| Formato de pesos | GGUF (conversion desde `bfloat16` con `llama.cpp` v1.0.0, commit `b1b770d9`) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-31B` y fue ajustado de extremo a extremo en todos sus parametros (30,7B) sobre pares de traduccion ingles→neerlandes, segun indica la model card. Los datasets citados incluyen `yhavinga/dutch-prose-refined-bt-en-nl-gemma4`, `yhavinga/fineweb-2-bt-en-nl-gemma4`, `yhavinga/handelingen-tweede-kamer-bt-en-nl-gemma4`, `HuggingFaceFW/fineweb-2` y `yhavinga/dutch-handelingen-modern`. No se especifican en la informacion disponible el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO.

La innovacion tecnica destacable es la cuantizacion con matriz de importancia (`--imatrix gemma-4-31b-translate-en-nl.imatrix`), calibrada sobre 64 fragmentos de 512 tokens de pares bilingues en modo dual (50% modo B, 50% modo A) procedentes de los splits `train` de `yhavinga/dutch-prose-refined-bt-en-nl-gemma4`, `yhavinga/rechtspraak-bt-en-nl-gemma4` y `yhavinga/openraadsinformatie-bt-en-nl-gemma4`. Ademas, la plantilla de chat de doble modo de Gemma 4 se incrusta directamente en los metadatos GGUF, lo que permite alternar entre traduccion con plan estructurado y traduccion directa sin cambiar de archivo.

## Capacidades

- Traduccion unidireccional ingles→neerlandes de documentos y parrafos multiples con registro idiomatico nativo.
- Preservacion de hechos, nombres propios, cifras, saltos de parrafo, encabezados Markdown y bloques de codigo cercados.
- Doble modo de inferencia: modo B (plan estructurado de traduccion en neerlandes antes de traducir, activado con `--reasoning on`) y modo A (traduccion directa sin razonamiento, `--reasoning off`).
- Generacion de texto conversacional (etiqueta `conversational` en el Hub).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Capacidad multilingue limitada a `en` y `nl`.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, vision, audio ni razonamiento multi-paso fuera del modo B de traduccion.

## Casos de uso

- Traduccion de documentacion tecnica en local: el modelo puede traducir manuales y guias Markdown preservando encabezados y bloques de codigo, ejecutandose en una RTX 4090 con la cuantizacion `Q4_K_M` (18,7 GB) que deja margen para la cache KV.
- Localizacion de articulos periodisticos y ensayos: con `Q6_K` (25,2 GB) se obtiene una fidelidad idiomatica cercana a `BF16` (`chrF` de 65,3 frente a referencia humana en modo B), adecuada para publicacion editorial.
- Traduccion de prosa literaria: el modelo fue evaluado sobre prosa literaria de `Helsinki-NLP/opus_books`, por lo que es apto para novela y narrativa con registro estilistico cuidado.
- Traduccion de actas parlamentarias y documentos administrativos neerlandeses: los datasets de calibracion incluyen `handelingen-tweede-kamer` y `openraadsinformatie`, lo que lo hace adecuado para texto institucional.
- Procesamiento por lotes de corpus bilingues en estaciones de trabajo: con `Q8_0` (32,6 GB) en GPUs de 48 GB o Macs de 64 GB se obtiene un rendimiento practicamente indistinguible de `BF16` (`chrF` de 97,3 frente a `BF16` en modo A).
- Integracion en pipelines de traduccion automatizada con `llama.cpp` o LM Studio: la plantilla de chat dual incrustada permite seleccionar el modo de razonamiento por peticion sin recargar el modelo.
- Traduccion de documentacion juridica: el dataset `rechtspraak-bt-en-nl-gemma4` usado en la calibracion sugiere un dominio juridico cubierto, aunque no se documentan evaluaciones especificas.

## Benchmarks y rendimiento

La model card incluye una evaluacion de fidelidad de la cuantizacion frente al modelo `BF16` sin cuantizar, sobre pasajes ingles→neerlandes de genero multiple sin solapamiento con los datos de calibracion o entrenamiento:

| Variante | Tamano | PPL EN→NL (ΔPPL) | KLD vs. BF16 (nats) | Coincidencia top-1 vs. BF16 | chrF modo B (vs. BF16 / Humano) | chrF modo A (vs. BF16 / Humano) | Margen estilo neerlandes 31B vs. BF16 |
|---|---:|---:|---:|---:|---:|---:|---:|
| BF16 (referencia) | 61,4 GB | 9,695 | 0,0000 | 100,0% | 100,0 / 65,1 | 100,0 / 65,4 | 0,00 |
| Q8_0 | 32,6 GB | 9,694 (-0,0005) | 0,0017 | 98,53% | 94,4 / 65,1 | 97,3 / 65,3 | +0,07 |
| Q6_K (+imatrix) | 25,2 GB | 9,713 (+0,0185) | 0,0103 | 95,66% | 91,9 / 65,3 | 94,5 / 65,4 | +0,79 |
| Q5_K_M (+imatrix) | 21,9 GB | 9,842 (+0,1...) | No disponible | No disponible | No disponible | No disponible | No disponible |

Los datos de `Q5_K_M` y `Q4_K_M` estan truncados en la informacion proporcionada. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: `Q4_K_M` 18,7 GB; `Q5_K_M` 21,9 GB; `Q6_K` 25,2 GB; `Q8_0` 32,6 GB.
- GPUs recomendadas: `Q4_K_M` en RTX 3090 o RTX 4090 (24 GB VRAM, con ~5 GB libres para cache KV y razonamiento en modo B); `Q5_K_M` en GPUs de 24 GB con contexto moderado o cache KV cuantizada; `Q6_K` en GPUs de 32 GB (RTX 5090); `Q8_0` en GPUs de 48 GB o superiores.
- Cabe en GPU de consumo: si, en RTX 3090 y RTX 4090 con `Q4_K_M` y `Q5_K_M`, y en RTX 5090 con `Q6_K`.
- En Apple Silicon: `Q4_K_M` en Macs de 32 GB; `Q5_K_M` en Macs de 32-36 GB de memoria unificada; `Q6_K` en Macs de 36 o 48 GB; `Q8_0` en Macs de 64 GB o superiores.
- Opciones de despliegue: `llama.cpp` (v1.0.0 o superior), LM Studio, y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---:|---|---|---|---|
| `yhavinga/gemma-4-31b-translate-en-nl-GGUF` (este) | 30,7B | No disponible | Apache 2.0 | GGUF en Hugging Face | Traduccion EN→NL con doble modo, cuantizaciones con imatrix |
| `yhavinga/gemma-4-31b-translate-en-nl` | 30,7B | No disponible | Apache 2.0 | Safetensors `bfloat16` en Hugging Face | Modelo base sin cuantizar, 61,4 GB |
| `google/gemma-4-31B` | 31B | No disponible | Licencia Gemma 4 | Hugging Face | Modelo generalista original, no especializado en traduccion |
| Helsinki-NLP/opus-mt-en-nl | No disponible | No disponible | No disponible | Hugging Face | Traductor neuronal clasico, no comparable en tamano ni modo dual |

No se dispone de datos comparativos de rendimiento frente a otros traductores EN→NL en la informacion proporcionada.

## Limitaciones y advertencias

- Traduccion unidireccional: solo ingles→neerlandes; no soporta neerlandes→ingles ni otros pares de idiomas.
- Sesgo de dominio: el ajuste se realizo sobre datasets de prosa, noticias, actas parlamentarias y documentacion juridica neerlandesa, por lo que el rendimiento fuera de esos dominios no esta documentado.
- Riesgo de alucinacion: no se documentan evaluaciones de fidelidad factual en la informacion disponible; la preservacion de hechos, nombres y cifras se afirma en la model card pero no se cuantifica con metricas especificas.
- Licencia: el modelo declara Apache 2.0, pero enlaza a la licencia de Gemma 4, lo que puede implicar terminos adicionales de uso comercial que deben verificarse.
- Cuantizacion: `Q4_K_M` y `Q5_K_M` presentan degradacion medible frente a `BF16` (los datos de `Q5_K_M` estan parcialmente truncados); para calidad literaria se recomienda `Q6_K` o superior.
- Contexto: la longitud de contexto no se especifica en la informacion disponible, lo que limita la planificacion de memoria para documentos largos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/yhavinga/gemma-4-31b-translate-en-nl-GGUF
- Modelo base (safetensors): https://huggingface.co/yhavinga/gemma-4-31b-translate-en-nl
- Modelo original: https://huggingface.co/google/gemma-4-31B
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset `yhavinga/dutch-prose-refined-bt-en-nl-gemma4`: https://huggingface.co/datasets/yhavinga/dutch-prose-refined-bt-en-nl-gemma4
- Dataset `yhavinga/fineweb-2-bt-en-nl-gemma4`: https://huggingface.co/datasets/yhavinga/fineweb-2-bt-en-nl-gemma4
- Dataset `yhavinga/handelingen-tweede-kamer-bt-en-nl-gemma4`: https://huggingface.co/datasets/yhavinga/handelingen-tweede-kamer-bt-en-nl-gemma4
- Dataset `HuggingFaceFW/fineweb-2`: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset `yhavinga/dutch-handelingen-modern`: https://huggingface.co/datasets/yhavinga/dutch-handelingen-modern
- Dataset `yhavinga/rechtspraak-bt-en-nl-gemma4`: https://huggingface.co/datasets/yhavinga/rechtspraak-bt-en-nl-gemma4
- Dataset `yhavinga/openraadsinformatie-bt-en-nl-gemma4`: https://huggingface.co/datasets/yhavinga/openraadsinformatie-bt-en-nl-gemma4
- Dataset `Helsinki-NLP/opus_books`: https://huggingface.co/datasets/Helsinki-NLP/opus_books
