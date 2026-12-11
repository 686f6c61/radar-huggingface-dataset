# risorc/risorc-Bilge-9B-MLX-3bit

## Resumen

risorc-Bilge-9B-MLX-3bit es un modelo de generacion de texto derivado de la familia Qwen3, publicado por el usuario risorc en Hugging Face. Se distribuye exclusivamente en formato MLX cuantizado a 3 bits, lo que lo orienta a la inferencia en hardware Apple Silicon (Macs con chip M1 en adelante) a traves del framework MLX de Apple. El repositorio contiene 9.031.693.312 parametros en pesos safetensors y ocupa 4,0 GB, un tamano coherente con una cuantizacion agresiva de un modelo de aproximadamente 9.000 millones de parametros.

La model card publicada es practicamente vacia: solo incluye metadatos minimos (idioma ingles, libreria mlx, tarea text-generation) y ninguna descripcion del entrenamiento, los datos utilizados ni las capacidades declaradas. No se especifica licencia, y el modelo no registra descargas ni likes en el momento de la consulta, lo que sugiere una publicacion reciente y sin validacion por parte de la comunidad.

Por su relevancia practica, el interes esta en disponer de un Qwen3 de ~9B ejecutable en Macs con memoria unificada modesta gracias a los 4 GB de pesos en 3 bits. Sin embargo, la ausencia total de documentacion tecnica, de licencia explicita y de benchmarks obliga a tratar esta ficha como una evaluacion preliminar basada en los metadatos disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen3, segun el tag del repo) |
| Parametros totales | 9.031.693.312 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3 bits (formato MLX); no se documentan otros niveles en el repo |
| Idiomas soportados | en (segun metadatos) |
| Licencia | no disponible |
| Formato de pesos | safetensors en formato MLX (repo de 4,0 GB) |

## Arquitectura y entrenamiento

No hay informacion publicada sobre la arquitectura interna, el proceso de entrenamiento, el volumen de tokens, la composicion del dataset ni el uso de tecnicas de alineacion como RLHF o DPO. El unico dato estructural fiable es el tag `qwen3`, que indica que el modelo base pertenece a la familia Qwen3 de Alibaba, una serie de transformers decoder-only con atencion por grupos (GQA) y, en algunas variantes, modos de razonamiento explicito mediante etiquetas think.

La unica transformacion documentada es la cuantizacion a 3 bits en formato MLX. Esta compresion reduce el peso del modelo a 4,0 GB, lo que implica una perdida de precision notable respecto a los pesos originales en BF16; no se documenta la tecnica exacta (por ejemplo, cuantizacion de grupo, calibracion o capas excluidas) ni se aportan metricas de degradacion frente al modelo sin cuantizar.

## Capacidades

- Generacion de texto en ingles, segun los metadatos del repositorio.
- Hereda potencialmente las capacidades del modelo base Qwen3 (razonamiento, codigo, matematicas), aunque no hay validacion publicada para esta version cuantizada.
- Soporte de tool calling y function calling: no disponible como dato verificado; depende de la plantilla de chat conservada, que no se documenta.
- Razonamiento multi-paso y modo de pensamiento: no disponible; no se confirma la presencia de etiquetas think en esta build.
- Capacidades multilingues: limitadas a ingles segun los metadatos; el resto de idiomas no esta declarado.
- Vision y audio: no disponibles.

## Casos de uso

- Prototipado local en Mac: ejecutar un modelo de ~9B en un Mac con memoria unificada de 16 GB o mas usando MLX, gracias a los 4,0 GB de pesos en 3 bits, para experimentar con generacion de texto sin GPU dedicada.
- Asistentes de escritura en ingles: redaccion, resumen y reescritura de textos en aplicaciones de escritorio nativas de macOS que integren MLX, con latencia aceptable en chips M-series.
- Generacion de codigo en local para desarrolladores: autocompletado y explicacion de fragmentos en un entorno de desarrollo sobre Mac, siempre que se valide la calidad tras la cuantizacion a 3 bits.
- Chat de proposito general en ingles: conversaciones multi-turno en herramientas personales o demos, asumiendo que la ventana de contexto real debe medirse empiricamente al no estar documentada.
- Evaluacion comparativa de cuantizacion: usar este repo como referencia para medir la degradacion de un Qwen3 de ~9B a 3 bits frente a versiones de 4 u 8 bits en MLX.
- Base para fine-tuning ligero o adaptadores: partir de los pesos cuantizados en MLX para experimentos de ajuste en hardware Apple, con las limitaciones propias de trabajar sobre pesos de 3 bits.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: los pesos ocupan 4,0 GB; con overhead de KV cache y runtime, se recomienda un minimo de 8 GB de memoria unificada, y 16 GB para contextos largos.
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante MLX; no esta pensado para CUDA.
- GPU dedicadas (A100, H100, RTX 4090): no soportadas de forma nativa por este repo al estar en formato MLX; requeriria conversion a otro formato.
- Cabe en GPU de consumo: si, en Macs con memoria unificada; en GPUs NVIDIA consumer solo tras conversion y recuantizacion.
- Despliegue: MLX y mlx-lm son las vias documentadas por la libreria declarada; vLLM, llama.cpp, Ollama y TGI no estan soportados directamente para pesos MLX sin conversion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| risorc-Bilge-9B-MLX-3bit | 9,03 B | no disponible | MLX 3 bits | no disponible | Sin benchmarks ni model card sustantiva |
| Qwen3 8B (original) | ~8 B | no disponible en esta ficha | safetensors BF16 | Apache 2.0 (familia Qwen3) | Modelo base de referencia, con documentacion y evaluaciones publicas |
| Llama 3.1 8B | 8 B | 128K | safetensors, GGUF | Llama 3.1 Community License | Amplia documentacion y ecosistema de cuantizaciones |
| Mistral 7B v0.3 | 7,2 B | 32K | safetensors, GGUF | Apache 2.0 | Alternativa ligera con licencia permisiva |

La comparacion con el Qwen3 original debe tomarse con cautela: este repo es una derivacion cuantizada sin documentacion propia, por lo que sus resultados no son directamente equiparables a los del modelo base.

## Limitaciones y advertencias

- La model card no aporta informacion sobre sesgos, datos de entrenamiento ni evaluaciones de seguridad.
- Riesgo de alucinacion no cuantificado; la cuantizacion a 3 bits puede incrementar errores factuales y degradar el razonamiento respecto al modelo original.
- La licencia no esta declarada, lo que impide asumir uso comercial permitido; es imprescindible contactar con el autor o verificar la licencia del modelo base Qwen3 antes de cualquier despliegue en produccion.
- Idioma declarado unicamente ingles; el rendimiento en castellano no esta verificado.
- Longitud de contexto no documentada; debe medirse empiricamente antes de disenar aplicaciones que dependan de ventanas largas.
- Formato exclusivamente MLX: no es portable a CUDA sin conversion y recuantizacion.
- Cero descargas y likes en el momento de la consulta: ausencia de validacion comunitaria y de reportes de calidad.
- No se confirma la presencia de plantilla de chat ni de modo de razonamiento, lo que puede afectar al uso conversacional.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/risorc/risorc-Bilge-9B-MLX-3bit
- Framework MLX (Apple): https://github.com/ml-explore/mlx
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
- Familia Qwen3 (modelo base de referencia): https://huggingface.co/Qwen
