# Xylolabs/MiniCPM5-2B-GGUF

## Resumen

MiniCPM5-2B-GGUF es la version cuantizada en formato GGUF del modelo base openbmb/MiniCPM5-2B, publicada por Xylolabs. Se trata de un modelo conversacional de aproximadamente 2,52 mil millones de parametros (2.516.756.480 segun los metadatos del Hub) redistribuido en una amplia familia de cuantizaciones que van desde BF16 (16 bits por peso) hasta IQ1_S (2,199 bits por peso), pensadas para ejecucion local en llama.cpp y entornos con memoria limitada.

El modelo resuelve el problema de desplegar un LLM conversacional de tamano compacto en hardware de consumo, ofreciendo ficheros desde 5,04 GB (BF16) hasta 692 MB (IQ1_S) con metricas de degradacion medidas frente al BF16 de referencia (KL y top-1 sobre WikiText-2, chat y texto reservado). La revision upstream utilizada es `42433e90dad95123ab87729fd7011e7110629556` y la licencia es Apache 2.0, lo que facilita el uso comercial.

La relevancia actual radica en que el repositorio incluye una matriz de calidad cuantitativa (KL medio, top-1 por split y retencion de respuestas correctas) que permite elegir el compromiso entre tamano y fidelidad sin adivinar, algo poco habitual en publicaciones GGUF de terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base openbmb/MiniCPM5-2B; no se detalla en la informacion proporcionada) |
| Parametros totales | 2.516.756.480 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de ejecucion usa `-c 32768` |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, IQ4_NL, Q4_K_S, Q4_0, IQ4_XS, Q3_K_L, Q3_K_M, IQ3_M, IQ3_S, Q3_K_S, Q2_K, IQ3_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ2_XXS, IQ1_M, IQ1_S |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (ficheros `.gguf` por cuantizacion, mas `imatrix.gguf` de calibracion) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base openbmb/MiniCPM5-2B ni sus datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO). Lo unico verificable es que se trata de un modelo conversacional de 2,52 mil millones de parametros y que Xylolabs publica cuantizaciones derivadas de la revision upstream `42433e90dad95123ab87729fd7011e7110629556`.

La innovacion tecnica destacable de esta publicacion es el proceso de cuantizacion: Xylolabs genera variantes etiquetadas como MIX (combinaciones de tipos de tensor ajustadas al tamano objetivo) y proporciona un fichero `imatrix.gguf` de 6.309.248 bytes como datos de calibracion. Ademas, publica una evaluacion de fidelidad frente al BF16 con KL y top-1 en tres splits (WikiText-2, chat y texto reservado) y un recuento de respuestas correctas con grading estricto y por palabra clave. Para cuantizaciones de 4,5 bits por peso o superiores, la puerta de calidad exige conservar todos los items correctos en BF16, un KL medio como maximo 1,5 veces el del Q4_K_M estandar y perder como maximo un item adicional frente al estandar; por debajo de 4,5 bits exige al menos un 80 % de retencion a partir de 3 bits y un 60 % por debajo de 3 bits.

## Capacidades

- Generacion de texto conversacional (el repositorio esta etiquetado como `conversational`).
- Razonamiento y respuesta a preguntas de formato chat, segun la evaluacion con split de chat incluida en la model card.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (el campo de idiomas del Hub aparece vacio).
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.
- Ejecucion local via llama.cpp con soporte de contexto configurable (el ejemplo usa 32.768 tokens) y descarga completa de capas a GPU (`-ngl 99`).

## Casos de uso

