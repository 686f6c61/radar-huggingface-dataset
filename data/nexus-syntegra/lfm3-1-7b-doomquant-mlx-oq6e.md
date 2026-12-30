# nexus-syntegra/LFM3-1.7B-DoomQuant-MLX-oQ6e

## Resumen

LFM3 1.7B DoomQuant MLX oQ6e es una version cuantizada a 6 bits del modelo LiquidAI/LFM3-1.7B, publicada por nexus-syntegra mediante el metodo propio DoomQuant y empaquetada en formato MLX para su ejecucion en equipos Mac con chip Apple. El modelo base, desarrollado por LiquidAI, esta orientado a generacion de texto y conversacion en 16 idiomas y dispone de una ventana de contexto de 262.144 tokens.

El repositorio reduce el peso original de 3,46 GB a 1,40 GB (un 59 % menos), manteniendo una coincidencia del 97,5 % en la eleccion del siguiente token respecto al modelo original sobre 279.459 tokens de evaluacion ajenos al proceso de cuantizacion. Frente a la cuantizacion oficial de 6 bits del mismo tamano, DoomQuant declara una desviacion un 43 % menor (drift 3,73 frente al valor que no se detalla).

Resulta relevante para desarrolladores que necesitan ejecutar un modelo conversacional de 1,7B parametros en hardware Apple con memoria limitada, conservando el contexto nativo de 262.144 tokens y la licencia original lfm1.0. La carga es directa con mlx-lm, sin dependencias adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LiquidAI/LFM3-1.7B; pesos en formato MLX con custom_code) |
| Parametros totales | 1.728.801.536 (datos del modelo base) |
| Parametros activos | no disponible (no se indica que el modelo sea MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | 6 bits (formato oQ6e de DoomQuant; media de 6,50 bits por parametro) |
| Idiomas soportados | 16: en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl |
| Licencia | lfm1.0 (identificador de licencia: "other" en los metadatos) |
| Formato de pesos | safetensors (formato MLX, libreria mlx) |

Datos adicionales del repositorio: tamano de 1,40 GB, pipeline text-generation, libreria mlx, creado y actualizado el 30 de diciembre de 2026, 0 descargas y 1 like en el momento de la consulta.

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base LiquidAI/LFM3-1.7B ni su procedimiento de entrenamiento: no se especifica si emplea atencion estandar, atencion lineal, arquitectura hibrida u otra variante, ni el numero de tokens de entrenamiento, la composicion del dataset o el uso de RLHF o DPO. El repositorio unicamente declara que se trata de una cuantizacion del modelo original, con el campo custom_code y la libreria mlx, lo que implica una implementacion de inferencia especifica para MLX.

La innovacion tecnica documentada es el metodo de cuantizacion DoomQuant, que optimiza cada version especifica para el modelo y el runtime de destino con prioridad en calidad, despues velocidad y por ultimo tamano. El proceso se valida sobre texto que no intervino en la cuantizacion y frente a archivos MLX publicados. Para esta variante oQ6e se midio una coincidencia del 97,5 % en la prediccion del siguiente token y una desviacion (drift) de 3,73 frente a 0 del original, con una media de 6,50 bits por parametro.

## Capacidades

- Generacion de texto y conversacion multi-turno orientada al pipeline text-generation y a tareas conversational.
- Ventana de contexto de 262.144 tokens, adecuada para documentos extensos y conversaciones con historial largo.
- Multilingue en 16 idiomas: ingles, arabe, chino, frances, aleman, italiano, japones, coreano, portugues, espanol, vietnamita, tailandes, indonesio, hindi, ruso y polaco.
- Compatibilidad de ejecucion con mlx-lm (chat interactivo y servidor con API compatible con OpenAI) y con LM Studio.
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling, function calling, modo de razonamiento ni agentes.

## Casos de uso

- Asistente conversacional local en Mac: el modelo se carga con mlx-lm y ofrece respuestas multi-turno en una maquina Apple con chip M1 o posterior, sin necesidad de GPU dedicada y con un unico fichero de 1,40 GB.
- Procesado de documentos largos: la ventana de 262.144 tokens permite resumir, buscar informacion o responder preguntas sobre contratos, informes o codigo extenso sin trocear el contenido.
- Servicio de API interno: mediante mlx_lm.server se expone un endpoint compatible con OpenAI en localhost:8080 para integrarlo en aplicaciones internas o prototipos.
- Prototipado y evaluacion de cuantizaciones: el repositorio forma parte de una familia de cinco variantes (oQ3e a oQ6e) con metricas de drift, utiles para comparar calidad y tamano antes de fijar una version en produccion.
- Aplicaciones multilingues: con 16 idiomas cubre asistencia en atencion al cliente o traduccion informal en mercados que incluyen arabe, hindi, tailandes, vietnamita o coreano.
- Uso en entornos con memoria restringida: la variante de 1,40 GB encaja en equipos Apple de gama de entrada donde el modelo original de 3,46 GB no cabria con comodidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Las unicas metricas de rendimiento son las proporcionadas por el autor de la cuantizacion:

| Metrica | oQ6e | Original |
|---|---:|---:|
| Tamano de descarga | 1,40 GB | 3,46 GB |
| Coincidencia del siguiente token (de 100) | 97,5 | 100 |
| Palabras cambiadas (de 100) | 2,5 | 0 |
| Drift | 3,73 | 0 |
| Bits por parametro (media) | 6,50 | 16 |
| Contexto (tokens) | 262.144 | 262.144 |

Segun el autor, de los 13 archivos MLX publicados que se probaron, esta version se acerca mas al original que 9 de ellos, empata con 1 y queda por detras de 3. La evaluacion se realizo sobre 279.459 tokens de texto no utilizado en la cuantizacion.

## Requisitos de hardware

- VRAM/ memoria unificada estimada: no disponible de forma oficial; el repositorio ocupa 1,40 GB en disco y requiere memoria suficiente para los pesos mas la cache KV asociada a un contexto de hasta 262.144 tokens, no cuantificada en la informacion.
- GPU recomendadas: se indica explicitamente un Mac con chip Apple M1 o posterior.
- No esta dirigido a GPU NVIDIA, AMD ni Intel: para esos casos el autor ofrece variantes GGUF, vLLM INT4 (W4A16) y vLLM INT4 large (W4A16-L).
- Despliegue: mlx-lm (probado con la version 0.32.3.dev0+bd0c171; versiones anteriores podrian no reconocer el modelo) y LM Studio. Comandos documentados: mlx_lm.chat y mlx_lm.server con endpoint compatible con OpenAI en http://localhost:8080.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Version | Tamano | Palabras cambiadas (de 100) | Drift | Contexto | Licencia | Ejecucion |
|---|---:|---:|---:|---:|---|---|
| oQ3e | 0,76 GB | 16,0 | 180,9 | 262.144 | lfm1.0 | MLX (Mac) |
| oQ3.5e | 0,92 GB | 9,6 | 61,7 | 262.144 | lfm1.0 | MLX (Mac) |
| oQ4e | 1,08 GB | 6,0 | 23,5 | 262.144 | lfm1.0 | MLX (Mac) |
| oQ5e | 1,24 GB | 3,7 | 8,87 | 262.144 | lfm1.0 | MLX (Mac) |
| oQ6e (este) | 1,40 GB | 2,5 | 3,73 | 262.144 | lfm1.0 | MLX (Mac) |
| Original LiquidAI/LFM3-1.7B | 3,46 GB | 0 | 0 | 262.144 | lfm1.0 | no especificado |

La cuantizacion oficial de 6 bits del modelo original se cita como referencia, pero no se ofrecen sus cifras concretas. Tampoco hay datos comparativos frente a otros modelos de 1,7B de terceros, por lo que la comparativa con alternativas de otra familia se considera no disponible.

## Limitaciones y advertencias

- Cuantizacion con perdida: el 2,5 % de tokens cambiados respecto al original introduce diferencias en la salida y un drift de 3,73; para tareas sensibles a la exactitud conviene usar oQ5e/oQ6e o el modelo sin cuantizar.
- Riesgo de alucinacion: el repositorio no publica evaluaciones de factualidad ni de razonamiento; el modelo base es de 1,7B parametros, tamano asociado a mayor probabilidad de errores factuales.
- Exclusividad de plataforma: esta variante solo funciona en MLX con chips Apple M1 o posteriores; no sirve para GPU NVIDIA, AMD ni Intel.
- Dependencia de version: requiere mlx-lm 0.32.3.dev0 o posterior; el modelo usa custom_code, por lo que el codigo remoto debe aceptarse en la carga.
- Licencia lfm1.0 (marcada como "other"): las condiciones exactas no estan en la informacion disponible; es obligatorio revisar el archivo LICENSE antes de cualquier uso comercial.
- Repositorio recien publicado, con 0 descargas y 1 like en la consulta: no hay evidencia de comunidad ni validacion independiente.
- No se documentan capacidades de tool calling, agentes, razonamiento estructurado ni vision; no conviene asumirlas por el nombre del modelo base.
- El recuento de parametros proviene del modelo base y no ha sido verificado para esta variante vectorizada.

## Enlaces

- Hugging Face: https://huggingface.co/nexus-syntegra/LFM3-1.7B-DoomQuant-MLX-oQ6e
- Variante oQ3e: https://huggingface.co/nexus-syntegra/LFM3-1.7B-DoomQuant-MLX-oQ3e
- Variante oQ3.5e: https://huggingface.co/nexus-syntegra/LFM3-1.7B-DoomQuant-MLX-oQ3.5e
- Variante oQ4e: https://huggingface.co/nexus-syntegra/LFM3-1.7B-DoomQuant-MLX-oQ4e
- Variante oQ5e: https://huggingface.co/nexus-syntegra/LFM3-1.7B-DoomQuant-MLX-oQ5e
- Variante GGUF: https://huggingface.co/nexus-syntegra/LFM3-1.7B-DoomQuant-GGUF
- Variante vLLM INT4 (W4A16): https://huggingface.co/nexus-syntegra/LFM3-1.7B-DoomQuant-W4A16
- Variante vLLM INT4 large (W4A16-L): https://huggingface.co/nexus-syntegra/LFM3-1.7B-DoomQuant-W4A16-L
- Licencia: LICENSE (en el propio repositorio)
- Modelo base: LiquidAI/LFM3-1.7B (papers, blog o demo no disponibles en la informacion proporcionada)
