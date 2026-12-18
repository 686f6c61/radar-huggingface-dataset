# Xylolabs/gemma-4-12B-MLX-8bit

## Resumen

`Xylolabs/gemma-4-12B-MLX-8bit` es una cuantizacion en 8 bits del modelo `google/gemma-4-12B` de Google DeepMind, convertida al formato MLX para su ejecucion con `mlx-lm` en hardware Apple Silicon. Se trata de un derivado de la familia Gemma 4, que en su version 12B combina comprension nativa de texto, imagen, video y audio en un unico modelo sin codificadores externos (encoder-free), con una ventana de contexto de hasta 256K tokens y soporte para mas de 140 idiomas.

El modelo base emplea una arquitectura hibrida de atencion que intercala atencion local de ventana deslizante con atencion global completa, aplicando RoPE proporcional (p-RoPE) y claves/valores unificados en las capas globales para reducir el consumo de memoria en contextos largos. Incluye modos de razonamiento configurables ("thinking modes") y soporte nativo de function calling, lo que lo orienta a cargas de trabajo agenticas y de generacion de codigo.

La relevancia de esta ficha concreta radica en que ofrece una version cuantizada a 8 bits (12,65 GB) que conserva una fidelidad muy alta respecto a los pesos BF16 originales (KL de 0,004048 en WikiText-2 y 97,45 % de top-1), permitiendo desplegar un modelo de 12B en equipos con memoria unificada limitada. No obstante, esta version **omite las torres de vision y audio**, por lo que solo conserva capacidades de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrida (atencion local de ventana deslizante + atencion global completa), con p-RoPE y KV unificados en capas globales |
| Parametros totales | ~12B (segun nombre del modelo base; recuento sin verificar) |
| Parametros activos | No aplica (variante densa; la familia Gemma 4 incluye variantes MoE como 26B A4B, pero esta es densa) |
| Longitud de contexto | Hasta 256K tokens (segun model card de Gemma 4 para modelos medianos) |
| Tipos de cuantizacion | 8-bit (esta version); el autor publica tambien una variante 4-bit |
| Idiomas soportados | Mas de 140 idiomas (segun model card de Gemma 4); no disponible detalle especifico para esta cuantizacion |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), libreria `mlx-lm` |

## Arquitectura y entrenamiento

El modelo base Gemma 4 12B es un transformer multimodal de Google DeepMind que procesa texto, imagen, video y audio de forma nativa, sin codificadores separados. Su mecanica de atencion es hibrida: alterna capas de atencion local con ventana deslizante y capas de atencion global completa, garantizando que la capa final sea siempre global. Las capas globales usan claves y valores unificados y RoPE proporcional (p-RoPE) para optimizar el uso de memoria en contextos largos de hasta 256K tokens. La familia Gemma 4 se distribuye en variantes preentrenadas e instruction-tuned, con tamanos E2B, E4B, 12B, 26B A4B y 31B.

No se dispone en la informacion proporcionada del numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. La cuantizacion realizada por Xylolabs convierte los pesos a MLX y los cuantiza a 8 bits, eliminando las torres de vision y audio. Segun las metricas publicadas por el autor, la version 8-bit mantiene un KL de 0,004048 y un top-1 del 97,451 % frente a los pesos BF16 de referencia en WikiText-2, con un tamano de 12,652 GB.

## Capacidades

- Generacion de texto en mas de 140 idiomas (segun model card de Gemma 4).
- Razonamiento con modos de "thinking" configurables (etiquetas think).
- Generacion de codigo y soporte mejorado para tareas de programacion.
- Function calling / tool calling nativo.
- Flujos agenticos y razonamiento multi-paso.
- Soporte nativo del rol `system` en prompts.
- Capacidades multimodales (texto, imagen, video, audio) presentes en el modelo base, **pero eliminadas en esta cuantizacion MLX**, que solo conserva los pesos de texto.

## Casos de uso

