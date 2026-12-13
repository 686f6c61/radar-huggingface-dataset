# peculiar-ragdoll/Nail-Qwen4-35B-A3B-GGUF

## Resumen

Nail-Qwen4-35B-A3B-GGUF es una coleccion de cuantizaciones GGUF del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario peculiar-ragdoll. El modelo base es un transformer de tipo mezcla de expertos (MoE) con capacidades multimodales (image-text-to-text), orientado a tareas de codigo agentico y conversacion token-eficiente. La particularidad de esta publicacion no reside en los pesos, sino en la plantilla de chat "Sharp Qwen4 template v1.0.0" embebida en cada cuantizacion, que modifica el comportamiento del modelo sin alterar sus pesos.

Las cuantizaciones proceden de los quants UD (Unsloth Dynamic) de Unsloth, en el rango de UD-IQ2_S a UD-Q4_K_M, y estan pensadas para su uso con llama.cpp. La plantilla Sharp aplica un prompt mas conciso que reduce el numero de tokens de respuesta y el tiempo por tarea en escenarios agenticos, a costa de una ligera perdida de precision en preguntas de conocimiento segun los datos del autor.

El modelo declara un contexto nativo de 1.048.576 tokens, soporte de vision mediante proyector multimodal y un diseno de eficiencia de tokens que lo hace relevante para pipelines de agentes y codificacion automatica donde el coste por token y la latencia importan. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), multimodal (vision + texto) |
| Parametros totales | 56.376.690.560 (56,4 mil millones, segun safetensors del modelo base) |
| Parametros activos | no disponible (el nombre indica 3B activos, no confirmado en la informacion) |
| Longitud de contexto | 1.048.576 tokens (nativo) |
| Tipos de cuantizacion | UD-IQ2_S, UD-IQ3_XXS, UD-IQ4_XS, UD-Q4_K_M (GGUF) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos shards por cuantizacion) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos con capacidades multimodales de entrada imagen-texto. Segun la model card, el modelo esta entrenado para operar con cache KV de 4 bits (NVFP4 en vLLM), lo que permite extender el contexto hasta 1.048.576 tokens con un coste de memoria adicional de aproximadamente 5 GB respecto a 262K tokens en f16. Incluye un proyector de vision que anade 0,9 GB de memoria y una tabla de embeddings n-gram por capa que llama.cpp mapea en memoria sin cargarla en VRAM.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La innovacion destacable de esta publicacion concreta es la plantilla Sharp Qwen4 v1.0.0 embebida, que modifica el prompt de sistema y el formato de conversacion para reducir la verbosidad de las respuestas y el consumo de tokens, manteniendo los mismos pesos. El autor reporta que la plantilla reduce un 24% el tiempo por tarea y un 9% los tokens por solucion en SWE-bench-Live, y un 37% los tokens de respuesta en Claw-Eval.

## Capacidades

- Generacion de texto y conversacion multi-turno con contexto muy largo (hasta 1M tokens).
- Razonamiento agentico y resolucion de tareas de codigo (agentic-coding), con soporte para flujos de multiples pasos.
- Comprension de imagenes (pipeline image-text-to-text) mediante proyector de vision.
- Modo de razonamiento con etiquetas think y presupuesto de tokens configurable (think budget de 256 tokens con salida temprana mediante Callo).
- Clasificacion de decisiones (System One) mediante el servidor Callosum, que devuelve probabilidades por opcion en un solo paso forward.
- Soporte de plantilla de chat Jinja con opcion `terse` para activar o desactivar el prompt conciso.
- Capacidades multilingues limitadas a ingles y chino.
- Compatibilidad con endpoints de llama.cpp y despliegue via `llama-server`.

## Casos de uso

- Codificacion agentica en produccion: el modelo resuelve tareas de reparacion de bugs y generacion de parches en entornos tipo SWE-bench, con un tiempo medio de 21,7 minutos por solucion y menor consumo de tokens que el modelo base, lo que reduce el coste de ejecucion en pipelines de CI/CD.
- Atencion al cliente automatizada: la ventana de 1M tokens permite gestionar conversaciones multi-turno con historial extenso y documentacion adjunta sin truncar el contexto.
- Analisis de documentos con imagenes: al ser image-text-to-text, puede procesar capturas, diagramas o documentos escaneados junto con texto para extraer informacion estructurada.
- Clasificacion y enrutamiento de peticiones: mediante Callosum, el modelo actua como clasificador de System One que devuelve probabilidades por opcion en un solo paso, util para enrutar consultas en sistemas de agentes sin cargar un segundo modelo.
- Asistente de codigo en IDE: la plantilla Sharp reduce la verbosidad de las respuestas, lo que agiliza la interaccion en editores y reduce el coste por sugerencia.
- Despliegue en hardware de consumo: las cuantizaciones de 2 y 3 bits (25,5 GB y 28,7 GB de descarga) permiten ejecutar el modelo en equipos con RAM unificada o GPUs de gama alta con memoria suficiente, incluyendo Mac Studio.
- Investigacion en eficiencia de tokens: la publicacion incluye perfiles de pensamiento calibrados y utilidades para medir el impacto de la plantilla en calidad y latencia, util para experimentos de optimizacion de agentes.

## Benchmarks y rendimiento

