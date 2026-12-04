# Xylolabs/Qwen3-4B-SafeRL-MLX-4bit

## Resumen

Qwen3-4B-SafeRL-MLX-4bit es una cuantizacion de 4 bits en formato MLX del modelo Qwen/Qwen3-4B-SafeRL, publicada por Xylolabs para su ejecucion en Apple Silicon. El modelo subyacente es un transformer denso de 4.022 millones de parametros de la familia Qwen3, ajustado con RL para alineamiento de seguridad (de ahi el sufijo SafeRL). Esta version no introduce cambios arquitectonicos: su proposito es reducir el peso del modelo de los aproximadamente 8 GB en BF16 a 2,32 GB, manteniendo una fidelidad de distribucion alta respecto a la referencia.

La relevancia practica esta en el binomio tamano-calidad: con 2,32 GB de pesos y un contexto declarado de 32K tokens, el modelo cabe en equipos con 16 GB de memoria unificada, lo que lo hace util para prototipado local, asistentes de escritorio y pipelines de generacion de texto en portatiles Mac sin GPU dedicada. La cuantizacion se ha calibrado con un metodo Hessian OBS (Optimal Brain Surgeon) de precision mixta (4/6/8 bits) con grupo de cuantizacion g=64 y normas, escalas y sesgos en BF16.

El repo tiene un uso muy bajo (2 descargas, 0 likes) y fue creado el 3 de diciembre de 2026, por lo que debe tratarse como un artefacto reciente y poco validado por la comunidad. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3), cuantizado en MLX |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 32K tokens (segun tabla de hardware de la model card) |
| Tipos de cuantizacion | 4 bits con precision mixta 4/6/8 bits, affine g=64, normas/escalas/sesgos en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX), libreria mlx |

## Arquitectura y entrenamiento

La arquitectura es la del Qwen3-4B original: un transformer decoder-only denso con atencion por cabezas y capas de feed-forward convencionales. El ajuste SafeRL del modelo base implica una fase de reinforcement learning orientada a seguridad y alineamiento sobre el modelo preentrenado y posteriormente instruido; la model card de esta cuantizacion no detalla la composicion del dataset de RL ni el numero de tokens empleados en esa fase, por lo que esos datos no estan disponibles.

La innovacion tecnica de esta publicacion esta exclusivamente en el proceso de cuantizacion. Se aplica un esquema de precision mixta con calibracion Hessian OBS, que asigna 4, 6 u 8 bits por bloque segun la sensibilidad de cada capa, manteniendo normas, escalas y sesgos en BF16 y usando grupos de 64 elementos. El autor reporta la fidelidad frente a la referencia BF16 mediante divergencia KL y acuerdo top-1 sobre WikiText-2 y prosa reservada, lo que permite cuantificar la perdida introducida por la compresion.

## Capacidades

- Generacion de texto y conversacion multi-turno en el pipeline text-generation.
- Razonamiento y respuesta a instrucciones heredados del ajuste SafeRL del modelo base.
- Generacion de codigo y matematicas: capacidades propias de la familia Qwen3, aunque no se documentan resultados especificos para esta cuantizacion.
- Soporte de etiquetas think: el modelo base Qwen3 emplea modo de razonamiento explicito; la model card de esta cuantizacion no lo detalla.
- Tool calling y function calling: no documentado en la model card; debe validarse empiricamente.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision y audio: no soportados (modelo exclusivamente de texto).

## Casos de uso

- Asistente local en portatiles Apple Silicon: el modelo cabe en 2,32 GB y funciona con 16 GB de memoria unificada, lo que permite desplegar un asistente conversacional offline sin GPU dedicada ni conexion a la nube.
- Prototipado rapido de aplicaciones de chat: con `mlx_lm.generate` se puede levantar un endpoint de generacion en minutos para validar prompts, flujos de conversacion y formatos de salida antes de migrar a infraestructura mayor.
- Procesamiento de documentos de hasta 32K tokens: resumen, extraccion de entidades y preguntas sobre contratos o informes tecnicos que quepan en esa ventana, ejecutado en local para evitar enviar datos sensibles a terceros.
- Generacion de codigo en entornos de desarrollo locales: autocompletado, explicacion de fragmentos y generacion de tests dentro de editores o scripts de CLI, aprovechando la ejecucion en el propio Mac del desarrollador.
- Filtrado y clasificacion de contenido con criterio de seguridad: al derivar de un modelo ajustado con SafeRL, es adecuado para tareas de moderacion o reescritura de respuestas donde prima el alineamiento sobre la creatividad.
- Evaluacion comparativa de cuantizaciones: sirve como referencia practica para medir el impacto real de 4 bits frente a la version 8 bits del mismo autor en tareas concretas, usando las metricas KL y top-1 publicadas como linea base.
- Educacion e investigacion: permite estudiar el comportamiento de un modelo alineado con RL en hardware de consumo, sin necesidad de clústeres.

