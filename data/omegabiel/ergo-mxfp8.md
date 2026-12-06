# omegabiel/Ergo-mxfp8

## Resumen

Ergo es un modelo de lenguaje de tipo mixture-of-experts (MoE) desarrollado por Amazon (bajo la organizacion Amazon-FMR en Hugging Face), disenado especificamente para ingenieria de software y flujos de trabajo agenticos. Con 1,1 billones de parametros totales y 55 mil millones de parametros activos por token, Ergo apunta a tareas complejas y de larga duracion manteniendo un coste computacional por token relativamente bajo gracias a su arquitectura dispersa. Su ventana de contexto alcanza el millon de tokens, lo que lo situa en la categoria de modelos de contexto ultralargo.

La version aqui descrita, `omegabiel/Ergo-mxfp8`, es una cuantizacion en formato MXFP8 del checkpoint oficial `Amazon-FMR/Ergo-bf16`. Se trata, por tanto, de una redistribucion cuantizada del modelo base, no de un modelo entrenado de forma independiente. El repositorio ocupa aproximadamente 1,17 TB, lo que refleja el enorme tamano de un modelo de esta escala incluso tras aplicar cuantizacion de 8 bits en bloque.

Ergo resulta relevante porque combina un contexto de 1M tokens con un rendimiento destacado en benchmarks de ingenieria de software y tareas agenticas de horizonte largo, y porque Amazon lo ofrece tanto como pesos abiertos en Hugging Face como en Amazon Bedrock con precios publicados. La licencia es propietaria (amazon-ergo-open-weight-license), lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo mixture-of-experts (MoE) |
| Parametros totales | 1.139.373.801.216 (aprox. 1,1 billones) |
| Parametros activos | 55 mil millones por token |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | MXFP8 (esta version); el modelo base tambien se distribuye en MXFP4 y BF16 |
| Idiomas soportados | Ingles (en) |
| Licencia | amazon-ergo-open-weight-license (licencia "other", propietaria) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

Ergo es un transformer de tipo mixture-of-experts con 1,1 billones de parametros totales y 55 mil millones activos por token. Esta relacion de activacion (en torno al 5 % del total) es la que permite un throughput elevado pese al tamano del modelo: en Amazon Bedrock se reportan mas de 400 tokens de salida por segundo, y un "modo turbo" en preview limitada que alcanza los 2200 tokens por segundo. La ventana de contexto es de 1M tokens, orientada a tareas agenticas de larga duracion que acumulan historial extenso de herramientas, ficheros y trazas.

La informacion disponible no detalla la composicion del dataset de entrenamiento, el numero de tokens vistos ni si se aplicaron tecnicas de RLHF o DPO. La model card menciona que el modelo fue evaluado bajo el Frontier Model Safety Framework de Amazon, con un informe de seguridad pendiente de publicacion. Tampoco se especifican innovaciones de atencion (por ejemplo, atencion lineal o hibrida) mas alla de la propia arquitectura MoE. Para inferencia y fine-tuning con Transformers, el autor remite al checkpoint BF16, lo que sugiere que esta version MXFP8 esta pensada para despliegue en SGLang y vLLM.

## Capacidades

- Generacion de texto conversacional en ingles.
- Ingenieria de software: resolucion de tareas de codigo, parcheo de repositorios y trabajo sobre terminales, segun los benchmarks reportados (DeepSWE, FrontierSWE v2, Terminal-Bench 4.0).
- Flujos agenticos de horizonte largo: la ventana de 1M tokens y los resultados en Ultra Long Horizon indican capacidad para mantener estado a lo largo de muchas interacciones.
- Razonamiento multi-paso orientado a tareas de ingenieria.
- Integracion con herramientas de serving: soporte declarado en SGLang y vLLM desde el primer dia.
- Capacidades multilingues: limitadas al ingles segun la metadata del modelo.
- No se documentan en la informacion disponible capacidades de vision, audio ni un modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Agentes de ingenieria de software autonomos: el modelo puede recibir un repositorio, ejecutar comandos en terminal y aplicar parches de forma iterativa, apoyandose en los 1M tokens de contexto para retener el estado del proyecto a lo largo de sesiones largas.
- Revision y refactorizacion de codigo a gran escala: con contexto de un millon de tokens es viable cargar modulos completos o varios ficheros relacionados y pedir cambios coherentes entre ellos, reduciendo la perdida de contexto entre ficheros.
- Automatizacion de tareas de mantenimiento en CI/CD: integrado via vLLM o SGLang, puede generar parches y mensajes de commit o resolver fallos de build dentro de un pipeline, con el coste por token contenido que permite su naturaleza MoE.
- Asistencia en terminal y operaciones: los resultados en Terminal-Bench 4.0 lo hacen adecuado para agentes que interpretan salidas de shell y deciden el siguiente comando en entornos de desarrollo.
- Despliegue como API gestionada: a traves de Amazon Bedrock a 1 USD por millon de tokens de entrada y 3 USD por millon de salida, util para equipos que quieren el modelo sin gestionar infraestructura y con retencion cero de datos.
- Evaluacion de codigo y generacion de tests: el modelo puede analizar una base de codigo extensa y proponer suites de pruebas, aprovechando el contexto largo para cubrir dependencias entre modulos.
- Investigacion sobre agentes de horizonte largo: su rendimiento en Ultra Long Horizon lo convierte en una referencia para experimentos academicos sobre planificacion y memoria en agentes.

