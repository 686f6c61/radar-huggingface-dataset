# Xylolabs/clairic-flash-MLX-4bit

## Resumen

Xylolabs/clairic-flash-MLX-4bit es una cuantizacion de 4 bits de los pesos del modelo Cloudflare/clairic-flash, empaquetada en formato MLX (safetensors) para su uso con la libreria mlx-lm en Apple Silicon. El pipeline declarado es image-text-to-text y la etiqueta de arquitectura de la libreria es qwen3_5, lo que indica una base de tipo Qwen 3.5 con capacidad multimodal de imagen y texto.

El repositorio ocupa 5.2 GB y el archivo de pesos principal pesa 5.14 GB, aproximadamente un 46% menos que la version de 8 bits del mismo autor. La cuantizacion reduce el coste de memoria lo suficiente como para ejecutar el modelo con 32K de contexto en un Mac con 16 GB de memoria unificada.

Es relevante ahora porque ofrece una via practica de ejecutar un modelo multimodal de la familia Qwen 3.5 en equipos Apple sin GPU dedicada, con metricas de fidelidad frente a BF16 publicadas (KL y Top-1 sobre WikiText-2 y prosa reservada).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (etiqueta qwen3_5), cuantizada a 4 bits |
| Parametros totales | No disponible (el recuento de parametros de la fuente no esta verificado y no permite inferir tamano) |
| Parametros activos | No disponible |
| Longitud de contexto | 32K con 16 GB de memoria unificada |
| Tipos de cuantizacion | 4 bits (pesos cuantizados; existe tambien una variante de 8 bits del mismo autor) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (libreria mlx-lm) |

## Arquitectura y entrenamiento

El modelo base es Cloudflare/clairic-flash, etiquetado en la libreria como qwen3_5 y con pipeline image-text-to-text. La variante aqui descrita es una cuantizacion post-entrenamiento a 4 bits realizada por Xylolabs y empaquetada para mlx-lm, por lo que hereda la arquitectura y el entrenamiento del modelo original. No se dispone en la informacion proporcionada de detalles sobre datos de entrenamiento, numero de tokens, composicion del corpus ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion destacable de esta ficha es el metodo de cuantizacion: el autor publica evaluaciones de fidelidad frente al modelo BF16, con KL media de 0.0281 y Top-1 del 92.7% sobre WikiText-2, y KL de 0.0291 y Top-1 del 92.5% sobre prosa reservada. El repositorio de referencia del metodo es XylolabsInc/tensix-bfp-gptq, lo que sugiere una cuantizacion del tipo GPTQ/BFP para MLX.

## Capacidades

- Generacion de texto y conversacion multirronda (tag conversational).
- Entrada multimodal de imagen y texto (pipeline image-text-to-text).
- Ejecucion local en Apple Silicon mediante la libreria mlx-lm.
- Compatibilidad con flujos de agentes de codigo, segun el prompt de inicio rapido que propone el autor para lanzar el modelo con un agente.
- Aplicacion de cuantizacion de 4 bits con evaluacion de fidelidad frente a BF16 publicada.
- No se dispone de informacion sobre tool calling, capacidades multilingues especificas, modo de razonamiento o soporte de audio.

## Casos de uso

- Asistentes conversacionales locales en macOS: el modelo puede ejecutarse con mlx-lm y una ventana de 32K con 16 GB de memoria unificada, lo que permite mantener conversaciones largas con contexto de imagen y texto sin servidores externos.
- Procesamiento de documentos con imagenes en un portatil Apple: el pipeline image-text-to-text permite extraer texto y describir capturas, diagramas o fragmentos de PDFs procesados localmente.
- Automatizacion con agentes de codigo: el autor propone un prompt para que un agente de programacion instale y ejecute el modelo, util para entornos de desarrollo en Mac que quieran lanzar tareas de generacion asistida sin salir de la maquina.
- Prototipado de aplicaciones multimodales: la disponibilidad en MLX simplifica las pruebas de concepto en portatiles con chip Apple, sin necesidad de NVIDIA ni de infraestructura en la nube.
- Evaluacion y despliegue de cuantizacion en produccion ligera: las metricas de KL y Top-1 publicadas frente a BF16 permiten comparar el impacto de usar 4 bits frente a 8 bits antes de elegir la variante a desplegar.
- Generacion de descripciones de imagenes para catalogos o accesibilidad en entornos privados: la cuantizacion de 4 bits reduce la huella en disco a 5.14 GB y mantiene el modelo ejecutable en un equipo personal.

## Benchmarks y rendimiento

El autor publica una evaluacion de fidelidad de la cuantizacion frente al modelo BF16:

| Metrica | Valor |
|---|---|
| Tamano del archivo (GB) | 5.14 |
| WikiText-2 KL | 0.0281 |
| WikiText-2 Top-1 | 92.7% |
| Held-out KL | 0.0291 |
| Held-out Top-1 | 92.5% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada: 5.14 GB de pesos; 32K de contexto caben con 16 GB de memoria unificada.
- GPU recomendadas: equipos Apple Silicon con memoria unificada; en particular, Mac con 16 GB o mas.
- Cabe en consumer GPU: no es su objetivo; esta empaquetado para MLX en Apple Silicon, no para CUDA.
- Opciones de despliegue: mlx-lm es el unico runtime declarado en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Variante | Tamano de pesos | Cuantizacion | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Xylolabs/clairic-flash-MLX-4bit | 4 bits MLX | 5.14 GB | 4 bits | MLX safetensors | Apache 2.0 | Hugging Face |
| Xylolabs/clairic-flash-MLX-8bit | 8 bits MLX | ~9.5 GB (aprox., 46% mayor que 4 bits) | 8 bits | MLX safetensors | Apache 2.0 | Hugging Face |
| Cloudflare/clairic-flash | Base BF16 | No disponible | Sin cuantizar | No disponible | No disponible | Hugging Face |

La comparativa con modelos de otros autores no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- No se dispone de informacion sobre sesgos conocidos ni sobre la composicion del dataset de entrenamiento del modelo base.
- El riesgo de alucinacion no esta cuantificado en la fuente; cabe esperar el comportamiento habitual de un modelo generativo multimodal.
- Los idiomas soportados no se especifican en la ficha; la cuantizacion puede degradar el rendimiento en idiomas distintos de los usados en el modelo base.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Cloudflare/clairic-flash antes de desplegar.
- El recuento de parametros de la fuente no esta verificado y no debe usarse para inferir tamano de pesos ni VRAM.
- La cuantizacion a 4 bits introduce una divergencia medible frente a BF16 (KL de 0.0281 en WikiText-2, Top-1 del 92.7%); para tareas sensibles a precision puede ser preferible la variante de 8 bits.
- El modelo esta empaquetado para mlx-lm y Apple Silicon; no se ha verificado su ejecucion en otros runtimes.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/clairic-flash-MLX-4bit
- Modelo base: https://huggingface.co/Cloudflare/clairic-flash
- Variante de 8 bits: https://huggingface.co/Xylolabs/clairic-flash-MLX-8bit
- Guia de ejecucion en el Model Zoo: https://modelzoo.xylolabs.com/m/clairic-flash-mlx-4bit/
- Repositorio del metodo de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Metodologia de benchmarks: BENCHMARKS.md en el repositorio de Hugging Face
