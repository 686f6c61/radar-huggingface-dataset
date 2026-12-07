# Xylolabs/Hy4-flash-MLX-4bit

## Resumen

Hy4-flash es un modelo multimodal de tipo image-text-to-text desarrollado por Tencent, publicado originalmente como `tencent/Hy4-flash`. Se trata de un modelo de arquitectura MoE (mixture of experts) con 220.000 millones de parámetros totales y 12.000 millones activos por token, lo que lo sitúa en la categoria de modelos de gran escala con coste de inferencia contenido. La variante aqui descrita es una conversion y cuantizacion a 4 bits realizada por Xylolabs para el framework MLX de Apple, orientada a ejecucion en Apple silicon.

El modelo resuelve tareas de conversacion multimodal (texto e imagen), razonamiento y generacion de texto en ingles y chino. Su relevancia actual radica en que permite ejecutar un modelo de 220B parametros en hardware de escritorio de Apple con memoria unificada alta, algo impensable en precision completa. La cuantizacion a 4 bits reduce el peso a unos 160 GB, con una perdida de calidad medida frente a BF16 de 0,256 de divergencia KL en WikiText-2 y un 83,6% de coincidencia top-1.

Esta ficha se centra en la version MLX 4-bit de Xylolabs, si bien los datos de arquitectura y entrenamiento provienen del modelo base de Tencent. La licencia es la Tencent Hy License 1.0, que impone condiciones especificas de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), multimodal image-text-to-text |
| Parametros totales | 155.578.270.229 (segun safetensors); la model card del autor declara 220B |
| Parametros activos | 12B (declarado en la model card) |
| Longitud de contexto | 1M tokens (segun tabla de hardware de la model card) |
| Tipos de cuantizacion | 4 bits (MLX); el modelo base admite otros formatos no detallados |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Tencent Hy License, Version 1.0 |
| Formato de pesos | safetensors (MLX), repositorio de 163,5 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura de mezcla de expertos (MoE), con 220.000 millones de parametros totales y 12.000 millones activos por token. La model card menciona ficheros "Engram" que se leen de forma aleatoria durante la generacion, lo que sugiere un mecanismo de memoria externa o de recuperacion asociado a la arquitectura. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica destacable de esta version es la conversion a MLX con cuantizacion a 4 bits, acompanada de un drafter de decodificacion especulativa denominado DFly2, que el comando de chat usa por defecto. El modelo soporta niveles de esfuerzo de razonamiento configurables: `no_think`, `high` y `max`, lo que permite ajustar el coste computacional al tipo de tarea. La model card advierte que los ficheros Engram se leen de forma aleatoria durante la generacion, por lo que recomienda mantener el directorio en un SSD local.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y chino.
- Comprension de imagenes (pipeline image-text-to-text).
- Razonamiento con niveles de esfuerzo configurables (`no_think`, `high`, `max`).
- Decodificacion especulativa mediante el drafter DFly2 para acelerar la generacion.
- Contexto de hasta 1M tokens en la configuracion de hardware recomendada.
- Soporte de cuantizacion 4-bit para despliegue en Apple silicon.
- No se documenta soporte explicito de tool calling, function calling ni uso como agente multi-paso en la informacion disponible.

## Casos de uso

