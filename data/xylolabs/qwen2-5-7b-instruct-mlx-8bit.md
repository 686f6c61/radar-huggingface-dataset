# Xylolabs/Qwen2.5-7B-Instruct-MLX-8bit

## Resumen

Xylolabs/Qwen2.5-7B-Instruct-MLX-8bit es una cuantizacion de 8 bits para Apple Silicon (framework MLX) del modelo Qwen2.5-7B-Instruct de Alibaba Qwen. Lo publica el usuario Xylolabs y su proposito es ofrecer una version del modelo base que quepa y funcione de forma eficiente en hardware de Apple con memoria unificada, manteniendo una fidelidad muy alta respecto a la referencia en BF16. El modelo base es un transformer denso de 7.615.616.512 parametros (unos 7.600 millones) con ventana de contexto de 32.768 tokens segun la documentacion del modelo original.

La relevancia de esta publicacion es practica: permite ejecutar un modelo instructivo de 7B en un MacBook Air o Mac mini de 16 GB de memoria unificada con 8K de contexto, o en equipos de 24 GB o mas con los 32K completos. La cuantizacion emplea aritmetica afin de 8 bits con grupo de 64 (g=64) y normas, escalas y sesgos en BF16, y se acompana de una variante de 4 bits con calibracion OBS (Hessian) para quienes necesiten menor huella de memoria.

El repo ocupa 8,1 GB y la licencia es Apache 2.0, heredada del modelo base. No se han publicado resultados de benchmarks de tareas en la informacion disponible; la model card solo reporta metricas de fidelidad de cuantizacion (divergencia KL y acuerdo top-1 frente a BF16).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2, decoder-only) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (segun modelo base); 8K en equipos de 16 GB |
| Tipos de cuantizacion | 8 bits afin (g=64, normas/escalas/sesgos en BF16); variante 4 bits OBS mixta 4/6/8 bits |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), libreria mlx |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen2.5-7B-Instruct, un transformer decoder-only denso de aproximadamente 7.600 millones de parametros. Esta publicacion no reentrena el modelo: aplica cuantizacion post-entrenamiento sobre los pesos del checkpoint base (commit a09a3545) para el runtime MLX de Apple. La cuantizacion de 8 bits usa cuantizacion afin por grupos de 64 elementos, manteniendo normas, escalas y sesgos en BF16 para preservar precision en las capas sensibles.

La model card reporta una fidelidad muy alta frente a la referencia BF16: divergencia KL media de 0,001391 y acuerdo top-1 del 97,76% en WikiText-2, y KL de 0,001103 con acuerdo top-1 del 98,23% en prosa reservada. La variante de 4 bits, calibrada con OBS (Optimal Brain Surgeon basado en Hessiano) y esquema mixto 4/6/8 bits, presenta mayor degradacion (KL 0,036836 y top-1 91,01% en WikiText-2). No se detallan en la informacion disponible los datos de entrenamiento originales del modelo base (numero de tokens, composicion del dataset, RLHF/DPO).

## Capacidades

- Generacion de texto conversacional e instructiva, heredada de Qwen2.5-7B-Instruct.
- Razonamiento y respuesta a instrucciones en formato chat.
- Generacion de codigo y matematicas (capacidades del modelo base Qwen2.5; no verificadas con benchmarks en esta publicacion).
- Soporte de tool calling y function calling (propio del modelo base Qwen2.5-Instruct).
- Capacidades multilingues segun el modelo base; el listado concreto de idiomas no esta disponible en la informacion proporcionada.
- Ejecucion local en Apple Silicon mediante MLX, sin necesidad de GPU dedicada.

## Casos de uso

- Asistente conversacional local en Mac: ejecutar el modelo con `mlx_lm.generate` o `mlx_lm.server` para un chatbot privado que no sale del equipo, aprovechando la fidelidad del 8 bits frente a BF16.
- Desarrollo y pruebas en portatil: usar el modelo como banco de pruebas de prompts y pipelines de agentes en un MacBook Air de 16 GB con contexto de 8K, sin depender de la nube.
- Generacion de codigo en local: integrar el modelo en editores o scripts de automatizacion para autocompletado y explicacion de codigo, con la ventaja de privacidad del despliegue on-device.
- Procesamiento de documentos de longitud media: resumen y extraccion de informacion sobre textos de hasta 32K tokens en equipos de 24 GB o mas.
- Prototipado de aplicaciones con tool calling: validar flujos de function calling y agentes multi-paso antes de migrar a infraestructura de produccion.
- Educacion e investigacion: experimentar con cuantizacion y evaluar el impacto de 8 bits frente a BF16 usando las metricas KL y top-1 publicadas como referencia.
- Clasificacion y etiquetado de texto por lotes en local: tareas de extraccion de entidades o categorizacion ejecutadas por scripts sobre MLX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo incluye metricas de fidelidad de cuantizacion:

| Variante | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| MLX 8 bits (afin g=64, BF16) | 8,09 GB | 0,001391 | 97,76% | 0,001103 | 98,23% |
| MLX 4 bits OBS (mixta 4/6/8, g=64) | 4,39 GB | 0,036836 | 91,01% | 0,023599 | 92,93% |

## Requisitos de hardware

- Memoria unificada estimada: 8,09 GB de pesos en 8 bits; con overhead de runtime, encaja en equipos de 16 GB con contexto de 8K.
- Equipos de 16 GB (MacBook Air, Mac mini): contexto de 8K.
- Equipos de 24 GB o mas (MacBook Pro, Mac mini, Mac Studio): contexto completo de 32K.
- GPU dedicadas: no aplica; el formato MLX esta pensado para Apple Silicon (M-series). No es compatible directamente con CUDA.
- Despliegue: `mlx_lm.generate` y `mlx_lm.server` del paquete MLX-LM; tambien puede cargarse desde codigo con la API de MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---:|---|---|---|
| Xylolabs/Qwen2.5-7B-Instruct-MLX-8bit | 7,6B | 32K | MLX safetensors 8 bits | Apache 2.0 | Cuantizacion MLX, fidelidad KL 0,0014 |
| Xylolabs/Qwen2.5-7B-Instruct-MLX-4bit | 7,6B | 32K | MLX safetensors 4 bits mixta | Apache 2.0 | Menor huella (4,39 GB), KL 0,0368 |
| Qwen/Qwen2.5-7B-Instruct (BF16) | 7,6B | 32K | safetensors BF16 | Apache 2.0 | Referencia sin cuantizar, mayor memoria |

No se dispone de datos de benchmarks de tareas para comparar el rendimiento funcional con otras alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Es una cuantizacion: introduce una pequena degradacion respecto a BF16 (KL 0,0014, top-1 97,76% en WikiText-2), aceptable para la mayoria de usos pero no identica al original.
- Solo funciona en Apple Silicon con MLX; no es utilizable en GPU NVIDIA ni en entornos CUDA sin conversion previa.
- Riesgo de alucinacion inherente al modelo base; no se ha evaluado especificamente en esta version cuantizada.
- El listado de idiomas soportados no esta disponible en la informacion proporcionada; conviene validar el comportamiento en castellano antes de usarlo en produccion.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los terminos del modelo base Qwen2.5-7B-Instruct.
- Repositorio con muy pocas descargas (3) y sin likes; no hay evidencia de uso comunitario ni validacion externa de la cuantizacion.
- No se han publicado benchmarks de tareas, por lo que el rendimiento funcional debe medirse por cuenta propia.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Variante 4 bits: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-MLX-4bit
- Repositorio de herramientas Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
