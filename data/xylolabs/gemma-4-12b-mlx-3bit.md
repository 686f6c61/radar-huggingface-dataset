# Xylolabs/gemma-4-12B-MLX-3bit

## Resumen

Gemma 4 12B Unified es un modelo multimodal abierto desarrollado por Google DeepMind, publicado originalmente como `google/gemma-4-12B`. Forma parte de la familia Gemma 4, que incluye variantes densas y MoE de cinco tamanos (E2B, E4B, 12B, 26B A4B y 31B). La variante 12B destaca por su enfoque "unificado" y libre de codificadores externos: procesa texto, imagen, video y audio de forma nativa dentro del propio modelo, sin necesidad de encoders separados, lo que reduce el tamano de despliegue y facilita la ejecucion local en dispositivos de consumo.

El repositorio que nos ocupa, `Xylolabs/gemma-4-12B-MLX-3bit`, es una cuantizacion de 3 bits del modelo base realizada por Xylolabs para la libreria MLX (Apple Silicon). Con un tamano de pesos de aproximadamente 5,98 GB, esta pensada para entornos con memoria limitada, sacrificando precision frente a las variantes de 4, 6 y 8 bits del mismo autor. La licencia es Apache 2.0 y el pipeline declarado es image-text-to-text.

La relevancia de esta ficha radica en que combina tres tendencias actuales: multimodalidad nativa sin encoders, cuantizacion agresiva para hardware de consumo y soporte de razonamiento configurable con ventana de contexto de hasta 256K tokens en los modelos medios de la familia. Es una opcion practica para desarrolladores que quieran ejecutar un modelo multimodal de 12B en un Mac con memoria unificada moderada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion hibrida (familia Gemma 4); multimodal unificada sin encoders externos |
| Parametros totales | No disponible (el recuento de parametros no esta verificado; no se debe inferir del tamano de pesos) |
| Parametros activos | No aplica (la variante 12B es densa; la MoE de la familia es 26B A4B) |
| Longitud de contexto | Hasta 256K tokens en los modelos medios de la familia (segun model card del modelo base) |
| Tipos de cuantizacion | 3 bits (esta release); el autor publica tambien 4, 6 y 8 bits |
| Idiomas soportados | Mas de 140 idiomas segun la familia Gemma 4; no se detalla lista concreta |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en formato MLX (libreria `mlx`) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura transformer con atencion hibrida (la model card del modelo base menciona "hybrid attention mechanism", aunque el texto proporcionado se corta antes de detallar el mecanismo exacto). La innovacion principal es la multimodalidad unificada: el modelo procesa texto, imagen con relacion de aspecto y resolucion variables, video y audio de forma nativa, sin encoders separados, lo que simplifica el despliegue y reduce el coste de memoria. La familia Gemma 4 incorpora modo de razonamiento configurable (thinking modes), soporte nativo del rol `system` y function calling.

No se dispone en la informacion proporcionada del numero de tokens de entrenamiento, la composicion del dataset ni los detalles de RLHF/DPO del modelo base. La release de Xylolabs es una conversion y cuantizacion a 3 bits de los pesos originales (`google/gemma-4-12B`, revision `1a2c77293925`), realizada con la libreria MLX. El autor reporta metricas de fidelidad frente a BF16 medidas en una NVIDIA H200 con `mlx-lm`, lo que constituye la unica informacion cuantitativa de entrenamiento/conversion disponible.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento configurable (etiquetas think).
- Comprension de imagen con soporte de relacion de aspecto y resolucion variables.
- Comprension de video y audio de forma nativa (sin encoders externos) en las variantes E2B, E4B y 12B.
- Generacion de codigo y capacidades agenticas mejoradas respecto a generaciones anteriores de Gemma.
- Soporte nativo de function calling / tool calling.
- Soporte de agentes y razonamiento multi-paso.
- Multilingue: mas de 140 idiomas segun la familia.
- Soporte nativo del rol `system` para conversaciones estructuradas.
- Salida exclusivamente de texto (el pipeline es image-text-to-text).

## Casos de uso