- Asistente conversacional local en Mac: con 1M tokens de contexto y ejecucion en MLX sobre un Mac Studio con 256 GB de memoria unificada, permite mantener conversaciones largas con historial extenso sin salir del dispositivo.
- Analisis de documentos e imagenes: al ser image-text-to-text, puede procesar capturas, diagramas o documentos escaneados junto con instrucciones en texto para extraer informacion o resumir contenido.
- Procesamiento de corpus largos en chino e ingles: la ventana de 1M tokens facilita tareas de resumen, extraccion o clasificacion sobre documentos extensos sin troceado manual.
- Desarrollo y prototipado en Apple silicon: integrable con `mlx-lm` 0.32.2 mediante el modulo `hy4_mlx.chat`, lo que simplifica la experimentacion en entornos macOS sin GPU dedicada.
- Razonamiento con control de coste: los modos `no_think`, `high` y `max` permiten usar el modelo en tareas simples con baja latencia y reservar el razonamiento profundo para problemas complejos.
- Investigacion sobre cuantizacion: la tabla de precision frente a BF16 (KL y top-1) lo convierte en un caso de estudio util para evaluar el impacto de la cuantizacion 4-bit en modelos MoE de gran escala.
- Despliegue en estaciones de trabajo de alta memoria: con 256 o 512 GB de memoria unificada se puede servir el modelo completo a 4 bits con contexto de 1M, adecuado para entornos de investigacion con requisitos de privacidad.

## Benchmarks y rendimiento

La model card publica unicamente metricas de fidelidad de la cuantizacion frente a BF16, no benchmarks de tareas estandar.

| Metrica | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|---:|
| MLX 4-bit (160,18 GB) | 0,256439 | 83,608% | 0,397236 | 83,821% | 0,184808 | 86,922% |

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: aproximadamente 160,2 GB para los pesos a 4 bits, mas memoria adicional para el contexto y los ficheros Engram.
- Hardware recomendado segun la model card: Mac Studio M5 Ultra con 256 GB o 512 GB de memoria unificada (esta ultima con GPU de 80 nucleos).
- Los equipos con 36, 48, 64, 96 y 128 GB de memoria unificada no tienen fichero asignado en la tabla del autor, es decir, no se considera que puedan ejecutar el modelo.
- No cabe en GPU de consumo convencionales (RTX 4090, etc.) ni en Apple silicon de gama baja.
- Despliegue: `mlx-lm` 0.32.2 sobre MLX; el comando de chat se ejecuta con `python -m hy4_mlx.chat --model .`.
- Almacenamiento: se recomienda SSD local por la lectura aleatoria de los ficheros Engram durante la generacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato/plataforma |
|---|---|---|---|---|---|
| Hy4-flash MLX 4-bit (Xylolabs) | 155,6B (safetensors) / 220B declarados | 12B | 1M | Tencent Hy License 1.0 | MLX, Apple silicon |
| tencent/Hy4-flash (base) | 220B | 12B | no disponible | Tencent Hy License 1.0 | safetensors, BF16 |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables adicionales en la documentacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion 4-bit introduce degradacion medible: 83,6% de coincidencia top-1 en WikiText-2 y 83,8% en chat respecto a BF16, con divergencia KL de 0,256 y 0,397 respectivamente.
- El modelo solo declara soporte de ingles y chino; el rendimiento en castellano no esta garantizado ni documentado.
- La licencia Tencent Hy License 1.0 es de tipo "other" y puede imponer restricciones al uso comercial; es necesario revisar el fichero LICENSE antes de un despliegue en produccion.
- Requiere hardware muy especifico (Mac Studio M5 Ultra con 256 GB o mas); no es viable en equipos de consumo.
- La lectura aleatoria de los ficheros Engram durante la generacion exige almacenamiento SSD local y puede afectar a la latencia.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- Sesgos conocidos: no documentados.
- No se documenta soporte de tool calling ni de agentes, lo que limita su uso en pipelines automatizados complejos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Hy4-flash-MLX-4bit
- Modelo base: https://huggingface.co/tencent/Hy4-flash
- Licencia: https://huggingface.co/Xylolabs/Hy4-flash-MLX-4bit/blob/main/LICENSE
- Repositorio de codigo de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- MLX: https://github.com/ml-explore/mlx
- mlx-lm: https://github.com/ml-explore/mlx-lm
- Licencia del codigo del drafter: https://huggingface.co/Xylolabs/Hy4-flash-MLX-4bit/blob/main/hy4_mlx/LICENSE.transformers
