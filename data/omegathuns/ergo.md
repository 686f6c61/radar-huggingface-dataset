# omegathuns/Ergo

## Resumen

Amazon Ergo es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por Amazon Frontier Model Research (Amazon-FMR), orientado especificamente a ingenieria de software y flujos de trabajo agenticos. Con 1,1 billones de parametros totales y 55.000 millones de parametros activos por token, Ergo esta disenado para abordar tareas complejas y de larga duracion manteniendo una latencia y un coste reducidos. Su ventana de contexto alcanza 1.048.576 tokens (1M), lo que lo situa en la categoria de modelos de contexto ultralargo.

La version publicada en `omegathuns/Ergo` es una cuantizacion MXFP4 (8-bit) del checkpoint oficial `Amazon-FMR/Ergo-bf16`, con un tamano de repositorio de 626,1 GB frente a los 2,22 TB del BF16 original. El modelo se distribuye bajo la licencia propietaria amazon-ergo-open-weight-license y solo declara soporte para ingles. Su relevancia actual reside en que combina un rendimiento puntero en benchmarks de ingenieria de software con una velocidad de inferencia superior a 400 tokens por segundo en Amazon Bedrock, lo que lo hace competitivo tanto en despliegue cloud como en infraestructura propia mediante SGLang y vLLM.

La arquitectura es transformer con mezcla de expertos, y el modelo esta pensado para tareas de razonamiento multi-paso, uso de herramientas y ejecucion de tareas de codigo de horizonte largo. Amazon lo presenta como un modelo "frontier open-weights" para workflows agenticos, con evaluacion de seguridad bajo el Frontier Model Safety Framework de la compania.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) |
| Parametros totales | 1.105.550.933.760 (1,1 billones) |
| Parametros activos | 55.000 millones |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | MXFP4 (8-bit), MXFP8, BF16 |
| Idiomas soportados | Ingles (en) |
| Licencia | amazon-ergo-open-weight-license |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

Ergo es un modelo transformer con arquitectura de mezcla de expertos: 1,1 billones de parametros totales de los que se activan 55.000 millones por token, lo que reduce el coste computacional de inferencia en comparacion con un modelo denso del mismo tamano. La model card no detalla el numero de expertos, el ratio de activacion ni la composicion del dataset de entrenamiento, ni especifica si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones de atencion (atencion lineal, decodificacion especulativa) mas alla de la ventana de 1M tokens.

El modelo se publica en tres precisiones: MXFP4 (626 GB), MXFP8 (1,17 TB) y BF16 (2,22 TB). Para inferencia o ajuste fino con Hugging Face Transformers, la model card recomienda usar el checkpoint BF16. SGLang y vLLM dan soporte a Ergo desde el primer dia. Los parametros de muestreo recomendados son temperature 1.0, top_p 0.99 y max_tokens de hasta 131.072 (128K).

## Capacidades

- Generacion de texto y conversacion multi-turno con contexto de hasta 1M tokens.
- Ingenieria de software: resolucion de tareas de codigo, parcheo de repositorios y trabajo en terminales (Terminal-Bench 4.0, DeepSWE, FrontierSWE v2).
- Razonamiento agentico de horizonte largo: ejecucion de tareas complejas de multiples pasos (Ultra Long Horizon).
- Uso de herramientas y function calling, segun el tag `endpoints_compatible` y el enfoque agentico del modelo.
- Flujos de trabajo de codigo en produccion con integracion en SGLang y vLLM.
- Capacidades multilingues limitadas al ingles (unico idioma declarado).
- Modo turbo en Amazon Bedrock con hasta 2.200 tokens de salida por segundo (preview limitado).

## Casos de uso

- Atencion al cliente automatizada: la ventana de 1M tokens permite mantener conversaciones multi-turno con historial extenso y documentacion de producto sin truncar el contexto, manteniendo coherencia a lo largo de sesiones largas.
- Generacion de codigo en produccion: el modelo puede integrarse en pipelines de CI/CD para generar parches, revisar pull requests y corregir errores, apoyandose en su rendimiento en DeepSWE (74,2%) y su soporte de tool calling.
- Agentes autonomos de ingenieria de software: con 46,2% en Terminal-Bench 4.0 y 31,5% en FrontierSWE v2, es adecuado para agentes que operan terminales, ejecutan comandos y resuelven incidencias de repositorio de forma autonoma.
- Migracion y refactorizacion de codebases grandes: la ventana de 1M tokens permite cargar modulos completos o varios ficheros relacionados y razonar sobre dependencias sin fragmentar el contexto.
- Asistentes de documentacion tecnica: puede generar y mantener documentacion de API a partir de codigo fuente extenso, con coherencia entre secciones gracias al contexto largo.
- Analisis de logs y diagnostico de fallos: el modelo puede procesar trazas y logs de gran volumen en una sola pasada y proponer causas raiz y correcciones.
- Despliegue en Bedrock con retencion cero de datos: para organizaciones que requieren que Amazon no almacene prompts ni salidas y que el modelo corra sobre AWS Nitro con acceso cero de operadores.

