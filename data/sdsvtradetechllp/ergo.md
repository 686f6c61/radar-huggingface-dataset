# SDSVTradetechllp/Ergo

## Resumen

Amazon Ergo es un modelo de lenguaje de tipo mixture-of-experts (MoE) desarrollado por Amazon FMR, orientado específicamente a ingeniería de software y flujos de trabajo agénticos. Con 1,1 billones de parámetros totales y 55 mil millones de parámetros activos por token, está diseñado para abordar tareas complejas y de larga duración manteniendo una latencia y un coste bajos. Su ventana de contexto alcanza 1.048.576 tokens (1M), lo que lo sitúa en la gama alta de modelos open-weights para tareas de contexto extenso.

El modelo se distribuye bajo la licencia Amazon Ergo Open Weight License y está disponible en tres precisiones: MXFP4 (626 GB), MXFP8 (1,17 TB) y BF16 (2,22 TB). La versión aquí referenciada es una cuantización de 8 bits en formato MXFP4 derivada del checkpoint BF16 `Amazon-FMR/Ergo-bf16`. Está pensado para despliegues tanto en Amazon Bedrock como en hardware propio mediante SGLang y vLLM.

Su relevancia actual radica en que combina una ventana de contexto de 1M tokens con un rendimiento destacado en benchmarks de ingeniería de software (74,2 % en DeepSWE, 46,2 % en Terminal-Bench 4.0) y una velocidad superior a 400 tokens de salida por segundo en Bedrock, lo que lo posiciona como una alternativa open-weights a modelos propietarios en el ámbito del desarrollo de software asistido y los agentes autónomos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE), transformer |
| Parámetros totales | 1.105.550.933.760 (1,1 billones) |
| Parámetros activos | 55 mil millones |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantización | MXFP4 (8-bit), MXFP8, BF16 |
| Idiomas soportados | Inglés (en) |
| Licencia | Amazon Ergo Open Weight License |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

Ergo es un modelo de mezcla de expertos (MoE) con 1,1 billones de parámetros totales y 55 mil millones activos por token, lo que permite un coste computacional por inferencia muy inferior al de un modelo denso del mismo tamaño. La ventana de contexto de 1M tokens está orientada a tareas de ingeniería de software de larga duración, donde el modelo debe mantener el estado de repositorios completos, trazas de terminal y conversaciones multi-turno extensas.

La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. Sí se indica que el modelo fue evaluado para su publicación bajo el Frontier Model Safety Framework de Amazon, con un informe de seguridad pendiente de publicación. Se recomienda el checkpoint BF16 para inferencia o ajuste fino con Hugging Face Transformers, y SGLang y vLLM ofrecen soporte desde el primer día.

## Capacidades

- Generación de texto conversacional en inglés.
- Ingeniería de software: resolución de tareas de código, parcheo y razonamiento sobre repositorios (DeepSWE 74,2 %, Terminal-Bench 4.0 46,2 %).
- Flujos agénticos de múltiples pasos y horizonte largo (Ultra Long Horizon 20,5 % en FMR-Bench).
- Razonamiento sobre contextos muy extensos gracias a la ventana de 1M tokens.
- Calidad de código evaluada mediante rúbrica (Code Quality 32,1 en FMR-Bench).
- Capacidad de operar en entornos de terminal y tareas de ingeniería reales (FMR-Bench AI SWE 65,4 %).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponible en la información proporcionada.
- Modo de razonamiento explícito (thinking): no disponible en la información proporcionada.

## Casos de uso

- Desarrollo de software asistido en producción: el modelo puede generar, revisar y parchear código en repositorios reales, con un 74,2 % en DeepSWE y un 65,4 % en tareas internas de ingeniería, lo que lo hace adecuado para pipelines de revisión automatizada y generación de parches.
- Agentes autónomos de larga duración: su ventana de 1M tokens y su rendimiento en Ultra Long Horizon (20,5 %) permiten mantener el estado de tareas que se extienden durante muchas iteraciones sin perder contexto.
- Automatización de operaciones en terminal: con un 46,2 % en Terminal-Bench 4.0, puede emplearse para tareas de administración de sistemas, ejecución de comandos y depuración guiada.
- Análisis de bases de código extensas: la ventana de 1M tokens permite cargar módulos completos o múltiples ficheros y razonar sobre dependencias sin fragmentar el contexto.
- Asistentes de atención al cliente técnicos: conversaciones multi-turno con contexto largo para soporte de producto y resolución de incidencias.
- Generación de documentación técnica y explicación de código: a partir de repositorios completos, el modelo puede producir documentación coherente con el estado real del código.
- Integración en pipelines de CI/CD: mediante SGLang o vLLM, puede desplegarse para revisar pull requests y sugerir correcciones automáticamente.

