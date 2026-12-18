# shardiolabs/FrogNano-4B-2609-MLX-4bit

## Resumen

FrogNano-4B-2609-MLX-4bit es una cuantización afín de 4 bits en formato MLX del modelo base microsoft/FrogNano-4B-2609 (revisión `b90468c1`), publicada por shardiolabs. El objetivo del repositorio no es crear un modelo nuevo, sino adaptar el checkpoint BF16 original a un formato de pesos que TensorFold (motor CUDA de shardiolabs) pueda servir en GPUs NVIDIA, ya que su motor CUDA solo lee pesos cuantizados.

El modelo base pertenece a la familia Qwen 3.5 (según las etiquetas del repositorio) y está orientado a generación de código, tool calling y conversación en inglés. La cuantización usa pesos afín de 4 bits con group size 64 generados con mlx-lm 0.32.0, ocupa unos 2,6 GB en disco (2,7 GB de repositorio) y mantiene el tokenizador y la plantilla de chat originales.

La relevancia práctica del checkpoint es que reduce el uso de VRAM de 13,1 GiB (BF16 en vLLM) a entre 3,4 y 9,9 GiB en una RTX 4090 Laptop de 16 GB, manteniendo una tasa de acierto del 91 % frente al 93 % del original en una comprobación de 80 prompts, con decodificación de 52,4 tok/s en un solo flujo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de la familia Qwen 3.5 (etiqueta `qwen3_5`), solo texto |
| Parametros totales | 4B (según el nombre del modelo base; el recuento no está verificado) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible de forma explícita; se han medido decodificaciones estables hasta 32k tokens de contexto |
| Tipos de cuantizacion | MLX affine 4-bit, group size 64 (mlx-lm 0.32.0) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT según la etiqueta del repositorio; la model card original cita Apache 2.0 en su fila de licencia |
| Formato de pesos | Safetensors (MLX), cuantización afín de 4 bits, ~2,6 GB |

## Arquitectura y entrenamiento

El checkpoint deriva de microsoft/FrogNano-4B-2609, un modelo denso de 4B parámetros de la familia Qwen 3.5 orientado a código, tool calling y conversación. La conversión a MLX 4-bit se realizó con mlx-lm 0.32.0 usando cuantización afín con group size 64. Respecto al original se introdujeron varios cambios de formato: la capa de salida `lm_head` se escribió como copia exacta de `embed_tokens` antes de cuantizar con `tie_word_embeddings: false` (TensorFold 0.6.3 rechaza cabezas con pesos atados); se eliminó la torre de visión (297 tensores y `vision_config`), ya que el uso previsto del modelo es solo texto; se eliminó la capa MTP (15 tensores); y se añadió un `generation_config.json` con `eos_token_id: [248046, 248044]` para que las respuestas terminen al final del turno.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base. La model card del derivado indica explícitamente que no cambia nada más allá del formato de almacenamiento y remite a la model card original para el uso previsto, las limitaciones y las directrices de seguridad.

## Capacidades

- Generación de texto en inglés con modo conversacional y plantilla de chat incluida.
- Generación de código: en la comprobación del autor, 27 de 30 prompts de código Python pasaron tests unitarios en sandbox.
- Tool calling / function calling: 26 de 30 llamadas correctas (herramienta y argumentos); todas las llamadas generadas fueron JSON válido.
- Razonamiento y matemáticas: 20 de 20 prompts correctos en la comprobación con thinking desactivado.
- Modo thinking (etiquetas think): disponible; con thinking activado y `max_tokens` 4096, 8 de 10 prompts correctos.
- Razonamiento multi-paso y uso en agentes: soportado a través de tool calling y modo thinking, aunque sin evaluación específica de agentes.
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma del repositorio.
- Capacidades de visión: no disponibles; la torre de visión fue eliminada en esta conversión y la model card original no declara soporte de imagen o vídeo.

## Casos de uso

- Asistente de código en local: el modelo puede generar funciones y parches en Python con una tasa de acierto del 91 % en la comprobación del autor, y cabe en una GPU de portátil de 16 GB, lo que permite integrarlo en flujos de desarrollo sin conexión.
- Automatización de tool calling en pipelines: con 26 de 30 llamadas correctas y JSON válido en el 100 % de los casos, es adecuado para orquestar APIs internas, consultas a bases de datos o ejecución de comandos en agentes ligeros.
- Servicio multi-cliente en una sola GPU: TensorFold con `--parallel 8` alcanza 319,1 tok/s agregados con 8 flujos simultáneos en una RTX 4090 Laptop, suficiente para atender varias sesiones de chat o agentes concurrentes.
- Procesamiento de documentos largos: la decodificación se mantiene en 49-50 tok/s entre 0,5k y 32k tokens de contexto, y ocho prompts de 28k tokens simultáneos completaron con 9,9 GiB de VRAM, lo que permite resumir o analizar documentos extensos en local.
- Razonamiento matemático asistido: con 20 de 20 aciertos en razonamiento y matemáticas en modo sin thinking, sirve para resolución de problemas paso a paso en entornos educativos o de validación.
- Despliegue en estaciones de trabajo con GPU consumer: al ocupar entre 3,4 y 9,9 GiB según la carga, es viable en RTX 4090, 4080 o portátiles de 16 GB para prototipado y demos internas.
- Evaluación comparativa de cuantizaciones: al incluir métricas frente al BF16 original, el repositorio sirve como referencia para medir la pérdida de calidad de la cuantización 4-bit en tareas de código y tool calling.

## Benchmarks y rendimiento

Comprobación cualitativa del autor contra el BF16 original (vLLM 0.30.0), greedy, thinking desactivado, `max_tokens` 1024:

