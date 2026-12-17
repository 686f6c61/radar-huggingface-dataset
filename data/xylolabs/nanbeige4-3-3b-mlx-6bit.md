# Xylolabs/Nanbeige4.3-3B-MLX-6bit

## Resumen

Nanbeige4.3-3B-MLX-6bit es una version cuantizada a 6 bits en formato MLX del modelo Nanbeige4.3-3B, publicada por Xylolabs para su uso con la libreria `mlx-lm` en hardware Apple Silicon. El modelo base, desarrollado por Nanbeige, es un modelo compacto de 3B parametros no de embedding orientado a tareas agenticas, con arquitectura Looped Transformer y entrenado mediante destilacion on-policy (OPD) a partir del modelo mayor Nanbeige4.3-33B.

La relevancia de esta variante reside en su empaquetado: ofrece los pesos del modelo base en 6 bits con un tamano de repositorio de 3,4 GB, lo que facilita la inferencia local en equipos con memoria unificada limitada. La cuantizacion se realizo con OBS (segun la model card) y se acompana de una evaluacion de degradacion frente a BF16 en WikiText-2, chat y texto reservado, con metricas de divergencia KL y acuerdo top-1.

La licencia es Apache 2.0, heredada del modelo base, lo que permite uso comercial sin restricciones adicionales conocidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped Transformer (modelo base Nanbeige4.3-3B) |
| Parametros totales | 3B no de embedding (dato del modelo base) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits (MLX), con variantes 8-bit y 4-bit publicadas por el mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-3B emplea una arquitectura Looped Transformer con 3B parametros no de embedding, construida sobre Nanbeige4.2-3B. Segun la model card del modelo base, el entrenamiento incorpora destilacion on-policy (OPD) desde Nanbeige4.3-33B entre las fases de SFT y RL, combinando alineacion densa a nivel de token con ponderacion de recompensa a nivel de respuesta, y centrando la curacion de datos en turnos criticos y propensos a error. No se detallan en la informacion disponible el numero de tokens de entrenamiento ni la composicion del dataset.

La variante aqui descrita es una conversion a MLX y cuantizacion a 6 bits realizada por Xylolabs sobre la revision upstream 3c941ac5 de Nanbeige4.3-3B. La model card indica que los pesos, tokenizer y ficheros de configuracion upstream son identicos byte a byte a la revision e46ac262 usada para la calibracion. La cuantizacion se realizo con OBS y se evaluo en NVIDIA H200 con MLX CUDA (`mlx 0.32.5`, `mlx-lm`) frente a BF16.

## Capacidades

- Generacion de texto y razonamiento, segun la descripcion del modelo base.
- Codigo y uso de herramientas (tool use), con enfasis en tareas agenticas.
- Trabajo de oficina profesional, investigacion profunda (deep research) y matematicas, segun los benchmarks citados en la model card del modelo base.
- Soporte de modo Non-Thinking para flujos locales de baja latencia.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: el modelo base se presenta como agentic y con generalizacion entre distintos harnesses de agente.
- Capacidades especiales (vision, audio): no disponibles.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el formato MLX y el tamano de 3,4 GB permiten ejecutar el modelo con `mlx-lm` en equipos con memoria unificada moderada, sin necesidad de GPU dedicada.
- Asistentes de codigo en local: el modelo base esta orientado a coding y tool use, por lo que puede integrarse en editores o CLI para autocompletado y generacion de parches en entornos sin conexion.
- Agentes de automatizacion de tareas de oficina: el modelo base declara rendimiento en tareas de oficina profesional y deep research, adecuado para flujos que combinan consulta de documentos y generacion de informes.
- Prototipado rapido de pipelines agenticos: al soportar tool calling y modo Non-Thinking, sirve para iterar sobre harnesses de agente en local antes de escalar a modelos mayores.
- Evaluacion comparativa de cuantizaciones: la model card publica metricas KL y top-1 frente a BF16 para 8, 6 y 4 bits, lo que permite elegir el compromiso tamano/calidad en funcion del presupuesto de memoria.
- Despliegue en entornos con memoria limitada: la variante de 6 bits (3,39 GB) ofrece un punto intermedio entre la 8-bit (4,40 GB) y la 4-bit (2,49 GB), con un Mean KL de 0,023394 frente a BF16.

## Benchmarks y rendimiento

