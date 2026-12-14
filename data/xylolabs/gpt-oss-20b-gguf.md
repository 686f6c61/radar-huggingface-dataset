# Xylolabs/gpt-oss-20b-GGUF

## Resumen

Xylolabs/gpt-oss-20b-GGUF es una cuantizacion en formato GGUF del modelo openai/gpt-oss-20b, publicada por Xylolabs. El modelo base es el GPT-OSS de 20B de OpenAI, una arquitectura de mezcla de expertos (MoE) disenada para razonamiento y generacion de texto, liberada bajo licencia Apache 2.0. Esta version GGUF esta pensada para ejecutarse con llama.cpp en CUDA, Metal o CPU, lo que facilita su despliegue en hardware de consumo y entornos sin infraestructura de GPU dedicada.

El repositorio incluye dos ficheros de pesos: una variante BF16 de 13,79 GB y una variante MXFP4 de 12,11 GB, ademas de una importance matrix (imatrix) de 56,18 MB usada para guiar la cuantizacion. Segun la model card, los expertos MoE conservan los pesos MXFP4 originales, mientras que las tensiones de atencion, embedding y LM head son BF16 en el fichero BF16 y Q8_0 en el fichero MXFP4; las normas, sesgos y el router permanecen en F32.

La relevancia de esta ficha radica en que ofrece una via practica para ejecutar localmente un modelo MoE de ~20,9 mil millones de parametros con calidad cercana al original, con metricas de divergencia KL y acuerdo top-1 publicadas frente a los pesos de referencia. Es una opcion util para desarrolladores que necesitan inferencia local con contexto de hasta 32.768 tokens y compatibilidad con el ecosistema llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), segun el modelo base openai/gpt-oss-20b |
| Parametros totales | 20.914.757.184 (~20,9 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (valor de ejemplo en el comando de la model card con `-c 32768`) |
| Tipos de cuantizacion | BF16 (13,79 GB) y MXFP4 (12,11 GB); expertos MoE en MXFP4, atencion/embedding/LM head en BF16 o Q8_0, normas/sesgos/router en F32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) de OpenAI. Esta version GGUF preserva la estructura MoE original: los pesos de los expertos se mantienen en MXFP4, mientras que el resto de componentes se almacenan en precisiones superiores (BF16 o Q8_0 para atencion, embedding y LM head; F32 para normas, sesgos y router). Esta mezcla de precisiones busca conservar la fidelidad del modelo original reduciendo el tamano del fichero.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base. La model card de esta cuantizacion se centra en el proceso de conversion a GGUF y en la evaluacion de la perdida de calidad mediante divergencia KL y acuerdo top-1, no en el entrenamiento original. La innovacion tecnica destacable de esta publicacion es el uso de una importance matrix (imatrix) para guiar la cuantizacion y la aplicacion de OBS/GPTQ en la variante MXFP4 (actualizacion del 2026-12-06).

## Capacidades

- Generacion de texto conversacional y no conversacional (pipeline text-generation).
- Razonamiento y respuesta multi-turno, segun el modelo base GPT-OSS.
- Ejecucion local mediante llama.cpp en CUDA, Metal o CPU.
- Compatibilidad con servidor llama.cpp (`llama-server`) y plantillas Jinja (`--jinja`).
- Soporte de contexto de hasta 32.768 tokens en la configuracion de ejemplo.
- Capacidades de codigo, matematicas y tool calling: no confirmadas en la informacion disponible para esta cuantizacion; dependen del modelo base openai/gpt-oss-20b.

## Casos de uso