## Benchmarks y rendimiento

Resultados publicados en la model card (pass@1 salvo indicacion):

| Benchmark | Ergo | Kimi K3.1 Pro | GLM 5.3 | Mistral Large 4 | Muse Spark Open | Beam | Inkling 2 Small | Nemotron 3 Ultra |
|---|---|---|---|---|---|---|---|---|
| FMR-Bench AI SWE (pass@1) | 65,4 | 58,6 | 44,3 | 39,4 | 28,1 | 26,4 | 51,3 | 4,1 |
| FMR-Bench Ultra Long Horizon (pass@1) | 20,5 | 13,1 | 9,7 | 7,5 | 1,2 | 0,8 | 6,0 | 0,0 |
| FMR-Bench Code Quality (rubric score) | 32,1 | 28,1 | 19,7 | 20,4 | 8,3 | no disponible | no disponible | no disponible |
| DeepSWE | 74,2 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| FrontierSWE v2 | 31,5 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| Terminal-Bench 4.0 | 46,2 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card solo incluye la comparativa completa para los tres benchmarks de FMR-Bench; para DeepSWE, FrontierSWE v2 y Terminal-Bench 4.0 unicamente se publica el resultado de Ergo.

## Requisitos de hardware

- VRAM estimada para MXFP4 (8-bit): aproximadamente 626 GB de pesos, mas overhead de KV cache; requiere multiples GPU de 80 GB (al menos 8x H100/A100 de 80 GB) para caber con margen.
- VRAM estimada para BF16: 2,22 TB de pesos; necesita un nodo multi-GPU de gran escala (por ejemplo, 28x H100 de 80 GB o equivalente) o infraestructura distribuida.
- MXFP8: 1,17 TB de pesos; requiere al menos 15x GPU de 80 GB.
- No cabe en GPU de consumo (RTX 4090, 24 GB) ni en configuraciones de una sola GPU.
- Opciones de despliegue: SGLang y vLLM con soporte desde el primer dia; Hugging Face Transformers para inferencia y ajuste fino con el checkpoint BF16.
- Throughput: mas de 400 tokens de salida por segundo en Amazon Bedrock; el modo turbo alcanza 2.200 tokens por segundo en preview limitado.
- Latencia y throughput en hardware propio: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | FMR-Bench AI SWE | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Amazon Ergo | 1,1 B totales / 55 B activos | 1M | 65,4 | amazon-ergo-open-weight-license | Hugging Face, Bedrock |
| Kimi K3.1 Pro | no disponible | no disponible | 58,6 | no disponible | no disponible |
| GLM 5.3 | no disponible | no disponible | 44,3 | no disponible | no disponible |
| Mistral Large 4 | no disponible | no disponible | 39,4 | no disponible | no disponible |
| Nemotron 3 Ultra | no disponible | no disponible | 4,1 | no disponible | no disponible |

Los datos de parametros, contexto y licencia de los modelos comparados no aparecen en la informacion proporcionada; solo se dispone de sus resultados en los benchmarks de FMR-Bench.

## Limitaciones y advertencias

- Solo soporta ingles; no se declara capacidad multilingue.
- La licencia amazon-ergo-open-weight-license es propietaria y puede imponer restricciones al uso comercial; es necesario revisar el texto completo antes de desplegar en produccion.
- Riesgo de alucinacion inherente a los modelos generativos, especialmente en tareas de codigo donde una salida incorrecta puede compilar pero ser semanticamente erronea.
- Los benchmarks FMR-Bench son internos de Amazon y no han sido verificados de forma independiente; los resultados de DeepSWE, FrontierSWE v2 y Terminal-Bench 4.0 no incluyen comparativa con otros modelos.
- El modelo no esta disponible en cuantizaciones para hardware de consumo; el despliegue en propia infraestructura exige clusters multi-GPU de gran escala.
- La model card no documenta sesgos conocidos ni la composicion del dataset de entrenamiento, lo que dificulta evaluar riesgos especificos.
- El modo turbo (2.200 tokens/s) esta en preview limitado y su precio aun no se ha anunciado.
- La fecha de creacion del repositorio (2026-12-05) y el estado del modelo deben verificarse antes de adoptarlo en produccion.

## Enlaces

- Modelo en Hugging Face (MXFP4): https://huggingface.co/omegathuns/Ergo
- Modelo base BF16: https://huggingface.co/Amazon-FMR/Ergo-bf16
- Checkpoint MXFP8: https://huggingface.co/Amazon-FMR/Ergo-mxfp8
- Blog de lanzamiento: https://www.aboutamazon.com/amazon-ergo
- Model card en Amazon Bedrock: https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-ergo-1-0.html
- Licencia: https://huggingface.co/Amazon-FMR/Ergo/blob/main/LICENSE.md
- Receta de vLLM: https://recipes.vllm.ai/Amazon-FMR/Ergo
- Cookbook de SGLang: https://docs.sglang.io/cookbook/autoregressive/Amazon/Ergo
- Perfil de X de Amazon FMR: https://x.com/AmazonFMR
