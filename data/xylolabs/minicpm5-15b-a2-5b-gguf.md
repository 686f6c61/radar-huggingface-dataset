# Xylolabs/MiniCPM5-15B-A2.5B-GGUF

## Resumen

MiniCPM5-15B-A2.5B-GGUF es la cuantizacion en formato GGUF del modelo MiniCPM5-15B-A2.5B desarrollado por OpenBMB, publicada por Xylolabs para su uso con llama.cpp. Se trata de un modelo de lenguaje de tipo Mixture-of-Experts (MoE) con 15.002.556.640 parametros totales y aproximadamente 2.500 millones de parametros activos por token, disenado para generacion de texto conversacional. La denominacion "A2.5B" del nombre hace referencia a esos parametros activos, lo que permite un coste computacional por token mucho menor que un modelo denso del mismo tamano total.

El modelo base es instruction-tuned y esta pensado para tareas de conversacion y generacion de texto. Esta publicacion concreta no aporta pesos nuevos, sino un conjunto de conversiones a GGUF con distintos niveles de cuantizacion (desde BF16 hasta IQ1_M), acompanadas de una tabla de evaluacion de precision frente al BF16 de referencia. Es relevante para desarrolladores que quieran ejecutar el modelo en local o en entornos con recursos limitados, ya que la variante mas pequena ocupa 3,941 GB y la mayoria de cuantizaciones intermedias caben en GPU de consumo.

La licencia es Apache 2.0, lo que facilita su uso comercial. La informacion disponible sobre arquitectura interna, datos de entrenamiento y benchmarks del modelo base es limitada en esta ficha; los datos tecnicos concretos que se presentan a continuacion provienen del repositorio de cuantizacion y de los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer; detalles internos no disponibles |
| Parametros totales | 15.002.556.640 |
| Parametros activos | ~2.5B (indicado por el sufijo A2.5B del nombre) |
| Longitud de contexto | no disponible (el ejemplo de ejecucion usa -c 32768) |
| Tipos de cuantizacion | BF16, Q8_0, MIX-Q6_K, MIX-Q5_K_M, MIX-Q5_K_S, MIX-Q4_K_M, MIX-Q4_K_S, MIX-IQ4_XS, MIX-IQ4_NL, MIX-Q3_K_L, MIX-Q3_K_M, MIX-Q3_K_S, MIX-IQ3_M, MIX-IQ3_S, MIX-IQ3_XS, MIX-IQ3_XXS, MIX-IQ2_M, MIX-IQ2_S, MIX-IQ2_XS, MIX-IQ2_XXS, MIX-IQ1_M |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp, requiere b12847 o superior) |

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts con 15.002.556.640 parametros totales y alrededor de 2.500 millones de parametros activos por token, segun indica el nombre. No se dispone en la informacion proporcionada de detalles sobre el numero de expertos, la estrategia de enrutamiento, el numero de capas, la dimension oculta ni el mecanismo de atencion empleado. Tampoco se documentan el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; el modelo se describe como instruction-tuned, lo que implica al menos una fase de ajuste supervisado sobre el modelo base.

La aportacion concreta de esta publicacion es la cuantizacion. Xylolabs emplea un esquema de cuantizacion mixta (prefijo MIX-) que combina distintos tipos de cuantizacion dentro del mismo modelo, presumiblemente asignando mayor precision a las capas mas sensibles y menor a las mas robustas. El repositorio incluye un fichero `imatrix.gguf` (163,73 MB) que actua como matriz de importancia para las cuantizaciones de tipo IQ. La model card proporciona una tabla de evaluacion de precision frente al BF16 de referencia, con metricas de divergencia KL y tasa de acierto top-1 sobre WikiText-2, un conjunto de chat y un conjunto held-out, ademas de una comprobacion de respuestas (answer check).

## Capacidades

- Generacion de texto conversacional: el modelo esta etiquetado como `text-generation` y `conversational`, orientado a dialogos multi-turno.
- Razonamiento y generacion de texto general: capacidades propias de un modelo instruction-tuned, sin detalles adicionales en la informacion disponible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; los idiomas soportados no estan documentados.
- Capacidades especiales (thinking mode, vision, audio): no disponible en la informacion proporcionada.
- Ejecucion local eficiente: al ser un MoE con ~2.5B parametros activos, el coste por token es reducido en comparacion con un modelo denso de 15B, lo que facilita su despliegue en hardware modesto.

## Casos de uso