- Inferencia local en estaciones de trabajo: ejecutar el modelo con llama.cpp en GPU consumer o CPU para prototipado y pruebas sin depender de APIs externas, usando el fichero MXFP4 de 12,11 GB.
- Asistentes conversacionales autoalojados: desplegar `llama-server` con contexto de 32.768 tokens para gestionar conversaciones multi-turno en entornos con requisitos de privacidad.
- Evaluacion de calidad de cuantizaciones: utilizar las metricas KL y top-1 publicadas para comparar el impacto de BF16 frente a MXFP4 antes de decidir el fichero a desplegar en produccion.
- Despliegue en hardware Apple Silicon: aprovechar el soporte Metal de llama.cpp para ejecutar el modelo en equipos Mac con memoria unificada.
- Experimentacion en investigacion: reproducir resultados con la imatrix incluida y comparar con los pesos de referencia del modelo base.
- Integracion en pipelines de generacion de texto: usar el formato GGUF con librerias compatibles (llama-cpp-python, servidores compatibles con endpoints) para tareas de generacion por lotes.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de la cuantizacion frente a los pesos de referencia (expertos MXFP4, resto BF16) sobre WikiText-2, chat y texto reservado (40/20/20 fragmentos de 512 tokens):

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs BF16 | 13,79 GB | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| Xylolabs MXFP4 | 12,11 GB | 0,064593 | 84,72% | 0,084704 | 84,99% | 0,063324 | 87,78% |

No se han publicado en la informacion disponible resultados de benchmarks de capacidades (MMLU, HumanEval, GSM8K, etc.) para esta cuantizacion.

## Requisitos de hardware

- VRAM estimada: al menos ~12,11 GB para el fichero MXFP4 y ~13,79 GB para el BF16, mas overhead de contexto y KV cache.
- GPU recomendadas: A100, H100 para despliegue de alta concurrencia; RTX 4090 (24 GB) y RTX 3090 (24 GB) para uso en una sola GPU consumer de gama alta.
- Cabe en GPU consumer: si, en tarjetas con 16-24 GB de VRAM para el fichero MXFP4; el BF16 requiere al menos 16 GB y margen adicional.
- Opciones de despliegue: llama.cpp (`llama-server`), llama-cpp-python y otros frontends compatibles con GGUF; requiere llama.cpp `caea914e9d05153aa32b96a846dca543e7cb16be` o posterior.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Xylolabs/gpt-oss-20b-GGUF | ~20,9 B (MoE) | 32.768 | Apache 2.0 | GGUF | Cuantizacion BF16/MXFP4 con imatrix |
| openai/gpt-oss-20b (modelo base) | ~20,9 B (MoE) | no disponible | Apache 2.0 | safetensors (original) | Pesos de referencia |
| Otras cuantizaciones GGUF de gpt-oss-20b | ~20,9 B (MoE) | no disponible | Apache 2.0 | GGUF | no disponible |

No se dispone de datos de rendimiento de modelos alternativos en la informacion proporcionada para una comparativa cuantitativa.

## Limitaciones y advertencias

- La cuantizacion introduce perdida de calidad: la variante MXFP4 presenta KL de 0,064593 en WikiText-2 y acuerdo top-1 del 84,72%, por debajo de los pesos de referencia.
- No se dispone de informacion sobre sesgos del modelo base ni de esta cuantizacion.
- Riesgo de alucinacion inherente a los modelos generativos; no cuantificado en la informacion disponible.
- Idiomas soportados no especificados; el rendimiento multilingue no esta documentado.
- Licencia Apache 2.0 permite uso comercial, pero la model card remite a `LICENSE`, `USAGE_POLICY` y `NOTICE`, que deben revisarse.
- Requiere una version concreta de llama.cpp o posterior; versiones anteriores pueden no cargar correctamente el modelo.
- El contexto de 32.768 tokens es un valor de ejemplo en el comando de la model card, no una especificacion oficial del limite maximo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gpt-oss-20b-GGUF
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Repositorio del autor (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: https://huggingface.co/Xylolabs/gpt-oss-20b-GGUF/blob/main/BENCHMARKS.md
- Grafico de KL media: https://huggingface.co/Xylolabs/gpt-oss-20b-GGUF/resolve/main/accuracy-mean-kl-dark.png
- Grafico de acuerdo top-1: https://huggingface.co/Xylolabs/gpt-oss-20b-GGUF/resolve/main/accuracy-top1-dark.png
