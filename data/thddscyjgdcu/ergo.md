# Thddscyjgdcu/Ergo

## Resumen

Amazon Ergo es un modelo de lenguaje de tipo mixture-of-experts (MoE) desarrollado por Amazon FMR, orientado especificamente a ingenieria de software y flujos de trabajo agenticos. Con 1,1 billones de parametros totales y 55 mil millones de parametros activos por token, Ergo se posiciona como un modelo de pesos abiertos de frontera disenado para tareas complejas y de larga duracion, manteniendo a la vez velocidad y eficiencia de coste.

La caracteristica mas destacable es su ventana de contexto de 1.048.576 tokens (1M), que lo habilita para razonamiento multi-paso sobre repositorios completos, sesiones agenticas prolongadas y analisis de documentacion extensa. El modelo se distribuye en tres precisiones (MXFP4, MXFP8 y BF16) y esta disponible tanto en Amazon Bedrock como para despliegue en hardware propio mediante SGLang y vLLM.

Ergo resuelve el problema de los agentes de codigo que necesitan mantener coherencia a lo largo de tareas largas: obteniendo 74,2% en DeepSWE, 31,5% en FrontierSWE v2 y 46,2% en Terminal-Bench 4.0, se situa por delante de alternativas como Kimi K3.1 Pro o GLM 5.3 en los benchmarks publicados por el autor. Su licencia es la Amazon Ergo Open Weight License, que conviene revisar antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE), transformer |
| Parametros totales | 1.105.550.933.760 (1,1 billones) |
| Parametros activos | 55 mil millones |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | MXFP4, MXFP8, BF16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Amazon Ergo Open Weight License (license: other) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Ergo es un transformer con arquitectura mixture-of-experts: 1,1 billones de parametros totales de los que se activan 55 mil millones por token, lo que permite un coste de inferencia muy inferior al de un modelo denso del mismo tamano. La ventana de contexto alcanza 1.048.576 tokens, y la generacion recomendada admite hasta 131.072 tokens de salida con temperatura 1,0 y top_p 0,99.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se especifican innovaciones de atencion (linear attention, decodificacion especulativa u otras). El modelo fue evaluado para su publicacion bajo el Frontier Model Safety Framework de Amazon; el informe de seguridad se anuncia como proximo. La informacion sobre el proceso de entrenamiento es, por tanto, limitada en la documentacion disponible.

## Capacidades

- Generacion de texto y conversacion multi-turno con contexto de hasta 1M tokens.
- Ingenieria de software: resolucion de tareas de codigo, parcheo de repositorios y trabajo sobre bases de codigo extensas.
- Razonamiento agentico multi-paso y tareas de horizonte largo (benchmark Ultra Long Horizon).
- Flujos de terminal y automatizacion de entornos de linea de comandos (Terminal-Bench 4.0).
- Generacion de codigo de calidad evaluada mediante rubrica (Code Quality).
- Despliegue compatible con endpoints y con tool calling segun los tags del modelo (conversational, coding, endpoints_compatible).
- Capacidades multilingues limitadas al ingles segun la model card.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Agentes de ingenieria de software autonomos: Ergo puede abordar tareas de reparacion de bugs y refactorizacion sobre repositorios completos gracias a su contexto de 1M tokens, manteniendo el estado de la tarea a lo largo de sesiones prolongadas.
- Revision de codigo a gran escala: analizar pull requests que afectan a multiples ficheros y dependencias, usando el contexto largo para correlacionar cambios dispersos en el repositorio.
- Automatizacion de terminal y CI/CD: con 46,2% en Terminal-Bench 4.0, es adecuado para agentes que ejecutan comandos, interpretan salidas y corrigen errores en pipelines.
- Asistentes de desarrollo integrados en IDE: generacion y completado de codigo con baja latencia (mas de 400 tokens/s en Bedrock) para interacciones interactivas.
- Migraciones y modernizacion de bases de codigo legacy: el contexto de 1M tokens permite cargar modulos enteros y planificar cambios coherentes entre ficheros.
- Analisis de documentacion tecnica extensa: resumir y responder preguntas sobre manuales, especificaciones o repositorios de documentacion que superan la ventana de modelos convencionales.
- Despliegue en infraestructura propia: mediante SGLang o vLLM con los checkpoints MXFP4/MXFP8 para reducir requisitos de memoria en comparacion con BF16.

## Benchmarks y rendimiento

