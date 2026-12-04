# Xylolabs/granite-3.0-8b-base-MLX-8bit

## Resumen

Granite-3.0-8b-base-MLX-8bit es una cuantizacion de 8 bits del modelo base IBM Granite 3.0 8B, publicada por Xylolabs y empaquetada en formato MLX para su ejecucion nativa en Apple Silicon. El modelo original es un transformer decoder-only de 8.170.835.968 parametros desarrollado por IBM Research, disenado como modelo base (sin instrucciones) para generacion de texto y como punto de partida para fine-tuning.

Esta version concreta no anade capacidades nuevas: su proposito es reducir el peso del modelo de los aproximadamente 16 GB en BF16 a 8,68 GB mediante cuantizacion afina de 8 bits con grupo de 64, manteniendo las normas, escalas y sesgos en BF16. Segun la model card del autor, la divergencia KL media frente a la referencia BF16 es de 0,000809 en WikiText-2 y 0,000948 en prosa reservada, con una concordancia top-1 del 98,28 % y 98,11 % respectivamente, lo que la situa como una cuantizacion de perdida practicamente despreciable.

Es relevante para desarrolladores que trabajan en Mac con memoria unificada, ya que permite ejecutar un modelo de 8B con contexto de hasta 32K tokens en equipos de 24 GB o mas, y de hasta 8K en maquinas de 16 GB, usando la libreria mlx_lm. La licencia Apache 2.0 del modelo base se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base IBM Granite 3.0) |
| Parametros totales | 8.170.835.968 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 32K tokens (segun hardware; 8K en 16 GB de memoria unificada) |
| Tipos de cuantizacion | 8-bit affine, grupo de 64, normas/escalas/sesgos en BF16 |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX), libreria mlx |
| Tamano del repo | 8,7 GB |
| Modelo base | ibm-granite/granite-3.0-8b-base (commit 4fad7f8a) |
| Fecha de publicacion | 2026-12-03 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo base IBM Granite 3.0 8B, un transformer decoder-only denso de 8.170 millones de parametros. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO; al tratarse de un modelo base, es esperable que no haya alineamiento por instrucciones, pero este dato no se confirma en la documentacion disponible.

La innovacion tecnica de esta publicacion reside en el proceso de cuantizacion. Se aplica cuantizacion afina de 8 bits con tamano de grupo 64, manteniendo en BF16 las normas, escalas y sesgos para preservar la estabilidad numerica. El autor menciona ademas una calibracion OBS basada en Hessiano para la variante de 4 bits emparejada, y reporta evaluacion de divergencia KL contra la referencia BF16 tanto en WikiText-2 como en un conjunto de prosa reservada. No se documentan tecnicas de decodificacion especulativa ni atencion lineal.

## Capacidades

- Generacion de texto autoregresiva como modelo base, sin ajuste por instrucciones.
- Razonamiento y conocimiento general heredados del modelo IBM Granite 3.0 8B.
- Generacion de codigo y matematicas (capacidad del modelo base; no se aportan benchmarks en esta ficha).
- Punto de partida para fine-tuning y especializacion en tareas concretas.
- Inferencia local en Apple Silicon mediante mlx_lm.
- Soporte de contexto largo de hasta 32K tokens en hardware con memoria suficiente.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Prototipado local en Mac: ejecutar un modelo de 8B en un MacBook con 16-24 GB de memoria unificada para experimentar con generacion de texto sin depender de GPU dedicada ni de la nube, usando `mlx_lm.generate`.
- Fine-tuning sobre dominio especifico: al ser un modelo base, sirve como inicializacion para ajuste supervisado en tareas como clasificacion de textos, resumen o extraccion de entidades, con un coste de memoria reducido gracias a los 8,68 GB de pesos.
- Generacion aumentada por recuperacion (RAG) en local: con 32K tokens de contexto en equipos de 24 GB o mas, puede ingerir documentos largos y responder preguntas sobre ellos en un pipeline privado sin salida de datos.
- Desarrollo y pruebas de pipelines MLX: util para validar integraciones con mlx_lm, comparar latencia y calidad frente a la variante de 4 bits del mismo autor, o medir el impacto de la cuantizacion en una aplicacion concreta.
- Educacion e investigacion: reproducir experimentos de cuantizacion y evaluar divergencia KL frente a BF16 en entornos de laboratorio con hardware Apple.
- Generacion de borradores y completado de texto: tareas de continuacion de texto donde no se requiere alineamiento por instrucciones, como autocompletado en editores o generacion de documentacion tecnica a partir de plantillas.
- Base para destilacion o evaluacion comparativa: usar el modelo como referencia cuantizada para medir el efecto de otras tecnicas de compresion.