La model card de esta variante publica metricas de degradacion por cuantizacion medidas en NVIDIA H200 con MLX CUDA frente a BF16:

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Mean KL | Answers |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| MLX 8-bit | 4,40 GB | 0,008645 | 97,07% | 0,002017 | 97,74% | 0,006929 | 97,12% | 0,005864 | 25/33 + 6/7 |
| MLX 6-bit | 3,39 GB | 0,027166 | 94,32% | 0,012319 | 96,18% | 0,030699 | 93,68% | 0,023394 | 24/33 + 5/7 |
| MLX 4-bit | 2,49 GB | 0,178019 | 84,17% | 0,106447 | 87,32% | 0,204412 | 82,04% | 0,162959 | 26/33 + 6/7 |

La model card del modelo base afirma que Nanbeige4.3-3B supera a todas las lineas base de 4B o menos en 41 benchmarks y lidera en conjunto frente a modelos de 9B y 15B, pero no se incluyen en la informacion proporcionada las cifras concretas de esos benchmarks.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 3,4 GB en pesos de 6 bits; la memoria de inferencia sera algo superior por el contexto y las estructuras de ejecucion de MLX.
- Hardware objetivo: Apple Silicon con memoria unificada, dado que el formato es MLX. La model card indica que las mediciones se realizaron en NVIDIA H200 con MLX CUDA, por lo que tambien es ejecutable en GPU NVIDIA mediante esa via.
- GPU consumer: no se especifican requisitos minimos en la informacion disponible.
- Opciones de despliegue: `mlx-lm` (comando `mlx_lm.generate`), y variantes GGUF y NVFP4 publicadas por el mismo autor para otros runtimes.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Xylolabs/Nanbeige4.3-3B-MLX-6bit | 3B no de embedding | no disponible | Apache 2.0 | MLX safetensors | Cuantizacion 6-bit, 3,39 GB |
| Xylolabs/Nanbeige4.3-3B-MLX-8bit | 3B no de embedding | no disponible | Apache 2.0 | MLX safetensors | 4,40 GB, Mean KL 0,005864 |
| Xylolabs/Nanbeige4.3-3B-MLX-4bit | 3B no de embedding | no disponible | Apache 2.0 | MLX safetensors | 2,49 GB, Mean KL 0,162959 |
| Nanbeige/Nanbeige4.3-3B | 3B no de embedding | no disponible | Apache 2.0 | safetensors | Modelo base sin cuantizar |

No se dispone en la informacion proporcionada de comparativas con modelos de otras familias.

## Limitaciones y advertencias

- La cuantizacion a 6 bits introduce degradacion medible frente a BF16: Mean KL de 0,023394 y acuerdo top-1 de 94,32% en WikiText-2, 96,18% en chat y 93,68% en texto reservado.
- El modelo base es de 3B parametros; la model card no detalla sesgos conocidos, pero al ser un modelo compacto cabe esperar mayor riesgo de alucinacion en tareas de conocimiento factual.
- No se especifican los idiomas soportados ni la longitud de contexto en la informacion disponible, lo que limita planificar despliegues multilingues o con contextos largos.
- La licencia Apache 2.0 permite uso comercial, pero deben revisarse los ficheros LICENSE y NOTICE del repositorio por si anaden condiciones.
- La cuantizacion se calibro sobre una revision concreta del modelo base (e46ac262); cambios en el modelo upstream podrian invalidar las metricas publicadas.
- El formato MLX esta pensado para `mlx-lm`; para otros runtimes deben usarse las variantes GGUF o NVFP4 del mismo autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-MLX-6bit
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Revision upstream: https://huggingface.co/Nanbeige/Nanbeige4.3-3B/tree/3c941ac514081ebd081626c3cdb8b5c8b89eb6ac
- Variante GGUF: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-GGUF
- Variante NVFP4: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-NVFP4
- Variante MLX 8-bit: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-MLX-8bit
- Variante MLX 4-bit: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-MLX-4bit
- Modelo base anterior: https://huggingface.co/Nanbeige/Nanbeige4.2-3B
- Modelo profesor: https://huggingface.co/Nanbeige/Nanbeige4.3-33B
- Organizacion Nanbeige en GitHub: https://github.com/Nanbeige/
- Organizacion Nanbeige en ModelScope: https://modelscope.cn/organization/nanbeige
