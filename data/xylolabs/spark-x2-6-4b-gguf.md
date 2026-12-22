# Xylolabs/Spark-X2.6-4B-GGUF

## Resumen

Spark-X2.6-4B-GGUF es la version cuantizada en formato GGUF de Spark-X2.6-4B, un modelo de generacion de texto de 4.112.079.360 parametros (aproximadamente 4,1 B) desarrollado por XHToken y cuantizado por Xylolabs para su uso con llama.cpp. El repositorio recoge un conjunto de cuantizaciones calibradas con imatrix que abarcan desde Q2_K hasta Q8_0, con tamanos que van de 1,22 GB (IQ1_S) a 4,38 GB (Q8_0).

La relevancia de esta ficha radica en que el autor publica datos de fidelidad frente a la referencia BF16 (divergencia KL y acuerdo top-1 en WikiText-2 y texto held-out) para cada nivel de cuantizacion, lo que permite elegir el compromiso tamano-calidad con criterio cuantitativo. Segun la model card, el modelo cabe en GPU de 8 GB o superiores y en Macs con Apple Silicon con hasta 32K de contexto usando la variante Q8_0 (4,4 GB).

El modelo base esta publicado bajo licencia Apache 2.0 y el repositorio GGUF hereda esa misma licencia. No se dispone de informacion sobre arquitectura interna, datos de entrenamiento ni idiomas soportados en la documentacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 4.112.079.360 (aproximadamente 4,1 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 32K (segun la model card, con Q8_0) |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K, IQ3_XXS, IQ3_S, IQ3_M, Q3_K_M, IQ4_XS, Q4_K_S, IQ4_NL, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp) |
| Modelo base | XHToken/Spark-X2.6-4B (commit 3460bfa8) |
| Calibracion | imatrix |
| Tamano del repo | 38,9 GB (todas las cuantizaciones) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo base Spark-X2.6-4B (tipo de transformer, atencion, capas, dimensiones ocultas) en la documentacion disponible. Tampoco se detallan el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO.

Lo unico documentado tecnicamente es el proceso de cuantizacion: Xylolabs genera cuantizaciones GGUF calibradas con imatrix a partir del modelo base en BF16 (commit 3460bfa8), cubriendo el rango de Q2_K a Q8_0 e incluyendo variantes IQ (IQ1_S a IQ4_NL). La model card reporta, para cada cuantizacion, la divergencia KL media y el acuerdo top-1 frente a la referencia BF16 en WikiText-2 y en prosa held-out, lo que constituye la principal innovacion documentada de este repositorio.

## Capacidades

- Generacion de texto en modo conversacional (el tag `conversational` aparece en los metadatos del Hub).
- Compatibilidad con endpoints de inferencia (`endpoints_compatible` en los tags).
- Ejecucion en llama.cpp mediante el comando `llama-cli -hf Xylolabs/Spark-X2.6-4B-GGUF:Q4_K_M`.
- Contexto de hasta 32K tokens segun la model card (con Q8_0).
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo thinking.
- No se documentan capacidades multilingues ni lista de idiomas.

## Casos de uso

