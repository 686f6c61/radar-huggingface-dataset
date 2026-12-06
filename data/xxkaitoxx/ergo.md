# XxKaitoxX/Ergo

## Resumen

Amazon Ergo es un modelo de lenguaje de tipo mixture-of-experts (MoE) desarrollado por Amazon FMR, disenado especificamente para ingenieria de software y flujos de trabajo agenticos. Con 1,1 billones de parametros totales y 55 mil millones de parametros activos, se posiciona como un modelo de pesos abiertos orientado a tareas de codigo complejas y de larga duracion, con una ventana de contexto de 1.048.576 tokens (1M).

La relevancia del modelo radica en su enfoque en tareas de ingenieria de software de horizonte largo, como demuestran sus resultados en benchmarks internos como FMR-Bench AI SWE (65,4% pass@1) y Ultra Long Horizon (20,5% pass@1), donde supera a alternativas como Kimi K3.1 Pro, GLM 5.3 y Mistral Large 4. Ademas, Amazon ofrece el modelo en Amazon Bedrock con velocidades superiores a 400 tokens de salida por segundo y un modo Turbo que alcanza 2.200 tokens por segundo en vista previa limitada.

El modelo se distribuye en tres precisiones (MXFP4, MXFP8 y BF16) y cuenta con soporte nativo en SGLang y vLLM desde el primer dia. La version aqui presentada (XxKaitoxX/Ergo) es una cuantizacion de 8 bits en formato MXFP4 del checkpoint base Amazon-FMR/Ergo-bf16, con un tamano de repositorio de 626,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE), transformer |
| Parametros totales | 1.105.550.933.760 (1,1 billones) |
| Parametros activos | 55 mil millones |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | MXFP4 (8-bit), MXFP8, BF16 |
| Idiomas soportados | Ingles (en) |
| Licencia | amazon-ergo-open-weight-license |
| Formato de pesos | safetensors (transformers), MXFP4/MXFP8/BF16 |

## Arquitectura y entrenamiento

Ergo es un modelo transformer con arquitectura mixture-of-experts que activa 55 mil millones de parametros de un total de 1,1 billones, lo que permite un equilibrio entre capacidad y eficiencia computacional en inferencia. La ventana de contexto de 1M tokens esta orientada a tareas de ingenieria de software que requieren procesar repositorios completos, trazas de terminal largas o conversaciones multi-turno extensas.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. El modelo fue evaluado para su publicacion bajo el Frontier Model Safety Framework de Amazon, y se anuncia un informe de seguridad (Ergo Frontier Model Safety Report) de proxima aparicion. Los parametros de muestreo recomendados son temperature 1.0, top_p 0.99 y max_tokens de hasta 131.072 (128K).

## Capacidades

- Generacion de texto y conversacion multi-turno con contexto de hasta 1M tokens.
- Ingenieria de software: generacion, revision y depuracion de codigo en tareas de horizonte largo.
- Razonamiento agentico multi-paso para tareas de larga duracion (Ultra Long Horizon).
- Ejecucion de tareas en terminal y entornos de linea de comandos (Terminal-Bench 4.0).
- Capacidades de coding evaluadas en DeepSWE, FrontierSWE v2 y FMR-Bench AI SWE.
- Soporte de tool calling y function calling (etiqueta endpoints_compatible en los tags del modelo).
- Modo Turbo de alta velocidad (hasta 2.200 tokens de salida por segundo) en vista previa limitada.
- Capacidades multilingues limitadas al ingles segun la model card.

## Casos de uso

- Automatizacion de ingenieria de software en produccion: el modelo puede resolver tareas de reparacion de bugs y generacion de parches en repositorios reales, con un 65,4% pass@1 en FMR-Bench AI SWE, integrándose en pipelines de CI/CD para revision automatica de pull requests.
- Agentes de terminal autonomos: con un 46,2% en Terminal-Bench 4.0, es adecuado para agentes que ejecutan comandos, interpretan salidas y corrigen errores en entornos de linea de comandos de forma iterativa.
- Tareas de horizonte largo: su 20,5% en Ultra Long Horizon lo hace apto para flujos agenticos que requieren decenas o cientos de pasos sin perder el hilo, como migraciones de codigo o refactorizaciones extensas.
- Analisis de repositorios completos: la ventana de 1M tokens permite cargar bases de codigo enteras y responder preguntas sobre arquitectura, dependencias o impacto de cambios.
- Asistencia conversacional tecnica: atencion a desarrolladores en conversaciones multi-turno con contexto largo, manteniendo coherencia sobre decisiones de diseno previas.
- Despliegue en Amazon Bedrock: para equipos que prefieren no gestionar infraestructura, con precio de 1 USD por millon de tokens de entrada, 0,03 USD por millon de tokens de entrada en cache y 3 USD por millon de tokens de salida, con retencion cero de datos.
- Inferencia en hardware propio: mediante SGLang o vLLM para equipos con capacidad de GPU suficiente, o con Transformers usando el checkpoint BF16 para fine-tuning.

