# Xylolabs/Ministral-3-14B-Instruct-2512-MLX-4bit

## Resumen

Ministral-3-14B-Instruct-2512-MLX-4bit es una cuantizacion en 4 bits para Apple MLX del modelo mistralai/Ministral-3-14B-Instruct-2512-BF16, publicada por Xylolabs. Se trata de un modelo de generacion de texto conversacional de la familia Ministral 3 de Mistral AI, con 14B parametros en su version base, redistribuido en un formato optimizado para ejecucion en Apple Silicon mediante la libreria mlx-lm.

La relevancia de esta variante radica en que reduce el peso del repositorio a 7.82 GB mediante una cuantizacion mixta de 4/6/8 bits con escalas y sesgos en BF16, lo que permite ejecutar el modelo en equipos con 16 GB de memoria unificada manteniendo una fidelidad frente a la referencia BF16 de 0.02897 de divergencia KL media en WikiText-2 y un 91.38% de acuerdo top-1.

El modelo esta pensado para desarrolladores que trabajan en macOS con chips Apple Silicon y necesitan un asistente conversacional local sin depender de GPUs dedicadas ni de servicios en la nube. La licencia Apache 2.0 facilita su uso comercial y su integracion en productos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (mistral3), segun los tags del repositorio |
| Parametros totales | 14B (denominacion del modelo base; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | 32K tokens segun la tabla de hardware de la model card |
| Tipos de cuantizacion | 4-bit mixta con capas de 4/6/8 bits, affine g=64, normas, escalas y sesgos en BF16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento del checkpoint mistralai/Ministral-3-14B-Instruct-2512-BF16 (commit e4cc0348). La arquitectura subyacente corresponde a la familia mistral3, un transformer decoder-only de 14B parametros en su version original en BF16. La cuantizacion emplea el metodo OBS de Xylolabs con granularidad de grupo g=64 y precision mixta (4, 6 y 8 bits segun la capa), manteniendo normas, escalas y sesgos en BF16 para preservar la fidelidad numerica.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base se sometio a RLHF o DPO. La model card del repositorio cuantizado no detalla el proceso de ajuste por instrucciones del modelo original. El modelo se distribuye como pareja de la variante de 8 bits (Xylolabs/Ministral-3-14B-Instruct-2512-MLX-8bit), que ocupa 14.35 GB y sirve como referencia de mayor precision dentro del mismo ecosistema MLX.

## Capacidades

- Generacion de texto conversacional en modo instruct.
- Razonamiento y respuesta a instrucciones en formato multi-turno.
- Generacion de codigo (capacidad inferida del formato instruct de la familia Ministral, no detallada en la model card).
- Ejecucion local en Apple Silicon mediante mlx-lm.
- Compatibilidad con el flujo de trabajo de agentes de programacion que ejecutan la instruccion de quickstart incluida en la model card.
- Capacidad de contexto de hasta 32K tokens segun la tabla de hardware proporcionada.
- Soporte de cuantizacion mixta con fidelidad medida frente a BF16 en WikiText-2 y prose held-out.

## Casos de uso

- Asistente conversacional local en MacBook Air o Mac mini de 16 GB: el modelo cabe en memoria unificada con 32K de contexto, lo que permite mantener conversaciones largas sin conexion a la nube.
- Generacion de codigo en un portatil Apple Silicon: la cuantizacion en 4 bits reduce el peso a 7.82 GB y permite usar el modelo como copiloto local dentro de editores y agentes de programacion compatibles con mlx-lm.
- Prototipado de aplicaciones de IA en macOS: desarrolladores que quieran iterar sobre prompts y flujos conversacionales sin costes de API pueden ejecutar el modelo con `mlx_lm.generate` tras instalar mlx-lm.
- Procesamiento de documentos largos en local: los 32K tokens de contexto permiten resumir, extraer informacion o responder preguntas sobre documentos de longitud media sin salir del equipo.
- Evaluacion comparativa de cuantizaciones: la pareja 4-bit/8-bit publicada por Xylolabs permite medir el impacto de la precision en tareas reales antes de decidir el despliegue.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse completamente en local, el modelo es adecuado para prototipos donde los datos no pueden salir del dispositivo.
- Pipelines de agentes en macOS: la instruccion de quickstart para agentes de programacion facilita la integracion automatica del modelo en flujos de desarrollo.

## Benchmarks y rendimiento

La model card proporciona unicamente metricas de fidelidad de la cuantizacion frente a la referencia BF16, no benchmarks academicos de tarea.

| Metrica | MLX 4-bit OBS | MLX 8-bit |
|---|---:|---:|
| Tamano | 7.82 GB | 14.35 GB |
| WikiText-2 KL | 0.02897 | 0.01305 |
| WikiText-2 top-1 | 91.38% | 95.48% |
| Held-out KL | 0.02314 | 0.00790 |
| Held-out top-1 | 92.43% | 96.58% |

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Memoria unificada minima: 16 GB en MacBook Air y Mac mini, segun la tabla de la model card.
- Equipos validados: MacBook Air, MacBook Pro, Mac mini, Mac Studio y Mac Studio Ultra con 16, 24, 36, 48, 64, 128 y 256 GB de memoria unificada.
- Contexto soportado en todos los equipos listados: 32K tokens.
- Peso del repositorio: 7.8 GB; el archivo cuantizado ocupa 7.82 GB.
- No esta pensado para GPUs NVIDIA o AMD; la libreria mlx requiere Apple Silicon.
- Despliegue: mlx-lm (`pip install -U mlx-lm` y `mlx_lm.generate --model Xylolabs/Ministral-3-14B-Instruct-2512-MLX-4bit`).
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Opciones alternativas de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponibles para este formato MLX.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano | Licencia | Formato |
|---|---|---:|---:|---|---|
| Xylolabs/Ministral-3-14B-Instruct-2512-MLX-4bit | 14B | 32K | 7.82 GB | apache-2.0 | MLX safetensors 4-bit |
| Xylolabs/Ministral-3-14B-Instruct-2512-MLX-8bit | 14B | 32K | 14.35 GB | apache-2.0 | MLX safetensors 8-bit |
| mistralai/Ministral-3-14B-Instruct-2512-BF16 | 14B | 32K | no disponible | apache-2.0 | BF16 |

La variante de 8 bits ofrece mayor fidelidad (KL 0.01305 frente a 0.02897 en WikiText-2) a cambio de casi el doble de peso. La referencia BF16 del autor original es la base de ambas cuantizaciones. No se dispone de comparativas con modelos de otros ecosistemas en la informacion proporcionada.

## Limitaciones y advertencias

- El recuento de parametros de 14B procede del nombre del modelo base y no ha sido verificado en el repositorio.
- La cuantizacion introduce una perdida de fidelidad medible: 0.02897 de KL media y 91.38% de acuerdo top-1 en WikiText-2, lo que puede degradar tareas sensibles a precision.
- La model card no detalla sesgos conocidos ni riesgos de alucinacion especificos del modelo base.
- No se especifican los idiomas soportados en el repositorio; no se puede garantizar un rendimiento multilingue fuera del ingles sin verificacion.
- La licencia Apache 2.0 permite uso comercial, pero las condiciones del modelo base de Mistral AI deben revisarse en su repositorio original.
- El modelo solo es utilizable en hardware Apple Silicon con memoria unificada; no hay soporte para GPUs dedicadas en este formato.
- La ausencia de benchmarks de tarea dificulta evaluar el rendimiento real en razonamiento, codigo o matematicas frente a otras alternativas.
- El modelo se distribuye como cuantizacion de terceros (Xylolabs) y no como version oficial de Mistral AI.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Ministral-3-14B-Instruct-2512-MLX-4bit
- Modelo base: https://huggingface.co/mistralai/Ministral-3-14B-Instruct-2512-BF16
- Variante 8 bits: https://huggingface.co/Xylolabs/Ministral-3-14B-Instruct-2512-MLX-8bit
- Guia de ejecucion: https://modelzoo.xylolabs.com/m/ministral-3-14b-instruct-2512-mlx-4bit/
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de la metodologia de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: https://huggingface.co/Xylolabs/Ministral-3-14B-Instruct-2512-MLX-4bit/blob/main/BENCHMARKS.md
