# Xylolabs/Qwen3.5-9B-MLX-4bit

## Resumen

Xylolabs/Qwen3.5-9B-MLX-4bit es una cuantizacion en 4 bits del modelo Qwen/Qwen3.5-9B, convertida al formato MLX para su ejecucion con la libreria `mlx-lm` sobre el framework MLX de Apple. La publica el usuario Xylolabs y deriva de los pesos de texto del modelo original de Qwen; la torre de vision y la capa MTP (multi-token prediction) del modelo base quedan excluidas de esta conversion.

El modelo resuelve el problema de ejecutar un LLM de 9.000 millones de parametros en hardware Apple Silicon con un consumo de memoria reducido: el repositorio ocupa 5,7 GB, frente a los aproximadamente 18 GB que requeriria la version en BF16. Es relevante para desarrolladores que trabajan en Mac con chip M y necesitan inferencia local de un modelo conversacional con modo de razonamiento activado por defecto.

La ficha se centra en las especificaciones derivadas de la informacion disponible en Hugging Face. No se dispone de datos sobre composicion del dataset de entrenamiento, idiomas soportados ni benchmarks estandar (MMLU, HumanEval, GSM8K); unicamente se publican metricas de fidelidad de la cuantizacion frente a la referencia BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3.5; arquitectura exacta no disponible) |
| Parametros totales | No disponible (el recuento de parametros de Hugging Face es sin verificar) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit (MLX); el autor publica tambien variantes de 3, 6 y 8 bits |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria `mlx`) |
| Tamano del repositorio | 5,70 GB |
| Modelo base | Qwen/Qwen3.5-9B |
| Relacion con el base | Quantized (cuantizado) |
| Libreria | mlx-lm (version recomendada 0.32.2) |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen3.5-9B es un transformer de la familia Qwen3.5. Esta ficha no contiene informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otras variantes de alineacion. Tampoco se detalla la arquitectura interna mas alla de la identificacion como transformer conversacional de generacion de texto.

La innovacion tecnica principal de esta publicacion es la conversion y cuantizacion a 4 bits en el formato de MLX, orientada a la ejecucion eficiente en Apple Silicon. Segun la model card, la torre de vision y la capa MTP del modelo base se omiten en esta conversion, por lo que el resultado es un modelo exclusivamente de texto. El autor publica metricas de fidelidad de la cuantizacion frente a la referencia BF16 (divergencia KL y acuerdo top-1 sobre WikiText-2, un conjunto de chat y un conjunto held-out), lo que permite evaluar el coste de precision de la cuantizacion a 4 bits. El modelo activa el modo de razonamiento por defecto (etiquetas think) y puede desactivarse mediante `enable_thinking: false` en la configuracion de la plantilla de chat.

## Capacidades

- Generacion de texto conversacional en modo chat y en modo generacion directa.
- Modo de razonamiento activado por defecto (etiquetas think), desactivable por configuracion de la plantilla de chat.
- Generacion de codigo y matematicas: no hay datos especificos publicados, pero el modelo base Qwen3.5-9B esta orientado a tareas generales de razonamiento y codigo; la ficha no confirma resultados.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (no se listan idiomas en la model card).
- Vision: no soportada en esta conversion (la torre de vision se omite).
- Prediccion multi-token (MTP): no incluida en esta conversion.
- Ejecucion nativa en Apple Silicon mediante MLX.

## Casos de uso

- Asistente de chat local en Mac: ejecucion de conversaciones multi-turno con `mlx_lm.chat` en un equipo Apple Silicon con 8-16 GB de memoria unificada, aprovechando el formato MLX y el peso de 5,7 GB para mantener el modelo residente en memoria.
- Generacion de codigo en editor local: integracion mediante `mlx_lm.generate` en flujos de autocompletado o generacion de funciones en un entorno de desarrollo sin conexion, con el modo de razonamiento desactivado para reducir latencia.
- Prototipado de aplicaciones de razonamiento: uso del modo think activado por defecto para tareas de analisis paso a paso, con la opcion de desactivarlo cuando se prioriza la velocidad de respuesta.
- Evaluacion comparativa de cuantizaciones: el autor publica variantes de 3, 6 y 8 bits junto con metricas de divergencia KL y acuerdo top-1, lo que permite elegir el punto de equilibrio entre tamano y fidelidad para un caso concreto.
- Despliegue en portatiles sin GPU dedicada: al ejecutarse sobre MLX en Apple Silicon, el modelo cubre escenarios de inferencia local donde no hay acceso a GPUs NVIDIA ni a servicios en la nube.
- Procesamiento de texto por lotes en local: generacion de resumenes, clasificacion o reescritura de documentos mediante scripts con `mlx_lm.generate`, sin coste de API y con datos que no salen del equipo.
- Base para ajuste fino o experimentacion: al estar bajo licencia Apache 2.0 y en formato safetensors, puede servir como punto de partida para experimentos de cuantizacion o evaluacion en el ecosistema MLX.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de la cuantizacion frente a la referencia BF16 (divergencia KL y acuerdo top-1). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 5,70 GB | 0,024386 | 92,22% | 0,017237 | 92,84% | 0,027930 | 92,30% |
| Xylolabs MLX 8-bit | 9,514533 GB | 0,000573 | 99,049% | 0,000806 | 99,157% | 0,000343 | 98,647% |
| Xylolabs MLX 6-bit | 7,276 GB | 0,003068 | 97,27% | no disponible | no disponible | 0,002201 | 97,57% |
| Xylolabs MLX 3-bit | 4,690 GB | 0,062546 | 88,67% | 0,047200 | 90,749% | 0,082314 | 87,72% |