## Benchmarks y rendimiento

Datos reportados en la model card (pass@1 salvo donde se indique):

| Benchmark | Ergo | Kimi K3.1 Pro | GLM 5.3 | Mistral Large 4 | Muse Spark Open | Beam | Inkling 2 Small | Nemotron 3 Ultra |
|---|---|---|---|---|---|---|---|---|
| FMR-Bench AI SWE (pass@1) | 65,4 | 58,6 | 44,3 | 39,4 | 28,1 | 26,4 | 51,3 | 4,1 |
| FMR-Bench Ultra Long Horizon (pass@1) | 20,5 | 13,1 | 9,7 | 7,5 | 1,2 | 0,8 | 6,0 | 0,0 |
| FMR-Bench Code Quality (rubrica) | 32,1 | 28,1 | 19,7 | 20,4 | 8,3 | 5,4 | 26,6 | 1,4 |
| DeepSWE | 74,2 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| FrontierSWE v2 | 31,5 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| Terminal-Bench 4.0 | 46,2 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

Los resultados de DeepSWE, FrontierSWE v2 y Terminal-Bench 4.0 solo se ofrecen para Ergo en la informacion disponible; la tabla comparativa de la model card se centra en los benchmarks internos FMR-Bench. No se han publicado en la informacion disponible resultados de MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada: esta version MXFP8 ocupa aproximadamente 1,17 TB en disco, por lo que la inferencia requiere del orden de 1,2 TB de memoria agregada en GPU, mas overhead de activaciones y cache KV para contexto largo.
- GPU recomendadas: despliegue multi-GPU con aceleradores de centro de datos (H100, H200, B200 o A100 de 80 GB en configuraciones amplias); no es viable en una sola GPU consumer.
- GPU consumer: no cabe en ninguna GPU consumer individual; requeriria agregacion de muchas unidades y no es un escenario realista.
- Opciones de despliegue: SGLang y vLLM soportados de forma oficial; Transformers con el checkpoint BF16 para inferencia y fine-tuning; Amazon Bedrock como alternativa gestionada.
- Latencia y throughput: mas de 400 tokens de salida por segundo en Bedrock; modo turbo en preview limitada a 2200 tokens por segundo. No se publican cifras de latencia para despliegue propio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ergo (esta ficha) | 1,1 B totales / 55 B activos | 1M | 74,2 DeepSWE; 65,4 FMR-Bench AI SWE | amazon-ergo-open-weight-license (propietaria) | Pesos en HF (MXFP4, MXFP8, BF16) y Bedrock |
| Kimi K3.1 Pro | no disponible | no disponible | 58,6 FMR-Bench AI SWE | no disponible | no disponible |
| GLM 5.3 | no disponible | no disponible | 44,3 FMR-Bench AI SWE | no disponible | no disponible |
| Mistral Large 4 | no disponible | no disponible | 39,4 FMR-Bench AI SWE | no disponible | no disponible |

La informacion proporcionada solo permite comparar el rendimiento en los benchmarks FMR-Bench; no se detallan parametros, contexto ni licencia de los modelos competidores.

## Limitaciones y advertencias

- Idioma: el modelo solo declara soporte de ingles, por lo que su uso en castellano no esta garantizado ni evaluado.
- Licencia propietaria: la amazon-ergo-open-weight-license condiciona el uso comercial; es necesario revisar sus terminos antes de desplegar en produccion.
- Riesgo de alucinacion: como todo modelo generativo, puede producir codigo o afirmaciones plausibles pero incorrectas; en tareas de ingenieria conviene validar con tests y revision humana.
- Sesgos: no se documentan en la informacion disponible evaluaciones de sesgo.
- Contexto: aunque la ventana es de 1M tokens, el rendimiento efectivo en contextos muy largos no se detalla mas alla del benchmark Ultra Long Horizon.
- Esta version es una cuantizacion MXFP8 de terceros (omegabiel) del checkpoint oficial; puede presentar diferencias de calidad frente al BF16 original, y el autor remite al BF16 para fine-tuning.
- Requisitos de infraestructura muy elevados: 1,17 TB de pesos hacen inviable el despliegue fuera de clusters de GPU de centro de datos.
- El informe de seguridad del modelo esta pendiente de publicacion en el momento de redactar esta ficha.

## Enlaces

- Repositorio de esta version: https://huggingface.co/omegabiel/Ergo-mxfp8
- Modelo base BF16: https://huggingface.co/Amazon-FMR/Ergo-bf16
- Version MXFP4 oficial: https://huggingface.co/Amazon-FMR/Ergo
- Version MXFP8 oficial: https://huggingface.co/Amazon-FMR/Ergo-mxfp8
- Blog de lanzamiento: https://www.aboutamazon.com/amazon-ergo
- Model card en Amazon Bedrock: https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-ergo-1-0.html
- Licencia: https://huggingface.co/Amazon-FMR/Ergo-mxfp8/blob/main/LICENSE.md
- Receta de SGLang: https://docs.sglang.io/cookbook/autoregressive/Amazon/Ergo
- Receta de vLLM: https://recipes.vllm.ai/Amazon-FMR/Ergo