| Benchmark | Ergo | Kimi K3.1 Pro | GLM 5.3 | Mistral Large 4 | Muse Spark Open | Beam | Inkling 2 Small | Nemotron 3 Ultra |
|---|---|---|---|---|---|---|---|---|
| FMR-Bench AI SWE (pass@1) | 65,4 | 58,6 | 44,3 | 39,4 | 28,1 | 26,4 | 51,3 | 4,1 |
| Ultra Long Horizon (pass@1) | 20,5 | 13,1 | 9,7 | 7,5 | 1,2 | 0,8 | 6,0 | 0,0 |
| Code Quality (rubrica) | 32,1 | 28,1 | 19,7 | 20,4 | 8,3 | no disponible | no disponible | no disponible |
| DeepSWE | 74,2 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| FrontierSWE v2 | 31,5 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| Terminal-Bench 4.0 | 46,2 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

Los datos de DeepSWE, FrontierSWE v2 y Terminal-Bench 4.0 provienen de los highlights de la model card y no incluyen comparativa con otros modelos. El resto de cifras procede de la tabla de evaluaciones del autor; FMR-Bench es un benchmark interno de Amazon.

## Requisitos de hardware

- VRAM estimada: el checkpoint MXFP4 ocupa 626 GB en descarga, por lo que la inferencia requiere al menos ese volumen de memoria agregada; el MXFP8 ocupa 1,17 TB y el BF16, 2,22 TB.
- No cabe en GPU de consumo: con 1,1 billones de parametros totales, se necesita un cluster multi-GPU (por ejemplo, nodos con multiples A100/H100/H200) o instancias en la nube.
- GPU recomendadas: aceleradores de centro de datos con memoria agregada suficiente; no se especifican modelos concretos en la documentacion.
- Opciones de despliegue: SGLang y vLLM con soporte desde el primer dia; Transformers para inferencia y fine-tuning usando el checkpoint BF16.
- Rendimiento: mas de 400 tokens de salida por segundo en Amazon Bedrock; el modo Turbo alcanza 2.200 tokens/s en vista previa limitada.
- Precio en Bedrock: 1 USD por millon de tokens de entrada, 0,03 USD por millon de tokens de entrada en cache y 3 USD por millon de tokens de salida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | FMR-Bench AI SWE | Ultra Long Horizon | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Amazon Ergo | 1,1 B totales / 55 B activos (MoE) | 1M | 65,4 | 20,5 | Amazon Ergo Open Weight License | Pesos abiertos + Bedrock |
| Kimi K3.1 Pro | no disponible | no disponible | 58,6 | 13,1 | no disponible | no disponible |
| GLM 5.3 | no disponible | no disponible | 44,3 | 9,7 | no disponible | no disponible |
| Mistral Large 4 | no disponible | no disponible | 39,4 | 7,5 | no disponible | no disponible |

La model card no detalla parametros, contexto ni licencia de los modelos comparados; solo se dispone de sus puntuaciones en los benchmarks del autor.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible.
- Riesgo de alucinacion: no cuantificado en la model card; como en cualquier LLM, conviene validar las salidas en tareas de codigo y agenticas.
- Idioma: soporte declarado unicamente en ingles, lo que limita su uso en castellano u otros idiomas.
- Licencia: la Amazon Ergo Open Weight License es una licencia "other"; es imprescindible revisar sus terminos antes de un uso comercial.
- Los benchmarks FMR-Bench y Code Quality son internos de Amazon y no son verificables de forma independiente.
- El modelo tiene 1,1 billones de parametros totales: el despliegue en hardware propio exige infraestructura de gran escala (626 GB como minimo en MXFP4).
- No se detallan los datos de entrenamiento ni el proceso de alineacion, lo que dificulta evaluar riesgos de sesgo y seguridad.
- El informe de seguridad (Ergo Frontier Model Safety Report) se anuncia como proximo y no esta disponible.

## Enlaces

- Modelo en Hugging Face (MXFP4): https://huggingface.co/Thddscyjgdcu/Ergo
- Modelo base BF16: https://huggingface.co/Amazon-FMR/Ergo-bf16
- Checkpoint MXFP8: https://huggingface.co/Amazon-FMR/Ergo-mxfp8
- Checkpoint MXFP4 oficial: https://huggingface.co/Amazon-FMR/Ergo
- Blog de lanzamiento: https://www.aboutamazon.com/amazon-ergo
- Model card en Amazon Bedrock: https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-ergo-1-0.html
- Licencia: https://huggingface.co/Amazon-FMR/Ergo/blob/main/LICENSE.md
- Receta de vLLM: https://recipes.vllm.ai/Amazon-FMR/Ergo
- Cookbook de SGLang: https://docs.sglang.io/cookbook/autoregressive/Amazon/Ergo
- Cuenta de X de Amazon FMR: https://x.com/AmazonFMR