- Asistente local multimodal en Mac: ejecutar el modelo con `mlx_lm.generate` en un Apple Silicon con memoria unificada suficiente para los ~6 GB de pesos, permitiendo conversaciones con imagen y audio sin conexion a la nube.
- Atencion al cliente automatizada: conversaciones multi-turno con contexto largo (hasta 256K tokens en la familia) y soporte del rol `system` para definir politicas de respuesta y tono.
- Procesamiento de documentos con imagen: extraccion y resumen de informacion de capturas, formularios o graficos gracias a la entrada de imagen con resolucion variable.
- Generacion de codigo en pipelines de CI/CD: el soporte de function calling permite integrar el modelo en herramientas que invocan APIs o ejecutan comandos, con el modo de razonamiento activado para tareas complejas.
- Agentes autonomos multi-paso: combinacion de tool calling, razonamiento configurable y contexto extendido para tareas de planificacion y ejecucion encadenada.
- Transcripcion y analisis de audio local: al soportar audio de forma nativa, puede resumir reuniones o notas de voz sin depender de servicios externos.
- Prototipado rapido en investigacion: la cuantizacion de 3 bits permite iterar en hardware de consumo con un coste de memoria bajo, aceptando la perdida de fidelidad documentada por el autor.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad de la cuantizacion frente a BF16 (no benchmarks de tareas como MMLU o HumanEval). Se midieron en una NVIDIA H200 con `mlx-lm` sobre WikiText-2, chat y texto reservado (held-out):

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 3-bit | 5,98 GB | 0,179380 | 85,35% | 0,119189 | 87,04% | 0,208921 | 83,25% | 7/7 |
| Xylolabs MLX 4-bit | 6,90 GB | 0,054240 | 91,54% | 0,036347 | 92,49% | 0,075444 | 88,82% | no disponible |
| Xylolabs MLX 6-bit | 10,11 GB | 0,005160 | 96,69% | 0,003740 | 97,55% | 0,008998 | 96,33% | 7/7 |
| Xylolabs MLX 8-bit | 12,65 GB | 0,004251 | 97,52% | 0,002580 | 98,00% | 0,006829 | 97,16% | no disponible |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: aproximadamente 6 GB solo para los pesos en 3 bits; anadir margen para KV cache y overhead del runtime (el contexto de 256K requiere memoria adicional considerable).
- GPU recomendadas: el formato es MLX, por lo que el hardware objetivo es Apple Silicon (M1/M2/M3/M4 con memoria unificada). El autor midio fidelidad en NVIDIA H200, pero la ejecucion practica es en Mac.
- Cabe en GPU de consumo: si, en Mac con memoria unificada de 8 GB o mas (recomendable 16 GB para margen de contexto); en GPU NVIDIA consumer no es el formato nativo.
- Opciones de despliegue: `mlx-lm` (comando `mlx_lm.generate`), ecosistema MLX de Apple. No se indica soporte de vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-12B-MLX-3bit (esta ficha) | 12B (no verificado) | 256K (familia) | Texto, imagen, video, audio | Apache 2.0 | Hugging Face, formato MLX 3 bits |
| Xylolabs/gemma-4-12B-MLX-4bit | 12B (no verificado) | 256K (familia) | Texto, imagen, video, audio | Apache 2.0 | Hugging Face, formato MLX 4 bits |
| Xylolabs/gemma-4-12B-MLX-8bit | 12B (no verificado) | 256K (familia) | Texto, imagen, video, audio | Apache 2.0 | Hugging Face, formato MLX 8 bits |
| google/gemma-4-12B (base) | 12B (no verificado) | 256K | Texto, imagen, video, audio | Apache 2.0 | Hugging Face, safetensors BF16 |

La comparativa con modelos de otros fabricantes (p. ej. Llama, Qwen) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 3 bits degrada la fidelidad de forma notable: KL de 0,179 en WikiText-2 y top-1 del 85,35%, frente al 97,52% del 8 bits. Para tareas sensibles a la precision, usar 4, 6 u 8 bits.
- El recuento de parametros no esta verificado; no se debe inferir el tamano real del modelo a partir del tamano de los pesos.
- No se dispone de informacion sobre sesgos especificos del modelo base en la documentacion proporcionada.
- Riesgo de alucinacion inherente a los modelos generativos; la cuantizacion agresiva puede incrementarlo.
- La lista concreta de idiomas soportados no esta detallada; solo se indica "mas de 140 idiomas" para la familia.
- El formato MLX limita el despliegue a Apple Silicon; no es portable a ecosistemas CUDA sin conversion.
- Aunque la licencia es Apache 2.0, conviene revisar los terminos del modelo base de Google para uso comercial en produccion.
- El contexto de 256K pertenece a la familia; no se confirma explicitamente para esta variante cuantizada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-12B-MLX-3bit
- Modelo base: https://huggingface.co/google/gemma-4-12B
- Variante 4 bits: https://huggingface.co/Xylolabs/gemma-4-12B-MLX-4bit
- Variante 6 bits: https://huggingface.co/Xylolabs/gemma-4-12B-MLX-6bit
- Variante 8 bits: https://huggingface.co/Xylolabs/gemma-4-12B-MLX-8bit
- Benchmarks del autor: https://huggingface.co/Xylolabs/gemma-4-12B-MLX-3bit/blob/main/BENCHMARKS.md
- Coleccion Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/introducing-gemma-4-12B/
- Documentacion: https://ai.google.dev/gemma/docs/core
- Informe tecnico (arXiv): https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
