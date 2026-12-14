# Xylolabs/Qwen3.5-0.8B-MLX-8bit

## Resumen

Qwen3.5-0.8B-MLX-8bit es una version cuantizada a 8 bits del modelo multimodal Qwen/Qwen3.5-0.8B, publicada por Xylolabs mediante su pipeline OBS/GPTQ adaptado a MLX. El modelo base pertenece a la familia Qwen3.5 de Alibaba, con 0,8 mil millones de parametros, y esta disenado para tareas de imagen-a-texto y conversacion. Esta version concreta preserva la torre de vision en BF16 mientras cuantiza el resto de pesos a 8 bits, lo que permite ejecutar un modelo multimodal en hardware Apple Silicon con una perdida de calidad muy reducida respecto a la referencia BF16.

La relevancia de esta ficha radica en que ofrece una alternativa practica para desplegar un modelo vision-lenguaje pequeno en entornos locales con memoria limitada: el repositorio ocupa 1,0 GB y la cuantizacion a 8 bits mantiene una divergencia KL de 0,001132 en WikiText-2 y un 97,99 % de coincidencia top-1 frente al modelo original. La licencia Apache 2.0 facilita su uso comercial y su integracion en productos.

No se dispone de informacion detallada sobre la arquitectura interna, el dataset de entrenamiento ni los idiomas soportados en la informacion proporcionada; la model card remite a la ficha del modelo base para esos detalles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.5, multimodal imagen-texto) |
| Parametros totales | no disponible (el nombre indica 0,8B; recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (pesos principales), torre de vision en BF16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo es una conversion cuantizada del Qwen/Qwen3.5-0.8B original (commit 2fc06364) realizada con la herramienta OBS/GPTQ de Xylolabs para MLX. La cuantizacion aplica 8 bits a los pesos del transformer y conserva la torre de vision en BF16, un detalle relevante porque evita degradar la representacion visual en un modelo multimodal. No se proporcionan detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO; esa informacion corresponde al modelo base y no se incluye en la ficha.

La innovacion tecnica principal de esta publicacion es el proceso de cuantizacion con metricas de fidelidad publicadas: divergencia KL frente a BF16 en WikiText-2 (0,001132), en un conjunto de chat (0,001239) y en un conjunto held-out (0,001217), con coincidencia top-1 del 97,99 %, 98,09 % y 97,89 % respectivamente. Tambien se publica una comprobacion de respuesta (6/7) y graficas comparativas frente a las versiones de 4 y 6 bits del mismo autor.

## Capacidades

- Generacion de texto conversacional en formato chat.
- Procesamiento de imagenes y texto combinados (pipeline image-text-to-text).
- Razonamiento multimodal basico a partir de imagenes de entrada.
- Ejecucion local en Apple Silicon mediante la libreria MLX.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo thinking, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Asistente conversacional local en macOS: el modelo puede ejecutarse con `mlx_lm.generate` en un Mac con Apple Silicon, gestionando dialogos multi-turno sin conexion a la nube y con un peso de solo 1,0 GB en disco.
- Descripcion automatica de imagenes: al ser un modelo image-text-to-text, puede generar pies de foto o descripciones para catalogos y bibliotecas de imagenes en un pipeline local.
- Prototipado rapido de aplicaciones multimodales: su tamano reducido y su licencia Apache 2.0 permiten integrarlo en demos y pruebas de concepto sin coste de licencia.
- Extraccion de informacion de capturas y documentos escaneados: combinando entrada visual y texto, puede responder preguntas sobre el contenido de una imagen en tareas de soporte interno.
- Educacion y accesibilidad: generacion de descripciones de contenido visual para lectores de pantalla o materiales didacticos, ejecutandose en el dispositivo del usuario.
- Filtrado y moderacion de contenido visual: clasificacion y descripcion de imagenes en flujos de revision, con la ventaja de que los datos no salen del equipo local.
- Evaluacion comparativa de cuantizaciones: util como referencia para medir el impacto de 8 bits frente a 4 y 6 bits en tareas multimodales, gracias a las metricas KL publicadas.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de cuantizacion frente a la referencia BF16, no benchmarks de tareas estandar (MMLU, HumanEval, GSM8K). Se reproducen a continuacion:

| Variante | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX 8-bit | 1,00 GB | 0,001132 | 97,99 % | 0,001239 | 98,09 % | 0,001217 | 97,89 % | 6/7 |
| MLX 6-bit | 0,81 GB | 0,004391 | 96,00 % | 0,005776 | 95,62 % | 0,005256 | 95,62 % | 6/7 |
| MLX 4-bit | 0,63 GB | 0,063234 | 84,86 % | 0,082466 | 84,34 % | 0,076741 | 84,17 % | 6/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 1,0 GB; en ejecucion hay que sumar la cache KV y el estado del modelo, por lo que se recomienda al menos 2-3 GB de memoria disponible. No se dispone de una cifra oficial.
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 y superiores) mediante la libreria MLX. No es un formato para GPU NVIDIA.
- Cabe en cualquier Mac con Apple Silicon con 8 GB o mas de memoria unificada, dado el tamano reducido del modelo.
- Despliegue: `mlx_lm.generate` (CLI) o la API de MLX-LM en Python. No es compatible directamente con vLLM, llama.cpp, Ollama ni TGI en su formato MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-0.8B-MLX-8bit | 0,8B (sin verificar) | no disponible | 8 bits | apache-2.0 | MLX safetensors |
| Xylolabs/Qwen3.5-0.8B-MLX-6bit | 0,8B (sin verificar) | no disponible | 6 bits | apache-2.0 | MLX safetensors |
| Xylolabs/Qwen3.5-0.8B-MLX-4bit | 0,8B (sin verificar) | no disponible | 4 bits | apache-2.0 | MLX safetensors |
| Qwen/Qwen3.5-0.8B | 0,8B (sin verificar) | no disponible | BF16 | apache-2.0 | safetensors |

Las tres variantes cuantizadas comparten el mismo modelo base y licencia; la diferencia esta en el equilibrio entre tamano y fidelidad. La version de 8 bits es la que menor divergencia KL presenta, a costa de ocupar 1,0 GB frente a 0,63 GB de la de 4 bits.

## Limitaciones y advertencias

- Modelo de 0,8B parametros: la capacidad de razonamiento y de conocimiento factual es limitada en comparacion con modelos de mayor tamano; es esperable una tasa alta de alucinacion en preguntas abiertas.
- La cuantizacion a 8 bits introduce una divergencia pequena pero no nula respecto a BF16 (KL de 0,001132 en WikiText-2); para tareas muy sensibles conviene validar contra el modelo original.
- Solo funciona con la libreria MLX y, por tanto, en hardware Apple Silicon; no es portable a CUDA sin conversion adicional.
- No se dispone de informacion sobre sesgos, idiomas soportados ni evaluaciones de seguridad en la informacion proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero el usuario debe verificar las condiciones del modelo base Qwen3.5-0.8B, ya que la model card remite a su ficha.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir del nombre del modelo.
- La torre de vision se conserva en BF16, lo que implica que el consumo de memoria en tareas de imagen es mayor que el de un modelo solo-texto del mismo tamano.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-0.8B-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Variante 4 bits: https://huggingface.co/Xylolabs/Qwen3.5-0.8B-MLX-4bit
- Variante 6 bits: https://huggingface.co/Xylolabs/Qwen3.5-0.8B-MLX-6bit
- Benchmarks completos: https://huggingface.co/Xylolabs/Qwen3.5-0.8B-MLX-8bit/blob/main/BENCHMARKS.md
- Repositorio de la herramienta de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
