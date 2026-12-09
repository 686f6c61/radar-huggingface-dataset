# rob-x-ai/kai-decider-26b-inkling2-mini-MLX-4bit

## Resumen

kai-decider-26b-inkling2-mini es un modelo de decisión (decision model) desarrollado por rob-x-ai, una conversión a MLX del modelo base kroonen-ai/kai-decider-26b-inkling2-mini, cuantizada a 4 bits para su ejecución en Apple silicon. A diferencia de un modelo generativo convencional, el modelo recibe un estado (state) y un conjunto de preguntas tipadas (`choice`, `noul`, `score`) y devuelve, para cada pregunta, una distribución de probabilidad sobre las opciones disponibles, extraída de la distribución next-token sobre las etiquetas de las opciones.

El modelo cuenta con 26.388.559.360 parámetros totales (26,4 mil millones) y se distribuye en formato MLX safetensors con cuantización afín de 4 bits y tamaño de grupo 64, lo que resulta en un repositorio de 15,4 GB. La arquitectura subyacente es Inkling 2 (según la librería mlx-lm y el pull request #2086 que añade soporte), aunque la información disponible no detalla si se trata de un transformer denso, MoE o híbrido.

Su relevancia radica en que aborda una tarea concreta y poco cubierta: la toma de decisiones estructurada con salidas probabilísticas calibradas, en lugar de generación de texto libre. La conversión a MLX 4 bits permite ejecutar un modelo de 26B en hardware de Apple, y el autor ha validado la fidelidad de la cuantización frente al modelo bf16 original en varios conjuntos de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Inkling 2 (familia `inkling2_loop`; no se especifica si es transformer denso, MoE o hibrido) |
| Parametros totales | 26.388.559.360 (26,4 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits afin, tamano de grupo 64 (esta version); existe version 8 bits MLX y GGUF |
| Idiomas soportados | en (ingles) |
| Licencia | muse-spark-open (licencia personalizada, ver LICENSE-MUSE-SPARK-OPEN.md) |
| Formato de pesos | MLX safetensors (4-bit); tambien bf16 safetensors y GGUF en otros repos |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de la etiqueta `inkling2_loop` y la referencia a Inkling 2 en el pull request de mlx-lm. No se especifica si se trata de un transformer denso, una mezcla de expertos (MoE), un modelo hibrido o una arquitectura con atencion lineal. Tampoco se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

Lo que si se documenta es el proceso de cuantizacion: la conversion se realizo con `mlx_lm.convert --quantize --q-bits 4 --q-group-size 64` usando mlx-lm en el commit `de9a97b`, correspondiente al pull request #2086 (no fusionado). El autor modifico una linea del cargador de pesos de dicho pull request, que leia todos los pesos de expertos como bytes NVFP4 empaquetados (`.view(mx.uint32)`); dado que los expertos de este checkpoint estan en bf16, la vista se limito a tensores uint8. La carga de los pesos convertidos no requiere cambios adicionales.

La validacion de la cuantizacion se realizo con mlx-lm sobre el backend CUDA de MLX (MLX 0.32.5, una RTX PRO 6000), no en Apple silicon, comparando contra los resultados de evaluacion del modelo bf16 en transformers con las mismas preguntas. En OpenDecisions (40 preguntas) y JevBench (40 preguntas) la opcion superior coincide en todas las preguntas (diferencia media de probabilidad 0,010 y 0,020 respectivamente). En 200 preguntas de Typed Decisions la coincidencia es del 85,0% (diferencia media 0,096, maxima 0,41), con una precision de 0,635 frente a 0,655 del bf16.

## Capacidades

- Clasificacion de decisiones estructurada: responde preguntas tipadas `choice` (seleccion entre criterios con probabilidad por opcion), `noul` (probabilidad de verdadero) y `score` (probabilidad por nivel y valor esperado).
- Salidas probabilisticas calibradas: las probabilidades se calibran con temperaturas por tipo de pregunta definidas en `decision.json` (`choice` 0,979, `noul` 0,882, `score` 1,07).
- Procesamiento de estados estructurados: acepta un objeto `state` (por ejemplo, JSON con campos de factura) del que extrae informacion para responder.
- Razonamiento sobre criterios: cada pregunta `choice` puede incluir criterios con descripcion textual, y el modelo asigna probabilidad a cada uno.
- Integracion con transformers: usa `DecisionConfig`, `label_token_ids` y `process_scores` del modulo `transformers.decision` para construir prompts y leer respuestas.
- Soporte multi-pregunta: procesa varias preguntas en una sola peticion mediante `config.prepare_inputs`.
- Capacidad multilingue: limitada al ingles (`language: en`).
- No se documentan capacidades de generacion de texto libre, codigo, matematicas, vision, audio, tool calling ni agentes multi-paso.

## Casos de uso

- Clasificacion de estado de facturas: dado un JSON con proveedor, importe, estado de pago y fecha de vencimiento, el modelo devuelve la probabilidad de cada estado (pagada, vencida, borrador) y una alerta booleana para finanzas. Es adecuado porque la tarea es exactamente una decision `choice` con criterios textuales.
- Triaje de urgencia en soporte: con un estado que describa un ticket (prioridad, cliente, tiempo abierto), se pregunta por el nivel de urgencia mediante una pregunta `score` con niveles ("puede esperar", "esta semana", "hoy", "ahora") y se obtiene el valor esperado para priorizar la cola.
- Enrutamiento de solicitudes: dada una solicitud con campos estructurados, decidir a que departamento asignarla usando una pregunta `choice` con un criterio por departamento; las probabilidades permiten umbrales de confianza y derivacion a revision humana.
- Deteccion de riesgo en operaciones: evaluar si una transaccion debe marcarse para revision con una pregunta `noul` (probabilidad de verdadero) sobre el estado de la operacion, aprovechando la calibracion por temperatura del tipo `noul`.
- Moderacion de contenido estructurado: clasificar publicaciones o comentarios descritos por metadatos en categorias de politica mediante preguntas `choice`, con la probabilidad por categoria como senal de confianza.
- Validacion de formularios y datos: comprobar si un registro cumple condiciones (por ejemplo, "el campo X es coherente con Y") como pregunta `noul`, integrado en pipelines de calidad de datos.
- Toma de decisiones en agentes: usar el modelo como componente de decision dentro de un agente, donde el estado es el contexto acumulado y las preguntas definen las acciones posibles, devolviendo probabilidades para la seleccion de accion.

## Benchmarks y rendimiento

Los unicos datos de evaluacion disponibles comparan la version MLX 4 bits con el modelo bf16 original, no con modelos de referencia externos:

| Benchmark | Preguntas | Coincidencia en opcion superior | Diferencia media de probabilidad | Precision 4-bit vs bf16 |
|---|---|---|---|---|
| OpenDecisions | 40 | 100% | 0,010 | no disponible |
| JevBench | 40 | 100% | 0,020 | no disponible |
| Typed Decisions | 200 | 85,0% | 0,096 (maxima 0,41) | 0,635 vs 0,655 |

No se han publicado resultados de benchmarks frente a otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 15,4 GB para los pesos en 4 bits, mas overhead de activaciones y cache; el autor no proporciona cifras exactas de memoria total.
- GPU recomendadas: el autor valido en una RTX PRO 6000 con el backend CUDA de MLX; para Apple silicon se requiere MLX 0.32.5 o superior y mlx-lm en el commit `de9a97b`.
- Cabe en GPU de consumo: si, en tarjetas con al menos 16-24 GB de VRAM (por ejemplo, RTX 4090, RTX 3090) o en Mac con memoria unificada de 24 GB o mas, aunque no se documentan pruebas en estas configuraciones.
- Opciones de despliegue: mlx-lm (con el commit indicado) para MLX; el modelo base bf16 esta disponible para transformers; existe una conversion GGUF para Ollama y llama.cpp en `rob-x-ai/kai-decider-26b-inkling2-mini-GGUF` y una version MLX 8 bits.
- Latencia y throughput: no disponibles. Nota: no existe un servidor MLX que responda peticiones de decision; el codigo de ejemplo ejecuta el forward pass en mlx-lm y delega la construccion de prompts y lectura de respuestas al codigo de decision de transformers.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables de la misma categoria (modelos de decision con salidas probabilisticas) en la documentacion proporcionada. Como referencia de formatos alternativos del mismo modelo:

| Modelo | Parametros | Cuantizacion | Formato | Licencia |
|---|---|---|---|---|
| rob-x-ai/kai-decider-26b-inkling2-mini-MLX-4bit | 26,4B | 4 bits | MLX safetensors | muse-spark-open |
| rob-x-ai/kai-decider-26b-inkling2-mini-MLX-8bit | 26,4B | 8 bits | MLX safetensors | muse-spark-open |
| rob-x-ai/kai-decider-26b-inkling2-mini-GGUF | 26,4B | no disponible | GGUF | muse-spark-open |
| kroonen-ai/kai-decider-26b-inkling2-mini | 26,4B | bf16 | safetensors | muse-spark-open |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible.
- Riesgo de alucinacion: aunque el modelo no genera texto libre, las probabilidades pueden estar mal calibradas en dominios alejados de los datos de entrenamiento; la calibracion por temperatura se ajusto sobre los tipos de pregunta del modelo base.
- Limitacion de idioma: solo soporta ingles (`language: en`); no se garantiza comportamiento en castellano ni otros idiomas.
- Restriccion de licencia: la licencia `muse-spark-open` es personalizada; es necesario revisar `LICENSE-MUSE-SPARK-OPEN.md` antes de cualquier uso comercial. El modelo se creo para la competicion "White Circle Halo Competition".
- Dependencia de codigo no fusionado: la carga requiere mlx-lm en el commit `de9a97b` (pull request #2086 no fusionado); futuras versiones de mlx-lm podrian romper la compatibilidad.
- Sin servidor de inferencia: no existe un servidor MLX que responda peticiones de decision; es necesario ejecutar el forward pass manualmente y usar el codigo de decision de transformers (version >= 5.26).
- Perdida de fidelidad por cuantizacion: en Typed Decisions la coincidencia con el bf16 es del 85,0% y la precision cae de 0,655 a 0,635; en tareas sensibles a la calibracion conviene validar contra el modelo bf16.
- Solapamiento de fuentes en entrenamiento: el autor reconoce que, aunque ningun item de benchmark esta en los datos de entrenamiento (45.385 filas eliminadas por coincidencia exacta, MinHash y rachas de 13 palabras), el mix de entrenamiento contiene otros ejemplos de datasets publicos de los que se construyen esos benchmarks, por lo que persiste solapamiento a nivel de fuente.
- Validacion solo en CUDA: la conversion se verifico en el backend CUDA de MLX, no en Apple silicon, pese a ser el objetivo declarado del formato MLX.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rob-x-ai/kai-decider-26b-inkling2-mini-MLX-4bit
- Modelo base (bf16 safetensors): https://huggingface.co/kroonen-ai/kai-decider-26b-inkling2-mini
- Conversion GGUF: https://huggingface.co/rob-x-ai/kai-decider-26b-inkling2-mini-GGUF
- Conversion MLX 8 bits: https://huggingface.co/rob-x-ai/kai-decider-26b-inkling2-mini-MLX-8bit
- Licencia: https://huggingface.co/rob-x-ai/kai-decider-26b-inkling2-mini-MLX-4bit/blob/main/LICENSE-MUSE-SPARK-OPEN.md
- Pull request de mlx-lm que anade Inkling 2: https://github.com/ml-explore/mlx-lm/pull/2086
- Commit de mlx-lm usado en la conversion: https://github.com/ml-explore/mlx-lm/commit/de9a97b3080b56a8f8de5846c0562c7a84ffba85
