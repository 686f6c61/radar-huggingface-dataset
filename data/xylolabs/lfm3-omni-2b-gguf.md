# Xylolabs/LFM3-Omni-2B-GGUF

## Resumen

LFM3-Omni-2B-GGUF es la cuantizacion en formato GGUF del modelo multimodal LFM3-Omni-2B desarrollado por Liquid AI. Este repositorio lo publica Xylolabs y ofrece pesos listos para su uso con llama.cpp, con soporte de entrada de texto, imagen, video y audio, generando salida de texto. El modelo base es un transformer de aproximadamente 1.728 millones de parametros (1,73 B), lo que lo situa en la gama ligera y permite ejecutarlo en GPUs de consumo.

La relevancia de esta publicacion radica en que empaqueta un modelo omni-modal en cuantizaciones que van de 0,75 GB (MIX-Q2_K) a 1,846 GB (Q8_0), con un proyector multimodal (mmproj) separado de 0,95 GB en BF16 o 0,507 GB en Q8_0. Esto hace viable el procesamiento local de imagen, audio y video en hardware modesto, algo poco habitual en modelos con capacidades multimodales completas.

El contexto declarado es de 32K tokens segun la tabla de hardware del autor, y la licencia es la LFM Open License v1.0, que impone requisitos de atribucion. La cuantizacion emplea la tecnica imatrix, lo que se traduce en una perdida de fidelidad reducida respecto a los pesos BF16 originales, segun las metricas de divergencia KL publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto, imagen, video, audio) |
| Parametros totales | 1.728.801.600 (1,73 B) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | 32K tokens |
| Tipos de cuantizacion | MIX-Q2_K, MIX-Q3_K_M, MIX-IQ4_XS, Q4_K_S, MIX-Q4_K_M, Q5_K_M, Q6_K, Q8_0; proyector en BF16 y Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (lfm1.0) |
| Formato de pesos | GGUF (llama.cpp), con mmproj separado para modalidades no textuales |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base mas alla de su caracter multimodal: acepta texto, imagen, video y audio como entrada y produce texto como salida. El repositorio GGUF separa el modelo principal del proyector multimodal (mmproj), un patron habitual en llama.cpp para modelos con vision y audio. El tamano de parametros (1,73 B) corresponde al modelo de lenguaje, mientras que el proyector anade 0,95 GB en BF16.

No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La cuantizacion se realizo con imatrix (matriz de importancia), y el autor publica metricas de divergencia KL frente a los pesos BF16 para cada nivel de cuantizacion, lo que permite evaluar la perdida de calidad de forma objetiva. Se referencia el paper arXiv:2612.00514 en las etiquetas del repositorio, pero su contenido no se incluye en la informacion proporcionada.

## Capacidades

- Generacion de texto a partir de entrada textual.
- Comprension de imagenes: descripcion, respuesta a preguntas visuales y analisis de contenido grafico.
- Procesamiento de audio: transcripcion y respuesta a instrucciones sobre el audio de entrada.
- Procesamiento de video: analisis de contenido audiovisual (requiere llama.cpp b11960 o superior).
- Conversacion multi-turno (etiqueta "conversational").
- Compatibilidad con endpoints (etiqueta "endpoints_compatible").
- Soporte de tool calling / function calling: no disponible en la informacion.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: no disponible en la informacion.
- Modo thinking explicito: no disponible en la informacion.

## Casos de uso

