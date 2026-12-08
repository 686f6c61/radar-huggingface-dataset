# Xylolabs/Qwen3.6-35B-A3B-MLX-4bit

## Resumen

Qwen3.6-35B-A3B-MLX-4bit es una cuantizacion en 4 bits del modelo Qwen/Qwen3.6-35B-A3B, publicada por Xylolabs y empaquetada en formato MLX para su ejecucion en hardware Apple Silicon mediante la libreria `mlx-lm`. El modelo base es un transformer de tipo Mixture of Experts (MoE) con 34.660.608.768 parametros totales y, segun su denominacion, aproximadamente 3.000 millones de parametros activos por token. La conversion conserva unicamente los pesos de texto y omite la torre de vision y la capa MTP (multi-token prediction) del modelo original.

El interes de esta publicacion radica en que permite ejecutar un modelo de casi 35.000 millones de parametros en equipos de consumo con memoria unificada, concretamente en Mac con 32 GB o mas. El archivo en 4 bits ocupa 20,72 GB, lo que lo hace viable en un Mac Studio M5 Max de 36 GB con una ventana de contexto de 203K tokens, o de 256K en configuraciones de 48 GB en adelante. La cuantizacion mantiene una divergencia KL media de 0,018223 frente a BF16 en WikiText-2, con una concordancia top-1 del 94,53 %.

Xylolabs ofrece ademas variantes en 3, 6 y 8 bits, lo que permite ajustar el equilibrio entre calidad y memoria. La licencia es Apache 2.0, heredada del modelo base, lo que facilita el uso comercial. La model card documenta el proceso de conversion y cuantizacion, pero no detalla la composicion del dataset de entrenamiento ni los resultados de benchmarks estandar (MMLU, HumanEval, GSM8K), que no se han publicado en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), tag `qwen3_5_moe` |
| Parametros totales | 34.660.608.768 |
| Parametros activos | aproximadamente 3.000 millones (segun denominacion A3B; no confirmado en la model card) |
| Longitud de contexto | 203K tokens en 36 GB; 256K tokens en 48 GB o mas |
| Tipos de cuantizacion | 4 bits (esta publicacion); variantes 3, 6 y 8 bits del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX, libreria `mlx-lm` version 0.32.2 |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-35B-A3B emplea una arquitectura de transformer con capas Mixture of Experts, identificada en los tags como `qwen3_5_moe`. La publicacion de Xylolabs es una conversion de los pesos de texto a MLX seguida de una cuantizacion a 4 bits; la model card indica explicitamente que la conversion omite la torre de vision y la capa MTP (multi-token prediction) del modelo original. Por tanto, esta variante no conserva capacidades multimodales ni decodificacion especulativa basada en MTP.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si el modelo base utilizo RLHF, DPO u otras tecnicas de alineacion. La model card de esta cuantizacion no reproduce esos detalles del modelo original. La innovacion tecnica documentada se limita al proceso de cuantizacion: Xylolabs publica metricas de divergencia KL y concordancia top-1 frente a BF16 para cada nivel de bits, lo que permite evaluar la perdida de calidad de forma objetiva.

## Capacidades

