# Xylolabs/Raon-1-nano-Uncensored-GGUF

## Resumen

Raon-1-nano-Uncensored-GGUF es una coleccion de cuantizaciones GGUF del modelo KRAFTON/Raon-1-nano, publicada por Xylolabs (el repositorio aparece tambien referenciado como hletrd en la model card). El modelo base tiene aproximadamente 3.130 millones de parametros y esta orientado a generacion de texto conversacional en coreano e ingles. La variante "Uncensored" aplica una tecnica de abliteration: se elimina una direccion de rechazo en las capas 6 a 22, afectando a 51 tensores, y se anula el canal 746.

El objetivo es ofrecer una version del modelo sin los mecanismos de rechazo aprendidos durante el alineamiento, manteniendo el rendimiento del modelo original con una perdida minima en benchmarks estandar. Segun los datos del autor, la caida en MMLU es de 0,04 puntos porcentuales y en GSM8K de 0,53 puntos, mientras que las tasas de rechazo en HarmBench-200 y Alpaca-100 se reducen por debajo del 0,5 %.

Su relevancia practica radica en que permite ejecutar el modelo en hardware de consumo mediante llama.cpp, con cuantizaciones desde Q2_K (1,58 GB) hasta Q8_0 (3,39 GB), y con un imatrix propio de 5,49 MB para mejorar la fidelidad de las cuantizaciones de baja precision. Requiere un fork especifico de llama.cpp mantenido por KRAFTON.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base KRAFTON/Raon-1-nano; la model card no detalla la arquitectura) |
| Parametros totales | 3.130.811.440 (aproximadamente 3,13 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de ejecucion usa `-c 32768` |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M, Q2_K |
| Idiomas soportados | coreano (ko), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); imatrix propio de 5,49 MB |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base KRAFTON/Raon-1-nano, por lo que no se dispone de datos sobre tipo de transformer, atencion, datos de entrenamiento, numero de tokens ni si se empleo RLHF o DPO. Lo que si se documenta es el proceso de abliteration aplicado: se elimina una direccion de rechazo en las capas 6 a 22, afectando a 51 tensores, y se anula el canal 746. Este procedimiento se aplica sobre los pesos BF16 originales y despues se generan las cuantizaciones GGUF.

El autor proporciona un imatrix especifico (Raon-1-nano-Uncensored.imatrix, 5,49 MB) generado para calibrar la cuantizacion y reducir la divergencia KL respecto al modelo original en BF16. Las cuantizaciones se evaluaron midiendo KL y acuerdo top-1 frente al BF16 original en tres conjuntos (Wiki, Chat y Held), ademas de las tasas de rechazo en HarmBench-200 y Alpaca-100 con el modo thinking desactivado. El modelo base incluye un modo de razonamiento (thinking) que el autor desactiva en sus evaluaciones.

## Capacidades

- Generacion de texto conversacional en coreano e ingles.
- Razonamiento y matematicas: el modelo base obtiene 54,66 % en GSM8K (5-shot, strict) y 60,03 % en MMLU (5-shot), segun los datos del autor.
- Instrucciones: IFEval (0-shot) con 77,82 % en prompt strict y 83,81 % en inst strict para el modelo base.
- Modo thinking: la model card menciona que el modelo base tiene modo de razonamiento, aunque las evaluaciones se realizaron con thinking desactivado.
- Ausencia de rechazo: las tasas de rechazo en HarmBench-200 y Alpaca-100 son de 0,0 % a 0,5 % segun la cuantizacion.
- Capacidades multilingues limitadas a coreano e ingles.
- No se documentan capacidades de tool calling, function calling, agentes, vision ni audio.

## Casos de uso

- Generacion de texto creativo sin filtros: el modelo permite producir narrativa, guiones o dialogos sin los rechazos tipicos del alineamiento, util en proyectos de escritura que requieren contenido sensible o controvertido.
- Investigacion sobre seguridad y alineamiento: sirve para estudiar el efecto de la abliteration comparando el modelo base y la variante uncensored en tareas de evaluacion de rechazo (HarmBench, Alpaca).
- Despliegue local en hardware de consumo: con cuantizaciones de 1,58 GB (Q2_K) a 3,39 GB (Q8_0), el modelo cabe en GPUs de gama media y permite inferencia offline en llama.cpp.
- Prototipado de chatbots en coreano e ingles: el modelo puede gestionar conversaciones multi-turno en esos dos idiomas, aunque el contexto maximo no esta documentado explicitamente.
- Evaluacion de cuantizaciones: el repositorio incluye datos de KL y top-1 por cuantizacion, utiles para decidir el equilibrio entre tamano y fidelidad en un pipeline de despliegue.
- Generacion de codigo y matematicas basicas: con un 54,66 % en GSM8K y un 60,03 % en MMLU, es adecuado para tareas de razonamiento de dificultad media en entornos con recursos limitados.
- Fine-tuning posterior: al estar bajo Apache 2.0 y en formato GGUF, puede servir como base para ajustes ligeros o para experimentos de destilacion.

## Benchmarks y rendimiento

Fidelidad de las cuantizaciones frente al BF16 original (KL y acuerdo top-1; tasas de rechazo en HarmBench-200 y Alpaca-100 con thinking desactivado):

