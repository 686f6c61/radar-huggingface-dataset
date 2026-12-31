# nexus-syntegra/Qwen4-35B-A3B-DoomQuant-GGUF

## Resumen

Qwen4-35B-A3B-DoomQuant-GGUF es una familia de cuantizaciones GGUF del modelo Qwen/Qwen4-35B-A3B, publicada por nexus-syntegra bajo licencia Apache 2.0. El modelo base es un modelo de arquitectura Mixture of Experts (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, orientado a tareas de conversacion y vision-lenguaje (pipeline image-text-to-text). La cuantizacion elimina la parte de vision, por lo que estos ficheros son solo de texto.

La propuesta de DoomQuant es priorizar la fidelidad al modelo original antes que el tamano: la variante DQ-Q4_K_M ocupa 32,95 GB frente a los 113,65 GB del original (un 71 % menos) y mantiene la misma prediccion del siguiente token en el 95,3 % de los casos, con 4,87 bits por parametro de media. Se ofrecen seis niveles de cuantizacion, desde DQ-IQ3_XXS (26,04 GB) hasta DQ-Q6_K (40,32 GB), todos con una ventana de contexto declarada de 1.048.576 tokens.

Es relevante ahora porque permite ejecutar un modelo MoE de 35B en hardware de consumo: DQ-Q4_K_M necesita 33,77 GB con 8K de contexto (22,25 GB en GPU de 24 GB mas 11,52 GB en RAM del sistema), con 175 tokens/s en un RTX 5090 en un chat y 601 tokens/s agregados con 32 chats concurrentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), derivada de Qwen/Qwen4-35B-A3B |
| Parametros totales | 55.518.065.792 (metadatos del Hub) / 35B segun denominacion del modelo base |
| Parametros activos | no disponible (denominacion A3B sugiere ~3B activos) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | GGUF: DQ-IQ3_XXS, DQ-Q3_K_M, DQ-IQ4_XS, DQ-Q4_K_M, DQ-Q5_K_M, DQ-Q6_K |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del Qwen/Qwen4-35B-A3B, un modelo MoE con 35B parametros totales y unos 3B activos por token, segun la nomenclatura del nombre. La model card de la cuantizacion no aporta detalles sobre el entrenamiento del modelo base: no se indica numero de tokens de entrenamiento, composicion del dataset, ni si hubo RLHF o DPO. Tampoco se documenta ninguna innovacion de atencion o decodificacion del modelo original.

Lo que si documenta la model card es el proceso de cuantizacion: cada variante se calibra y ajusta especificamente para el modelo y para el motor de inferencia, y se evalua sobre 148.689 tokens de texto no visto comparandola contra ficheros GGUF publicados de terceros. DoomQuant define una metrica propia llamada "drift" (0 = copia perfecta del modelo original, valores menores son mejores). Para el modelo base se indica media de 4,87 bits por parametro en DQ-Q4_K_M, frente a 16 bits del original. La parte de vision del modelo original no esta incluida en el repositorio.

## Capacidades

- Generacion de texto y conversacion (tag conversational).
- Razonamiento y respuestas multi-turno dentro de una ventana de 1.048.576 tokens.
- Soporte de tool calling / function calling: no disponible (no se menciona en la informacion).
- Soporte de agentes y razonamiento multi-paso: no disponible (no se menciona).
- Multilingue: no disponible (idiomas no disponibles en los metadatos).
- Vision (image-text-to-text): el modelo base la soporta, pero el repositorio GGUF es solo texto ("The original model also reads images; the part that does is not in this repo").
- Endpoints compatibles: tag endpoints_compatible.

## Casos de uso

- Inferencia local en estaciones de trabajo con GPU de 24 GB: cargando DQ-Q4_K_M (22,25 GB en GPU con 8K de contexto y 11,52 GB en RAM del sistema) se puede ejecutar un modelo de 35B con llama.cpp, Ollama o LM Studio sin servidor dedicado.
- Atencion al cliente automatizada: el modelo admite conversaciones multi-turno con hasta 1.048.576 tokens de contexto, lo que permite mantener historial extenso y documentos de referencia en la misma ventana sin recuperacion externa.
- Generacion de codigo asistida en IDE local: la cuantizacion conserva el 95,3 % de coincidencia con la prediccion del siguiente token del original en DQ-Q4_K_M, con 175 tokens/s en RTX 5090, suficiente para autocompletado interactivo.
- Procesamiento de documentos largos: resumen, extraccion y preguntas sobre libros, expedientes o logs extensos aprovechando la ventana de un millon de tokens.
- Servidores de inferencia con concurrencia: el rendimiento agregado de 601 tokens/s con 32 chats simultaneos en RTX 5090 permite desplegar un servicio interno de chat con varias sesiones activas.
- Entornos sin GPU: la model card indica que los ficheros corren en equipos con grafica NVIDIA, AMD, Intel, Mac o sin grafica, lo que habilita uso en portatiles o servidores solo-CPU con las variantes mas pequenas (DQ-IQ3_XXS, 26,04 GB de descarga).
- Prototipado de agentes conversacionales: la API compatible con OpenAI de llama-server facilita integrar el modelo en pipelines existentes via HTTP.
- Evaluacion comparativa de cuantizaciones: usar las metricas de drift y palabras cambiadas publicadas para elegir el nivel de cuantizacion segun el presupuesto de memoria disponible.