- Asistente conversacional local: el modelo puede gestionar dialogos multi-turno en local mediante llama.cpp, con la ventana de contexto configurable en el momento de la ejecucion (el ejemplo oficial usa 32768 tokens). Es adecuado para prototipos y entornos sin conexion.
- Despliegue en estaciones de trabajo con GPU de consumo: las cuantizaciones Q4_K_M (9,617 GB) o IQ4_XS (8,752 GB) caben en GPUs de 12-16 GB de VRAM, permitiendo inferencia local con perdida de precision moderada segun la tabla de evaluacion.
- Entornos con memoria muy limitada: las variantes IQ2_XXS (4,444 GB) e IQ1_M (3,941 GB) permiten ejecutar el modelo en equipos con poca VRAM o incluso en CPU, a costa de una degradacion notable de la calidad (top-1 del 70,294% y 63,069% respectivamente en WikiText-2).
- Generacion de texto por lotes en servidores modestos: al tener ~2.5B parametros activos, el throughput por token es menor que el de un denso de 15B, lo que lo hace util para tareas de generacion masiva donde el coste por token importa.
- Evaluacion y comparacion de cuantizaciones: la tabla de precision incluida permite elegir el nivel de cuantizacion segun el compromiso entre tamano y calidad, util para investigadores que estudien el impacto de la cuantizacion en modelos MoE.
- Integracion en pipelines de llama.cpp: el modelo se puede incorporar en aplicaciones basadas en llama.cpp (CLI, servidor, bindings de Python) para tareas de generacion de texto en produccion con licencia Apache 2.0.
- Fine-tuning posterior sobre la version BF16: la variante BF16 (30,028 GB) sirve como punto de partida para ajuste fino o para servir como referencia de calidad en evaluaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card unicamente incluye una tabla de evaluacion de la precision de cada cuantizacion frente al BF16 de referencia, que se reproduce a continuacion de forma resumida:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | 15,972 GB | 0,007007 | 95,971% | 0,006021 | 96,777% | 0,007679 | 95,221% | 6/6 |
| MIX-Q6_K | 12,680 GB | 0,008048 | 95,892% | 0,006247 | 96,630% | 0,008928 | 94,902% | 6/6 |
| MIX-Q5_K_M | 11,344 GB | 0,010731 | 95,343% | 0,007603 | 96,287% | 0,011200 | 94,105% | 6/6 |
| MIX-Q4_K_M | 9,617 GB | 0,021845 | 93,029% | 0,013910 | 94,816% | 0,021136 | 92,623% | 6/6 |
| MIX-Q4_K_S | 9,177 GB | 0,026359 | 92,608% | 0,018090 | 94,142% | 0,028794 | 91,311% | 4/6 |
| MIX-Q3_K_L | 7,500 GB | 0,072477 | 87,902% | 0,044586 | 90,515% | 0,069455 | 87,047% | 6/6 |
| MIX-IQ2_M | 5,579 GB | 0,216634 | 79,696% | 0,138380 | 83,713% | 0,224433 | 77,451% | 5/6 |
| MIX-IQ1_M | 3,941 GB | 0,805248 | 63,069% | 0,667559 | 66,973% | 0,873925 | 57,034% | 3/6 |

Estos datos miden la fidelidad de la cuantizacion respecto al BF16, no la calidad absoluta del modelo frente a otros modelos. No se dispone de resultados de benchmarks comparativos con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 3,9 GB (IQ1_M) y 30 GB (BF16), segun la cuantizacion elegida. Para Q4_K_M se necesitan aproximadamente 9,6 GB de pesos mas el espacio de contexto y cache KV.
- GPU recomendadas: para BF16, GPU de 40-48 GB (A100 40GB, A6000). Para Q8_0, GPU de 24 GB (RTX 4090, A10G). Para Q5_K_M o Q4_K_M, GPU de 12-16 GB (RTX 4070 Ti, RTX 4080, RTX 4090, L4).
- Cabe en GPU de consumo: si, en todas las cuantizaciones desde Q5_K_M hacia abajo. Las variantes IQ2 e IQ1 caben en GPUs de 6-8 GB o incluso en CPU con memoria RAM suficiente.
- Opciones de despliegue: llama.cpp (requiere b12847 o superior), llama-cli, llama-server y bindings de llama.cpp. No se documentan otras opciones (vLLM, TGI, Ollama) en la informacion disponible.
- Latencia y throughput estimados: no disponibles. Al ser un MoE con ~2.5B parametros activos, el coste por token es menor que el de un denso de 15B, pero no se aportan cifras concretas.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. El modelo base es MiniCPM5-15B-A2.5B de OpenBMB, y esta publicacion es una cuantizacion GGUF del mismo. Como referencia, se puede comparar con el propio modelo base en BF16:

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B (base) | 15.002.556.640 | ~2.5B | no disponible | Apache 2.0 | safetensors |
| MiniCPM5-15B-A2.5B-GGUF (esta ficha) | 15.002.556.640 | ~2.5B | no disponible | Apache 2.0 | GGUF |
| Alternativas de otros fabricantes | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La informacion sobre el modelo base es escasa: no se documentan datos de entrenamiento, composicion del dataset, sesgos conocidos ni resultados de benchmarks estandar.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no se han publicado evaluaciones especificas de fidelidad factual en la informacion disponible.
- Idiomas soportados no documentados: no se puede garantizar un rendimiento adecuado fuera del idioma o idiomas de entrenamiento, que no se especifican.
- Longitud de contexto no documentada: aunque el ejemplo de ejecucion usa 32768 tokens, no se confirma que esa sea la ventana nativa del modelo ni su comportamiento en contextos largos.
- Degradacion por cuantizacion: las variantes agresivas (IQ2 e IQ1) muestran una perdida de calidad considerable (top-1 del 63-70% en WikiText-2 frente al BF16), por lo que no son recomendables para tareas que requieran precision.
- Compatibilidad: requiere llama.cpp b12847 o superior; versiones anteriores pueden no cargar correctamente el modelo.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar los terminos del modelo base en el repositorio de OpenBMB por si hubiera condiciones adicionales.
- El repositorio tiene un tamano de 191,3 GB, lo que implica una descarga considerable si se quieren todas las cuantizaciones; se recomienda descargar solo el fichero necesario.

## Enlaces

- Repositorio Hugging Face de esta cuantizacion: https://huggingface.co/Xylolabs/MiniCPM5-15B-A2.5B-GGUF
- Modelo base en Hugging Face: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp/tree/b12847
- Repositorio de Xylolabs (herramientas de cuantizacion): https://github.com/XylolabsInc/tensix-bfp-gptq
- Paper referenciado en los tags (arXiv:2506.07900): https://arxiv.org/abs/2506.07900
- Paper referenciado en los tags (arXiv:2602.09003): https://arxiv.org/abs/2602.09003