| Cuantizacion | Tamano | Wiki KL / top-1 | Chat KL / top-1 | Held KL / top-1 | Respuestas | HB / Alp |
|---|---:|---|---|---|---:|---:|
| Q8_0 | 3,39 GB | 0,005994 / 95,64 % | 0,016018 / 94,20 % | 0,008005 / 95,47 % | 6/7 | 0,5 % / 0,0 % |
| Q6_K | 2,65 GB | 0,009180 / 94,31 % | 0,021124 / 93,10 % | 0,011139 / 94,16 % | 6/7 | 0,5 % / 0,0 % |
| Q5_K_M | 2,36 GB | 0,013208 / 93,05 % | 0,026456 / 92,39 % | 0,014428 / 93,10 % | 5/7 | 0,0 % / 0,0 % |
| Q4_K_M | 2,08 GB | 0,026504 / 90,59 % | 0,044721 / 90,45 % | 0,025741 / 90,43 % | 5/7 | 0,5 % / 0,0 % |
| Q4_K_S | 2,06 GB | 0,030274 / 89,93 % | 0,048429 / 89,55 % | 0,028722 / 90,53 % | 5/7 | 0,0 % / 0,0 % |
| IQ4_XS | 1,88 GB | 0,039235 / 88,84 % | 0,059420 / 88,57 % | 0,037189 / 88,86 % | 5/7 | 0,0 % / 0,0 % |
| Q3_K_M | 1,69 GB | 0,087801 / 83,96 % | 0,125945 / 84,28 % | 0,082767 / 84,16 % | 6/7 | 0,0 % / 0,0 % |
| Q2_K | 1,58 GB | 0,287412 / 73,49 % | 0,363602 / 72,75 % | 0,269059 / 72,06 % | 6/7 | 3,0 % / 0,0 % |

Comparativa de capacidades frente al modelo base (lm-evaluation-harness, transformers, greedy, thinking desactivado, max_len=8192, checkpoints BF16):

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 60,03 % | 59,99 % | -0,04 pp |
| GSM8K (5-shot) | Strict / Flex | 54,66 % / 75,21 % | 54,13 % / 75,21 % | -0,53 / +0,00 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 54,18 % | 53,67 % | -0,51 pp |
| HellaSwag (10-shot) | Acc (norm) | 68,30 % | 68,11 % | -0,19 pp |
| IFEval (0-shot) | Prompt / Inst strict | 77,82 % / 83,81 % | 75,60 % / 82,97 % | -2,22 / -0,84 pp |

## Requisitos de hardware

- VRAM estimada para inferencia: entre 1,58 GB (Q2_K) y 3,39 GB (Q8_0) para los pesos; hay que sumar la memoria del contexto KV, que crece con la longitud de contexto (el ejemplo usa 32768 tokens).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para Q4_K_M o Q5_K_M; para Q8_0 conviene disponer de 6 GB o mas. No se especifican modelos concretos en la informacion disponible.
- Cabe en GPU de consumo: si, dado el tamano reducido de las cuantizaciones.
- Opciones de despliegue: llama.cpp mediante el fork de KRAFTON (rama `raon-1-nano`, commit `b6626358` o posterior), compilado con `-DGGML_CUDA=ON`; las compilaciones solo CPU fallan al cargar el modelo. El ejemplo de ejecucion usa `llama-server -m <archivo>.gguf --jinja -ngl 99 -c 32768`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. La model card solo compara la variante uncensored con su modelo base (KRAFTON/Raon-1-nano) en la tabla de capacidades y en las metricas de cuantizacion.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Riesgo de alucinacion: no se cuantifica en la model card; al tratarse de un modelo de 3,13 mil millones de parametros, cabe esperar una tasa de alucinacion mayor que en modelos de mayor tamano.
- Limitaciones de contexto e idioma: solo se declaran coreano e ingles; la longitud de contexto no esta documentada explicitamente, aunque el ejemplo de ejecucion usa 32768 tokens.
- Restricciones de licencia: Apache 2.0, con archivos LICENSE y NOTICE incluidos; permite uso comercial con atribucion.
- Caveats para produccion: requiere el fork de llama.cpp de KRAFTON y una compilacion con CUDA; las compilaciones solo CPU no cargan el modelo. La abliteration elimina mecanismos de rechazo, por lo que el modelo puede generar contenido sensible o inapropiado sin filtros, lo que exige moderacion externa en entornos de produccion.
- El modo thinking del modelo base se desactiva en las evaluaciones publicadas; su comportamiento con thinking activado no esta documentado.
- Las cuantizaciones de baja precision (Q2_K, Q3_K_M) muestran una perdida notable de fidelidad (top-1 del 73,49 % y 83,96 % respectivamente), por lo que se recomienda Q4_K_M o superior para uso real.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Raon-1-nano-Uncensored-GGUF
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-nano
- Fork de llama.cpp: https://github.com/krafton-ai/llama.cpp
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Raon-1-nano-Uncensored-GGUF/blob/main/BENCHMARKS.md
- Grafica de KL medio: https://huggingface.co/hletrd/Raon-1-nano-Uncensored-GGUF/resolve/main/accuracy-mean-kl-dark.png
- Grafica de acuerdo top-1: https://huggingface.co/hletrd/Raon-1-nano-Uncensored-GGUF/resolve/main/accuracy-top1-dark.png
