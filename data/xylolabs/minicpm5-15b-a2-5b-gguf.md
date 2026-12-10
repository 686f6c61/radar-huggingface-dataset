# Xylolabs/MiniCPM5-15B-A2.5B-GGUF

## Resumen

MiniCPM5-15B-A2.5B es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por OpenBMB, con 15.000 millones de parametros totales y aproximadamente 2.500 millones de parametros activos por token. La version aqui descrita es una cuantizacion en formato GGUF publicada por Xylolabs, pensada para su ejecucion con llama.cpp en hardware de consumo y servidores sin GPU de gama alta. El modelo base es de tipo instruction-tuned, lo que lo orienta a tareas conversacionales y de generacion de texto guiada por instrucciones.

La relevancia de esta ficha radica en que la cuantizacion GGUF permite desplegar un MoE de 15B en equipos con entre 4 y 16 GB de VRAM efectiva, segun el nivel de compresion elegido. Xylolabs publica una matriz completa de cuantizaciones que va desde BF16 (30 GB) hasta IQ1_M (3,9 GB), con metricas de divergencia (KL) frente al modelo BF16, lo que facilita elegir el compromiso entre calidad y memoria.

No se dispone de informacion publica sobre la longitud de contexto, los idiomas soportados ni los datos de entrenamiento del modelo base en la informacion proporcionada; estos datos se marcan como no disponibles a lo largo de la ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), transformer (detalle no disponible) |
| Parametros totales | 15.002.556.640 (15B) |
| Parametros activos | Aproximadamente 2.500 millones (2,5B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, Q8_0, MIX-Q6_K, MIX-Q5_K_M, MIX-Q5_K_S, MIX-Q4_K_M, MIX-Q4_K_S, MIX-IQ4_XS, MIX-IQ4_NL, MIX-Q3_K_L, MIX-Q3_K_M, MIX-Q3_K_S, MIX-IQ3_M, MIX-IQ3_S, MIX-IQ3_XS, MIX-IQ3_XXS, MIX-IQ2_M, MIX-IQ2_S, MIX-IQ2_XS, MIX-IQ2_XXS, MIX-IQ1_M, IQ1_S, Q2_K |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp b12847 o superior) |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura de mezcla de expertos: 15.000 millones de parametros totales de los que se activan aproximadamente 2.500 millones por token. Este diseno reduce el coste computacional por token frente a un modelo denso del mismo tamano, manteniendo una capacidad de representacion cercana a la de un 15B denso. La model card de la cuantizacion no detalla el numero de expertos, la estrategia de enrutamiento ni la composicion del dataset de entrenamiento.

La informacion disponible no especifica el volumen de tokens de entrenamiento, la presencia de RLHF o DPO, ni innovaciones tecnicas concretas como decodificacion especulativa o atencion lineal. La model card menciona dos referencias arXiv (2506.07900 y 2602.09003) asociadas al modelo, pero no se incluye su contenido en la informacion proporcionada. La cuantizacion de Xylolabs emplea una estrategia denominada MIX, que combina distintos tipos de cuantizacion por capas o tensores para optimizar el tamano sin degradar en exceso la calidad, y publica una matriz de imatrix para las variantes IQ.

## Capacidades

- Generacion de texto conversacional y guiada por instrucciones (el modelo base es instruction-tuned).
- Razonamiento multi-turno y mantenimiento de contexto en conversaciones (longitud de contexto no disponible).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling o function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no disponibles en la informacion proporcionada.
- Ejecucion local mediante llama.cpp con soporte de cuantizaciones de 1 a 8 bits.

## Casos de uso

