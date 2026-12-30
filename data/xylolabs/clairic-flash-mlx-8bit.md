# Xylolabs/clairic-flash-MLX-8bit

## Resumen

Clairic Flash MLX 8-bit es una cuantización de 8 bits, publicada por Xylolabs, de los pesos de texto del modelo Cloudflare/clairic-flash, empaquetada en formato MLX para su uso con la librería mlx-lm en ordenadores con chips Apple Silicon. Se distribuye como repositorio de safetensors de 9,5 GB bajo licencia Apache 2.0 y está etiquetada con la arquitectura qwen3_5, lo que indica una familia de modelos derivada de Qwen 3.5.

El problema que resuelve es doble: reducir el tamaño de pesos de un modelo de texto para que quepa en memoria unificada de Macs de gama alta (el autor indica que 9,51 GB permiten 256K de contexto en un Mac Studio M5 Max de 36 GB), y hacerlo conservando una fidelidad muy alta respecto al BF16 original. Según la model card, la cuantización mantiene el 99,0 % de acuerdo en el siguiente token en texto reservado, con una divergencia KL media de 0,0006 en held-out, 0,0017 en WikiText-2 y 0,0041 en conversación.

Es relevante ahora porque permite ejecutar en local, vía mlx-lm, un modelo de la familia Clairic Flash con contexto largo y sin salir del ecosistema Apple, algo útil para prototipado y desarrollo en estaciones de trabajo con memoria unificada. El repositorio es pequeño en popularidad (482 descargas, 1 like en el momento de la ficha), por lo que debe tratarse como una opción experimental más que como un estándar consolidado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 (según etiqueta de la model card); detalle interno no disponible |
| Parametros totales | no disponible (el recuento de parámetros del repositorio figura sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | 256K (según el autor, cabe en un Mac Studio M5 Max de 36 GB con estos pesos) |
| Tipos de cuantizacion | Wi8 / 8-bit MLX (único formato publicado en este repositorio) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors cuantizados en formato MLX (librería mlx) |
| Tamano del repositorio | 9,5 GB (9,51 GB según la model card) |
| Libreria de inferencia | mlx-lm 0.32.2 |
| Modelo base | Cloudflare/clairic-flash |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna más allá de la etiqueta qwen3_5 y del hecho de que es un modelo de generación de texto de tipo conversacional (`pipeline_tag: text-generation`). No se publican datos sobre número de capas, atención, uso de mezcla de expertos, decodificación especulativa ni otras innovaciones técnicas. Tampoco se informa del proceso de entrenamiento del modelo base: no hay número de tokens, composición del dataset, si hubo RLHF, DPO u otras fases de alineamiento.

Lo que sí se documenta es el proceso de cuantización posterior: se generan pesos de texto de 8 bits a partir del modelo base para mlx-lm, y se evalúa la fidelidad frente al BF16 de referencia mediante divergencia KL y acuerdo top-1 sobre tres tipos de texto (WikiText-2, conversación y texto reservado). El autor remite a BENCHMARKS.md para la metodología completa. No hay información disponible sobre cuantización de las capas de atención, uso de técnicas tipo GPTQ o BFP (el repositorio de herramientas aparece referenciado como tensix-bfp-gptq, pero la model card no afirma qué método se usó para esta build).

## Capacidades

- Generación de texto y chat conversacional en formato de instrucciones, según la etiqueta `conversational` y el uso de `mlx_lm.chat`.
- Resúmenes y extracción de información en documentos: la model card incluye un ejemplo de resumen de factura (Northwind Supply, total 1080,00 $).
- Ventana de contexto larga de hasta 256K en hardware con suficiente memoria unificada.
- Ejecución local en Apple Silicon mediante mlx-lm, sin depender de servicios externos.
- Uso como modelo base de texto de otros derivados de la familia Clairic Flash (el modelo base es Cloudflare/clairic-flash).
- Capacidades de razonamiento, código, matemáticas, visión, audio, tool calling, function calling y agentes multietapa: no documentadas de forma explícita en la información disponible. No se puede confirmar su presencia ni su calidad.

## Casos de uso

- Resumen y extracción de datos de facturas y documentos administrativos: el modelo recibe el texto de una factura y devuelve un resumen estructurado, tarea que el propio autor usa como ejemplo de arranque. Es adecuado porque la cuantización conserva el 99,0 % de acuerdo top-1 en texto reservado, por lo que tareas extractivas con poca variabilidad de salida se comportan de forma casi idéntica al modelo BF16.
- Chat de soporte en local sobre bases de conocimiento extensas: la ventana de 256K permite cargar manuales o transcripciones largas sin recuperación previa, algo viable en un Mac Studio de 36 GB. Es útil para entornos con datos sensibles que no deben salir del equipo.
- Procesamiento de contratos y documentos legales de gran extensión: gracias al contexto largo y a que el modelo se distribuye bajo Apache 2.0, se puede integrar en herramientas internas de revisión sin restricciones de licencia comerciales. La cuantización 8-bit reduce la huella de memoria a 9,51 GB.
- Asistente de codificación y edición de texto en el editor o la terminal: se lanza con `mlx_lm.generate` o `mlx_lm.chat` desde un flujo de trabajo en macOS. Apto para tareas de generación y autocompletado de texto; el soporte de tool calling no está confirmado y habría que verificarlo antes de automatizar acciones.
- Prototipado de pipelines RAG: el modelo sirve como generador local en una arquitectura de recuperación. La ventaja es la fidelidad respecto a BF16, que permite validar prompts y respuestas sobre una cuantización y pasar después al modelo completo sin cambios de comportamiento grandes.
- Análisis y anotación de corpus académicos en local por investigadores: permite clasificar, resumir y etiquetar textos con un modelo de contexto largo sin coste de API y con licencia Apache 2.0, adecuada para publicación de resultados y código derivado.
- Evaluación comparativa de cuantizaciones: el autor publica KL y top-1 por tipo de texto, lo que facilita comparar esta build de 8 bits frente a otras alternativas (BF16 GGUF, cuantizaciones de menor precisión) en el mismo hardware Apple.

## Benchmarks y rendimiento

Los únicos datos publicados son las métricas de fidelidad de la cuantización frente al BF16 GGUF de referencia, no benchmarks de capacidades (no hay MMLU, HumanEval, GSM8K ni similares en la información disponible).

| Metrica | WikiText-2 | Chat | Texto reservado |
|---|---:|---:|---:|
| Divergencia KL media | 0,0017 | 0,0041 | 0,0006 |
| Acuerdo top-1 con BF16 | 98,8 % | 98,5 % | 99,0 % |
| Tamano de pesos | 9,51 GB (todas las columnas) | | |

No se han publicado resultados de benchmarks de capacidades (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card enlaza a accuracy-by-size.csv y BENCHMARKS.md, que contienen comparativas por tamaño de pesos frente a otras cuantizaciones; no se dispone de las cifras concretas de esos ficheros.

## Requisitos de hardware

- VRAM/memoria: 9,51 GB solo para pesos; el autor indica que un Mac Studio M5 Max de 36 GB con memoria unificada permite 256K de contexto. Para contexto reducido, la memoria necesaria para la caché KV sería menor y no está cuantificada en la información disponible.
- Hardware objetivo: Apple Silicon con memoria unificada (M-series), ya que el formato es MLX y no funciona en GPUs NVIDIA/AMD sin conversión previa.
- GPUs de datacenter (A100, H100) y consumer (RTX 4090): no aplicables directamente a este repositorio. Para esos entornos hay que usar el modelo base Cloudflare/clairic-flash en safetensors BF16 o generar cuantizaciones GGUF/otras.
- Opciones de despliegue: mlx-lm 0.32.2 (`mlx_lm.generate` y `mlx_lm.chat`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI para este formato MLX.
- Latencia y throughput: no disponibles. La model card no publica tokens por segundo ni latencias para este repositorio.

## Comparativa con modelos similares

No hay datos suficientes en la información proporcionada para construir una comparativa cuantitativa contra modelos alternativos. Se indica a continuación lo que sí se conoce:

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Clairic Flash MLX 8-bit (este) | no disponible | 256K (según autor) | Apache 2.0 | MLX safetensors 8-bit, 9,5 GB | Hugging Face, 482 descargas |
| Cloudflare/clairic-flash (base) | no disponible | no disponible | no disponible (el derivado hereda Apache 2.0) | no disponible | Hugging Face (referenciado como modelo base) |
| Otras cuantizaciones Clairic Flash | no disponible | no disponible | no disponible | comparadas en accuracy-by-size.csv | Hugging Face |

Comparativa con modelos de la categoría: no disponible.

## Limitaciones y advertencias

- Solo está disponible un formato MLX; no es utilizable directamente en CUDA ni en servidores Linux con GPU NVIDIA sin conversión o sin acudir al modelo base.
- La cuantización introduce deriva: aunque el acuerdo top-1 es del 98,5–99,0 %, hay entre un 1,0 % y un 1,5 % de predicciones distintas frente a BF16, lo cual puede acumularse en generaciones largas o en tareas de razonamiento encadenado.
- No hay información sobre sesgos, comportamiento multilingüe ni calidad en idiomas distintos del inglés; los idiomas soportados figuran como no disponibles.
- Riesgo de alucinación: no evaluado en la documentación disponible; debe asumirse el comportamiento típico de un modelo de lenguaje de su escala.
- El recuento de parámetros del repositorio figura sin verificar y no debe usarse para deducir tamaño del modelo ni requisitos de memoria.
- Popularidad reducida del repositorio (482 descargas, 1 like) y ausencia de benchmarks de capacidades: conviene validar el modelo en la tarea objetivo antes de llevarlo a producción.
- La licencia Apache 2.0 permite uso comercial, pero la documentación del modelo base Cloudflare/clairic-flash debería revisarse para confirmar términos del modelo original y de la cuantización.
- La compatibilidad está fijada en la model card a mlx-lm 0.32.2; versiones distintas pueden requerir ajustes de formato o tokenizador.
- El contexto de 256K depende de una configuración concreta de hardware (36 GB de memoria unificada en Mac Studio M5 Max); en máquinas con menos memoria habrá que reducir la ventana.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/clairic-flash-MLX-8bit
- Modelo base: https://huggingface.co/Cloudflare/clairic-flash
- Guía de ejecución de Xylolabs Model Zoo: https://modelzoo.xylolabs.com/m/clairic-flash-mlx-8bit/
- Repositorio de herramientas tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Tabla de precisión por tamaño: https://huggingface.co/Xylolabs/clairic-flash-MLX-8bit/resolve/main/accuracy-by-size.csv
- Metodología de benchmarks: https://huggingface.co/Xylolabs/clairic-flash-MLX-8bit/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/clairic-flash-MLX-8bit/blob/main/LICENSE
