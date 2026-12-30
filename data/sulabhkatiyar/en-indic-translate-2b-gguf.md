# sulabhkatiyar/en-indic-translate-2b-GGUF

## Resumen

`en-indic-translate-2b-GGUF` es la coleccion de builds cuantizados en formato GGUF del modelo de traduccion `sulabhkatiyar/en-indic-translate-2b`, publicado por el mismo autor (sulabhkatiyar). Traduce documentos completos de ingles a once lenguas indicas: asames, bengali, gujarati, hindi, kannada, malayalam, marati, odia, punyabi, tamil y telugu.

A diferencia de los modelos de traduccion por frases, esta afinado para documentos largos y densamente estructurados, donde el LaTeX, los encabezados de seccion y los bloques de codigo deben atravesar la traduccion sin alterarse. Es un fine-tune de `google/gemma-4-E2B-it`, una familia de arquitectura Gemma 4, y los pesos completos ocupan 4.647.450.147 parametros segun los metadatos del Hub.

El repositorio publica tres cuantizaciones (Q8_0, Q5_K_M y Q4_K_M) con evaluacion medida contra la referencia F16 sin cuantizar en un conjunto de 99 documentos (11 idiomas x 9 documentos). Es relevante porque ofrece traduccion en 11 lenguas indicas con despliegue local via llama.cpp, con un consumo de 3,2 a 4,6 GiB y calidad verificada frente a la version sin comprimir. La ventana de contexto no se especifica en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tune de google/gemma-4-E2B-it) |
| Parametros totales | 4.647.450.147 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q5_K_M, Q4_K_M (GGUF) |
| Idiomas soportados | en, as, bn, gu, hi, kn, ml, mr, or, pa, ta, te |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base sin cuantizar usa formato safetensors presumiblemente, no confirmado |

## Arquitectura y entrenamiento

El modelo base es un fine-tune de `google/gemma-4-E2B-it` orientado a traduccion documento a documento de ingles hacia 11 lenguas indicas. El repo GGUF no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; esa informacion no esta disponible en la model card proporcionada. Si se indica que el entrenamiento esta orientado a documentos largos con LaTeX, encabezados y codigo entre valla, y que la evaluacion se hizo con 99 documentos retenidos en ingles traducidos por cada variante.

El proceso de cuantizacion lo ejecuta el propio autor (campo `quantized_by: sulabhkatiyar`) y publica tres variantes. Se incluye una medicion que indica que el formato GGUF en si no penaliza la calidad: los mismos pesos en bf16 servidos por vLLM puntuan 0,10 chrF++ por encima del GGUF F16 sobre 85 documentos limpios emparejados, lo que la card califica de ruido. La diferencia frente a F16 procede de la cuantizacion, no del formato.

## Capacidades

- Traduccion de documentos completos de ingles a 11 lenguas indicas (asames, bengali, gujarati, hindi, kannada, malayalam, marati, odia, punyabi, tamil, telugu).
- Preservacion de estructuras complejas: LaTeX matematico, encabezados de seccion y bloques de codigo entre valla.
- Enfoque en documentos largos y densamente estructurados, no en frases sueltas.
- Capacidad de generacion de texto (pipeline `text-generation`) con etiquetas think heredadas del modelo base Gemma, segun la model card.
- Soporte de despliegue en llama.cpp, llama-server, llama-cli, LM Studio y cargadores compatibles con Ollama.
- Endpoints compatibles segun los tags del Hub (`endpoints_compatible`).
- No se documentan capacidades de vision, audio, tool calling, agentes ni modo multi-paso en la informacion disponible.

## Casos de uso

- Traduccion de documentacion tecnica a lenguas indicas: el modelo esta disenado para conservar LaTeX, encabezados y bloques de codigo, lo que permite traducir manuales y articulos tecnicos sin romper el marcado.
- Localizacion de articulos academicos con formulas: los documentos de evaluacion (como el identificador 2003.02051) sugieren el uso en textos con LaTeX y numerales que deben permanecer intactos.
- Generacion de contenido multilingue para mercados indios: un pipeline puede generar una version en ingles y traducirla a 11 idiomas con un solo modelo y un solo punto de despliegue.
- Traduccion por lotes en entornos con GPU modesta: con Q5_K_M (3,381 GiB) puede servirse en una T4 o una GPU consumer de 8 GB, adecuado para automatizar traducciones nocturnas de corpus.
- Despliegue local en estaciones de trabajo: al ser GGUF compatible con llama.cpp y LM Studio, se puede instalar en portatiles para traducir documentacion sin salida a la nube.
- Traduccion de bases de conocimiento y FAQs internas: el modelo esta afinado a documento completo, por lo que encaja en pipelines que ingieren documentos enteros y generan versiones localizadas para soporte y onboarding.
- Evaluacion y generacion de datasets paralelos: sirve como traductor de referencia para crear corpus paralelos de ingles a lenguas indicas en investigacion.

## Benchmarks y rendimiento

Evaluacion sobre 99 documentos (11 idiomas x 9 documentos), con chrF++ y spBLEU de corpus frente a traducciones de referencia. F16 es la referencia control, no publicada en este repositorio.