## Benchmarks y rendimiento

| Benchmark | Ergo | Kimi K3.1 Pro | GLM 5.3 | Mistral Large 4 | Muse Spark Open | Beam | Inkling 2 Small | Nemotron 3 Ultra |
|---|---|---|---|---|---|---|---|---|
| FMR-Bench AI SWE (pass@1) | 65,4 | 58,6 | 44,3 | 39,4 | 28,1 | 26,4 | 51,3 | 4,1 |
| FMR-Bench Ultra Long Horizon (pass@1) | 20,5 | 13,1 | 9,7 | 7,5 | 1,2 | 0,8 | 6,0 | 0,0 |
| FMR-Bench Code Quality (rubric score) | 32,1 | 28,1 | 19,7 | 20,4 | 8,3 | no disponible | no disponible | no disponible |
| DeepSWE | 74,2 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| FrontierSWE v2 | 31,5 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| Terminal-Bench 4.0 | 46,2 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

Los datos de la tabla de FMR-Bench provienen de la model card; las filas de DeepSWE, FrontierSWE v2 y Terminal-Bench 4.0 solo incluyen el resultado de Ergo, sin comparativas publicadas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint MXFP4 ocupa 626 GB en disco, por lo que requiere al menos esa cantidad de memoria agregada en GPU; el MXFP8 ocupa 1,17 TB y el BF16 2,22 TB.
- GPU recomendadas: se necesita un cluster multi-GPU de clase datacenter (H100, H200, B200 o A100 de 80 GB en configuracion multiple) para alojar el modelo completo; no cabe en GPUs de consumo.
- No es viable en GPUs consumer (RTX 4090, 3090, etc.) por el tamano del modelo incluso en MXFP4.
- Opciones de despliegue: SGLang y vLLM con soporte nativo desde el primer dia; Transformers con el checkpoint BF16 para inferencia o fine-tuning; Amazon Bedrock como opcion gestionada.
- Latencia y throughput: mas de 400 tokens de salida por segundo en Amazon Bedrock; el modo Turbo alcanza 2.200 tokens por segundo en vista previa limitada. No se dispone de cifras de throughput para despliegues propios.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | FMR-Bench AI SWE | Ultra Long Horizon | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Amazon Ergo | 1,1 B totales / 55 mM activos | 1M | 65,4 | 20,5 | amazon-ergo-open-weight-license | Pesos abiertos (HF) y Bedrock |
| Kimi K3.1 Pro | no disponible | no disponible | 58,6 | 13,1 | no disponible | no disponible |
| GLM 5.3 | no disponible | no disponible | 44,3 | 9,7 | no disponible | no disponible |
| Mistral Large 4 | no disponible | no disponible | 39,4 | 7,5 | no disponible | no disponible |
| Inkling 2 Small | no disponible | no disponible | 51,3 | 6,0 | no disponible | no disponible |

Los datos de parametros, contexto y licencia de los modelos comparados no estan disponibles en la informacion proporcionada; solo se dispone de sus resultados en los benchmarks de FMR-Bench.

## Limitaciones y advertencias

- El modelo solo declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta garantizado ni evaluado.
- Riesgo de alucinacion inherente a los modelos de lenguaje, especialmente en tareas de codigo donde puede generar APIs o funciones inexistentes.
- La licencia amazon-ergo-open-weight-license es de tipo "other"; es imprescindible revisar sus terminos antes de cualquier uso comercial, ya que puede imponer restricciones adicionales.
- El checkpoint aqui presentado es una cuantizacion MXFP4 de 8 bits; puede haber una perdida de calidad respecto al BF16 original, y para fine-tuning se recomienda usar Amazon-FMR/Ergo-bf16.
- Los benchmarks FMR-Bench son internos de Amazon y no han sido verificados de forma independiente.
- El informe de seguridad (Ergo Frontier Model Safety Report) aun no esta publicado, por lo que las evaluaciones de sesgo y seguridad no son publicas.
- El modelo no cabe en hardware de consumo; su despliegue propio exige infraestructura multi-GPU de datacenter con costes elevados.
- No se han publicado detalles sobre datos de entrenamiento, sesgos conocidos ni composicion del dataset.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/XxKaitoxX/Ergo
- Modelo base BF16: https://huggingface.co/Amazon-FMR/Ergo-bf16
- Checkpoint MXFP4 original: https://huggingface.co/Amazon-FMR/Ergo
- Checkpoint MXFP8: https://huggingface.co/Amazon-FMR/Ergo-mxfp8
- Blog de lanzamiento: https://www.aboutamazon.com/amazon-ergo
- Model card en Amazon Bedrock: https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-ergo-1-0.html
- Licencia: https://huggingface.co/Amazon-FMR/Ergo/blob/main/LICENSE.md
- Receta de vLLM: https://recipes.vllm.ai/Amazon-FMR/Ergo
- Cookbook de SGLang: https://docs.sglang.io/cookbook/autoregressive/Amazon/Ergo
- Cuenta de X de Amazon FMR: https://x.com/AmazonFMR