- Inferencia local en equipos de consumo: con cuantizaciones Q4_K_M (2,60 GB) o Q5_K_M (2,98 GB) el modelo se ejecuta en GPU de 8 GB o en Macs con Apple Silicon, lo que permite desplegar generacion de texto sin depender de la nube.
- Asistentes conversacionales embebidos: el tag `conversational` y el pipeline `text-generation` indican que el modelo esta orientado a dialogos; su tamano de 4,1 B lo hace adecuado para asistentes en aplicaciones de escritorio o moviles.
- Despliegue en entornos con memoria muy limitada: las variantes IQ2_S (1,55 GB) o Q2_K (1,79 GB) permiten ejecutar el modelo en dispositivos con menos de 2 GB de VRAM, aceptando la perdida de fidelidad documentada (acuerdo top-1 de 51,99% y 54,22% en WikiText-2 respectivamente).
- Evaluacion de compromiso calidad-tamano: los datos de divergencia KL y acuerdo top-1 por cuantizacion permiten seleccionar la variante optima para un presupuesto de memoria concreto, por ejemplo Q4_K_M (81,93% top-1 en WikiText-2, 2,60 GB) frente a Q5_K_M (89,72%, 2,98 GB).
- Generacion de texto por lotes en servidores modestos: al ser un modelo de 4,1 B en GGUF, puede servirse con llama.cpp en CPU o GPU de gama media para tareas de resumen, redaccion o clasificacion.
- Integracion en pipelines compatibles con endpoints: el tag `endpoints_compatible` sugiere su uso en infraestructuras de inferencia que consumen modelos GGUF a traves de API.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card unicamente reporta metricas de fidelidad de cuantizacion frente a la referencia BF16:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| IQ1_S | 1,22 GB | 9,633321 | 0,23% | 9,182147 | 0,95% |
| IQ1_M | 1,28 GB | 7,078987 | 4,04% | 6,866544 | 4,06% |
| IQ2_XXS | 1,39 GB | 5,546814 | 12,87% | 3,360657 | 23,32% |
| IQ2_XS | 1,49 GB | 3,553278 | 25,71% | 1,871828 | 38,86% |
| IQ2_S | 1,55 GB | 1,304266 | 51,99% | 0,974922 | 55,00% |
| IQ2_M | 1,56 GB | 1,554176 | 49,06% | 0,932782 | 56,27% |
| Q2_K | 1,79 GB | 1,283776 | 54,22% | 0,666529 | 61,65% |
| IQ3_XXS | 1,80 GB | 0,545303 | 68,29% | 0,360488 | 72,59% |
| IQ3_S | 1,98 GB | 0,422701 | 71,43% | 0,269915 | 75,49% |
| IQ3_M | 2,04 GB | 0,409944 | 72,32% | 0,236469 | 77,39% |
| Q3_K_M | 2,17 GB | 0,351744 | 74,03% | 0,166171 | 80,69% |
| IQ4_XS | 2,38 GB | 0,155348 | 82,22% | 0,081670 | 86,33% |
| Q4_K_S | 2,43 GB | 0,160067 | 82,23% | 0,073105 | 87,01% |
| IQ4_NL | 2,48 GB | 0,157363 | 82,08% | 0,082217 | 86,13% |
| Q4_K_M | 2,60 GB | 0,167080 | 81,93% | 0,065449 | 87,63% |
| Q5_K_M | 2,98 GB | 0,055326 | 89,72% | 0,022816 | 92,47% |
| Q6_K | 3,38 GB | 0,021935 | 93,67% | 0,008554 | 95,48% |
| Q8_0 | 4,38 GB | 0,005312 | 97,08% | 0,001999 | 97,79% |

## Requisitos de hardware

- VRAM estimada: desde aproximadamente 1,5 GB (IQ2_S, 1,55 GB de pesos) hasta 4,4 GB (Q8_0, 4,38 GB de pesos), mas el overhead de contexto KV.
- GPU recomendadas: segun la model card, el modelo cabe en GPU de 8 GB o superiores y en Macs con Apple Silicon con hasta 32K de contexto usando Q8_0 (4,4 GB).
- GPU de consumo: si, cualquier GPU con 8 GB o mas de VRAM puede ejecutar las cuantizaciones Q4_K_M a Q8_0; las variantes IQ2 e IQ3 permiten bajar de 2 GB de pesos.
- Opciones de despliegue: llama.cpp (comando documentado `llama-cli -hf Xylolabs/Spark-X2.6-4B-GGUF:Q4_K_M`), y cualquier runtime compatible con GGUF. La model card enlaza una guia de ejecucion en Model Zoo de Xylolabs.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base ni de modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable. Como referencia estructural, el modelo pertenece a la categoria de modelos de aproximadamente 4 B de parametros en formato GGUF para llama.cpp, pero no se han documentado alternativas concretas ni sus metricas en esta ficha.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Spark-X2.6-4B-GGUF | 4,1 B | hasta 32K | Apache 2.0 | GGUF |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No se documentan sesgos conocidos del modelo base ni del proceso de cuantizacion.
- Riesgo de alucinacion: no evaluado en la informacion disponible; no hay benchmarks de calidad generativa.
- Las cuantizaciones de muy baja precision (IQ1_S, IQ1_M, IQ2_XXS) presentan una fidelidad muy reducida frente a BF16 (acuerdo top-1 de 0,23% a 12,87% en WikiText-2), por lo que no son recomendables para uso en produccion.
- El contexto maximo de 32K solo se afirma para Q8_0; no se especifica el contexto soportado por las demas cuantizaciones.
- No se dispone de informacion sobre idiomas soportados, lo que impide garantizar un rendimiento adecuado en castellano.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base XHToken/Spark-X2.6-4B.
- El repositorio ocupa 38,9 GB en total; descargar todas las cuantizaciones simultaneamente puede ser costoso en disco.
- No hay informacion sobre tool calling, agentes ni capacidades multimodales, por lo que no deben asumirse en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Spark-X2.6-4B-GGUF
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-4B
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/spark-x2.6-4b-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio de assets de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