Datos reportados por el autor con UD-Q4_K_M en Mac Studio M2 Ultra con llama.cpp, misma GGUF en ambos brazos y solo cambiando la plantilla:

| Benchmark | Nail-Qwen4 | Qwen4 stock |
|---|---|---|
| SWE-bench-Live, resueltos / 25 (3 semillas) | 13,3 | 12,0 |
| Minutos por solucion (SWE-bench-Live) | 21,7 | 28,4 |
| Claw-Eval multi-turno, calidad de respuesta | 91,8% | 91,3% |
| Tokens de respuesta por conversacion (Claw-Eval) | 6,1K | 9,8K |
| Minutos por conversacion (Claw-Eval) | 7,8 | 10,2 |
| MMLU-Pro (100 preguntas x 3 semillas) | 81,7% | 86,3% |
| Decision Index (subconjunto publico, think 256) | 54,2 | no disponible (Clef-Flash: 54,9) |

El autor advierte que la plantilla terse reduce la precision en MMLU-Pro (p = 0,045) y que la puntuacion oficial de Claw-Eval es 86,4% frente a 87,5% del modelo stock, dentro del ruido estadistico. Solo UD-Q4_K_M esta benchmarkeado.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia con contexto de 262K y KV en f16: 21,3 GB (UD-IQ2_S), 24,5 GB (UD-IQ3_XXS), 27,7 GB (UD-IQ4_XS), 30,8 GB (UD-Q4_K_M).
- Memoria con contexto de 1M y KV q4_0: 26,2 GB (UD-IQ2_S), 29,4 GB (UD-IQ3_XXS), 32,5 GB (UD-IQ4_XS), 35,6 GB (UD-Q4_K_M).
- La tabla de embeddings n-gram (11,5 GB, segundo shard) se mapea en memoria y no ocupa VRAM; solo se cachea en RAM libre.
- El proyector de vision anade 0,9 GB adicionales si se carga con `-hf`; se omite con `--no-mmproj`.
- En Mac, la GPU recibe por defecto entre dos tercios y tres cuartos de la RAM; el autor ha medido en Mac Studio M2 Ultra.
- No se especifican GPU recomendadas (A100, H100, RTX 4090) en la informacion disponible; las cifras de memoria permiten inferir que las cuantizaciones de 2 y 3 bits caben en GPUs de consumo de gama alta con 24 GB o mas, aunque no esta confirmado.
- Opciones de despliegue: llama.cpp (`llama-server`), con soporte de Jinja, flash attention (`-fa on`) y cache KV cuantizada (`-ctk q4_0 -ctv q4_0`). Tambien compatible con endpoints y con el servidor Callosum (`callo serve`).
- Latencia y throughput: el autor reporta 21,7 minutos por solucion en SWE-bench-Live y 7,8 minutos por conversacion en Claw-Eval en Mac Studio M2 Ultra; no se proporcionan tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Nail-Qwen4-35B-A3B-GGUF | 56,4B totales (MoE) | 1.048.576 | Apache 2.0 | Cuantizaciones GGUF con plantilla Sharp; SWE-bench-Live 13,3/25 |
| Qwen4-35B-A3B (stock) | 56,4B totales (MoE) | 1.048.576 | Apache 2.0 | Modelo base sin plantilla modificada; SWE-bench-Live 12,0/25, MMLU-Pro 86,3% |
| Clef-Flash | no disponible | no disponible | no disponible | Modelo dedicado a decisiones; Decision Index 54,9 frente a 54,2 de Nail-Qwen4 |
| CyberTiel, Swift 1.5, Swift-Qwen4 | no disponible | no disponible | no disponible | Referencias incluidas en el benchmark SWE-bench-Live del autor, sin datos numericos en la informacion |

## Limitaciones y advertencias

- La plantilla terse reduce la precision en preguntas de conocimiento (MMLU-Pro 81,7% frente a 86,3%); se puede desactivar con `chat_template_kwargs: {"terse": false}`.
- El modelo pide menos aclaraciones que el stock (64,7% frente a 72,3%), lo que puede degradar la calidad en conversaciones que requieren desambiguacion.
- Solo esta benchmarkeado UD-Q4_K_M; el resto de cuantizaciones comparten plantilla pero no tienen mediciones publicadas.
- El perfil de pensamiento `nail-qwen4.think.json` esta calibrado para UD-Q4_K_M y Callo lo rechaza en otras cuantizaciones, que requieren recalibracion con `callo calibrate`.
- Idiomas soportados limitados a ingles y chino; no se declara soporte de castellano.
- Riesgo de alucinacion no cuantificado en la informacion disponible; al ser un modelo de 56B en cuantizaciones agresivas de 2 y 3 bits, la degradacion de calidad respecto a Q4 es esperable aunque no medida.
- Las cifras de memoria no incluyen el proyector de vision ni el margen del sistema operativo; en Mac la GPU solo recibe parte de la RAM total.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar la licencia del modelo base Qwen4-35B-A3B y de los quants de Unsloth.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/peculiar-ragdoll/Nail-Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Quants de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Plantillas Sharp Qwen4: https://huggingface.co/peculiar-ragdoll/Qwen-Sharp-Chat-Templates/tree/main/qwen4
- Repositorio Callosum: https://github.com/peculiar-ragdoll/callosum