## Benchmarks y rendimiento

La model card del autor reporta unicamente metricas de fidelidad de la cuantizacion frente a la referencia BF16, no benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.).

| Metrica | MLX 8-bit | MLX 4-bit OBS (referencia del autor) |
|---|---|---|
| Tamano | 8,68 GB | 5,99 GB |
| WikiText-2 KL | 0,000809 | 0,024944 |
| WikiText-2 top-1 | 98,28 % | 92,05 % |
| Held-out KL | 0,000948 | 0,020731 |
| Held-out top-1 | 98,11 % | 91,77 % |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 8,68 GB de pesos; en la practica se recomienda al menos 16 GB de memoria unificada para contexto corto y 24 GB o mas para contexto de 32K.
- MacBook Air / Mac mini con 16 GB: cabe la variante de 8 bits con contexto de hasta 8K.
- MacBook Pro / Mac mini con 24 GB o mas: contexto de hasta 32K.
- Mac Studio con 64-256 GB: contexto de hasta 32K con margen amplio.
- GPU dedicadas (A100, H100, RTX 4090): no aplica directamente, ya que el formato MLX esta pensado para Apple Silicon; para CUDA seria necesario convertir los pesos o usar la version original en safetensors/Hugging Face Transformers.
- Despliegue: mlx_lm (libreria oficial de MLX); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/granite-3.0-8b-base-MLX-8bit | 8,17B | hasta 32K | MLX safetensors 8-bit | Apache 2.0 | Hugging Face (0 descargas) |
| Xylolabs/granite-3.0-8b-base-MLX-4bit | 8,17B | hasta 32K | MLX safetensors 4-bit mixto | Apache 2.0 | Hugging Face |
| ibm-granite/granite-3.0-8b-base | 8,17B | no disponible en la informacion | safetensors BF16 | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento en tareas para comparar con modelos de otros fabricantes; la comparativa se limita a las variantes del mismo modelo base.

## Limitaciones y advertencias

- Modelo base sin alineamiento por instrucciones: no es adecuado para uso conversacional directo sin fine-tuning o sin un prompt de tarea muy estructurado.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones de fidelidad factual en la informacion disponible.
- Idiomas soportados no documentados en esta ficha; conviene verificar la model card de IBM Granite 3.0 antes de usarlo en produccion multilingue.
- La cuantizacion introduce una perdida minima pero medible (KL de aproximadamente 0,0008-0,0009); para aplicaciones sensibles a la precision exacta, comparar con la version BF16.
- Formato MLX especifico de Apple Silicon: no es portable a CUDA sin conversion.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion ni validacion independiente de las metricas reportadas por el autor.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los terminos del modelo base de IBM por si hubiera condiciones adicionales no reflejadas en esta ficha.
- No se documentan capacidades de tool calling, agentes, vision ni audio; no asumirlas.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/granite-3.0-8b-base-MLX-8bit
- Modelo base: https://huggingface.co/ibm-granite/granite-3.0-8b-base
- Variante 4-bit del mismo autor: https://huggingface.co/Xylolabs/granite-3.0-8b-base-MLX-4bit
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Libreria MLX: no se proporciona enlace en la informacion disponible.