- Asistente conversacional local en portatil: con la cuantizacion MIX-Q4_K_M (1,56 GB) o IQ4_XS (1,43 GB) el modelo cabe en cualquier GPU de consumo con 4 GB de VRAM o incluso en CPU, permitiendo un chatbot privado sin conexion con un KL medio de 0,026 frente al BF16.
- Despliegue en dispositivos de memoria muy limitada: las variantes IQ2 e IQ1 (entre 692 MB y 970 MB) permiten ejecutar el modelo en Raspberry Pi, moviles o mini-PCs sin GPU, aceptando la perdida de fidelidad documentada (retencion minima del 60 % por debajo de 3 bits).
- Servicio de chat de bajo coste en produccion: con Q8_0 (2,68 GB) se obtiene un top-1 del 98,17 % en WikiText-2 y un KL medio de 0,0013, adecuado para endpoints donde la fidelidad al BF16 es critica y el presupuesto de VRAM es de 4-6 GB.
- Generacion aumentada por recuperacion (RAG) en entornos aislados: el ejemplo de la model card configura 32.768 tokens de contexto, suficiente para inyectar varios documentos en el prompt en un despliegue on-premise con llama.cpp.
- Evaluacion y benchmarking de cuantizaciones: el repositorio sirve como caso de estudio reproducible para comparar tecnicas de cuantizacion (Q_K frente a IQ y MIX) usando las metricas KL y top-1 publicadas.
- Integracion en pipelines de CI/CD para pruebas de regresion de modelos: al disponer de ficheros con tamano y bpw conocidos, se puede fijar una cuantizacion concreta (por ejemplo MIX-Q5_K_M, 5,7472 bpw, KL 0,0106) como referencia estable en tests automatizados.
- Prototipado de agentes conversacionales en estaciones de trabajo sin GPU dedicada: la variante Q4_0 (1,49 GB) o Q4_K_S (1,50 GB) permite iterar rapidamente en CPU con llama-cli antes de escalar a un modelo mayor.

## Benchmarks y rendimiento

Los datos publicados en la model card son metricas de fidelidad de cuantizacion frente al BF16 (KL y top-1), no benchmarks estandar de tareas (MMLU, HumanEval, GSM8K). Se reproducen a continuacion las filas disponibles:

| Cuantizacion | Bytes | bpw | KL medio | Wiki KL / top-1 | Chat KL / top-1 | Held KL / top-1 | Respuestas estrictas | Respuestas clave | Items BF16 conservados |
|---|---|---|---|---|---|---|---|---|---|
| BF16 | 5.039.005.120 | 16,0175 | 0,000000 | 0,000000 / 100,000 % | 0,000000 / 100,000 % | 0,000000 / 100,000 % | 4/6 | 4/6 | 4/4 |
| Q8_0 (stock) | 2.679.709.600 | 8,5180 | 0,001273 | 0,001249 / 98,172 % | 0,001076 / 98,596 % | 0,001495 / 97,833 % | 4/6 | 4/6 | 4/4 |
| MIX-Q6_K | 2.070.183.840 | 6,5805 | 0,004240 | 0,004035 / 96,304 % | 0,003635 / 97,399 % | 0,005050 / 96,520 % | 4/6 | 4/6 | 4/4 |
| MIX-Q5_K_M | 1.808.043.936 | 5,7472 | 0,010614 | 0,009797 / 94,691 % | 0,009135 / 95,820 % | 0,012910 / 94,490 % | 4/6 | 4/6 | 4/4 |
| MIX-Q5_K_S | 1.771.474.848 | 5,6310 | 0,012008 | 0,011068 / 94,309 % | 0,010713 / 95,635 % | 0,014242 / 94,147 % | 4/6 | 4/6 | 4/4 |
| MIX-Q4_K_M | 1.561.284.512 | 4,9629 | 0,026337 | 0,024889 / 92,147 % | 0,022850 / 93,560 % | 0,031273 / 91,382 % | 4/6 | 4/6 | 4/4 |
| MIX-IQ4_NL | 1.500.934.048 | 4,7710 | 0,032991 | 0,031665 / 91,142 % | 0,029291 / 92,580 % | 0,038018 / 90,392 % | 4/6 | 4/6 | 4/4 |

