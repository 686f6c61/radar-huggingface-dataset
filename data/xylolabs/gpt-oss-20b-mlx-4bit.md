# Xylolabs/gpt-oss-20b-MLX-4bit

## Resumen

gpt-oss-20b-MLX-4bit es una cuantizacion a 4 bits en formato MLX del modelo openai/gpt-oss-20b, publicada por Xylolabs. El modelo original es un transformer de tipo Mixture of Experts (MoE) desarrollado por OpenAI bajo licencia Apache 2.0, disenado para generacion de texto, razonamiento y uso conversacional. Esta version concreta traduce los pesos a un formato optimizado para Apple Silicon mediante la libreria MLX, lo que permite ejecutar el modelo en Macs con memoria unificada sin necesidad de GPUs dedicadas.

El interes de esta ficha radica en que combina dos factores poco habituales: por un lado, la licencia Apache 2.0 del modelo base, que permite uso comercial sin restricciones adicionales; por otro, la cuantizacion a 4 bits con un sesgo controlado. El autor reporta una divergencia KL de 0.114787 sobre WikiText-2 y un acuerdo top-1 del 78.07% respecto a los pesos de referencia, lo que situa esta cuantizacion por encima de otras alternativas de 4 bits del ecosistema MLX (MXFP4-Q4 reporta KL de 0.641462 y top-1 del 41.38%).

El modelo cuenta con 20.914.755.648 parametros totales y un repositorio de 11.5 GB. Esta pensado para desarrolladores que trabajan en macOS y necesitan inferencia local de un modelo de razonamiento de tamano medio sin depender de servicios en la nube. La ausencia de datos publicados sobre longitud de contexto, composicion del dataset de entrenamiento e idiomas soportados limita la evaluacion exhaustiva, pero la informacion disponible sobre precision de cuantizacion es inusualmente detallada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), segun el modelo base openai/gpt-oss-20b |
| Parametros totales | 20.914.755.648 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (MLX); el autor publica tambien una variante MLX 8-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), libreria mlx-lm 0.32.2 |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde al modelo base openai/gpt-oss-20b, un transformer con capas de mezcla de expertos (MoE). El autor de esta cuantizacion no detalla la configuracion interna (numero de capas, dimension del modelo, numero de expertos ni parametros activos por token), por lo que esos datos deben consultarse en la model card del modelo original. Los pesos de referencia del modelo base emplean expertos en formato MXFP4 y el resto de pesos en BF16, con un tamano de 13.76 GB.

El proceso de cuantizacion aplicado por Xylolabs va mas alla de una conversion ingenua a 4 bits. Segun las actualizaciones de la model card, el 2 de diciembre de 2026 se reajustaron los pesos de atencion afin y de la cabeza de salida mediante un metodo OBS (Optimal Brain Surgeon) ponderado por la matriz Hessiana, lo que redujo la divergencia KL de 0.354894 a 0.114787 en WikiText-2, de 0.704089 a 0.145192 en datos de chat y de 0.452159 a 0.115458 en texto retenido. Esta tecnica de calibracion explica la diferencia de calidad frente a cuantizaciones MXFP4-Q4 de terceros. No se dispone de informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens utilizados ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno, segun el pipeline declarado (text-generation, conversational).
- Razonamiento y uso como modelo de proposito general, heredado del modelo base gpt-oss-20b.
- Ejecucion local en Apple Silicon mediante MLX, sin dependencia de CUDA.
- Compatibilidad con la herramienta de linea de comandos `mlx_lm.generate` para pruebas rapidas.
- Capacidades de tool calling, agentes y modo thinking: no disponibles en la informacion proporcionada para esta cuantizacion concreta; deben verificarse en la model card del modelo base.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Inferencia local en Mac: desarrolladores con MacBook Pro o Mac Studio pueden ejecutar el modelo con `mlx-lm` aprovechando la memoria unificada, sin GPU dedicada ni conexion a servicios externos. El tamano de 11.47 GB encaja en configuraciones de 16 GB o mas.
- Prototipado de asistentes conversacionales: el pipeline conversational y la licencia Apache 2.0 permiten integrar el modelo en prototipos de atencion al cliente o asistentes internos sin coste de licencia.
- Evaluacion de cuantizaciones: investigadores que comparan tecnicas de cuantizacion pueden usar esta ficha como referencia, ya que el autor publica metricas KL y top-1 frente a BF16 y a alternativas MXFP4-Q4 y MXFP4-Q8.
- Generacion de texto en lote sobre macOS: el formato MLX permite procesar lotes de prompts en hardware Apple, util para tareas de resumen, clasificacion o extraccion de informacion en entornos de desarrollo locales.
- Desarrollo de aplicaciones offline: al ejecutarse localmente, el modelo es adecuado para escenarios con requisitos de privacidad o sin conectividad, como procesamiento de documentos sensibles en el propio dispositivo.
- Base para ajuste fino o experimentacion: el formato safetensors y la licencia permisiva facilitan partir de estos pesos para experimentos de investigacion, aunque la cuantizacion a 4 bits limita el ajuste fino directo.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad de cuantizacion (divergencia KL y acuerdo top-1) frente a los pesos de referencia, no benchmarks de tareas estandar como MMLU o HumanEval.

