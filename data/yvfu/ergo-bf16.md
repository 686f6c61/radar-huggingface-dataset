# yvfu/Ergo-bf16

## Resumen

Amazon Ergo es un modelo de lenguaje de pesos abiertos orientado a ingenieria de software y flujos de trabajo agenticos, desarrollado por Amazon. Se trata de un modelo de mezcla de expertos (MoE) de 1,1 billones de parametros totales con 55.000 millones de parametros activos y una ventana de contexto de 1 millon de tokens, disenado para tareas complejas y de larga duracion manteniendo velocidad y eficiencia de coste.

La relevancia de Ergo radica en su combinacion de escala, contexto extenso y rendimiento en tareas de programacion agentica: la model card reporta 74,2% en DeepSWE, 31,5% en FrontierSWE v2, 46,2% en Terminal-Bench 4.0 y 65,4% en FMR-Bench AI SWE (benchmark interno de tareas reales de ingenieria). Ademas, se distribuye en tres precisiones (MXFP4, MXFP8 y BF16) y cuenta con soporte de dia uno en SGLang y vLLM, asi como disponibilidad en Amazon Bedrock.

El repositorio analizado, `yvfu/Ergo-bf16`, es un espejo del checkpoint BF16 publicado por el autor original (`Amazon-FMR/Ergo-bf16`), con un tamano de repositorio de 2215,8 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), transformer; detalles internos no disponibles |
| Parametros totales | 1.105.550.933.760 (1,1 billones) |
| Parametros activos | 55.000 millones |
| Longitud de contexto | 1 millon de tokens |
| Tipos de cuantizacion | BF16 (este repositorio), MXFP8 (1,17 TB), MXFP4 (626 GB) |
| Idiomas soportados | Ingles (en) |
| Licencia | amazon-ergo-open-weight-license (licencia de pesos abiertos de Amazon) |
| Formato de pesos | safetensors (libreria transformers) |
| Tamano del repositorio | 2215,8 GB (BF16) |
| Pipeline | text-generation |
| Descargas / likes (Hub) | 0 / 0 |

## Arquitectura y entrenamiento

Ergo es un modelo de mezcla de expertos (MoE) con 1,1 billones de parametros totales y 55.000 millones de parametros activos por token. La model card no detalla el numero de expertos, el mecanismo de enrutamiento ni la estructura exacta de capas, por lo que estos datos se consideran no disponibles. El modelo se publica en tres formatos de precision: BF16 (recomendado para inferencia y ajuste fino con Hugging Face Transformers), MXFP8 y MXFP4 (estos dos con menor huella de memoria).

No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. La model card indica que el modelo fue evaluado para su publicacion bajo el Frontier Model Safety Framework de Amazon, con un informe de seguridad (Ergo Frontier Model Safety Report) anunciado como proximo. Tampoco se detallan innovaciones tecnicas internas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional y razonamiento de largo alcance (ventana de 1M de tokens).
- Ingenieria de software y programacion: resolucion de tareas de codigo reales, con resultados destacados en DeepSWE, FrontierSWE v2, Terminal-Bench 4.0 y FMR-Bench AI SWE.
- Flujos de trabajo agenticos y tareas de horizonte ultralargo (benchmark interno Ultra Long Horizon).
- Calidad de codigo medida mediante evaluacion por rubrica (FMR-Bench Code Quality).
- Soporte multilingue limitado al ingles segun los metadatos del Hub.
- Capacidad de ejecucion en entornos de terminal y tareas de ingenieria automatizada (segun los benchmarks Terminal-Bench y DeepSWE).
- Modo turbo en Amazon Bedrock con hasta 2200 tokens de salida por segundo (preview limitado).
- Soporte de tool calling / function calling: no disponible de forma explicita en la informacion proporcionada.

## Casos de uso

- Agentes de programacion autonomos: el modelo puede gestionar tareas de ingenieria de varias horas o pasos gracias a su ventana de 1M de tokens y su rendimiento en benchmarks agenticos como DeepSWE y Ultra Long Horizon.
- Automatizacion de tareas en terminal: adecuado para pipelines que requieren ejecutar comandos, interpretar salidas y corregir errores, dado su resultado del 46,2% en Terminal-Bench 4.0.
- Revision y mejora de calidad de codigo: su puntuacion de 32,1 en el rubric score de FMR-Bench lo hace util para tareas de refactorizacion y auditoria de codigo en repositorios grandes.
- Atencion al cliente tecnica multi-turno: la ventana de 1M de tokens permite mantener conversaciones extensas con historial completo de tickets y documentacion sin truncar contexto.
- Asistentes de desarrollo integrados en IDE o CI/CD: el soporte de SGLang y vLLM desde el primer dia facilita su despliegue como servicio de generacion de codigo en produccion.
- Procesamiento de repositorios completos: la combinacion de contexto largo y capacidad de codigo permite analizar y modificar codebases enteras en una sola pasada, util para migraciones o analisis de dependencias.
- Investigacion sobre modelos MoE a gran escala: el checkpoint BF16 y las variantes cuantizadas MXFP8/MXFP4 permiten estudiar el comportamiento de un modelo de 1,1T bajo distintas precisiones.

## Benchmarks y rendimiento

Resultados reportados en la model card (pass@1 salvo indicacion):