El resto de cuantizaciones (Q4_K_S, Q4_0, IQ4_XS, Q3_K_L, Q3_K_M, IQ3_M, IQ3_S, Q3_K_S, Q2_K) aparecen en la tabla de ficheros con su tamano, pero sus metricas de fidelidad no estan incluidas en la informacion proporcionada. Las variantes IQ3_XXS, IQ2_XS, IQ2_S, IQ1_M, IQ1_S, IQ2_XXS e IQ2_M figuran como "pending" con bpw declarados (3,379; 2,730; 2,915; 2,328; 2,199; 2,541; 3,083).

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,5 GB para BF16 (5,04 GB de pesos mas overhead de contexto y KV cache), unos 3 GB para Q8_0, 1,8-2,3 GB para Q5/Q6, 1,5-1,7 GB para Q4 y 0,7-1,0 GB para IQ2/IQ1.
- GPU recomendadas: cualquier GPU con 6 GB o mas de VRAM ejecuta BF16; una RTX 3060 de 12 GB o RTX 4090 de 24 GB sobran para todas las variantes. En el extremo bajo, una GTX 1650 de 4 GB o una iGPU con memoria compartida puede ejecutar Q4 y Q3.
- Cabe en GPU de consumo: si, desde GPUs de 4 GB para cuantizaciones Q4/IQ4 y desde 2 GB para IQ2/IQ1; el modelo tambien funciona integramente en CPU.
- Opciones de despliegue: llama.cpp (requiere build b12847 o superior, segun la model card), y por compatibilidad GGUF, Ollama, LM Studio, llama-cpp-python y servidores compatibles con la API de llama.cpp. vLLM y TGI no se mencionan en la informacion disponible para este formato.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Nota de ejecucion: la model card recomienda `llama-cli -m MiniCPM5-2B-MIX-Q4_K_M.gguf -c 32768 -ngl 99 --min-p 0`.

## Comparativa con modelos similares

No se dispone de datos comparativos con otros modelos en la informacion proporcionada. Como referencia estructural, el propio repositorio permite comparar internamente sus cuantizaciones (BF16, Q8_0, MIX-Q6_K, MIX-Q5_K_M, MIX-Q5_K_S, MIX-Q4_K_M, MIX-IQ4_NL) en terminos de tamano, bpw y KL medio, segun la tabla de benchmarks anterior. La comparacion con alternativas de la misma categoria (modelos conversacionales de ~2-3B en GGUF) queda como no disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; las metricas publicadas miden fidelidad de cuantizacion, no veracidad.
- Limitaciones de contexto o idioma: el campo de idiomas del Hub esta vacio y la model card no detalla cobertura linguistica. El contexto maximo no se declara; el ejemplo usa 32.768 tokens, pero no se confirma que sea el limite nativo.
- Restricciones de licencia: Apache 2.0, permite uso comercial con atribucion y sin restricciones copyleft; no obstante, el modelo base openbmb/MiniCPM5-2B debe verificarse por separado.
- Caveats para produccion: las cuantizaciones por debajo de 4,5 bits por peso estan marcadas como "for memory-limited use" y pierden fidelidad de forma apreciable; las variantes IQ2/IQ1 e IQ3_XXS estan en estado "pending" y sus metricas de calidad no estan publicadas. La evaluacion de fidelidad se basa en solo 6 items de respuesta estricta y 4 items BF16 conservados, una muestra muy pequena para extraer conclusiones robustas. Se requiere llama.cpp b12847 o superior. El tamano total del repositorio es de 34,2 GB, por lo que conviene descargar solo el fichero necesario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/MiniCPM5-2B-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- Revision upstream utilizada: https://huggingface.co/openbmb/MiniCPM5-2B/tree/42433e90dad95123ab87729fd7011e7110629556
- Repositorio de assets de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Articulos referenciados en los tags del Hub: arXiv:2506.07900 y arXiv:2602.09003 (no se dispone de URL directa en la informacion proporcionada)
