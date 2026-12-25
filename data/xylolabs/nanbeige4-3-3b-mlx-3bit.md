# Xylolabs/Nanbeige4.3-3B-MLX-3bit

## Resumen

Nanbeige4.3-3B-MLX-3bit es una version cuantizada a 3 bits del modelo Nanbeige4.3-3B, publicada por Xylolabs, que la distribuye en formato MLX para su uso con `mlx-lm`, la libreria de inferencia de MLX, el framework de computacion tensorial de Apple para Apple Silicon y otros backends. El modelo original lo desarrolla Nanbeige y este repositorio aplica una cuantizacion de 3 bits mediante OBS (optimal brain surgeon) de dos bucles sobre los pesos convertidos al formato MLX.

El modelo resuelve el problema de desplegar un modelo de 3.000 millones de parametros en equipos con memoria limitada: el build de 3 bits ocupa 2,36 GB frente a los 4,40 GB del build de 8 bits, lo que lo hace apto para portatiles con Apple Silicon. Su relevancia ahora es que la cuantizacion extrema a 3 bits reduce el tamano del checkpoint a algo menos de 2,4 GB de peso en disco, manteniendo una fidelidad frente al modelo BF16 superior al 78 % en coincidencia top-1 en WikiText-2.

El pipeline es `text-generation` y el modelo tiene soporte de conversacion, con una licencia Apache 2.0 derivada del modelo base. El repo tiene 429 descargas y 0 likes en el momento de la consulta, y fue actualizado el 24 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer (arquitectura exacta del modelo base no disponible) |
| Parametros totales | no disponible (el alcance del recuento de parametros del repo no esta verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3 bits (este repo); variantes de 8, 6 y 4 bits en otros repos de Xylolabs |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

La arquitectura del modelo base Nanbeige4.3-3B no se detalla en la informacion proporcionada; el repo indica que el modelo original pertenece a Nanbeige y que esta version es una cuantizacion de 3 bits realizada por Xylolabs. No hay datos sobre numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO. La unica innovacion tecnica documentada es el metodo de cuantizacion: OBS (optimal brain surgeon) de dos bucles con reajuste conjunto de pesos (joint OBS), aplicado tras convertir el modelo base a MLX.

El repo incluye el aviso de que el modelo base tiene `custom_code`, por lo que la carga requiere `trust_remote_code=True`. Los pesos se distribuyen en safetensors y se cargan con `mlx_lm.load`.

## Capacidades

- Generacion de texto apta para conversacion (`pipeline_tag: text-generation`, tag `conversational`).
- Soporte de chat template del tokenizer via `apply_chat_template`.
- Capacidad multilingue: no disponible en la informacion.
- Generacion de codigo, matematicas, tool calling, agentes o modo de razonamiento: no disponible en la informacion.
- Capacidad de vision o audio: no disponible en la informacion.
- Etiquetas think: no se mencionan en la model card.

## Casos de uso

- Generacion de texto en portatiles Apple Silicon: el build de 3 bits ocupa 2,36 GB, de modo que un Mac con 16 GB de memoria unificada puede cargar el modelo y la app de chat simultaneamente sin swap, a costa de una fidelidad top-1 de entorno al 78 % frente al BF16.
- Prototipado con `mlx-lm`: el codigo de inicio rapido permite cargar el modelo en quince lineas de Python, útil para probar prompts, chat templates y evaluar respuestas del modelo antes de pasar a un build de mayor precision.
- Chat local con un unico modelo: gracias al soporte de chat template, el modelo se puede integrar en una interfaz de conversacion multi-turno con el formato prompt de sistema, usuario y asistente; el limite de longitud de contexto no esta documentado.
- Evaluacion comparativa de cuantizaciones: el repo publica un benchmark de KL y top-1 frente a BF16 para los builds de 8, 6, 4 y 3 bits sobre WikiText-2, chat y texto reservado, lo que permite elegir la cuantizacion segun la memoria disponible y la calidad requerida.
- Inferencia en entornos con GPU NVIDIA: el benchmark se midio en una H200 con MLX CUDA, de modo que el modelo puede ejecutarse tambien en CUDA cuando la app use MLX con backend CUDA y no solo en Apple Silicon.
- Uso como modelo base para ajuste fino o destilado: la licencia Apache 2.0 y los pesos en safetensors permiten modificar y redistribuir derivados, siempre que se respete el aviso de `NOTICE` de Xylolabs.

## Benchmarks y rendimiento

Medido en NVIDIA H200 con MLX CUDA (`mlx 0.32.5`, `mlx-lm`) frente a BF16 sobre WikiText-2, chat y texto reservado:

| Build | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Mean KL | Respuestas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX 8-bit | 4,40 GB | 0,008645 | 97,07 % | 0,002017 | 97,74 % | 0,006929 | 97,12 % | 0,005864 | 25/33 + 6/7 |
| MLX 6-bit | 3,39 GB | 0,027166 | 94,32 % | 0,012319 | 96,18 % | 0,030699 | 93,68 % | 0,023394 | 24/33 + 5/7 |
| MLX 4-bit | 2,49 GB | 0,178019 | 84,17 % | 0,106447 | 87,32 % | 0,204412 | 82,04 % | 0,162959 | 26/33 + 6/7 |
| **MLX 3-bit** | 2,36 GB | 0,299767 | 78,58 % | 0,166858 | 83,90 % | 0,289334 | 78,40 % | 0,251986 | 24/33 + 6/7 |

La reduccion de precision penaliza la KL de 0,0059 en 8 bits a 0,2520 en 3 bits, es decir, aproximadamente 43 veces mas divergencia respecto a BF16, con un top-1 de 78,58 % en WikiText-2. El benchmark compara solo builds cuantizados de Xylolabs, no con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia en 3 bits: el repo contiene 2,36 GB de pesos; a ello hay que sumar el coste de la cache KV, que depende del contexto, no documentado.
- Recomendacion para Apple Silicon: Mac con al menos 8-16 GB de memoria unificada; el modelo cabe holgadamente en el rango de 16 GB.
- GPU NVIDIA: el benchmark se ejecuto en H200 con MLX CUDA; no se publican requisitos minimos para CUDA.
- Consumer GPU: no hay datos publicados; por tamano de pesos, un unico modelo de 2,4 GB en 3 bits cabria en GPUs de 8 GB, pero el formato es MLX y no llama.cpp, por lo que el soporte depende del backend MLX CUDA.
- Opciones de despliegue: `mlx-lm` con backend Apple Silicon o MLX CUDA. No hay builds GGUF, Ollama, vLLM ni TGI en este repo; Xylolabs publica un GGUF equivalente separado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Nanbeige4.3-3B-MLX-3bit | 3B (segun nombre; no verificado) | no disponible | 3 bits | 2,36 GB | Apache 2.0 | MLX safetensors |
| Nanbeige4.3-3B-MLX-4bit | 3B (segun nombre) | no disponible | 4 bits | 2,49 GB | Apache 2.0 | MLX safetensors |
| Nanbeige4.3-3B-GGUF | 3B (segun nombre) | no disponible | no disponible | no disponible | Apache 2.0 | GGUF |
| Nanbeige/Nanbeige4.3-3B | 3B (segun nombre) | no disponible | BF16 (base) | no disponible | Apache 2.0 | safetensors |

No se dispone de comparativas con modelos de otras familias (por ejemplo, Llama o Qwen de 3B) en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 3 bits introduce una perdida considerable de fidelidad: top-1 del 78,58 % en WikiText-2 y KL media de 0,2520 frente a BF16. No es recomendable para tareas sensibles a errores precisos (codigo, matematicas) sin validacion; el repo no documenta resultados en esas tareas.
- La arquitectura, el contexto y los idiomas del modelo base no estan documentados en esta ficha; conviene consultar la model card de Nanbeige/Nanbeige4.3-3B antes de fijar expectativas.
- Requiere `trust_remote_code=True`, con el riesgo de seguridad que implica ejecutar codigo del repositorio.
- El formato es MLX y depende de `mlx-lm`; no es directamente compatible con llama.cpp, Ollama, vLLM ni TGI. Para esos entornos debe usarse el build GGUF de Xylolabs.
- El repo tiene 429 descargas y 0 likes: comunidad pequena, sin validacion externa.
- Licencia Apache 2.0 con avisos `LICENSE` y `NOTICE` de Xylolabs que deben conservarse al redistribuir.
- Sesgos conocidos y riesgo de alucinacion: no documentados en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-MLX-3bit
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Revision upstream: https://huggingface.co/Nanbeige/Nanbeige4.3-3B/tree/2840e39d4ab71e0b7fc34c9ee2b3acfcae134a12
- Build GGUF: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-GGUF
- Build NVFP4: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-NVFP4
- Build MLX 8-bit: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-MLX-8bit
- Build MLX 6-bit: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-MLX-6bit
- Build MLX 4-bit: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-MLX-4bit
- Guia de uso: https://modelzoo.xylolabs.com/m/nanbeige4.3-3b-mlx-3bit/
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