| Benchmark | Ergo | Kimi K3.1 Pro | GLM 5.3 | Mistral Large 4 | Muse Spark Open | Beam | Inkling 2 Small | Nemotron 3 Ultra |
|---|---|---|---|---|---|---|---|---|
| FMR-Bench AI SWE (interno) | **65,4** | 58,6 | 44,3 | 39,4 | 28,1 | 26,4 | 51,3 | 4,1 |
| FMR-Bench Ultra Long Horizon | **20,5** | 13,1 | 9,7 | 7,5 | 1,2 | 0,8 | 6,0 | 0,0 |
| FMR-Bench Code Quality (rubrica) | **32,1** | 28,1 | 19,7 | 20,4 | 8,3 | 5,4 | 26,6 | 1,4 |
| DeepSWE | 74,2 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| FrontierSWE v2 | 31,5 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| Terminal-Bench 4.0 | 46,2 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La tabla comparativa de la model card se corta tras la primera fila de DeepSWE, por lo que no constan los valores del resto de modelos en DeepSWE, FrontierSWE v2 y Terminal-Bench 4.0.

## Requisitos de hardware

- VRAM estimada para BF16: aproximadamente 2,2 TB de pesos en BF16 (tamano del repositorio 2215,8 GB), mas memoria para KV cache y activaciones; requiere clustering multi-GPU de gran escala.
- VRAM estimada para MXFP8: aproximadamente 1,17 TB de pesos.
- VRAM estimada para MXFP4: aproximadamente 626 GB de pesos.
- GPU recomendadas: dado el tamano, son necesarios nodos multi-GPU de clase datacenter (H100, B200 o equivalentes). No cabe en GPU de consumo (RTX 4090 o similares).
- Opciones de despliegue: SGLang y vLLM con soporte de dia uno; Hugging Face Transformers para inferencia y ajuste fino con el checkpoint BF16; Amazon Bedrock como servicio gestionado.
- Latencia y throughput: mas de 400 tokens de salida por segundo en Amazon Bedrock; el modo turbo alcanza 2200 tokens por segundo en preview limitado. No se detalla throughput para despliegue propio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento (FMR-Bench AI SWE) |
|---|---|---|---|---|---|
| Amazon Ergo | 1,1T totales / 55B activos (MoE) | 1M tokens | amazon-ergo-open-weight-license | Pesos abiertos en Hugging Face (MXFP4, MXFP8, BF16) y Amazon Bedrock | 65,4 |
| Kimi K3.1 Pro | no disponible | no disponible | no disponible | no disponible | 58,6 |
| GLM 5.3 | no disponible | no disponible | no disponible | no disponible | 44,3 |
| Mistral Large 4 | no disponible | no disponible | no disponible | no disponible | 39,4 |
| Inkling 2 Small | no disponible | no disponible | no disponible | no disponible | 51,3 |
| Nemotron 3 Ultra | no disponible | no disponible | no disponible | no disponible | 4,1 |

Los datos de parametros, contexto, licencia y disponibilidad de los modelos comparados no figuran en la informacion proporcionada; solo constan sus resultados en los benchmarks de la model card de Ergo.

## Limitaciones y advertencias

- Idiomas: los metadatos indican soporte exclusivo de ingles; el rendimiento en castellano u otros idiomas no esta documentado y previsiblemente sera inferior.
- Sesgos conocidos: no disponibles en la informacion proporcionada; la model card remite al Ergo Frontier Model Safety Report aun por publicar.
- Riesgo de alucinacion: no cuantificado en la documentacion disponible; como modelo generativo de gran escala, debe aplicarse validacion en tareas criticas.
- Licencia: `amazon-ergo-open-weight-license` (licencia de pesos abiertos con condiciones propias de Amazon); es imprescindible revisar el texto completo antes de uso comercial. No es una licencia permisiva estandar como Apache 2.0 o MIT.
- Requisitos de despliegue muy altos: incluso en MXFP4 (626 GB) es inviable en hardware de consumo; el uso local exige infraestructura de datacenter.
- Este repositorio (`yvfu/Ergo-bf16`) no es la fuente oficial de Amazon y no registra descargas ni likes; para produccion conviene referenciar los repositorios oficiales `Amazon-FMR/Ergo`, `Amazon-FMR/Ergo-mxfp8` y `Amazon-FMR/Ergo-bf16`.
- El modo turbo (2200 tokens/s) esta en preview limitado y sin precio anunciado.
- Soporte de tool calling y capacidades multimodales no documentados de forma explicita en la informacion disponible.

## Enlaces

- Repositorio analizado: https://huggingface.co/yvfu/Ergo-bf16
- Repositorio oficial BF16: https://huggingface.co/Amazon-FMR/Ergo-bf16
- Repositorio oficial MXFP8: https://huggingface.co/Amazon-FMR/Ergo-mxfp8
- Repositorio oficial MXFP4: https://huggingface.co/Amazon-FMR/Ergo
- Licencia: https://huggingface.co/Amazon-FMR/Ergo-bf16/blob/main/LICENSE.md
- Blog de lanzamiento: https://www.aboutamazon.com/amazon-ergo
- Model card en Amazon Bedrock: https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-ergo-1-0.html
- Receta de SGLang: https://docs.sglang.io/cookbook/autoregressive/Amazon/Ergo
- Receta de vLLM: https://recipes.vllm.ai/Amazon-FMR/Ergo
