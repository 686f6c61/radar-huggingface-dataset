# Xylolabs/Ministral-3-14B-Instruct-2512-MLX-4bit

## Resumen

Ministral-3-14B-Instruct-2512-MLX-4bit es una cuantizacion de 4 bits en formato MLX del modelo Ministral-3-14B-Instruct-2512-BF16 de Mistral AI, publicada por Xylolabs. El modelo base tiene 14 mil millones de parametros y esta orientado a generacion de texto conversacional e instrucciones. Esta version concreta esta disenada para ejecutarse en Apple Silicon mediante el framework MLX, con pesos en formato safetensors y una mezcla de precisiones (4, 6 y 8 bits) calibrada con el metodo Hessian OBS.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 14B en equipos Apple con 16 GB de memoria unificada, algo inviable con los pesos BF16 originales (que superarian los 28 GB). El repositorio ocupa 7,8 GB y la model card reporta una divergencia KL media de 0,028965 frente a la referencia BF16 en WikiText-2, con una tasa de acuerdo top-1 del 91,38 %.

Es importante senalar que esta ficha se basa en la informacion disponible del repositorio de cuantizacion; muchos detalles del modelo base (datos de entrenamiento, benchmarks estandar, idiomas) no estan presentes en la informacion proporcionada y se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (mistral3, segun tags del repositorio) |
| Parametros totales | 14B (segun nombre del modelo; recuento sin verificar) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32K (segun tabla de hardware de la model card) |
| Tipos de cuantizacion | 4-bit/6-bit/8-bit mixta (afina g=64, normas/escalas/sesgos en BF16); cuantizacion OBS con calibracion Hessian |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX, libreria mlx) |

## Arquitectura y entrenamiento

La arquitectura del modelo base es de tipo transformer, identificada en los tags del repositorio como "mistral3". No se dispone en la informacion proporcionada de detalles sobre el numero de capas, dimensiones de atencion, mecanismos de atencion (por ejemplo, atencion lineal o sliding window), ni sobre el proceso de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO). Tampoco se indica si el modelo emplea decodificacion especulativa u otras optimizaciones de inferencia.

La innovacion tecnica destacable de esta version concreta es el proceso de cuantizacion: se aplica una cuantizacion mixta de 4, 6 y 8 bits con calibracion basada en el metodo Hessian OBS (Optimal Brain Surgeon), manteniendo normas, escalas y sesgos en BF16. La model card reporta metricas de fidelidad frente a la referencia BF16: divergencia KL media de 0,028965 y acuerdo top-1 del 91,38 % en WikiText-2, y 0,023139 de KL con 92,43 % de acuerdo top-1 en prosa reservada (held-out). Para comparar, la version de 8 bits del mismo autor obtiene 0,013054 de KL y 95,48 % de acuerdo top-1 en WikiText-2.

## Capacidades

- Generacion de texto conversacional e instrucciones (pipeline text-generation, tags conversational).
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base Instruct, aunque no se detallan en la informacion disponible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (los idiomas no estan listados).
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.
- Ejecucion optimizada en Apple Silicon mediante MLX (ml-explore/mlx-lm).

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede gestionar conversaciones multi-turno con una ventana de contexto de 32K tokens, ejecutandose integramente en un MacBook Air o Mac mini con 16 GB de memoria unificada, sin necesidad de conexion a la nube.
- Generacion de codigo en entornos de desarrollo locales: al ser una cuantizacion 4-bit de un modelo Instruct de 14B, es adecuado para autocompletado y generacion de codigo en IDE sobre Apple Silicon, manteniendo la privacidad del codigo fuente.
- Prototipado rapido de aplicaciones de IA en portatiles: desarrolladores que necesitan probar prompts y flujos conversacionales sin acceso a GPU dedicada pueden usar `mlx_lm.generate` directamente desde linea de comandos.
- Procesamiento de documentos largos: con 32K de contexto, el modelo puede resumir o extraer informacion de documentos extensos en local, util para analisis de contratos o informes en equipos con 24 GB o mas de memoria unificada.
- Inferencia offline en entornos sin conectividad: al ejecutarse localmente con MLX, es util en escenarios de campo o entornos aislados donde no se permite enviar datos a servicios externos.
- Evaluacion comparativa de cuantizaciones: investigadores pueden usar esta version junto con la de 8 bits del mismo autor para medir el impacto de la cuantizacion en tareas concretas, gracias a las metricas KL y top-1 publicadas.

