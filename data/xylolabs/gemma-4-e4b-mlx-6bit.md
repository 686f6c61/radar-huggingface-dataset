# Xylolabs/gemma-4-E4B-MLX-6bit

## Resumen

gemma-4-E4B-MLX-6bit es una cuantizacion de 6 bits en formato MLX del modelo google/gemma-4-E4B, publicada por Xylolabs. El modelo base pertenece a la familia Gemma 4 de Google DeepMind, una coleccion de modelos abiertos multimodales que procesan texto e imagen (y audio en las variantes E2B, E4B y 12B) y generan texto. El E4B es una de las variantes orientadas a ejecucion local en portatiles y dispositivos moviles, con una ventana de contexto de 128K tokens y soporte de mas de 140 idiomas.

El aporte de esta ficha no es el modelo original, sino el proceso de cuantizacion: Xylolabs aplica OBS/GPTQ con un mapa de precision mixta (capas de atencion y embeddings en 8 bits, proyecciones MLP en 6 bits) para reducir el tamano del repositorio a 6,4 GB manteniendo una divergencia KL muy baja respecto a la referencia BF16 (0,008834 en WikiText-2 y 0,007882 en prosa reservada). Esto la hace relevante para desarrolladores que quieran ejecutar Gemma 4 E4B en Apple Silicon con mlx-lm minimizando la perdida de calidad.

La licencia declarada es apache-2.0. El modelo esta pensado para generacion de texto, razonamiento configurable mediante modos de pensamiento, codigo con soporte nativo de function calling y comprension multimodal de imagen y audio, segun la documentacion del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con atencion local de ventana deslizante intercalada con atencion global (modelo base Gemma 4); cuantizacion OBS/GPTQ sobre MLX |
| Parametros totales | no disponible (el recuento de parametros no esta verificado; no debe inferirse del tamano de pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | 128K tokens (modelo base E4B, segun la model card de Gemma 4) |
| Tipos de cuantizacion | 6 bits con mapa de precision mixta: embeddings per-layer y proyecciones MLP en 6 bits affine (group_size=64); embed_tokens, proyecciones de atencion y proyecciones per-layer en 8 bits affine (group_size=64); RMSNorm y layer_scalar en BF16 |
| Idiomas soportados | mas de 140 idiomas (modelo base); no se detalla lista especifica para esta cuantizacion |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx) |

## Arquitectura y entrenamiento

El modelo base Gemma 4 E4B emplea un transformer con atencion hibrida: capas de atencion local de ventana deslizante intercaladas con capas de atencion global, de modo que la capa final es global. Esta variante E4B forma parte de las versiones pequenas de la familia, disenadas para ejecucion on-device, con soporte nativo del rol de sistema y modos de pensamiento configurables. La familia Gemma 4 incluye variantes densas y MoE; la model card del modelo base no detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset en la informacion disponible.

Sobre el proceso de cuantizacion, Xylolabs aplica tecnicas OBS/GPTQ con un esquema de precision mixta por grupos de capas: las proyecciones de atencion (q, k, v, o) y las proyecciones per-layer se mantienen en 8 bits, mientras que las proyecciones MLP (gate, up, down) y los embeddings per-layer se reducen a 6 bits. Los embeddings de tokens (con lm_head atado) tambien quedan en 8 bits. La validacion se realizo en mlx-lm comparando contra la referencia BF16 sobre WikiText-2 (80x512) y prosa reservada (40x512), con decodificacion greedy y una comprobacion de respuestas que el modelo BF16 supera en 7/7 y esta cuantizacion tambien en 7/7.

## Capacidades

- Generacion de texto y razonamiento con modos de pensamiento configurables (etiquetas think en el modelo base).
- Comprension de imagen con soporte de relacion de aspecto y resolucion variables (heredado del modelo base).
- Entrada de audio nativa en las variantes E2B, E4B y 12B, por lo que esta cuantizacion del E4B deberia conservar esa capacidad si el pipeline MLX la expone.
- Soporte nativo de function calling y tool calling para flujos agénticos.
- Soporte del rol system para conversaciones estructuradas y controlables.
- Capacidades multilingues en mas de 140 idiomas.
- Generacion de codigo con mejoras notables en benchmarks de codificacion segun la model card del modelo base.
- Razonamiento multi-paso orientado a agentes autonomos.

## Casos de uso

- Inferencia local en Apple Silicon: cargar el modelo con `mlx_lm.generate` en un Mac con memoria unificada suficiente para alojar los 6,4 GB de pesos mas el overhead de activaciones, ideal para prototipado sin GPU dedicada.
- Asistente de codigo en el editor: usar el soporte de function calling y el contexto de 128K para mantener conversaciones largas sobre un repositorio y generar parches o tests.
- Procesamiento de documentos con imagenes: aprovechar la entrada multimodal para extraer informacion de capturas, diagramas o formularios escaneados en un pipeline local.
- Transcripcion y analisis de audio en local: al conservar la entrada de audio del E4B, puede emplearse para resumir reuniones o generar notas a partir de grabaciones sin enviar datos a la nube.
- Agentes autonomos de escritorio: el soporte de system prompt y tool calling permite orquestar tareas multi-paso (consulta de APIs, manipulacion de ficheros) en un entorno controlado.
- Atencion al cliente multilingue: con mas de 140 idiomas y contexto largo, puede gestionar conversaciones multi-turno con historial extenso en una sola pasada.
- Evaluacion de calidad de cuantizaciones: util como referencia para comparar el impacto de 4, 6 y 8 bits en tareas de generacion, dado que el autor publica metricas KL y top-1 frente a BF16.