## Benchmarks y rendimiento

| Metrica | DQ-IQ3_XXS | DQ-Q3_K_M | DQ-IQ4_XS | DQ-Q4_K_M | DQ-Q5_K_M | DQ-Q6_K | Original |
|---|---|---|---|---|---|---|---|
| Descarga | 26,04 GB | 28,51 GB | 30,71 GB | 32,95 GB | 36,52 GB | 40,32 GB | 113,65 GB |
| Memoria con contexto 8K | 26,86 GB | 29,33 GB | 31,53 GB | 33,77 GB | 37,33 GB | 41,13 GB | no medido |
| Palabras cambiadas (de 100) | 7,4 | 5,9 | 5,1 | 4,7 | 4,1 | 3,9 | 0 |
| Drift | 83,6 | 54,1 | 37,9 | 33,9 | 25,6 | 22,6 | 0 |
| Generacion, 1 chat (tokens/s) | 181 | 177 | 180 | 175 | 175 | 126 | no medido |
| Bits por parametro (media) | no disponible | no disponible | no disponible | 4,87 | no disponible | no disponible | 16 |

Adicional para DQ-Q4_K_M: memoria con contexto de 32K de 34,42 GB; 601 tokens/s agregados con 32 chats concurrentes; 0.90 GB de memoria la cifra 22,25 GB en GPU se deduce del texto "needs 22.25 GB with 8K of context" (22,25 GB + 11,52 GB en memoria del sistema). Comparacion con 4 ficheros GGUF publicados de terceros: el modelo de DoomQuant fue mas cercano al original 0 veces, igual 1 vez y peor 3 veces. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada (contexto 8K, segun model card): DQ-IQ3_XXS 26,86 GB; DQ-Q3_K_M 29,33 GB; DQ-IQ4_XS 31,53 GB; DQ-Q4_K_M 33,77 GB; DQ-Q5_K_M 37,33 GB; DQ-Q6_K 41,13 GB. Con contexto 32K, DQ-Q4_K_M sube a 34,42 GB.
- GPU recomendadas: RTX 5090 (las cifras de velocidad se midieron en una); para DQ-Q6_K hace falta una tarjeta con mas de 41 GB y parte se ejecuto en RAM del sistema en la prueba, con caida a 126 tokens/s.
- Cabe en GPU de consumo: DQ-Q4_K_M requiere 22,25 GB en GPU mas 11,52 GB en RAM del sistema, por lo que entra en una GPU de 24 GB.
- Opciones de despliegue: llama.cpp (probado con build b13435), Ollama, LM Studio y cualquier aplicacion compatible con GGUF. Comando: `llama-server -hf nexus-syntegra/Qwen4-35B-A3B-DoomQuant-GGUF:DQ-Q4_K_M`.
- Rendimiento (RTX 5090): 175 tokens/s en un chat; 601 tokens/s agregados con 32 chats concurrentes; las otras variantes van de 177 a 181 tokens/s, salvo DQ-Q6_K (126 tokens/s por desbordamiento a memoria del sistema).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Fidelidad al original (drift) | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-DoomQuant DQ-Q4_K_M | 35B totales / ~3B activos | 1.048.576 | 33,9 (95,3 % de coincidencia) | Apache 2.0 | GGUF |
| Qwen4-35B-A3B original | 35B totales / ~3B activos | 1.048.576 | 0 (referencia) | Apache 2.0 | safetensors |
| 4 GGUF publicados de terceros (no identificados) | no disponible | no disponible | mejor en 0 casos, similar en 1, peor en 3 | no disponible | GGUF |

No se dispone de datos sobre modelos comparables de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- La parte de vision del modelo base no esta incluida: el repositorio es solo de texto, pese a que el pipeline declarado en el Hub sea image-text-to-text.
- Riesgo de alucinacion inherente al modelo base; la cuantizacion introduce ademas hasta 7,4 palabras cambiadas por cada 100 en la variante DQ-IQ3_XXS, con un drift de 83,6 frente a 33,9 en DQ-Q4_K_M.
- La metrica de drift es propia del autor y no se corresponde con benchmarks estandar (MMLU, HumanEval); no caer en compararla directamente.
- En la comparacion contra 4 GGUF publicados el modelo resulto igual o peor que ellos en 4 de 5 emparejamientos (mejor en 0, similar en 1, peor en 3).
- La model card advierte de que una version antigua de llama.cpp puede no reconocer el modelo; se recomienda build b13435 o posterior.
- Con DQ-Q6_K en una GPU de 24 GB parte del modelo se ejecuta en memoria del sistema y la velocidad cae a 126 tokens/s.
- No hay informacion sobre idiomas soportados ni sobre sesgos; al ser cuantizacion de Qwen, conviene validar el comportamiento en castellano antes de usar en produccion.
- Licencia Apache 2.0: permite uso comercial y modificaciones con atribucion y manteniendo el aviso de licencia; verificar el cumplimiento de la licencia del modelo base.
- Las cifras de tamano del archivo descargado pueden diferir de los pesos solos: en la comparativa de terceros no se incluyeron la tabla de n-gramas ni el draft head.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nexus-syntegra/Qwen4-35B-A3B-DoomQuant-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Proyecto llama.cpp: https://github.com/ggml-org/llama.cpp