- Asistente conversacional local en estaciones de trabajo: con la cuantizacion MIX-Q4_K_M (9,6 GB) el modelo cabe en una GPU de consumo con 12 GB de VRAM y permite mantener conversaciones multi-turno sin enviar datos a la nube, lo que resulta adecuado para entornos con requisitos de privacidad.
- Prototipado rapido de aplicaciones de texto: la variante IQ2_M (5,6 GB) permite ejecutar el modelo en portatiles con GPU de 6-8 GB para pruebas de concepto y evaluacion de prompts antes de escalar a hardware mayor.
- Generacion de texto en lote sobre CPU: las variantes IQ1_M (3,9 GB) e IQ2_XXS (4,4 GB) posibilitan inferencia en servidores sin GPU, utiles para tareas de clasificacion, resumen o extraccion de informacion donde la latencia no es critica.
- Despliegue en entornos con memoria limitada: la matriz de cuantizaciones de Xylolabs incluye metricas de divergencia KL que permiten seleccionar la variante mas comprimida que mantenga una calidad aceptable para el caso de uso concreto.
- Integracion en pipelines de llama.cpp: el formato GGUF y la compatibilidad con llama-cli y llama-server facilitan su inclusion en herramientas existentes del ecosistema (Ollama, LM Studio, etc.) sin conversion adicional.
- Evaluacion comparativa de cuantizaciones: la tabla de precision publicada (KL y top-1 frente a BF16) sirve como referencia para decidir el nivel de compresion en funcion del presupuesto de memoria y la tolerancia a la perdida de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card unicamente incluye metricas de fidelidad de la cuantizacion frente al BF16:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | 15,972 GB | 0,007007 | 95,971% | 0,006021 | 96,777% | 0,007679 | 95,221% | 6/6 |
| MIX-Q6_K | 12,680 GB | 0,008048 | 95,892% | 0,006247 | 96,630% | 0,008928 | 94,902% | 6/6 |
| MIX-Q5_K_M | 11,344 GB | 0,010731 | 95,343% | 0,007603 | 96,287% | 0,011200 | 94,105% | 6/6 |
| MIX-Q4_K_M | 9,617 GB | 0,021845 | 93,029% | 0,013910 | 94,816% | 0,021136 | 92,623% | 6/6 |
| MIX-IQ4_XS | 8,752 GB | 0,029879 | 92,059% | 0,020034 | 93,909% | 0,032484 | 91,042% | 5/6 |
| MIX-Q3_K_L | 7,500 GB | 0,072477 | 87,902% | 0,044586 | 90,515% | 0,069455 | 87,047% | 6/6 |
| MIX-IQ2_M | 5,579 GB | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| MIX-IQ1_M | 3,941 GB | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

Las cuantizaciones por debajo de 4,5 bits por peso (IQ1_S, Q2_K) se marcan en la model card como "pending" y orientadas a uso con memoria muy limitada.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 3,9 GB (IQ1_M) y 30 GB (BF16), pasando por 9,6 GB (MIX-Q4_K_M) y 12,7 GB (MIX-Q6_K).
- GPU recomendadas: RTX 4090 (24 GB) para BF16 y Q8_0; RTX 4080/4070 Ti (16 GB) para Q6_K y Q5_K_M; RTX 4060 Ti (16 GB) o RTX 3060 (12 GB) para Q4_K_M; GPU de 8 GB para IQ4_XS e inferiores.
- Cabe en GPU de consumo: si, desde la variante MIX-Q4_K_M (9,6 GB) en adelante en GPUs de 12 GB, y desde IQ3_M (7,3 GB) en GPUs de 8 GB.
- Opciones de despliegue: llama.cpp (b12847 o superior), llama-cli, llama-server; compatible con el ecosistema GGUF (Ollama, LM Studio y similares, aunque no se confirma explicitamente en la model card).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base ni de modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. A modo orientativo, se puede comparar con otras alternativas MoE de tamano similar en el ecosistema abierto:

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B (este) | 15B | ~2,5B | no disponible | Apache 2.0 | GGUF |
| Alternativas MoE de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han identificado en la informacion proporcionada modelos comparables concretos con datos verificables.

## Limitaciones y advertencias

- No se dispone de informacion sobre sesgos conocidos del modelo base; se recomienda evaluar el comportamiento en dominios sensibles antes de un despliegue en produccion.
- Riesgo de alucinacion inherente a los modelos de lenguaje generativos; no se han publicado evaluaciones de factualidad en la informacion disponible.
- La longitud de contexto no esta documentada, lo que impide garantizar el comportamiento en conversaciones o documentos largos.
- Los idiomas soportados no estan documentados; el rendimiento en castellano no puede confirmarse a partir de la informacion disponible.
- Las cuantizaciones por debajo de 4 bits (IQ3, IQ2, IQ1) muestran una degradacion notable de la fidelidad (KL superior a 0,07 en Q3_K_L y sin datos para IQ2/IQ1); no se recomiendan para tareas que requieran precision.
- Las variantes IQ1_S y Q2_K se marcan como "pending" en la model card y estan pensadas exclusivamente para entornos con memoria muy limitada.
- La licencia Apache 2.0 permite uso comercial, pero las condiciones del modelo base deben verificarse en su repositorio original.
- Requiere llama.cpp b12847 o superior; versiones anteriores pueden no cargar correctamente los tensores MIX.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/MiniCPM5-15B-A2.5B-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Licencia: https://huggingface.co/Xylolabs/MiniCPM5-15B-A2.5B-GGUF/blob/main/LICENSE
- Codigo llama.cpp (rama b12847): https://github.com/ggml-org/llama.cpp/tree/b12847
- Repositorio Xylolabs tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Paper arXiv 2506.07900: https://arxiv.org/abs/2506.07900
- Paper arXiv 2602.09003: https://arxiv.org/abs/2602.09003