- Generacion de texto y conversacion multi-turno, con modo de razonamiento activado por defecto (el modelo "piensa" antes de responder; se puede desactivar con `enable_thinking: false` en la configuracion de la plantilla de chat).
- Razonamiento y respuesta directa, segun el modo de pensamiento configurado.
- Capacidades multilingues: no detalladas en la informacion disponible.
- Vision: no incluida en esta conversion, ya que la torre de vision fue omitida.
- Tool calling y function calling: no documentado en la model card de esta cuantizacion.
- Soporte de agentes y razonamiento multi-paso: no documentado especificamente.
- Capacidad de contexto largo: hasta 203K o 256K tokens segun la memoria del equipo.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede gestionar conversaciones multi-turno con contexto largo (203K-256K tokens) en un Mac Studio con memoria unificada, sin necesidad de GPU dedicada ni servicios en la nube.
- Procesamiento de documentos extensos: con 256K tokens de contexto en equipos de 48 GB o mas, permite analizar contratos, informes o bases de codigo completas en una sola pasada.
- Generacion de codigo en local: el modelo base Qwen3.6 esta orientado a tareas de codigo; esta cuantizacion permite integrarlo en flujos de desarrollo en Apple Silicon, aunque la model card no documenta tool calling.
- Prototipado e investigacion: investigadores que necesiten experimentar con un MoE de 35B en hardware de consumo pueden usar esta variante en 4 bits con una perdida de calidad medida (KL 0,018 frente a BF16).
- Razonamiento con modo de pensamiento: util en tareas que se benefician de cadenas de razonamiento explicitas, como matematicas o analisis logico, activando el modo por defecto.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse integramente en local, los datos no salen del equipo, lo que resulta adecuado para datos sensibles.
- Evaluacion comparativa de cuantizaciones: las metricas publicadas (KL y top-1 por nivel de bits) permiten elegir el equilibrio entre memoria y calidad para un caso concreto.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de la cuantizacion frente a BF16, no benchmarks de tareas estandar:

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | 7 preguntas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX 4-bit (esta) | 20,72 GB | 0,018223 | 94,53 % | 0,019602 | 96,07 % | 0,033360 | 94,16 % | 6/7 (BF16: 7/7) |
| MLX 6-bit | 28,795 GB | 0,005390 | 97,17 % | 0,005816 | 98,02 % | 0,008581 | 96,85 % | 6/7 |
| MLX 8-bit | 36,828 GB | 0,004650 | 97,48 % | 0,005061 | 98,30 % | 0,006632 | 97,31 % | 6/7 |
| MLX 3-bit | 16,530 GB | 0,049861 | 90,91 % | 0,049752 | 93,47 % | 0,094646 | 90,19 % | 7/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 20,72 GB para los pesos en 4 bits; el contexto adicional requiere memoria extra. En un Mac con 36 GB de memoria unificada se alcanzan 203K tokens de contexto; con 48 GB o mas, 256K.
- GPU recomendadas: Apple Silicon con memoria unificada. La model card cita Mac Studio M5 Max (32 o 40 nucleos GPU) y Mac Studio M5 Ultra (80 nucleos GPU).
- Cabe en consumer GPU: si, en equipos Apple Silicon de gama alta con 32 GB o mas de memoria unificada. No se documenta compatibilidad con GPU NVIDIA o AMD en esta publicacion.
- Opciones de despliegue: `mlx-lm` version 0.32.2 mediante `mlx_lm.generate` y `mlx_lm.chat`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en esta variante MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Xylolabs Qwen3.6-35B-A3B MLX 4-bit | 34,66B (MoE) | 203K-256K | Apache 2.0 | MLX safetensors | Esta publicacion; 20,72 GB |
| Xylolabs Qwen3.6-35B-A3B MLX 8-bit | 34,66B (MoE) | 256K | Apache 2.0 | MLX safetensors | Mayor calidad (KL 0,0046), 36,83 GB |
| Xylolabs Qwen3.6-35B-A3B MLX 3-bit | 34,66B (MoE) | no disponible | Apache 2.0 | MLX safetensors | Menor tamano (16,53 GB), mayor perdida (KL 0,0499) |
| Qwen/Qwen3.6-35B-A3B (base) | 34,66B (MoE) | no disponible | Apache 2.0 | safetensors BF16 | Modelo original, incluye vision y MTP |

No se dispone de datos de benchmarks de tareas para comparar con modelos de otros autores de la misma categoria.

## Limitaciones y advertencias

- La cuantizacion en 4 bits introduce perdida de calidad medible: KL de 0,018 en WikiText-2 y 6/7 aciertos en la prueba de 7 preguntas, frente a 7/7 en BF16.
- La torre de vision y la capa MTP fueron omitidas en la conversion, por lo que esta variante no soporta entrada de imagenes ni decodificacion especulativa basada en MTP.
- Solo es compatible con el ecosistema MLX y hardware Apple Silicon; no se documenta soporte para CUDA, ROCm ni otras plataformas.
- No se detallan los idiomas soportados ni los sesgos conocidos del modelo base.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; es un riesgo inherente a los modelos de lenguaje y debe evaluarse en el caso de uso concreto.
- El modo de pensamiento esta activado por defecto, lo que incrementa la latencia y el consumo de tokens; debe desactivarse explicitamente si no se necesita.
- La licencia Apache 2.0 permite uso comercial, pero el aviso NOTICE del repositorio debe conservarse.
- No se han publicado benchmarks estandar de tareas, por lo que la evaluacion de capacidades reales queda pendiente de pruebas propias.
- El numero de parametros activos (aproximadamente 3.000 millones) se deduce de la denominacion del modelo, no de una confirmacion explicita en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Variante 8 bits: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-MLX-8bit
- Variante 6 bits: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-MLX-6bit
- Variante 3 bits: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-MLX-3bit
- Benchmarks completos: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-MLX-4bit/blob/main/BENCHMARKS.md
- Repositorio de herramientas de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- MLX: https://github.com/ml-explore/mlx
