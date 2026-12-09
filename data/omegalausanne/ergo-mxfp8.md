# omegalausanne/Ergo-mxfp8

## Resumen

Amazon Ergo es un modelo de lenguaje de tipo mixture-of-experts (MoE) desarrollado por Amazon FMR, orientado especificamente a ingenieria de software y flujos de trabajo agenticos. Con 1,1 billones de parametros totales y 55 mil millones de parametros activos por token, Ergo se posiciona como un modelo de pesos abiertos de frontera disenado para tareas complejas y de larga duracion, manteniendo a la vez velocidad y eficiencia de coste. La variante aqui descrita, `omegalausanne/Ergo-mxfp8`, es una cuantizacion en MXFP8 del checkpoint BF16 original de Amazon, publicada por un tercero.

El modelo destaca por su ventana de contexto de 1 millon de tokens, lo que lo hace adecuado para razonamiento sobre repositorios completos, sesiones de depuracion extensas y pipelines agenticos de multiples pasos. Segun la model card, alcanza un 74,2% en DeepSWE, un 31,5% en FrontierSWE v2, un 46,2% en Terminal-Bench 4.0 y un 65,4% en FMR-Bench AI SWE, su benchmark interno de tareas de ingenieria reales.

La relevancia actual de esta ficha radica en que ofrece una alternativa cuantizada (1,17 TB en disco frente a 2,22 TB del BF16) que mantiene el formato MXFP8, pensado para aceleradores con soporte de tipos de punto flotante de 8 bits con escala por bloque. No obstante, el repositorio no incluye informacion adicional sobre el proceso de cuantizacion ni validacion de calidad respecto al original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE), transformer |
| Parametros totales | 1.139.373.801.216 (1,1 billones) |
| Parametros activos | 55 mil millones |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | MXFP8 (este repositorio); MXFP4 y BF16 en repositorios hermanos |
| Idiomas soportados | Ingles (en) |
| Licencia | amazon-ergo-open-weight-license |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

Ergo es un modelo transformer con arquitectura mixture-of-experts, con 1,1 billones de parametros totales de los cuales 55 mil millones se activan por token. La model card no detalla la composicion del dataset de entrenamiento, el numero de tokens procesados ni si se aplicaron tecnicas de RLHF, DPO u otras fases de alineamiento posteriores al preentrenamiento. Tampoco se especifican innovaciones tecnicas concretas como decodificacion especulativa o mecanismos de atencion lineal.

La variante `Ergo-mxfp8` es una cuantizacion del checkpoint `Amazon-FMR/Ergo-bf16` realizada por el usuario `omegalausanne`, no por Amazon. La model card del repositorio cuantizado replica la informacion del modelo original e incluye enlaces a los checkpoints MXFP4 y BF16 oficiales, pero no documenta el procedimiento de cuantizacion, las metricas de degradacion ni los requisitos especificos de hardware para el formato MXFP8.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles.
- Ingenieria de software: resolucion de tareas de codigo, depuracion y refactorizacion, con resultados destacados en benchmarks como DeepSWE y Terminal-Bench 4.0.
- Flujos de trabajo agenticos de multiples pasos y horizonte largo, segun los resultados en Ultra Long Horizon y FMR-Bench AI SWE.
- Razonamiento sobre contextos muy extensos gracias a la ventana de 1 millon de tokens.
- Capacidad de codigo en entornos de terminal y tareas de ingenieria reales (Terminal-Bench 4.0, FMR-Bench AI SWE).
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion disponible, aunque la orientacion agentica del modelo lo sugiere.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma del repositorio.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Agentes de ingenieria de software autonomos: el modelo puede abordar tareas de larga duracion sobre repositorios completos gracias a su contexto de 1M tokens y a su entrenamiento orientado a SWE, como reflejan los resultados en DeepSWE y FMR-Bench AI SWE.
- Automatizacion de terminal y operaciones: con un 46,2% en Terminal-Bench 4.0, es adecuado para agentes que ejecutan comandos, interpretan salidas y corrigen errores en entornos de linea de comandos.
- Revision y refactorizacion de codigo a gran escala: la ventana de contexto permite cargar modulos o proyectos enteros y razonar sobre dependencias cruzadas sin truncar informacion.
- Depuracion de sesiones largas: el soporte de contexto de 1M tokens y su rendimiento en Ultra Long Horizon lo hacen util para tareas de diagnostico que requieren mantener estado durante muchas iteraciones.
- Pipelines de CI/CD asistidos por IA: integrable mediante SGLang o vLLM para generar parches, explicar fallos de tests o proponer correcciones en entornos de integracion continua.
- Despliegue en Amazon Bedrock: para equipos que prefieren una API gestionada con retencion cero de datos, a 1 USD por millon de tokens de entrada y 3 USD por millon de salida, con mas de 400 tokens de salida por segundo.
- Investigacion sobre modelos MoE de gran escala: la disponibilidad de checkpoints en MXFP4, MXFP8 y BF16 permite estudiar el impacto de la cuantizacion en un modelo de 1,1 billones de parametros.

## Benchmarks y rendimiento

Resultados publicados en la model card (pass@1 salvo donde se indica):