- **Asistente de texto en local en Apple Silicon**: ejecucion con `mlx-lm` en Macs con memoria unificada de 16 GB o superior, aprovechando la cuantizacion 8-bit (12,65 GB) para mantener calidad casi BF16 sin necesidad de GPU dedicada.
- **Generacion de codigo en pipelines de desarrollo**: el soporte nativo de function calling y el modo de razonamiento permiten integrar el modelo en flujos de autocompletado, revision de codigo o generacion de tests dentro de entornos locales.
- **Agentes autonomos multi-paso**: la ventana de 256K tokens y el soporte de tool calling habilitan agentes que mantienen contexto largo entre llamadas a herramientas, adecuados para tareas de automatizacion en escritorio.
- **Procesamiento de documentos largos**: resumen, extraccion de informacion y preguntas sobre contratos, informes o articulos extensos gracias al contexto de 256K tokens.
- **Atencion al cliente multilingue**: conversaciones multi-turno en mas de 140 idiomas con soporte de rol `system` para definir politicas y tono de forma estructurada.
- **Razonamiento tecnico y matematico asistido**: uso del modo de razonamiento configurable para resolver problemas paso a paso en entornos de investigacion o educacion.
- **Prototipado rapido en local**: al no requerir infraestructura cloud, es util para experimentar con prompts, evaluar comportamiento agentico o comparar cuantizaciones (8-bit frente a 4-bit del mismo autor).

## Benchmarks y rendimiento

Datos publicados por el autor de la cuantizacion (WikiText-2 frente a pesos MLX BF16):

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Held-out KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 12,652 GB | 0,004048 | 97,451 % | 0,003660 | 97,873 % | 6/7 |
| Xylolabs MLX 4-bit | 6,895771 GB | 0,054240 | 91,422 % | 0,053412 | 91,608 % | 5/7 |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) para esta cuantizacion concreta.

## Requisitos de hardware

- **VRAM/memoria estimada**: ~12,65 GB para los pesos en 8-bit; en Apple Silicon se usa memoria unificada, por lo que se recomienda un equipo con al menos 16 GB para dejar margen al contexto KV y al runtime.
- **GPU recomendadas**: hardware Apple Silicon (M1/M2/M3/M4 y variantes Pro/Max/Ultra) con `mlx-lm==0.32.2`. No esta pensado para GPUs NVIDIA/AMD, ya que el formato es MLX.
- **Cabe en consumer**: si, en Macs con 16 GB o mas de memoria unificada. La variante 4-bit del mismo autor (6,90 GB) facilita su uso en equipos de 8-16 GB.
- **Opciones de despliegue**: `mlx-lm` (comando `mlx_lm.generate`). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- **Latencia y throughput**: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-12B-MLX-8bit | ~12B (denso) | 256K | MLX safetensors 8-bit | Apache 2.0 | Solo texto; sin torres de vision/audio |
| Xylolabs/gemma-4-12B-MLX-4bit | ~12B (denso) | 256K | MLX safetensors 4-bit | Apache 2.0 | 6,90 GB; menor fidelidad (top-1 91,4 %) |
| google/gemma-4-12B | ~12B (denso) | 256K | safetensors BF16 | Apache 2.0 | Modelo base multimodal completo (texto, imagen, video, audio) |

No se dispone de datos comparativos frente a modelos de otros proveedores en la informacion proporcionada.

## Limitaciones y advertencias

- Esta cuantizacion **omite las torres de vision y audio** del modelo base: no es capaz de procesar imagenes, video ni audio, pese a que Gemma 4 12B si lo es.
- El recuento de parametros (~12B) proviene del nombre del modelo y no ha sido verificado; no debe inferirse tamano ni VRAM a partir de ese dato.
- La cuantizacion a 8 bits introduce una pequena degradacion respecto a BF16 (KL de 0,004048; answer check 6/7), aceptable para la mayoria de usos pero no identica al original.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones especificas de sesgo para esta cuantizacion.
- Restriccion de plataforma: al estar en formato MLX, solo es ejecutable en hardware Apple Silicon con `mlx-lm`; no es portable directamente a CUDA.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar los avisos del autor (`NOTICE`) y la licencia del modelo base de Google para confirmar obligaciones de atribucion.
- No se dispone de informacion sobre el dataset de entrenamiento ni sobre posibles sesgos del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-12B-MLX-8bit
- Variante 4-bit del mismo autor: https://huggingface.co/Xylolabs/gemma-4-12B-MLX-4bit
- Modelo base: https://huggingface.co/google/gemma-4-12B
- Informe tecnico (arXiv): https://arxiv.org/abs/2607.02770
- Blog de lanzamiento de Gemma 4 12B: https://blog.google/innovation-and-ai/technology/developers-tools/introducing-gemma-4-12B/
- Documentacion de Gemma: https://ai.google.dev/gemma/docs/core
- Coleccion Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Pagina de Gemma en Google DeepMind: https://deepmind.google/models/gemma/