## Benchmarks y rendimiento

Metricas de fidelidad de la cuantizacion publicadas por el autor (mlx-lm, referencia BF16, WikiText-2 80x512 y prosa reservada 40x512):

| Variante | Tamano (GB) | WikiText-2 KL | Top-1 | Held-out KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 6-bit | 6,400 | 0,008834 | 95,50% | 0,007882 | 95,87% | 7/7 |
| Xylolabs MLX 8-bit | 7,930 | 0,007998 | 95,64% | 0,007503 | 95,92% | no disponible |
| Xylolabs MLX 4-bit | 5,282 | 0,029642 | 92,34% | 0,023972 | 93,23% | 7/7 |

No se han publicado en la informacion disponible resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) para esta cuantizacion ni para el modelo base E4B.

## Requisitos de hardware

- VRAM/memoria estimada: los pesos ocupan 6,4 GB; con overhead de activaciones y cache KV para contexto largo, se recomienda al menos 10-12 GB de memoria unificada en Apple Silicon para uso comodo.
- GPU recomendadas: Apple Silicon (M1 Pro en adelante, M2/M3/M4 con 16 GB o mas de memoria unificada). El formato MLX no esta pensado para CUDA; en GPUs NVIDIA habria que recurrir a otra cuantizacion (GGUF, AWQ, etc.) del modelo base.
- Cabe en GPU de consumo: si, en Macs con memoria unificada suficiente; no es directamente desplegable en RTX 4090 u otras GPUs NVIDIA por el formato MLX.
- Opciones de despliegue: mlx-lm (libreria nativa), con posibilidad de servir via mlx-lm.server; para otros entornos habria que usar el modelo base o cuantizaciones alternativas con llama.cpp, Ollama, vLLM o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-E4B-MLX-6bit | no disponible | 128K | MLX safetensors 6-bit mixto | apache-2.0 | Hugging Face (47 descargas) |
| Xylolabs/gemma-4-E4B-MLX-8bit | no disponible | 128K | MLX safetensors 8-bit | apache-2.0 | Hugging Face |
| Xylolabs/gemma-4-E4B-MLX-4bit | no disponible | 128K | MLX safetensors 4-bit | apache-2.0 | Hugging Face |
| google/gemma-4-E4B | no disponible | 128K | safetensors BF16 | apache-2.0 | Hugging Face |

Las tres cuantizaciones de Xylolabs comparten arquitectura y contexto; la diferencia esta en el tamano y la fidelidad: la 8-bit es la mas fiel (KL 0,007998) pero ocupa 7,93 GB, la 4-bit es la mas ligera (5,28 GB) con mayor degradacion (KL 0,029642), y la 6-bit ofrece un equilibrio con 6,4 GB y KL 0,008834.

## Limitaciones y advertencias

- El recuento de parametros no esta verificado y no debe inferirse del tamano del repositorio; cualquier estimacion de VRAM basada en parametros seria especulativa.
- La cuantizacion introduce degradacion medible: la KL de 0,008834 frente a BF16 implica diferencias de distribucion que pueden acumularse en generaciones largas o tareas de razonamiento complejo.
- El formato MLX limita el despliegue a Apple Silicon; no es portable a CUDA ni a servidores x86 con GPU NVIDIA sin reconvertir.
- No se han publicado evaluaciones de sesgos, alucinacion ni seguridad especificas para esta cuantizacion; las del modelo base Gemma 4 deben consultarse en su documentacion.
- La lista concreta de idiomas soportados por esta cuantizacion no se detalla; la cifra de 140 idiomas corresponde al modelo base.
- La licencia apache-2.0 permite uso comercial, pero conviene revisar los terminos del modelo base google/gemma-4-E4B por si anaden condiciones adicionales.
- El repositorio tiene muy pocas descargas (47) y ningun like, por lo que la validacion comunitaria es practicamente inexistente; conviene verificar la integridad de los pesos antes de usarlos en produccion.
- El modelo base esta disenado para ejecucion on-device; no se debe asumir un rendimiento de nivel frontier en tareas de razonamiento avanzado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E4B-MLX-6bit
- Cuantizacion 8-bit: https://huggingface.co/Xylolabs/gemma-4-E4B-MLX-8bit
- Cuantizacion 4-bit: https://huggingface.co/Xylolabs/gemma-4-E4B-MLX-4bit
- Modelo base: https://huggingface.co/google/gemma-4-E4B
- Coleccion Gemma 4: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion: https://ai.google.dev/gemma/docs/core
- Informe tecnico (arXiv 2607.02770): https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Repositorio de Xylolabs (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