| Benchmark | Ergo | Kimi K3.1 Pro | GLM 5.3 | Mistral Large 4 | Muse Spark Open | Beam | Inkling 2 Small | Nemotron 3 Ultra |
|---|---|---|---|---|---|---|---|---|
| FMR-Bench AI SWE (pass@1) | 65,4 | 58,6 | 44,3 | 39,4 | 28,1 | 26,4 | 51,3 | 4,1 |
| FMR-Bench Ultra Long Horizon (pass@1) | 20,5 | 13,1 | 9,7 | 7,5 | 1,2 | 0,8 | 6,0 | 0,0 |
| FMR-Bench Code Quality (rubric score) | 32,1 | 28,1 | 19,7 | 20,4 | 8,3 | 5,4 | 26,6 | 1,4 |
| DeepSWE | 74,2 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| FrontierSWE v2 | 31,5 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| Terminal-Bench 4.0 | 46,2 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card solo incluye la tabla comparativa completa para los benchmarks internos FMR-Bench; para DeepSWE, FrontierSWE v2 y Terminal-Bench 4.0 unicamente se reportan los valores de Ergo, sin comparativas publicadas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint MXFP8 ocupa 1,17 TB en disco, por lo que la inferencia requiere un despliegue multi-GPU con al menos esa capacidad agregada de memoria, mas overhead de activaciones y cache KV.
- GPU recomendadas: no especificadas en la informacion disponible; por el tamano del modelo, se requiere un cluster de GPUs de centro de datos (A100, H100 o equivalentes con soporte de MXFP8).
- Cabe en GPU consumer: no. El tamano del checkpoint (1,17 TB) y los 1,1 billones de parametros lo hacen inviable en GPUs de consumo.
- Opciones de despliegue: SGLang y vLLM soportan Ergo desde el primer dia segun la model card; para transformers se recomienda el checkpoint BF16 (`Amazon-FMR/Ergo-bf16`).
- Latencia y throughput: mas de 400 tokens de salida por segundo en Amazon Bedrock; modo Turbo de hasta 2.200 tokens por segundo en vista previa limitada. No se proporcionan cifras de latencia o throughput para despliegues propios.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Ergo (este) | 1,1 B totales / 55 B activos | 1M tokens | amazon-ergo-open-weight-license | Hugging Face (MXFP4, MXFP8, BF16) y Amazon Bedrock |
| Kimi K3.1 Pro | no disponible | no disponible | no disponible | no disponible |
| GLM 5.3 | no disponible | no disponible | no disponible | no disponible |
| Mistral Large 4 | no disponible | no disponible | no disponible | no disponible |

La model card incluye comparativas de rendimiento con Kimi K3.1 Pro, GLM 5.3, Mistral Large 4, Muse Spark Open, Beam, Inkling 2 Small y Nemotron 3 Ultra, pero no proporciona sus especificaciones tecnicas (parametros, contexto, licencia) en la informacion disponible. Por tanto, la comparativa completa de parametros y contexto no esta disponible.

## Limitaciones y advertencias

- Idioma: el modelo solo declara soporte de ingles; su uso en castellano u otros idiomas no esta garantizado.
- Cuantizacion de terceros: este repositorio es una cuantizacion MXFP8 realizada por `omegalausanne`, no por Amazon; no se documenta la degradacion de calidad respecto al BF16 original.
- Licencia: `amazon-ergo-open-weight-license` con terminos especificos; es necesario revisar el archivo LICENSE.md antes de cualquier uso comercial.
- Alucinacion: no se proporcionan datos especificos sobre tasas de alucinacion; como todo modelo generativo, existe riesgo, especialmente en tareas de codigo donde una salida incorrecta puede compilar pero fallar en produccion.
- Sesgos: no se documentan sesgos conocidos en la informacion disponible.
- Requisitos de hardware: el despliegue propio exige infraestructura multi-GPU de centro de datos; no es viable en hardware de consumo.
- Seguridad: evaluado bajo el Frontier Model Safety Framework de Amazon, pero el informe de seguridad esta pendiente de publicacion.
- Benchmarks internos: FMR-Bench es un benchmark interno de Amazon, por lo que sus resultados no son verificables de forma independiente.

## Enlaces

- Repositorio Hugging Face (MXFP8): https://huggingface.co/omegalausanne/Ergo-mxfp8
- Checkpoint BF16 original: https://huggingface.co/Amazon-FMR/Ergo-bf16
- Checkpoint MXFP4: https://huggingface.co/Amazon-FMR/Ergo
- Checkpoint MXFP8 oficial: https://huggingface.co/Amazon-FMR/Ergo-mxfp8
- Blog de lanzamiento: https://www.aboutamazon.com/amazon-ergo
- Model card en Amazon Bedrock: https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-ergo-1-0.html
- Licencia: https://huggingface.co/Amazon-FMR/Ergo-mxfp8/blob/main/LICENSE.md
- Receta de SGLang: https://docs.sglang.io/cookbook/autoregressive/Amazon/Ergo
- Receta de vLLM: https://recipes.vllm.ai/Amazon-FMR/Ergo