| Variante | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| MLX 4-bit (esta ficha) | 11.47 GB | 0.114787 | 78.07% | 0.145192 | 77.14% | 0.115458 | 77.76% |
| MLX 8-bit | 12.08 GB | 0.069925 | 85.13% | 0.103656 | 89.75% | 0.074301 | 83.04% |
| mlx-community MXFP4-Q8 | 12.08 GB | 0.088387 | 82.00% | 0.226985 | 84.39% | 0.096826 | 80.41% |
| mlx-community MXFP4-Q4 | 11.18 GB | 0.641462 | 41.38% | 3.073213 | 30.84% | 1.003017 | 31.53% |
| BF16 (referencia) | 13.76 GB | - | - | - | - | - | - |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 11.47 GB para los pesos en 4 bits; el modelo requiere memoria unificada suficiente para pesos, cache KV y overhead de MLX. Se recomienda un minimo de 16 GB de memoria unificada.
- GPU recomendadas: Apple Silicon (series M1, M2, M3, M4 y variantes Pro, Max y Ultra). No es compatible con CUDA de forma nativa; para GPUs NVIDIA seria necesario convertir los pesos a otro formato.
- Cabe en consumer GPU: si, en equipos Apple con 16 GB o mas de memoria unificada; en el ecosistema NVIDIA no aplica directamente por el formato MLX.
- Opciones de despliegue: `mlx-lm` version 0.32.2 (requerida explicitamente por el autor). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Precision de cuantizacion |
|---|---|---|---|---|---|
| Xylolabs/gpt-oss-20b-MLX-4bit | 20.9B | no disponible | MLX 4-bit | Apache 2.0 | KL 0.114787 (WikiText-2), top-1 78.07% |
| mlx-community MXFP4-Q8 (gpt-oss-20b) | 20.9B (base) | no disponible | MLX 8-bit | Apache 2.0 | KL 0.088387, top-1 82.00% |
| mlx-community MXFP4-Q4 (gpt-oss-20b) | 20.9B (base) | no disponible | MLX 4-bit | Apache 2.0 | KL 0.641462, top-1 41.38% |
| openai/gpt-oss-20b (BF16) | 20.9B | no disponible | safetensors BF16 | Apache 2.0 | referencia |

La comparativa se limita a variantes del mismo modelo base, ya que no se dispone de datos de benchmarks de tareas que permitan contrastar con otros modelos de tamano similar. Frente a las alternativas MXFP4 de la comunidad, esta cuantizacion ofrece mejor fidelidad en 4 bits que MXFP4-Q4 y un tamano ligeramente menor que MXFP4-Q8, aunque con peor KL que esta ultima.

## Limitaciones y advertencias

- La cuantizacion a 4 bits introduce perdida de precision: el acuerdo top-1 del 77-78% implica que aproximadamente una de cada cuatro predicciones de token difiere de los pesos de referencia.
- La variante MLX 8-bit del mismo autor ofrece mejor fidelidad (top-1 83-90%) con solo 0.61 GB adicionales; para aplicaciones sensibles a la precision conviene evaluar esa opcion.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion ni limitaciones idiomaticas especificas de esta cuantizacion; deben consultarse en la model card de openai/gpt-oss-20b.
- El modelo esta ligado al ecosistema MLX y Apple Silicon; no es portable directamente a CUDA sin conversion de formato.
- La licencia Apache 2.0 permite uso comercial, pero el repositorio incluye archivos `USAGE_POLICY` y `NOTICE` que conviene revisar antes de desplegar en produccion.
- La fecha de creacion del repositorio (2026-11-26) y las actualizaciones posteriores indican un proyecto reciente con pocas descargas (342) y sin likes, lo que sugiere validacion limitada por parte de la comunidad.
- No se han publicado datos de longitud de contexto ni de idiomas soportados para esta cuantizacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gpt-oss-20b-MLX-4bit
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Libreria MLX: https://github.com/ml-explore/mlx
- Repositorio del metodo de cuantizacion del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Grafico de divergencia KL: https://huggingface.co/Xylolabs/gpt-oss-20b-MLX-4bit/resolve/main/accuracy-kl-dark.png
- Grafico de acuerdo top-1: https://huggingface.co/Xylolabs/gpt-oss-20b-MLX-4bit/resolve/main/accuracy-top1-dark.png
