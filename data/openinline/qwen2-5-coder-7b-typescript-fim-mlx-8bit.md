# OpenInline/Qwen2.5-Coder-7B-TypeScript-FIM-MLX-8bit

## Resumen

OpenInline/Qwen2.5-Coder-7B-TypeScript-FIM-MLX-8bit es un modelo de generacion de codigo especializado en TypeScript y TSX, afinado para tareas de fill-in-the-middle (FIM), es decir, completar codigo en la posicion del cursor dados un prefijo y un sufijo. Lo desarrolla OpenInline, un proyecto que publica un modelo base derivado de Qwen2.5-Coder-7B y una familia de artefactos (LoRA, BF16, MLX-8bit, MLX-4bit y GGUF) orientados a autocompletado local en editores como VS Code.

Esta variante concreta es la cuantizacion MLX de 8 bits con pesos afines en grupos de 64, pensada para inferencia local en Apple Silicon mediante `mlx-lm`. El modelo pesa 8,09 GB repartidos en dos ficheros safetensors y se distribuye bajo licencia Apache 2.0. Su relevancia practica esta en ofrecer autocompletado de TypeScript/TSX sin salida a la nube, integrándose con la extension OpenInline para VS Code y un servidor local compatible con el endpoint `/v1`.

El modelo usa los marcadores FIM nativos de Qwen (`<|fim_prefix|>`, `<|fim_suffix|>`, `<|fim_middle|>`) y fue entrenado sobre el dataset OpenInline/OpenInline-FIM. El autor publica una evaluacion propia (OpenInline Quality Score) y comprobaciones de formato sobre 720 prompts por build.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only basada en Qwen2 (no disponible el detalle de capas/cabezas en la informacion proporcionada) |
| Parametros totales | 7B (segun el nombre del modelo; no se detalla desglose) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MLX 8-bit con pesos afines en grupos de 64 (familia: LoRA, BF16, MLX-8bit, MLX-4bit, GGUF) |
| Idiomas soportados | No disponible (el modelo base Qwen2.5-Coder es multilingue, pero la model card no lo detalla) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (MLX), 2 ficheros: `model-00001-of-00002.safetensors` (5,32 GB) y `model-00002-of-00002.safetensors` (2,78 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-7B, un transformer decoder-only de 7.000 millones de parametros, y se ha afinado mediante LoRA sobre el dataset OpenInline/OpenInline-FIM para especializarlo en autocompletado de TypeScript y TSX en formato fill-in-the-middle. El adaptador LoRA esta fusionado en los pesos finales, de modo que el artefacto publicado es un modelo autonomo, no un adaptador separado.

La cuantizacion aplicada es MLX de 8 bits con cuantizacion afin por grupos de 64, lo que reduce el peso a 8,09 GB frente al BF16 de referencia. El autor no detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo etapas de RLHF o DPO. La model card menciona una evaluacion propia sobre 2.256 casos de desarrollo de TypeScript y TSX, y una comprobacion de formato con 720 prompts por build, lo que indica un proceso de validacion centrado en decisiones de editor (insercion natural, hechos soportados, identificadores existentes y hechos ausentes).

## Capacidades

- Generacion de codigo TypeScript y TSX en modo fill-in-the-middle usando los marcadores FIM nativos de Qwen.
- Autocompletado inline en editor: el modelo recibe prefijo y sufijo y devuelve la insercion en la posicion del cursor.
- Generacion de texto y modo conversacional (pipeline `text-generation`, tag `conversational`).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada; el modelo base Qwen2.5-Coder es multilingue, pero esta variante esta especializada en TypeScript/TSX.
- Capacidades especiales: cuantizacion MLX 8-bit optimizada para Apple Silicon; integracion con la extension OpenInline para VS Code y servidor local con endpoint `/v1`.

## Casos de uso

- Autocompletado de TypeScript en VS Code: el modelo se conecta a traves de la extension OpenInline a un servidor local compatible con `/v1` y completa codigo en la posicion del cursor con prefijo y sufijo, sin enviar codigo a la nube.
- Edicion asistida en proyectos TSX/React: al configurar el modelo para `typescriptreact`, el modelo completa componentes y logica JSX en la posicion del cursor, aprovechando el entrenamiento especifico en TSX.
- Desarrollo con privacidad de codigo: al ejecutarse localmente en Apple Silicon via `mlx-lm` u oMLX, el codigo del repositorio no sale de la maquina, lo que es adecuado para entornos con requisitos de confidencialidad.
- Prototipado rapido de funciones: el ejemplo de la model card muestra la generacion de una funcion `add(a, b)` a partir de un prefijo y un sufijo, util para completar firmas y cuerpos de funciones pequenas.
- Integracion en pipelines de CI/CD para sugerencias de codigo: el modelo puede servirse con un endpoint compatible con OpenAI (`/v1`) y consumirse desde herramientas internas de revision o generacion de parches, aunque la informacion disponible no detalla integraciones concretas.
- Evaluacion y comparacion de modelos de autocompletado: el autor publica el OpenInline Quality Score (OQS) y OQS-250, que permiten medir decisiones correctas de editor y latencia por debajo de 250 ms, util para equipos que comparan variantes (BF16, MLX-8bit, MLX-4bit, GGUF).
- Generacion de codigo en entornos de investigacion sobre FIM: el modelo sirve como referencia para estudiar el comportamiento de modelos FIM en TypeScript/TSX, incluyendo los casos de hechos ausentes y nombres de identificadores existentes que el autor documenta.

## Benchmarks y rendimiento

El autor publica dos conjuntos de resultados propios. La comparacion de desarrollo usa 2.256 casos de TypeScript y TSX y la metrica OpenInline Quality Score (OQS, escala 0-100; OQS-250 solo cuenta decisiones correctas completadas en menos de 250 ms):

| Modelo | OQS | OQS-250 |
|---|---:|---:|
| Qwen2.5-Coder Base | 51,9 | 46,4 |
| TypeScript v0.1.0 | 60,0 | 53,9 |

La comprobacion de formato sobre 720 prompts por build (MLX con precision equivalente) reporta:

| Run | Natural /240 | Supported facts /160 | Intact /96 | Existing name /48 | Missing /80 |
|---|---:|---:|---:|---:|---:|
| Base | 77 | 42 | 69 | 38 | 0 |
| MLX-8bit | 89 | 68 | 85 | 38 | 5 |

El autor indica que el decodificador en streaming de MLX omitio en ocasiones un espacio inicial; los recuentos de coincidencias exactas naturales fueron 89/240 tanto en el stream original como tras restaurar un espacio verificado en replay. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La comparacion se realizo con oMLX 0.8.5 y OpenInline 0.11.0 en un Mac Studio, y los casos de desarrollo contribuyeron a la seleccion de checkpoints.

## Requisitos de hardware

- VRAM/ memoria unificada estimada: el repo ocupa 8,1 GB y los pesos suman 8,09 GB, por lo que se necesita al menos esa cantidad de memoria unificada en Apple Silicon, mas margen para el contexto y el runtime.
- GPU recomendadas: Apple Silicon (M-series) con memoria unificada suficiente; el autor menciona un Mac Studio como equipo de evaluacion.
- Cabe en GPU consumer: si, en equipos Apple Silicon con memoria unificada igual o superior a ~10-12 GB; no esta pensado para GPU NVIDIA, ya que el formato es MLX.
- Opciones de despliegue: `mlx-lm` (libreria indicada en la model card), oMLX como servidor local con endpoint `/v1`, y la extension OpenInline para VS Code. El autor tambien publica variantes GGUF para otros runtimes.
- Latencia y throughput: no se publican cifras de throughput; el autor reporta OQS-250, que mide decisiones correctas completadas en menos de 250 ms, y advierte que los tiempos dependen del dispositivo y del runtime.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenInline/Qwen2.5-Coder-7B-TypeScript-FIM-MLX-8bit | 7B | No disponible | OQS 60,0; OQS-250 53,9 (dev, 2.256 casos) | Apache 2.0 | Hugging Face (MLX) |
| OpenInline/Qwen2.5-Coder-7B-TypeScript-FIM-BF16 | 7B | No disponible | No disponible | Apache 2.0 | Hugging Face (BF16) |
| OpenInline/Qwen2.5-Coder-7B-TypeScript-FIM-MLX-4bit | 7B | No disponible | No disponible | Apache 2.0 | Hugging Face (MLX 4-bit) |
| OpenInline/Qwen2.5-Coder-7B-TypeScript-FIM-GGUF | 7B | No disponible | No disponible | Apache 2.0 | Hugging Face (GGUF) |
| Qwen2.5-Coder Base | 7B | No disponible | OQS 51,9; OQS-250 46,4 | Apache 2.0 | Hugging Face |

Las variantes de la familia OpenInline comparten base y licencia; la diferencia principal es el formato y la precision (BF16, MLX-8bit, MLX-4bit, GGUF). No se dispone de datos comparativos con otros modelos FIM de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinacion en hechos ausentes: el autor advierte que el modelo tiende a adivinar cuando falta informacion; en la comprobacion de formato, la columna "Missing /80" paso de 0 en Base a 5 en MLX-8bit, y el texto indica que "todavia adivina con frecuencia cuando falta informacion".
- Errores en comprobaciones de tipos: en una comprobacion separada de transferencia en JavaScript, el modelo devolvio a veces un objeto en lugar de un literal.
- Texto extra antes de identificadores existentes: el autor senala que hay que vigilar la aparicion de texto adicional antes de un identificador ya presente.
- Formato FIM especifico: el modelo requiere los marcadores `<|fim_prefix|>`, `<|fim_suffix|>` y `<|fim_middle|>` de Qwen; no es un modelo de chat generico sin adaptacion.
- Espacios iniciales en streaming: el decodificador MLX en streaming puede omitir un espacio inicial; hay que decodificar los IDs generados en conjunto.
- Dependencia de Apple Silicon: el formato MLX no es portable a GPU NVIDIA sin conversion; para otros entornos hay que usar las variantes GGUF o BF16.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen2.5-Coder y del dataset OpenInline-FIM.
- Idiomas y contexto: no se detallan en la informacion disponible; la especializacion es TypeScript/TSX, por lo que el rendimiento en otros lenguajes o lenguas naturales no esta garantizado.
- Datos de evaluacion limitados: los benchmarks publicados son propios (OQS y comprobacion de formato) y no incluyen benchmarks estandar; los casos de desarrollo contribuyeron a la seleccion de checkpoints, lo que puede introducir sesgo de seleccion.

## Enlaces

- Hugging Face: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-TypeScript-FIM-MLX-8bit
- LoRA: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-TypeScript-FIM-LoRA
- BF16: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-TypeScript-FIM-BF16
- MLX-4bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-TypeScript-FIM-MLX-4bit
- GGUF: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-TypeScript-FIM-GGUF
- Checksums: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-TypeScript-FIM-MLX-8bit/blob/main/SHA256SUMS
- Documentacion: https://docs.openinline.dev/
- GitHub: https://github.com/OpenInline/OpenInline
- OpenInline Quality Score: https://github.com/OpenInline/training/blob/773b9c1f09379879b29e418204706fb2be6daf05/docs/evaluation/oqs.md
- Extension VS Code: https://marketplace.visualstudio.com/items?itemName=nick-rose-gh.openinline
