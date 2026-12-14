# Xylolabs/MiniCPM5-15B-A2.5B-GGUF

## Resumen

MiniCPM5-15B-A2.5B es un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por OpenBMB, con 15.000 millones de parametros totales y aproximadamente 2.500 millones de parametros activos por token. Esta ficha describe la version cuantizada a formato GGUF publicada por Xylolabs bajo el identificador `Xylolabs/MiniCPM5-15B-A2.5B-GGUF`, pensada para su ejecucion con llama.cpp en hardware de consumo y servidores sin GPU de gama alta.

El modelo base esta afinado para instrucciones y conversacion (instruction-tuned), y esta cuantizacion preserva ese comportamiento en una amplia gama de niveles de compresion, desde BF16 hasta IQ1_S. La relevancia de esta publicacion radica en que permite desplegar un MoE de 15B con solo 2,5B de parametros activos en equipos con 8-16 GB de VRAM o incluso en CPU, manteniendo una fidelidad alta frente al modelo original segun las metricas de divergencia KL publicadas por el autor de la cuantizacion.

La licencia Apache 2.0 facilita el uso comercial y la integracion en productos, y el formato GGUF lo hace compatible con el ecosistema llama.cpp, Ollama y otros motores que consumen este formato. La informacion publica disponible sobre el modelo base (contexto, idiomas, datos de entrenamiento) es limitada en la model card de esta cuantizacion, por lo que varios campos se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer; detalles completos del modelo base no disponibles en la informacion proporcionada |
| Parametros totales | 15.002.556.640 (aproximadamente 15B) |
| Parametros activos | aproximadamente 2.5B (segun el nombre del modelo) |
| Longitud de contexto | no disponible en la informacion proporcionada; el ejemplo de ejecucion usa `-c 32768` |
| Tipos de cuantizacion | BF16, Q8_0, MIX-Q6_K, MIX-Q5_K_M, MIX-Q5_K_S, MIX-Q4_K_M, MIX-Q4_K_S, MIX-IQ4_XS, MIX-IQ4_NL, MIX-Q3_K_L, MIX-Q3_K_M, MIX-Q3_K_S, MIX-IQ3_M, MIX-IQ3_S, MIX-IQ3_XS, MIX-IQ3_XXS, MIX-IQ2_M, MIX-IQ2_S, MIX-IQ2_XS, MIX-IQ2_XXS, MIX-IQ1_M, IQ1_S, Q2_K |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un Mixture of Experts con 15B de parametros totales y aproximadamente 2,5B activos por token, lo que reduce el coste computacional de inferencia respecto a un modelo denso del mismo tamano. La model card de esta cuantizacion no detalla la composicion del dataset de entrenamiento, el numero de tokens vistos, ni si se aplicaron tecnicas de RLHF o DPO; esa informacion corresponderia a la model card del modelo base `openbmb/MiniCPM5-15B-A2.5B`, no incluida en la informacion proporcionada.

La aportacion tecnica de esta publicacion es el proceso de cuantizacion de Xylolabs, que emplea una matriz de importancia (`imatrix.gguf`, 163,73 MB) para guiar las cuantizaciones de tipo MIX e IQ. El autor publica metricas de divergencia KL y de coincidencia top-1 frente al GGUF BF16 en tres conjuntos (WikiText-2, chat y held-out), lo que permite elegir el nivel de compresion con conocimiento del coste en calidad. El modelo requiere llama.cpp b12847 o superior.

## Capacidades

- Generacion de texto conversacional: pesos instruction-tuned orientados a dialogo multi-turno.
- Razonamiento y generacion de codigo: capacidades propias del modelo base, no documentadas en detalle en esta model card.
- Soporte de tool calling / function calling: no confirmado en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion proporcionada.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.
- Despliegue local eficiente: el caracter MoE con 2,5B activos permite inferencia rapida incluso en CPU.

## Casos de uso

- Asistente conversacional autoalojado: con la cuantizacion MIX-Q4_K_M (9,6 GB) el modelo cabe en una GPU de consumo de 12 GB y permite desplegar un chatbot privado sin dependencia de APIs externas, manteniendo una fidelidad del 94,8 % top-1 en chat frente al BF16.
- Generacion de codigo en entornos con recursos limitados: la variante MIX-Q5_K_M (11,3 GB) ofrece un equilibrio entre calidad y memoria para integrarse en asistentes de IDE o pipelines de revision de codigo en estaciones de trabajo con una sola GPU.
- Procesamiento por lotes en CPU: las cuantizaciones IQ2 e IQ3 (4,4-7,5 GB) permiten ejecutar tareas de clasificacion, resumen o extraccion sobre grandes volumenes de texto en servidores sin GPU, aceptando una perdida de calidad medible (KL de 0,12-0,47 en WikiText-2).
- Prototipado rapido de aplicaciones LLM: el formato GGUF y la compatibilidad con llama.cpp y Ollama facilitan probar el modelo en portatiles antes de decidir un despliegue mayor, gracias a los tamanos de 3,2-9,6 GB.
- Educacion e investigacion: sirve como banco de pruebas para estudiar el impacto de la cuantizacion en un MoE, ya que el autor publica metricas KL y top-1 por nivel de compresion.
- Despliegue en el borde (edge): la variante IQ1_S (3,2 GB) permite ejecutar el modelo en dispositivos con 4-6 GB de memoria, adecuada para demos y entornos con restricciones severas de RAM.
- Servicio de inferencia con throughput alto: al activar solo 2,5B de parametros por token, el modelo puede atender peticiones concurrentes con menor coste de computo que un denso de 15B en un servidor con llama.cpp.