Interpretacion: la variante de 4 bits mantiene un acuerdo top-1 superior al 92% en los tres conjuntos evaluados, con una divergencia KL de 0,017-0,028. La de 8 bits alcanza un acuerdo superior al 98,6% con un coste de 9,5 GB. La de 3 bits baja al 87-90% de acuerdo con 4,69 GB.

## Requisitos de hardware

- VRAM/memoria unificada estimada para inferencia: el repositorio ocupa 5,70 GB en disco; en ejecucion hay que sumar la memoria de la cache KV, cuyo tamano depende de la longitud de contexto (no disponible). Como referencia practica, se recomienda disponer de al menos 8 GB de memoria unificada libres para contexto corto y 16 GB para contextos largos.
- GPU recomendadas: el modelo esta pensado para Apple Silicon (series M1, M2, M3, M4) mediante MLX. No es un formato directamente ejecutable en GPUs NVIDIA sin reconversion.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con 8 GB o mas de memoria unificada; en GPUs NVIDIA consumer requeriria conversion previa a GGUF u otro formato compatible.
- Opciones de despliegue: `mlx-lm` (version 0.32.2 recomendada) con los comandos `mlx_lm.generate` y `mlx_lm.chat`. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks estandar que permitan comparar el rendimiento del modelo con alternativas de la misma categoria. La comparativa disponible es entre las propias cuantizaciones del autor, recogida en la seccion de benchmarks.

| Modelo | Parametros | Contexto | Formato | Licencia | Tamano |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-9B-MLX-4bit | no disponible (base 9B) | no disponible | MLX safetensors | Apache 2.0 | 5,70 GB |
| Xylolabs/Qwen3.5-9B-MLX-8bit | no disponible (base 9B) | no disponible | MLX safetensors | Apache 2.0 | 9,51 GB |
| Xylolabs/Qwen3.5-9B-MLX-6bit | no disponible (base 9B) | no disponible | MLX safetensors | Apache 2.0 | 7,28 GB |
| Xylolabs/Qwen3.5-9B-MLX-3bit | no disponible (base 9B) | no disponible | MLX safetensors | Apache 2.0 | 4,69 GB |
| Qwen/Qwen3.5-9B (base) | no disponible | no disponible | safetensors (BF16) | no disponible en esta ficha | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible; al derivar de Qwen3.5-9B, hereda los sesgos del modelo base, que no se detallan.
- Riesgo de alucinacion: no se publican evaluaciones de factualidad ni de tasas de alucinacion.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan documentados en la model card.
- Restricciones de licencia: Apache 2.0, que permite uso comercial y modificacion con atribucion. El autor indica que la conversion y cuantizacion son propias y remite a `NOTICE` para detalles de atribucion.
- Perdida de capacidades respecto al base: esta conversion omite la torre de vision y la capa MTP, por lo que no soporta entrada de imagenes ni prediccion multi-token.
- Fidelidad de la cuantizacion: a 4 bits el acuerdo top-1 frente a BF16 es del 92,2-92,8%, lo que implica una degradacion no trivial; para tareas sensibles a la precision puede ser preferible la variante de 6 u 8 bits.
- Dependencia de plataforma: el formato MLX solo se ejecuta en Apple Silicon; no es portable directamente a GPUs NVIDIA o entornos Linux x86 sin conversion.
- Modo de razonamiento por defecto: el modelo piensa por defecto (etiquetas think), lo que incrementa la latencia y el consumo de tokens si no se desactiva con `enable_thinking: false`.
- Recuento de parametros sin verificar: el identificador de Hugging Face advierte de que el recuento de parametros no esta verificado; no debe inferirse el tamano del modelo a partir de el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-9B-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Variante 8-bit: https://huggingface.co/Xylolabs/Qwen3.5-9B-MLX-8bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Qwen3.5-9B-MLX-6bit
- Variante 3-bit: https://huggingface.co/Xylolabs/Qwen3.5-9B-MLX-3bit
- Repositorio MLX: https://github.com/ml-explore/mlx
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- CSV de precision por tamano: https://huggingface.co/Xylolabs/Qwen3.5-9B-MLX-4bit/blob/main/accuracy-by-size.csv
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen3.5-9B-MLX-4bit/blob/main/BENCHMARKS.md