## Benchmarks y rendimiento

La model card no publica benchmarks de tareas (MMLU, HumanEval, GSM8K). Si publica metricas de fidelidad de cuantizacion frente a la referencia BF16:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| MLX 8-bit (affine g=64, BF16) | 4,27 GB | 0,001678 | 97,84% | 0,001728 | 97,82% |
| MLX 4-bit OBS (mixta 4/6/8 bits, g=64, BF16) | 2,32 GB | 0,059755 | 89,38% | 0,066354 | 88,84% |

La caida de acuerdo top-1 respecto a BF16 es de aproximadamente 10,6 puntos en WikiText-2 y 11,2 en prosa reservada, con una divergencia KL de 0,06. Es una perdida notable pero dentro de lo esperable para 4 bits en un modelo de 4B.

## Requisitos de hardware

- VRAM/memoria unificada: los pesos ocupan 2,32 GB; con cache KV para 32K tokens se recomienda un minimo de 16 GB de memoria unificada.
- Equipos compatibles segun la model card: MacBook Air y Mac mini con 16 GB; MacBook Pro y Mac mini con 24, 36 y 48 GB; MacBook Pro y Mac Studio con 64 GB; Mac Studio con 128 y 256 GB.
- GPU dedicadas: no aplica, el formato MLX esta pensado para Apple Silicon; no se documenta soporte en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: en el ecosistema Apple, si; en GPUs NVIDIA no es directamente desplegable con este formato.
- Opciones de despliegue: `mlx_lm` (comando `mlx_lm.generate`); para otros runtimes habria que convertir los pesos a GGUF u otro formato, lo que no esta documentado por el autor.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-SafeRL-MLX-4bit | 4,02B | 32K | 4 bits MLX (mixta) | Apache 2.0 | Hugging Face, MLX |
| Xylolabs/Qwen3-4B-SafeRL-MLX-8bit | 4,02B | 32K | 8 bits MLX | Apache 2.0 | Hugging Face, MLX |
| Qwen/Qwen3-4B-SafeRL (base) | 4,02B | no disponible en esta ficha | BF16 | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-4B | 4,02B | no disponible en esta ficha | BF16 y otras | Apache 2.0 | Hugging Face |

La comparacion directa mas util es contra la variante 8 bits del mismo autor: esta ocupa 4,27 GB y logra un top-1 del 97,84% frente al 89,38% del 4 bits, a cambio de casi el doble de memoria. Para equipos de 16 GB, la version 4 bits es la unica viable con contexto largo.

## Limitaciones y advertencias

- Perdida de fidelidad medible: el acuerdo top-1 cae por debajo del 90% respecto a BF16; en tareas de codigo o matematicas de alta precision el deterioro puede ser mayor que en texto general.
- Sesgos: no se documentan evaluaciones de sesgo para esta cuantizacion; hereda los del modelo base Qwen3-4B-SafeRL, que no estan descritos en la informacion disponible.
- Alucinacion: como todo modelo de 4B, tiende a inventar datos en dominios especializados; el ajuste SafeRL reduce respuestas inseguras pero no elimina errores factuales.
- Idiomas: la lista de idiomas soportados no esta disponible; no debe asumirse cobertura multilingue sin validacion.
- Contexto: los 32K tokens figuran en la tabla de hardware, pero no se especifica si el modelo base mantiene calidad plena en toda la ventana.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3-4B-SafeRL por si anaden restricciones adicionales.
- Madurez: repo con 2 descargas y creado recientemente; no hay evidencia de comunidad, issues resueltos ni validacion independiente.
- Compatibilidad: formato MLX exclusivo para Apple Silicon; no es desplegable directamente en vLLM, TGI ni llama.cpp sin conversion.
- Tool calling y modo agente: no documentados; no deberian asumirse en produccion sin pruebas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-SafeRL-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-SafeRL
- Variante 8 bits del mismo autor: https://huggingface.co/Xylolabs/Qwen3-4B-SafeRL-MLX-8bit
- Repositorio del metodo de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de MLX: no disponible en la informacion proporcionada
- Paper o blog tecnico del metodo OBS: no disponible en la informacion proporcionada