## Benchmarks y rendimiento

La model card no incluye resultados de benchmarks estandar (MMLU, HumanEval, GSM8K). Publica, en cambio, metricas de fidelidad de la cuantizacion frente al BF16:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | 15,972 GB | 0,007007 | 95,971 % | 0,006021 | 96,777 % | 0,007679 | 95,221 % | 6/6 |
| MIX-Q6_K | 12,680 GB | 0,008048 | 95,892 % | 0,006247 | 96,630 % | 0,008928 | 94,902 % | 6/6 |
| MIX-Q5_K_M | 11,344 GB | 0,010731 | 95,343 % | 0,007603 | 96,287 % | 0,011200 | 94,105 % | 6/6 |
| MIX-Q4_K_M | 9,617 GB | 0,021845 | 93,029 % | 0,013910 | 94,816 % | 0,021136 | 92,623 % | 6/6 |
| MIX-Q3_K_L | 7,500 GB | 0,072477 | 87,902 % | 0,044586 | 90,515 % | 0,069455 | 87,047 % | 6/6 |
| MIX-IQ2_M | 5,579 GB | 0,216634 | 79,696 % | 0,138380 | 83,713 % | 0,224433 | 77,451 % | 5/6 |
| IQ1_S | 3,181 GB | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente el tamano del archivo mas el contexto. Con Q4_K_M (9,6 GB) se necesitan unos 10-11 GB para 32K de contexto; con Q8_0 (16 GB), unos 17-18 GB; con IQ2_XXS (4,4 GB), unos 5-6 GB.
- GPU recomendadas: RTX 4090 (24 GB) para Q8_0 o Q6_K con contexto largo; RTX 4070 Ti / 4080 (12-16 GB) para Q4_K_M o Q5_K_M; RTX 3060 de 12 GB para Q4_K_S o IQ4_XS.
- GPU de consumo: si, cabe en tarjetas de 8 GB con cuantizaciones IQ3/IQ2, y en 12 GB con Q4.
- Despliegue: llama.cpp (b12847 o superior), Ollama y cualquier motor compatible con GGUF. vLLM y TGI no consumen GGUF de forma nativa.
- Latencia y throughput: no disponibles en la informacion proporcionada. El caracter MoE (2,5B activos) reduce el coste por token frente a un denso de 15B, pero no se publican cifras.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de benchmarks del modelo base en la informacion proporcionada, por lo que la comparacion se limita a parametros y licencia.

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B (esta ficha, GGUF) | 15B | 2,5B | no disponible | Apache 2.0 | GGUF |
| Modelo denso de 15B (referencia generica) | 15B | 15B | no disponible | variable | safetensors/GGUF |
| MoE de ~15B con ~2-3B activos (referencia generica) | 15B | 2-3B | no disponible | variable | variable |

No se identifican en la informacion proporcionada alternativas concretas con datos verificables para comparar rendimiento.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion proporcionada; el modelo base puede heredar sesgos de sus datos de entrenamiento.
- Riesgo de alucinacion: inherente a los modelos generativos; no se han publicado evaluaciones de factualidad.
- Perdida de calidad por cuantizacion: las variantes por debajo de Q4_K_M muestran caidas medibles (top-1 en WikiText-2 del 87,9 % en Q3_K_L y del 79,7 % en IQ2_M); las variantes IQ1_S e IQ2 no superan el 4,5 bits por peso y el autor las recomienda solo para entornos con memoria muy limitada.
- Contexto: la longitud de contexto nativa del modelo base no se especifica; el ejemplo de ejecucion usa 32.768 tokens, que debe confirmarse en la model card de OpenBMB.
- Idiomas: no se documenta la cobertura linguistica; no conviene asumir soporte de calidad en castellano sin evaluacion propia.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar la model card del modelo base por si anade condiciones adicionales.
- Produccion: la model card no documenta tool calling, agentes ni modo thinking; verificar estas capacidades antes de disenar flujos que dependan de ellas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/MiniCPM5-15B-A2.5B-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Repositorio de herramientas de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Paper referenciado (arXiv 2506.07900): https://arxiv.org/abs/2506.07900
- Paper referenciado (arXiv 2602.09003): https://arxiv.org/abs/2602.09003
