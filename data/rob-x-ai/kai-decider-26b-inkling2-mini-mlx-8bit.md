# rob-x-ai/kai-decider-26b-inkling2-mini-MLX-8bit

## Resumen

kai-decider-26b-inkling2-mini MLX 8-bit es una conversion a MLX del modelo de decision kai-decider-26b-inkling2-mini de kroonen-ai, cuantizada a 8 bits para su uso en Apple Silicon. El modelo original parte de una arquitectura Inkling 2 (denominada inkling2_loop en los tags) con 26.388.559.360 parametros, y ha sido adaptado especificamente para tareas de clasificacion y decision: dado un estado y una serie de preguntas tipadas, devuelve una distribucion de probabilidad sobre las opciones de respuesta leyendo los logits del siguiente token sobre las etiquetas de cada opcion.

La relevancia de este checkpoint es doble. Por un lado, demuestra el flujo de conversion de modelos Inkling 2 a MLX mediante mlx-lm, incluyendo un parche sobre un pull request aun no fusionado (PR #2086) para manejar pesos de expertos en bf16 en lugar de NVFP4. Por otro, valida que la cuantizacion a 8 bits preserva el comportamiento de decision del modelo bf16 original: en OpenDecisions y JevBench la opcion top coincide en todas las preguntas, y en 200 preguntas de Typed Decisions la coincidencia es del 89,0% con una precision de 0,670 frente a 0,655 del modelo sin cuantizar.

El modelo esta pensado para competiciones y evaluacion (White Circle Halo Competition), con licencia muse-spark-open, y solo declara soporte para ingles. Con 28,4 GB de pesos en 8 bits, es un modelo grande para inferencia local, aunque viable en equipos Apple con memoria unificada suficiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Inkling 2 (inkling2_loop), transformer con pesos convertidos a MLX |
| Parametros totales | 26.388.559.360 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits afín (affine), group size 64; existe tambien version 4-bit MLX y GGUF |
| Idiomas soportados | en (ingles) |
| Licencia | muse-spark-open (other) |
| Formato de pesos | safetensors en formato MLX (28,4 GB) |

## Arquitectura y entrenamiento

El modelo base es un Inkling 2, una arquitectura transformer con atencion estandar y pesos de expertos en bf16, segun se deduce del parche aplicado al cargador de pesos del PR #2086 de mlx-lm (que originalmente esperaba pesos de expertos empaquetados como NVFP4). La conversion a MLX se realizo con `mlx_lm.convert --quantize --q-bits 8 --q-group-size 64` sobre el commit `de9a97b`, con una modificacion de una linea en el cargador para limitar el `view(mx.uint32)` a tensores uint8, ya que en este checkpoint los expertos estan en bf16. La carga de los pesos convertidos no requiere cambios adicionales.

El entrenamiento original (datos, numero de tokens, composicion del dataset, RLHF/DPO) no se detalla en la informacion disponible; la model card remite a la del modelo base kroonen-ai/kai-decider-26b-inkling2-mini para los detalles de entrenamiento, exposicion a benchmarks y licencia. Si se documenta un control de contaminacion: antes del entrenamiento, cada fila de entrenamiento se comparo contra cada item de los benchmarks publicos (Typed Decisions, OpenDecisions, JevBench public tiers, DecisionPivot, BEV y toda la suite Decision Index 0.3) mediante hash exacto, MinHash de 5-gramas de caracteres con umbral 0,7 y coincidencia de runs de 13 palabras; se descartaron 45.385 filas coincidentes.

La innovacion tecnica principal es el modo de decision: el modelo no genera texto libre, sino que lee la distribucion del siguiente token sobre los identificadores de las etiquetas de cada opcion y aplica temperaturas de calibracion por tipo de pregunta (choice 0,979, noul 0,882, score 1,07) definidas en `decision.json`.

## Capacidades

- Decision tipada: responde preguntas de tipo `choice` (probabilidad por criterio), `noul` (probabilidad de verdadero) y `score` (probabilidad por nivel y valor esperado).
- Clasificacion de texto: pipeline declarado `text-classification`, orientado a etiquetar estados estructurados.
- Razonamiento sobre estados JSON: procesa estados con campos anidados (por ejemplo, facturas con vendor, total, paid, due) y responde preguntas sobre ellos.
- Calibracion de probabilidades: temperaturas por tipo de pregunta para ajustar la confianza de las respuestas.
- Plantillas de prompt: usa `decision_template.jinja` y `decision.json` del repositorio para construir las entradas.
- Multilingue: no disponible; solo declara ingles.
- Tool calling / function calling: no disponible.
- Capacidades de agente o razonamiento multi-paso: no disponibles como tales; el modelo esta disenado para decision de un solo paso sobre un estado dado.
- Vision o audio: no disponible.

## Casos de uso

- Clasificacion de facturas y cuentas por pagar: dado un estado JSON con proveedor, importe, estado de pago y fecha de vencimiento, el modelo devuelve la probabilidad de que la factura este pagada, vencida o en borrador, y la urgencia esperada; util para priorizar colas de finanzas.
- Triaje de alertas operativas: con preguntas de tipo `noul` ("deberia alertarse a finanzas?") el modelo produce una probabilidad calibrada que se puede umbralizar para enrutar alertas sin intervencion humana.
- Enrutamiento de tickets de soporte: usando preguntas `choice` con criterios definidos, se asigna cada ticket a una cola con una distribucion de probabilidad, lo que permite revision humana solo en casos ambiguos.
- Puntuacion de riesgo en pipelines de decision: las preguntas `score` devuelven niveles con valor esperado, adecuadas para ordenar casos por severidad antes de un revisor.
- Validacion de estados estructurados: comprobar si un registro cumple condiciones (por ejemplo, si un pago esta pendiente) leyendo directamente el estado, sin generar texto libre que requiera parseo.
- Evaluacion comparativa de modelos de decision: el checkpoint sirve para reproducir los resultados de OpenDecisions, JevBench y Typed Decisions en entornos Apple Silicon o CUDA con MLX, comparando contra el modelo bf16.
- Prototipado local en Apple Silicon: con mlx-lm y 28,4 GB de pesos, se puede ejecutar en equipos con memoria unificada amplia para experimentar con decisiones calibradas sin depender de servidores remotos.

## Benchmarks y rendimiento

Resultados reportados en la model card, comparando el checkpoint MLX 8-bit con el modelo bf16 original en transformers, con las mismas preguntas:

| Benchmark | Preguntas | Coincidencia opcion top | Brecha media de probabilidad | Precision MLX 8-bit | Precision bf16 |
|---|---|---|---|---|---|
| OpenDecisions | 40 | 100% | 0,014 | no disponible | no disponible |
| JevBench | 40 | 100% | 0,024 | no disponible | no disponible |
| Typed Decisions | 200 | 89,0% | 0,063 (maxima 0,41) | 0,670 | 0,655 |
| Decision score (test held-out) | no disponible | no disponible | no disponible | no disponible | 81,79 (bf16) frente a 73,56 del modelo base |

La evaluacion del checkpoint MLX se realizo en el backend CUDA de MLX (MLX 0.32.5, una RTX PRO 6000), no en Apple Silicon.

## Requisitos de hardware

- VRAM/memoria estimada: 28,4 GB solo para los pesos en 8 bits; se necesita memoria adicional para el estado de inferencia y el tokenizador. En la practica, un equipo con al menos 32-36 GB de memoria unificada o VRAM.
- GPU recomendadas: RTX PRO 6000 (usada en la validacion), A100 40/80 GB, H100; en Apple Silicon, equipos con memoria unificada de 36 GB o superior (M2 Max/Ultra, M3 Max/Ultra, M4 Max).
- Cabe en GPU consumer: si, en RTX 4090 (24 GB) no cabe con holgura en 8 bits; seria necesario usar la version 4-bit MLX o GGUF cuantizada. En Apple Silicon con 36 GB o mas es viable.
- Opciones de despliegue: mlx-lm (requiere el commit `de9a97b` del PR #2086), transformers >= 5.26 para el codigo de decision, y GGUF para Ollama/llama.cpp mediante el repositorio rob-x-ai/kai-decider-26b-inkling2-mini-GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kai-decider-26b-inkling2-mini MLX 8-bit (este) | 26,39 B | no disponible | MLX safetensors 8-bit | muse-spark-open | Hugging Face, 54 descargas |
| kai-decider-26b-inkling2-mini (bf16) | 26,39 B | no disponible | safetensors bf16 | muse-spark-open | Hugging Face (kroonen-ai) |
| kai-decider-26b-inkling2-mini MLX 4-bit | 26,39 B | no disponible | MLX safetensors 4-bit | muse-spark-open | Hugging Face (rob-x-ai) |
| kai-decider-26b-inkling2-mini GGUF | 26,39 B | no disponible | GGUF | muse-spark-open | Hugging Face (rob-x-ai) |

No se dispone de datos de benchmarks de modelos alternativos de la misma categoria en la informacion proporcionada; la comparativa se limita a las variantes del mismo modelo base.

## Limitaciones y advertencias

- Solo soporta ingles; no se declara soporte multilingue.
- Esta disenado exclusivamente para decision y clasificacion; no es un modelo generativo de texto libre ni un chatbot.
- La licencia muse-spark-open es de tipo "other"; es necesario revisar el archivo LICENSE-MUSE-SPARK-OPEN.md antes de cualquier uso comercial.
- La evaluacion del checkpoint MLX se hizo en CUDA, no en Apple Silicon; el rendimiento en hardware Apple no esta verificado en la informacion disponible.
- Requiere una version no fusionada de mlx-lm (commit `de9a97b`, PR #2086) y transformers >= 5.26; la API puede cambiar.
- Riesgo de alucinacion y sesgos: no se documentan en la informacion disponible; al ser un modelo de decision, los errores se manifiestan como probabilidades mal calibradas, no como texto inventado.
- La coincidencia con el modelo bf16 no es total: en Typed Decisions la opcion top difiere en un 11% de las preguntas, con brechas de hasta 0,41, lo que puede afectar a decisiones umbralizadas.
- El modelo esta vinculado a una competicion (White Circle Halo Competition); su mantenimiento y soporte a largo plazo no estan garantizados.
- No se especifican la longitud de contexto ni los datos de entrenamiento en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rob-x-ai/kai-decider-26b-inkling2-mini-MLX-8bit
- Modelo base bf16: https://huggingface.co/kroonen-ai/kai-decider-26b-inkling2-mini
- Version GGUF: https://huggingface.co/rob-x-ai/kai-decider-26b-inkling2-mini-GGUF
- Version MLX 4-bit: https://huggingface.co/rob-x-ai/kai-decider-26b-inkling2-mini-MLX-4bit
- Licencia: https://huggingface.co/rob-x-ai/kai-decider-26b-inkling2-mini-MLX-8bit/blob/main/LICENSE-MUSE-SPARK-OPEN.md
- Pull request de mlx-lm con soporte Inkling 2: https://github.com/ml-explore/mlx-lm/pull/2086
- Commit de mlx-lm usado: https://github.com/ml-explore/mlx-lm/commit/de9a97b3080b56a8f8de5846c0562c7a84ffba85
