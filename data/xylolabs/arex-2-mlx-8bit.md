# Xylolabs/AREX-2-MLX-8bit

## Resumen

AREX-2-MLX-8bit es una cuantizacion de 8 bits en formato MLX del modelo multimodal BAAI/AREX-2, publicada por Xylolabs para su ejecucion en Apple Silicon. El modelo original es image-text-to-text, es decir, acepta imagenes y texto como entrada y genera texto, lo que lo situa en la categoria de modelos de vision-lenguaje (VLM). Esta variante cuantizada ocupa 28,6 GB en el repositorio y se distribuye en safetensors bajo la libreria MLX.

La cuantizacion emplea cuantizacion afin de 8 bits con grupo de 64 (g=64) y mantiene las normas, escalas y sesgos en BF16, lo que reduce la perdida de calidad frente al modelo de referencia. Segun la model card, la divergencia KL media contra la referencia BF16 en WikiText-2 es de 0,001616 con una tasa de acuerdo top-1 del 98,42 %, y de 0,001663 y 98,80 % respectivamente en prosa reservada. Lo relevante ahora es que permite ejecutar un modelo multimodal grande en equipos Mac con memoria unificada de 48 GB o mas, con una ventana de contexto de 32K, sin depender de GPU NVIDIA.

El modelo base esta etiquetado con el tag qwen3_5, lo que apunta a una arquitectura de la familia Qwen 3.5, aunque la model card de esta cuantizacion no detalla los parametros del modelo original. La licencia es Apache 2.0 y el acceso es publico en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (tag qwen3_5); detalles exactos no disponibles |
| Parametros totales | No disponible (el recuento de parametros sin verificar no permite inferir tamano) |
| Parametros activos | No disponible |
| Longitud de contexto | 32K (segun tabla de hardware de la model card) |
| Tipos de cuantizacion | 8-bit affine, g=64, con normas/escalas/sesgos en BF16; existe variante MLX 4-bit (OBS) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors, libreria MLX |

## Arquitectura y entrenamiento

AREX-2-MLX-8bit es una cuantizacion posterior al entrenamiento del modelo base BAAI/AREX-2 (commit d4e3502f). El pipeline declarado es image-text-to-text, por lo que el modelo procesa pares de imagen y texto y genera respuestas conversacionales en texto. El tag qwen3_5 sugiere que el modelo base pertenece a la arquitectura Qwen 3.5, pero la model card no ofrece detalles sobre el numero de capas, dimensiones ocultas, tipo de atencion ni si hay componentes MoE.

La cuantizacion utilizada es afin de 8 bits por grupo de 64 pesos, manteniendo las capas de normalizacion y los parametros de escala y sesgo en BF16. Esta combinacion limita la degradacion respecto al modelo en BF16. Xylolabs publica tambien una variante de 4 bits con cuantizacion OBS (15,49 GB), lo que permite elegir entre memoria y fidelidad. No se proporciona informacion sobre el entrenamiento del modelo base: numero de tokens, composicion del dataset, uso de RLHF o DPO ni innovaciones tecnicas concretas del entrenamiento.

## Capacidades

- Generacion de texto conversacional a partir de entradas de imagen y texto.
- Comprension de imagenes en tareas image-text-to-text (descripcion, respuesta a preguntas sobre la imagen, etc.).
- Conversacion multiturno con historial, dentro de la ventana de 32K que indica la model card.
- Ejecucion en Apple Silicon mediante mlx-lm, con un comando de generacion directo.
- Cuantizacion de 8 bits con fidelidad alta frente al modelo BF16 (98,42 % de acuerdo top-1 en WikiText-2).
- Soporte de tool calling, agentes, razonamiento multi-paso o modo thinking: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistente conversacional con imagenes en local: ejecutar el modelo en un Mac con 48 GB o mas de memoria unificada para responder preguntas sobre capturas de pantalla, documentos escaneados o fotografias sin enviar datos a la nube.
- Analisis de documentos visuales: extraer descripciones o resumenes de paginas escaneadas o diagramas en entornos donde la privacidad impide usar APIs externas, aprovechando el contexto de 32K.
- Prototipado de aplicaciones VLM en Apple Silicon: integrar el modelo con mlx-lm mediante el comando `mlx_lm.generate` para validar flujos image-text-to-text antes de llevarlos a produccion.
- Investigacion academica sin GPU NVIDIA: reproducir experimentos de vision-lenguaje en Mac Studio o MacBook Pro con memoria unificada alta (64 GB o 128 GB) donde no hay acceso a A100/H100.
- Evaluacion de cuantizacion: comparar la variante 8-bit (28,58 GB, KL 0,001616) con la 4-bit (15,49 GB, KL 0,023979) para decidir el equilibrio entre calidad y memoria en un despliegue concreto.
- Asistente de escritorio offline: desplegar un chatbot multimodal local en una estacion de trabajo Mac que atiende consultas sobre imagenes en escenarios sin conexion a internet.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de cuantizacion (divergencia KL y acuerdo top-1) frente a la referencia BF16, no benchmarks de tareas como MMLU o HumanEval. No se han publicado resultados de benchmarks de tareas en la informacion disponible.

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| MLX 8-bit (afin g=64, BF16 en normas/escalas/sesgos) | 28,58 GB | 0,001616 | 98,42 % | 0,001663 | 98,80 % |
| MLX 4-bit (OBS) | 15,49 GB | 0,023979 | 93,31 % | 0,047571 | 92,84 % |

