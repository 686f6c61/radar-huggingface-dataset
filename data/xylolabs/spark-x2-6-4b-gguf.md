# Xylolabs/Spark-X2.6-4B-GGUF

## Resumen

Spark-X2.6-4B-GGUF es el conjunto de cuantizaciones GGUF del modelo base XHToken/Spark-X2.6-4B, publicado por Xylolabs para su uso con llama.cpp. El modelo original cuenta con 4.112.079.360 parámetros (aproximadamente 4,1 mil millones) y está pensado para generación de texto conversacional. Este repositorio no contiene pesos nuevos: ofrece el modelo base reempaquetado en una escalera de cuantizaciones calibradas con imatrix, desde Q2_K hasta Q8_0, además de una serie propia de cuantizaciones IQ de Xylolabs.

La relevancia de esta ficha está en la escalera de cuantizaciones y en la evaluación de fidelidad que la acompaña: el autor publica divergencia KL media y acuerdo top-1 frente a una referencia BF16 en WikiText-2 y en prosa reservada, lo que permite elegir el nivel de compresión con datos objetivos en lugar de estimaciones. La model card documenta además el soporte de contexto de 32K en todas las configuraciones de hardware listadas.

La licencia es Apache 2.0, lo que facilita el uso comercial y la integración en productos. El repositorio tiene 8.440 descargas y un tamaño total de 38,9 GB, coherente con alojar simultáneamente todas las variantes de cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base XHToken/Spark-X2.6-4B; no se detalla en la informacion proporcionada) |
| Parametros totales | 4.112.079.360 (4,1 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32K (segun la tabla de hardware de la model card) |
| Tipos de cuantizacion | Q2_K, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0, IQ4_NL, IQ1_S, IQ2_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_M, IQ3_M, IQ3_S, IQ3_XXS |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp); el modelo base se distribuye en safetensors |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base XHToken/Spark-X2.6-4B en los datos proporcionados: no se especifica si es un transformer denso, un modelo MoE, hibrido o de otro tipo, ni se detallan los datos de entrenamiento, el numero de tokens, la composicion del dataset o si hubo etapas de RLHF o DPO. La model card de este repositorio se centra exclusivamente en el proceso de cuantizacion.

La innovacion tecnica documentada es el pipeline de cuantizacion: las variantes GGUF se han calibrado con imatrix y se evaluan contra una referencia BF16 completa en GPU, con autodivergencia KL de 0,000000, lo que confirma que la escalera de cuantizaciones es estrictamente monotona en fidelidad. La model card indica que el 9 de diciembre de 2026 se reevaluaron todos los niveles con estas referencias exactas y se actualizaron las graficas, el CSV de precision por tamano y el MANIFEST. Las cuantizaciones IQ propias de Xylolabs aparecen marcadas como "pending" en el momento de la publicacion.

## Capacidades

- Generacion de texto y conversacion multi-turno, segun la etiqueta `conversational` y el pipeline `text-generation`.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Ejecucion local mediante llama.cpp, incluida la carga directa desde el Hub con `llama-cli -hf`.
- Contexto de 32K segun la tabla de hardware de la model card.
- Capacidades de razonamiento, codigo, matematicas, vision, tool calling o agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Despliegue local en estaciones de trabajo con GPU de consumo: con la variante Q4_K_M (2,60 GB) el modelo cabe holgadamente en GPUs de 8-12 GB de VRAM, lo que permite prototipar asistentes conversacionales sin infraestructura en la nube.
- Inferencia en el borde o en portatiles: las cuantizaciones IQ1_S (1,22 GB) e IQ2_S (1,55 GB) estan pensadas explicitamente para entornos con memoria limitada, aunque con perdida de fidelidad medible.
- Evaluacion de calidad frente a compresion: la tabla de divergencia KL y acuerdo top-1 permite seleccionar el nivel de cuantizacion adecuado para un presupuesto de memoria concreto antes de desplegar.
- Servicio conversacional de bajo coste: al ser un modelo de 4,1 B en formato GGUF, se puede servir con llama.cpp en CPU o GPU modesta para tareas de chat de proposito general.
- Integracion en pipelines de CI/CD para pruebas de regresion: la referencia BF16 y las metricas KL publicadas permiten comparar el comportamiento de nuevas cuantizaciones contra una linea base conocida.
- Experimentacion academica y docencia: el tamano reducido y la licencia Apache 2.0 facilitan el uso en laboratorios y cursos sin restricciones de licencia.
- Prototipado rapido con el Hub: el comando `llama-cli -hf Xylolabs/Spark-X2.6-4B-GGUF:Q4_K_M` descarga y ejecuta el modelo en un solo paso.