| Tarea | Este checkpoint (4-bit) | Original BF16 |
|---|---|---|
| Código Python (30 prompts, tests unitarios) | 27 | 26 |
| Tool calls (30 prompts, herramienta y argumentos) | 26 | 28 |
| Razonamiento y matemáticas (20 prompts) | 20 | 20 |
| Total (80 prompts) | 73 (91 %) | 74 (93 %) |

Con thinking activado (10 prompts, `max_tokens` 4096): 8 aciertos en el checkpoint 4-bit frente a 9 en BF16; el fallo fue una respuesta que repitió su razonamiento hasta el límite de tokens.

Rendimiento medido en una RTX 4090 Laptop (16 GB) con TensorFold 0.6.3, greedy, thinking activado, `max_tokens` 512, mediana de 3 prompts:

| Métrica | Este checkpoint (TensorFold 0.6.3) | Original BF16 (vLLM 0.30.0) |
|---|---|---|
| Decode, un flujo | 52,4 tok/s | 59,9 tok/s |
| Time to first token | 0,045 s | 0,054 s |
| Memoria GPU (tarjeta completa) | 3,4 GiB con prompts cortos; 7,3 GiB máximo en el benchmark (límite 11 GiB) | 13,1 GiB |

Escalado con TensorFold `--parallel 8` (512 tokens por petición, greedy, thinking activado, mediana de 5 rondas):

| Flujos | Total | Por flujo |
|---|---|---|
| 1 | 50,4 tok/s | 50,6 tok/s |
| 2 | 93,4 tok/s | 46,9 tok/s |
| 4 | 176,5 tok/s | 44,3 tok/s |
| 8 | 319,1 tok/s | 40,3 tok/s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 3,4 GiB con prompts cortos y un flujo; hasta 7,3 GiB en el benchmark de un flujo; hasta 9,9 GiB con ocho prompts de 28k tokens simultáneos bajo un límite de 11 GiB.
- GPU recomendadas: RTX 4090 (probada en versión Laptop de 16 GB); cualquier GPU NVIDIA con al menos 11-12 GB de VRAM para cargas multi-flujo con contexto largo.
- Cabe en GPU consumer: sí, en RTX 4090, 4080 y portátiles de 16 GB; el BF16 original necesitaba 13,1 GiB, por lo que esta cuantización amplía el rango de GPUs compatibles.
- Opciones de despliegue: TensorFold 0.6.3 o superior con CUDA (`tensorfold serve shardiolabs/FrogNano-4B-2609-MLX-4bit --no-drafts --parallel 8`), o mediante Keystone con la receta `tensorfold/frognano-4b-mlx-4bit-rtx4090`. No se mencionan otras opciones (vLLM, llama.cpp, Ollama, TGI) para este checkpoint cuantizado.
- Latencia y throughput: TTFT de 0,045 s; 52,4 tok/s en un flujo; 319,1 tok/s agregados con 8 flujos; 49-50 tok/s por flujo estable entre 0,5k y 32k tokens de contexto.
- Nota de configuración: `--no-drafts` es obligatorio porque no existe drafter para este modelo y el motor Qwen denso de TensorFold en CUDA requiere un drafter o esa opción. Conviene fijar `TENSORFOLD_CUDA_MEMORY_LIMIT_GB` según el contexto y los flujos previstos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FrogNano-4B-2609-MLX-4bit (este) | 4B (no verificado) | Hasta 32k medidos | 91 % en comprobación de 80 prompts; 52,4 tok/s en RTX 4090 Laptop | MIT (etiqueta) / Apache 2.0 (card original) | Hugging Face, formato MLX 4-bit, motor TensorFold |
| microsoft/FrogNano-4B-2609 (BF16) | 4B | No disponible | 93 % en la misma comprobación; 59,9 tok/s en vLLM | MIT / Apache 2.0 | Hugging Face, BF16, vLLM |
| Alternativas de 4B de la familia Qwen 3.5 | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de otros modelos comparables en la información proporcionada; la única comparación documentada es frente al checkpoint BF16 del que deriva.

## Limitaciones y advertencias

- Solo inglés: la etiqueta de idioma del repositorio es `en`; no hay evaluación multilingüe.
- Solo texto: la torre de visión fue eliminada en esta conversión y el modelo original no declara soporte de imagen o vídeo.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual; la comprobación del autor se limita a 80 prompts de código, tool calling y matemáticas.
- Modo thinking: con thinking activado se observó una respuesta que repetía su razonamiento hasta agotar el límite de tokens; es necesario fijar `max_tokens` cuando se activa.
- Licencia ambigua: el repositorio está etiquetado como MIT, pero la model card original cita Apache 2.0 en su fila de licencia; conviene revisar el repositorio original antes de uso comercial.
- Dependencia de motor: el checkpoint está pensado para TensorFold en CUDA y requiere `--no-drafts`; no se documenta compatibilidad con otros motores de inferencia.
- Memoria: el consumo crece con el contexto y el número de flujos; sin un límite de memoria configurado, ocho prompts de 28k tokens pueden acercarse a los 10 GiB.
- Recuento de parámetros no verificado: el tamaño de 4B proviene del nombre del modelo base, no de un recuento confirmado.
- Repositorio con poca tracción: 33 descargas y 0 likes en el momento de la consulta; no hay validación independiente de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/shardiolabs/FrogNano-4B-2609-MLX-4bit
- Modelo base: https://huggingface.co/microsoft/FrogNano-4B-2609
- TensorFold: https://github.com/ashhart/TensorFold
- Issue de TensorFold sobre cabezas atadas: https://github.com/ashhart/TensorFold/issues/306
- Keystone: https://github.com/shardiolabs/keystone
- Receta de despliegue: https://github.com/shardiolabs/recipes/tree/main/tensorfold/frognano-4b-mlx-4bit-rtx4090