- Transcripcion y analisis de audio en local: con el proyector mmproj y llama-mtmd-cli, el modelo transcribe ficheros WAV y responde preguntas sobre su contenido, util para actas de reuniones o analisis de llamadas sin enviar datos a la nube.
- Descripcion de imagenes para accesibilidad: integrado en una aplicacion de escritorio, genera descripciones textuales de fotografias para lectores de pantalla, aprovechando que el modelo completo en Q8_0 ocupa menos de 2 GB.
- Analisis de video de vigilancia o contenido multimedia: el soporte de video permite resumir o clasificar clips, adecuado para prototipos en estaciones de trabajo con una RTX 4090.
- Asistente conversacional multimodal en el borde: al caber en GPUs de consumo y en equipos con memoria unificada (Mac Studio, DGX Spark), puede desplegarse como chatbot que acepta texto, imagen y audio en entornos con requisitos de privacidad.
- Procesamiento por lotes de documentos escaneados: combinando entrada de imagen y salida de texto, se puede extraer informacion de facturas o formularios en pipelines automatizados con llama.cpp.
- Evaluacion e investigacion de cuantizaciones: las metricas KL y de acuerdo top-1 publicadas por el autor permiten estudiar el impacto de cada nivel de cuantizacion en tareas multimodales, util para investigadores que comparan tecnicas de compresion.
- Prototipado rapido de aplicaciones omni-modales: al disponer de ficheros unicos de menos de 2 GB, es sencillo iterar en local antes de escalar a un despliegue mayor.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad de cuantizacion (divergencia KL y acuerdo top-1) frente a los pesos BF16, sobre WikiText-2, un conjunto de chat y un conjunto reservado:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Reservado KL | Reservado top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| MIX-Q2_K | 0,750 GB | 0,416730 | 71,574% | 0,266619 | 79,157% | 0,348904 | 72,824% |
| MIX-Q3_K_M | 0,873 GB | 0,151519 | 81,779% | 0,091064 | 86,951% | 0,130535 | 82,961% |
| MIX-IQ4_XS | 0,972 GB | 0,075819 | 86,794% | 0,051856 | 90,324% | 0,066053 | 87,294% |
| Q4_K_S | 1,056 GB | 0,072354 | 87,490% | 0,043615 | 91,225% | 0,060388 | 88,029% |
| MIX-Q4_K_M | 1,071 GB | 0,049280 | 89,750% | 0,031278 | 92,667% | 0,041281 | 90,333% |
| Q5_K_M | 1,259 GB | 0,021820 | 92,902% | 0,013519 | 95,235% | 0,015880 | 93,951% |
| Q6_K | 1,428 GB | 0,008062 | 95,863% | 0,005255 | 96,971% | 0,007575 | 95,941% |
| Q8_0 | 1,846 GB | 0,002278 | 97,799% | 0,001543 | 98,431% | 0,002056 | 97,833% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: entre 1,7 GB (Q2_K mas proyector Q8_0) y 2,8 GB (Q8_0 mas proyector BF16) para los pesos; el contexto de 32K anade memoria para la cache KV.
- GPUs recomendadas por el autor: RTX 4090, RTX 3090, RTX 5090, RTX 6000 Ada, H100, H200, B200, B300 y RTX PRO 6000 Blackwell, todas con contexto de 32K.
- Cabe holgadamente en GPUs de consumo: cualquier tarjeta con 8 GB o mas puede ejecutar la configuracion Q8_0 con proyector BF16.
- Memoria unificada: validado en DGX Spark (128 GB), Mac Studio M5 Max (128 GB) y Mac Studio M5 Ultra (256 y 512 GB).
- Despliegue: llama.cpp b11941 o superior para texto, imagen y audio; b11960 o superior para video. Se usan llama-cli y llama-mtmd-cli con el fichero mmproj.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Formato |
|---|---|---|---|---|---|
| LFM3-Omni-2B (este) | 1,73 B | 32K | texto, imagen, video, audio | LFM Open 1.0 | GGUF |
| Modelos comparables de 2B multimodales | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos de rendimiento de modelos alternativos de la misma categoria que permitan una comparacion cuantitativa fiable.

## Limitaciones y advertencias

- La licencia LFM Open License v1.0 exige atribucion y notificacion de modificaciones; conviene revisar el fichero LICENSE y NOTICE antes de un uso comercial.
- No se han publicado datos sobre sesgos del modelo base ni evaluaciones de seguridad.
- Riesgo de alucinacion inherente a modelos de este tamano; las respuestas deben validarse en entornos de produccion.
- Los idiomas soportados no estan documentados, por lo que el rendimiento en castellano no puede garantizarse.
- Las cuantizaciones bajas (Q2_K, Q3_K_M) muestran una degradacion significativa: el acuerdo top-1 cae al 71,6% en Q2_K frente al 97,8% en Q8_0, segun las propias metricas del autor.
- El soporte de video requiere una version especifica de llama.cpp (b11960 o posterior); versiones anteriores no lo procesaran.
- No hay informacion sobre soporte de tool calling ni de razonamiento multi-paso, lo que limita su uso en pipelines de agentes sin validacion previa.
- El repositorio no registra "likes" ni un pipeline declarado, lo que sugiere una adopcion aun limitada; conviene verificar la integridad de los ficheros antes de desplegarlos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/LFM3-Omni-2B-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM3-Omni-2B
- Paper referenciado: https://arxiv.org/abs/2612.00514
- llama.cpp (version b11941): https://github.com/ggml-org/llama.cpp/releases/tag/b11941
- llama.cpp (version b11960, video): https://github.com/ggml-org/llama.cpp/releases/tag/b11960
- Repositorio de herramientas Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Comparativa completa de cuantizaciones: https://huggingface.co/Xylolabs/LFM3-Omni-2B-GGUF/blob/main/BENCHMARKS.md