## Benchmarks y rendimiento

La model card no publica benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.). Lo que si publica es una evaluacion de fidelidad de cuantizacion frente a la referencia BF16:

| Cuantizacion | Tamano | KL WikiText-2 | Top-1 WikiText-2 | KL held-out | Top-1 held-out |
|---|---:|---:|---:|---:|---:|
| Q2_K | 1,79 GB | 1,283776 | 54,22 % | 0,666529 | 61,65 % |
| Q3_K_M | 2,17 GB | 0,351744 | 74,03 % | 0,166171 | 80,69 % |
| IQ4_XS | 2,38 GB | 0,155348 | 82,22 % | 0,081670 | 86,33 % |
| Q4_K_S | 2,43 GB | 0,160067 | 82,23 % | 0,073105 | 87,01 % |
| Q4_K_M | 2,60 GB | 0,167080 | 81,93 % | 0,065449 | 87,63 % |
| Q5_K_M | 2,98 GB | 0,055326 | 89,72 % | 0,022816 | 92,47 % |
| Q6_K | 3,38 GB | 0,021935 | 93,67 % | 0,008554 | 95,48 % |
| Q8_0 | 4,38 GB | 0,005312 | 97,08 % | 0,001999 | 97,79 % |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: desde aproximadamente 1,2 GB (IQ1_S) hasta 4,4 GB (Q8_0) solo para los pesos; hay que sumar la memoria de la cache KV para el contexto configurado.
- GPU recomendadas segun la model card: RTX 4090 / 3090 (24 GB), RTX 5090 (32 GB), RTX 6000 Ada (48 GB), H100 (80 GB), RTX PRO 6000 (96 GB) y Mac Studio M5 Max (128 GB), todas con Q8_0 y contexto de 32K.
- Cabe en GPU de consumo: si, cualquier GPU con al menos 5-6 GB de VRAM libre puede ejecutar las variantes Q4 o Q5; las variantes IQ1/IQ2 reducen el requisito por debajo de 2 GB.
- Opciones de despliegue: llama.cpp (principal, con soporte de descarga directa desde el Hub), y por extension cualquier runtime compatible con GGUF.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de tareas del modelo base ni de modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable. Como referencia de categoria, se trata de un modelo denso de 4,1 B en GGUF con licencia Apache 2.0 y contexto de 32K; los datos de benchmarks frente a alternativas de tamano similar estan "no disponible".

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---:|---|---|---|
| Spark-X2.6-4B-GGUF | 4,1 B | 32K | Apache 2.0 | GGUF |
| Alternativas de tamano similar | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo base; se recomienda evaluar el comportamiento en dominios sensibles antes de un despliegue en produccion.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; es esperable en modelos de este tamano y debe mitigarse con verificacion externa.
- Las cuantizaciones por debajo de 4,5 bits por peso (IQ1_S, IQ2_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_M, IQ3_M, IQ3_S, IQ3_XXS) estan marcadas como "pending" y destinadas a entornos con memoria limitada; la propia model card advierte de que sacrifican fidelidad.
- Q2_K muestra una divergencia KL alta (1,28 en WikiText-2) y solo un 54,22 % de acuerdo top-1, por lo que no es recomendable para tareas que requieran precision.
- Idiomas soportados: no disponible; no se puede garantizar un rendimiento multilingue uniforme.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base XHToken/Spark-X2.6-4B por si impusieran terminos adicionales.
- El repositorio incluye todas las variantes (38,9 GB en total); descargar solo el archivo necesario para evitar consumo innecesario de disco y ancho de banda.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Spark-X2.6-4B-GGUF
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-4B
- Repositorio del pipeline de cuantizacion (Xylolabs): https://github.com/XylolabsInc/tensix-bfp-gptq