## Requisitos de hardware

- VRAM/memoria unificada: el repositorio ocupa 28,6 GB; la model card indica que cabe en Mac con 48 GB, 64 GB, 128 GB y 256 GB de memoria unificada, siempre con contexto de 32K.
- Hardware compatible: MacBook Pro, Mac mini (48 GB), Mac Studio (64/128/256 GB), Mac Studio Ultra (256 GB).
- GPU NVIDIA: no se documenta soporte; el formato MLX y la libreria mlx-lm estan orientados a Apple Silicon.
- Despliegue: mlx-lm (`mlx_lm.generate --model Xylolabs/AREX-2-MLX-8bit --prompt "Hello"`). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Existe una variante 4-bit de 15,49 GB para equipos con menos memoria unificada.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Fidelidad | Licencia | Plataforma |
|---|---:|---:|---|---|---|
| Xylolabs/AREX-2-MLX-8bit | 28,58 GB | 32K | KL 0,001616 / top-1 98,42 % (WikiText-2) | Apache 2.0 | Apple Silicon (MLX) |
| Xylolabs/AREX-2-MLX-4bit | 15,49 GB | 32K | KL 0,023979 / top-1 93,31 % (WikiText-2) | Apache 2.0 | Apple Silicon (MLX) |
| BAAI/AREX-2 (base, BF16) | No disponible | No disponible | Referencia | No disponible en la informacion | No disponible |

No hay datos de modelos comparables de otros autores en la informacion proporcionada; la unica comparativa disponible es frente a la variante 4-bit del mismo autor y frente al modelo base.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, idiomas soportados ni evaluaciones de seguridad.
- Riesgo de alucinacion: no cuantificado; como cualquier VLM, puede inventar contenido sobre imagenes o texto, y la cuantizacion 8-bit introduce una divergencia medible (KL 0,001616) respecto al BF16, aunque pequena.
- La cuantizacion 4-bit reduce la fidelidad de forma notable (acuerdo top-1 de 93,3 % frente a 98,4 % en 8-bit), por lo que no es intercambiable sin evaluar el impacto en la tarea.
- Compatibilidad restringida a Apple Silicon con mlx-lm; no hay instrucciones para GPU NVIDIA, servidores Linux o despliegue en produccion con vLLM/TGI.
- Los datos sobre parametros totales, arquitectura exacta y capacidades (tool calling, agentes) no estan publicados en esta pagina; el tag qwen3_5 es la unica indicacion arquitectonica.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar la licencia y condiciones del modelo base BAAI/AREX-2 antes de desplegar en produccion.
- El modelo tiene 361 descargas y 1 like, lo que indica una adopcion muy baja y poca validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/AREX-2-MLX-8bit
- Modelo base: https://huggingface.co/BAAI/AREX-2
- Variante 4-bit: https://huggingface.co/Xylolabs/AREX-2-MLX-4bit
- Guia Model Zoo: https://modelzoo.xylolabs.com/m/arex-2-mlx-8bit/
- mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio Xylolabs tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md del repositorio: https://huggingface.co/Xylolabs/AREX-2-MLX-8bit/blob/main/BENCHMARKS.md