## Benchmarks y rendimiento

Resultados publicados en la model card (FMR-Bench es un benchmark interno de Amazon):

| Benchmark | Ergo | Kimi K3.1 Pro | GLM 5.3 | Mistral Large 4 | Muse Spark Open | Beam | Inkling 2 Small | Nemotron 3 Ultra |
|---|---|---|---|---|---|---|---|---|
| AI SWE (pass@1) | 65,4 | 58,6 | 44,3 | 39,4 | 28,1 | 26,4 | 51,3 | 4,1 |
| Ultra Long Horizon (pass@1) | 20,5 | 13,1 | 9,7 | 7,5 | 1,2 | 0,8 | 6,0 | 0,0 |
| Code Quality (rúbrica) | 32,1 | 28,1 | 19,7 | 20,4 | 8,3 | no disponible | no disponible | no disponible |

Además, la model card reporta 74,2 % en DeepSWE, 31,5 % en FrontierSWE v2 y 46,2 % en Terminal-Bench 4.0. No se han publicado resultados de MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint MXFP4 ocupa 626 GB, por lo que requiere al menos ~640 GB de memoria agregada; el MXFP8 ocupa 1,17 TB y el BF16 2,22 TB.
- GPU recomendadas: no cabe en una sola GPU consumer; requiere nodos multi-GPU de clase数据中心 (A100, H100, H200) o instancias equivalentes en la nube.
- GPU consumer: no es viable en RTX 4090 ni en ninguna GPU consumer individual por el tamaño del modelo.
- Opciones de despliegue: SGLang y vLLM con soporte desde el primer día; Hugging Face Transformers para inferencia y ajuste fino con el checkpoint BF16; Amazon Bedrock como servicio gestionado.
- Latencia y throughput: más de 400 tokens de salida por segundo en Amazon Bedrock; el modo Turbo alcanza 2.200 tokens por segundo en vista previa limitada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | AI SWE | Ultra Long Horizon | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Amazon Ergo | 1,1 B totales / 55 B activos | 1M | 65,4 | 20,5 | Amazon Ergo Open Weight | HF + Bedrock |
| Kimi K3.1 Pro | no disponible | no disponible | 58,6 | 13,1 | no disponible | no disponible |
| GLM 5.3 | no disponible | no disponible | 44,3 | 9,7 | no disponible | no disponible |
| Mistral Large 4 | no disponible | no disponible | 39,4 | 7,5 | no disponible | no disponible |

Los datos de parámetros, contexto y licencia de los modelos comparados no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Idiomas: solo se declara soporte de inglés; el rendimiento en castellano u otros idiomas no está documentado.
- Sesgos: no se detallan sesgos conocidos en la model card; el informe de seguridad (Ergo Frontier Model Safety Report) está pendiente de publicación.
- Alucinación: no se proporcionan métricas específicas de tasa de alucinación; como todo modelo generativo, existe riesgo en tareas de código y razonamiento factual.
- Licencia: la Amazon Ergo Open Weight License es una licencia "other"; deben revisarse sus términos para uso comercial antes de desplegar en producción.
- Contexto: aunque la ventana es de 1M tokens, no se documenta el rendimiento degradado a longitudes extremas.
- Producción: el tamaño del modelo (626 GB en MXFP4) exige infraestructura multi-GPU significativa; el despliegue en hardware propio no es trivial.
- Datos de entrenamiento: no se especifican tokens, composición del dataset ni proceso de alineación, lo que limita la evaluación independiente.

## Enlaces

- Hugging Face (MXFP4): https://huggingface.co/SDSVTradetechllp/Ergo
- Modelo base BF16: https://huggingface.co/Amazon-FMR/Ergo-bf16
- MXFP8: https://huggingface.co/Amazon-FMR/Ergo-mxfp8
- Blog de lanzamiento: https://www.aboutamazon.com/amazon-ergo
- Amazon Bedrock: https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-ergo-1-0.html
- Licencia: https://huggingface.co/Amazon-FMR/Ergo/blob/main/LICENSE.md
- SGLang: https://docs.sglang.io/cookbook/autoregressive/Amazon/Ergo
- vLLM: https://recipes.vllm.ai/Amazon-FMR/Ergo
- X de Amazon FMR: https://x.com/AmazonFMR