## Benchmarks y rendimiento

La model card proporciona metricas de fidelidad de la cuantizacion frente a la referencia BF16, no benchmarks de tareas estandar (MMLU, HumanEval, GSM8K):

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit OBS | 7,82 GB | 0,028965 | 91,38 % | 0,023139 | 92,43 % |
| Xylolabs MLX 8-bit | 14,35 GB | 0,013054 | 95,48 % | 0,007901 | 96,58 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 7,8 GB; la model card indica que cabe en equipos Apple con 16 GB de memoria unificada con contexto de 32K.
- GPU recomendadas: Apple Silicon (MacBook Air, MacBook Pro, Mac mini, Mac Studio, Mac Studio Ultra), segun la tabla de hardware de la model card.
- Cabe en consumer GPU: si, en equipos Apple con 16 GB o mas de memoria unificada. No se proporciona informacion sobre GPUs NVIDIA.
- Opciones de despliegue: MLX (ml-explore/mlx-lm) mediante `mlx_lm.generate`. No se indica soporte para vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

Tabla de hardware de la model card:

| Hardware | Memoria unificada | Ajuste | Contexto |
|---|---:|---|---:|
| MacBook Air / Mac mini | 16 GB | Ministral-3-14B-Instruct-2512-MLX-4bit | 32K |
| MacBook Pro / Mac mini | 24 GB | Ministral-3-14B-Instruct-2512-MLX-4bit | 32K |
| MacBook Pro | 36 GB | Ministral-3-14B-Instruct-2512-MLX-4bit | 32K |
| MacBook Pro / Mac mini | 48 GB | Ministral-3-14B-Instruct-2512-MLX-4bit | 32K |
| MacBook Pro / Mac Studio | 64 GB | Ministral-3-14B-Instruct-2512-MLX-4bit | 32K |
| Mac Studio | 128 GB | Ministral-3-14B-Instruct-2512-MLX-4bit | 32K |
| Mac Studio Ultra | 256 GB | Ministral-3-14B-Instruct-2512-MLX-4bit | 32K |

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Ministral-3-14B-Instruct-2512-MLX-4bit | 14B (sin verificar) | 32K | MLX safetensors 4-bit | apache-2.0 | Hugging Face (297 descargas) |
| Xylolabs/Ministral-3-14B-Instruct-2512-MLX-8bit | 14B (sin verificar) | 32K | MLX safetensors 8-bit | apache-2.0 | Hugging Face |
| mistralai/Ministral-3-14B-Instruct-2512-BF16 | 14B (sin verificar) | no disponible | BF16 safetensors | apache-2.0 | Hugging Face |

La comparativa se limita a las variantes del mismo modelo base disponibles en la informacion proporcionada. No se dispone de datos de benchmarks de tareas para comparar con modelos de otros autores.

## Limitaciones y advertencias

- La cuantizacion a 4 bits introduce perdida de fidelidad: 0,028965 de divergencia KL y 91,38 % de acuerdo top-1 en WikiText-2 frente a BF16, lo que puede degradar tareas sensibles a precision.
- No se dispone de informacion sobre sesgos conocidos del modelo base ni sobre su comportamiento en idiomas distintos del ingles.
- Riesgo de alucinacion: no se proporcionan datos especificos; se aplican las limitaciones generales de los modelos de lenguaje.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero el modelo base y sus condiciones deben verificarse en el repositorio de Mistral AI.
- El modelo esta orientado exclusivamente a Apple Silicon con MLX; no es directamente desplegable en GPUs NVIDIA ni en frameworks como vLLM o llama.cpp.
- El recuento de parametros no esta verificado y no debe inferirse el tamano exacto de pesos ni la VRAM a partir de el.
- El repositorio tiene pocas descargas (297) y 0 likes, por lo que la validacion comunitaria es limitada.
- La model card no documenta los datos de entrenamiento del modelo base, lo que dificulta evaluar riesgos de contaminacion o sesgos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Ministral-3-14B-Instruct-2512-MLX-4bit
- Modelo base: https://huggingface.co/mistralai/Ministral-3-14B-Instruct-2512-BF16
- Variante 8-bit: https://huggingface.co/Xylolabs/Ministral-3-14B-Instruct-2512-MLX-8bit
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/ministral-3-14b-instruct-2512-mlx-4bit/
- Libreria MLX-LM: https://github.com/ml-explore/mlx-lm
- Repositorio Xylolabs (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