| Variante | chrF++ | spBLEU | Delta chrF++ vs F16 (documentos limpios emparejados, n) | Degenerados | Escritura objetivo >= 0.95 |
|---|---:|---:|---:|---:|---:|
| F16 (control, no publicado) | 73,59 | 63,41 | — | 9/99 | 98/99 |
| Q8_0 | 74,70 | 65,37 | +0,11 (n=87) | 8/99 | 97/99 |
| Q5_K_M | 73,09 | 61,98 | -0,07 (n=82) | 11/99 | 98/99 |
| Q4_K_M | 67,81 | 55,35 | -1,36 (n=76) | 17/99 | 98/99 |

Notas de lectura de la tabla (segun la model card): la columna chrF++ de corpus esta dominada por que documentos degeneran en bucles de repeticion, de ahi la existencia del delta sobre documentos limpios emparejados. El documento `(2003.02051, kn)` se queda en 0,915-0,917 en las cuatro variantes incluida F16, por lo que es una propiedad del documento (LaTeX y numerales), no de la cuantizacion. Q8_0 tiene un fallo genuino de escritura objetivo como segunda incidencia.

Tamano y velocidad (medido en una NVIDIA Tesla T4; la card avisa de que la ratio frente a F16 es la cifra transferible, no los tok/s absolutos):

| Variante | Tamano | Compresion vs F16 | Delta chrF++ | Decodificacion |
|---|---:|---:|---:|---:|
| Q5_K_M (recomendada) | 3,381 GiB | 2,565x | -0,07 | 1,485x |
| Q8_0 | 4,626 GiB | 1,874x | +0,11 | 1,402x |
| Q4_K_M | 3,192 GiB | 2,716x | -1,36 | 0,6% mas rapida que Q5_K_M |

## Requisitos de hardware

- VRAM minima segun el archivo: Q4_K_M 3,192 GiB; Q5_K_M 3,381 GiB; Q8_0 4,626 GiB. Cabe en GPU consumer de 6-8 GB (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores) y en GPU de servidor como la Tesla T4 o una A100.
- Con GPUs de 8 GB o mas, Q5_K_M es la opcion recomendada por calidad por byte y velocidad; Q8_0 para el maximo margen de calidad y Q4_K_M solo si los ultimos 0,19 GiB son determinantes.
- Despliegue via llama.cpp (`llama-server`, `llama-cli`), LM Studio y cargadores compatibles con Ollama.
- Velocidades relativas documentadas en una Tesla T4: Q5_K_M decodifica 1,485x respecto a F16, Q8_0 1,402x y Q4_K_M un 0,6% por encima de Q5_K_M. No se publican tok/s absolutos.
- Se indica que los mismos pesos 2b en bf16 via vLLM obtuvieron 0,10 chrF++ por encima del F16 GGUF sobre 85 documentos limpios emparejados, lo que sugiere que la calidad del formato es equivalente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sulabhkatiyar/en-indic-translate-2b-GGUF | 4.647.450.147 | no disponible | Traduccion EN -> 11 lenguas indicas, documentos completos | Apache 2.0 | GGUF (Q8_0, Q5_K_M, Q4_K_M) |
| sulabhkatiyar/en-indic-translate-2b (base) | 4.647.450.147 | no disponible | Mismo modelo sin cuantizar | Apache 2.0 | Pesos completos |
| google/gemma-4-E2B-it | no disponible | no disponible | Modelo base instructivo multilingue | no disponible en la informacion proporcionada | no disponible |

No se dispone de datos de benchmarks ni especificaciones de modelos de traduccion alternativos en la informacion proporcionada para realizar una comparativa cuantitativa.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card proporcionada.
- Riesgo de alucinacion y degeneracion: en la evaluacion, entre 8 y 17 documentos de 99 colapsaron en bucles de repeticion segun la variante (Q8_0: 8/99; Q5_K_M: 11/99; Q4_K_M: 17/99). En produccion conviene monitorizar la longitud de salida y el final de secuencia.
- La cuantizacion Q4_K_M degrada la calidad (-1,36 chrF++) y duplica con creces los degenerados frente a F16 (17 vs 9), ademas de truncar; solo es recomendable si el ahorro de 0,19 GiB sobre Q5_K_M es imperativo.
- Q8_0 presenta un fallo genuino de escritura objetivo (97/99 documentos en escritura correcta). El documento `(2003.02051, kn)` queda por debajo de 0,95 en todas las variantes incluiida F16.
- La direccion es solo EN -> indicas; no se documenta traduccion inversa ni entre lenguas indicas.
- No se documenta tool calling, agentes, ni modo think en la model card del repo.
- Restricciones de licencia: los terminos de la licencia Apache 2.0 estan declarados en el repo; la card no detalla terminos adicionales.
- Tengase en cuenta la etiqueta `base_model_relation: quantized` y que el repositorio depende del modelo base `sulabhkatiyar/en-indic-translate-2b` para los pesos sin cuantizar; los enlaces del README original pueden aparecer truncados en la informacion proporcionada.

## Enlaces

- Repositorio GGUF: https://huggingface.co/sulabhkatiyar/en-indic-translate-2b-GGUF
- Modelo base: https://huggingface.co/sulabhkatiyar/en-indic-translate-2b
- Modelo base de Google: google/gemma-4-E2B-it (referenciado en la model card; URL no incluida en la informacion proporcionada)
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Archivos publicados: en-indic-translate-2b-Q5_K_M.gguf, en-indic-translate-2b-Q8_0.gguf, en-indic-translate-2b-Q4_K_M.gguf (en el repositorio indicado)
- No se incluyen enlaces a papers, blogs ni demos en la informacion disponible.
