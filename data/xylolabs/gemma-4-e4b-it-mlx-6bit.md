# Xylolabs/gemma-4-E4B-it-MLX-6bit

## Resumen

Gemma 4 E4B IT es un modelo multimodal de Google DeepMind, cuarto lanzamiento de la familia Gemma, publicado en versiones preentrenada e instruida. Este repositorio concreto, `Xylolabs/gemma-4-E4B-it-MLX-6bit`, es una conversion cuantizada a 6 bits del checkpoint instruido oficial `google/gemma-4-E4B-it`, empaquetada en formato MLX para su ejecucion eficiente en hardware Apple Silicon. Xylolabs aplica su pipeline de cuantizacion (tensix-bfp-gptq) y publica metricas de divergencia KL frente a la referencia BF16.

El modelo base forma parte de la gama de tamano pequeno de Gemma 4, disenada para ejecucion local en portatiles y dispositivos moviles. Segun la model card heredada del modelo original, E4B declara 4,5B parametros efectivos (8B incluyendo embeddings) y una ventana de contexto de 128K tokens para los modelos pequenos. Es multimodal: procesa texto, imagen, video y audio (el audio de forma nativa en E2B, E4B y 12B) y genera texto.

La relevancia de esta ficha radica en que ofrece un punto de entrada practico para desarrolladores que quieran ejecutar un modelo multimodal de Google en Mac con MLX, con una perdida de fidelidad medida y documentada frente al BF16. El repo ocupa 6,3 GB y la cuantizacion 6-bit se situa como compromiso entre la variante 4-bit (5,28 GB) y la 8-bit (7,93 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con atencion local de ventana deslizante intercalada con atencion global (la ultima capa siempre global); Keys y Values unificadas en capas globales y Proportional RoPE (p-RoPE) |
| Parametros totales | 4,5B efectivos (8B con embeddings) segun la model card del modelo base; el recuento del repo no esta verificado |
| Parametros activos | No aplica (variante densa; la familia incluye MoE en 26B A4B) |
| Longitud de contexto | 128K tokens (modelos pequenos de la familia) |
| Tipos de cuantizacion | 6 bits (esta release); el autor publica tambien variantes 4-bit y 8-bit |
| Idiomas soportados | Mas de 140 idiomas segun la model card del modelo base; no se detalla lista en este repo |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX |

## Arquitectura y entrenamiento

El modelo base emplea un transformer hibrido que intercala capas de atencion local con ventana deslizante y capas de atencion global, garantizando que la capa final sea siempre global. Para reducir el coste de memoria en contextos largos, las capas globales unifican Keys y Values y aplican Proportional RoPE (p-RoPE). La familia Gemma 4 incluye variantes densas y Mixture-of-Experts; E4B es densa, con 42 capas segun la tabla de la model card.

La model card del modelo base indica que Gemma 4 se distribuye en versiones preentrenada e instruida, con modos de razonamiento (thinking) configurables, soporte nativo del rol `system` y function calling. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO. Esta release de Xylolabs no reentrena el modelo: solo convierte y cuantiza los pesos originales a 6 bits con su pipeline tensix-bfp-gptq y publica las metricas de fidelidad frente a BF16.

## Capacidades

- Generacion de texto y razonamiento con modos de pensamiento configurables (etiquetas think).
- Procesamiento de imagen con soporte de relacion de aspecto y resolucion variables.
- Procesamiento de video y audio nativo (audio en E2B, E4B y 12B).
- Generacion de codigo y capacidades agenticas mejoradas respecto a generaciones anteriores.
- Function calling nativo para agentes autononos.
- Soporte nativo del rol `system` para conversaciones estructuradas.
- Multilingue en mas de 140 idiomas.
- Conversacion multi-turno (pipeline `image-text-to-text`, tag `conversational`).

## Casos de uso

- Asistente local en Mac: ejecucion via `mlx_lm.generate` con el modelo cuantizado a 6 bits, aprovechando MLX para inferencia en Apple Silicon sin GPU dedicada.
- Analisis de documentos con imagenes: extraccion y descripcion de contenido visual en capturas, diagramas o PDFs renderizados, gracias al pipeline image-text-to-text.
- Transcripcion y comprension de audio en local: el modelo base soporta audio nativo en E4B, util para resumenes de reuniones o notas de voz en el dispositivo.
- Agente con function calling: integracion en flujos que requieran invocar herramientas externas mediante el soporte nativo de function calling del modelo base.
- Prototipado de asistentes conversacionales multilingues: cobertura declarada de mas de 140 idiomas para pruebas de internacionalizacion.
- Razonamiento con contexto largo: ventana de 128K tokens del modelo base para analisis de documentos extensos, aunque la cuantizacion 6-bit introduce una divergencia KL medible que conviene validar en la tarea concreta.
- Evaluacion comparativa de cuantizaciones: el repo publica metricas KL y top-1 frente a BF16, util para decidir entre 4, 6 y 8 bits segun el presupuesto de memoria.

## Benchmarks y rendimiento

Metricas de fidelidad publicadas por Xylolabs frente a la referencia BF16 (no son benchmarks de capacidad del modelo, sino de divergencia de la cuantizacion):

| Variante | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 6-bit | 6,28 GB | 0,012042 | 95,60% | 0,006540 | 96,78% | 0,009959 | 95,45% | 7/7 |
| Xylolabs MLX 8-bit | 7,93 GB | 0,007859 | 96,41% | 0,007557 | 97,24% | 0,006249 | 96,75% | no disponible |
| Xylolabs MLX 4-bit | 5,28 GB | 0,040110 | 91,70% | 0,029162 | 93,96% | 0,036326 | 91,98% | no disponible |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible para este repositorio.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repo ocupa 6,3 GB; la variante 6-bit pesa 6,28 GB en disco, por lo que se necesita al menos esa cantidad de memoria libre mas overhead de inferencia.
- Hardware objetivo: Apple Silicon (MLX), tipicamente Mac con chip M-series; no esta pensado para GPU NVIDIA en este formato.
- Cabe en equipos consumer Apple con 16 GB de memoria unificada o superior; con 8 GB el margen es muy ajustado.
- Despliegue: `mlx_lm.generate` segun la model card; el formato MLX no es directamente compatible con vLLM, llama.cpp, Ollama o TGI sin conversion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs gemma-4-E4B-it-MLX-6bit (este) | 4,5B efectivos (8B con embeddings) | 128K | MLX safetensors 6-bit | Apache 2.0 | 6,28 GB; KL WikiText-2 0,012042 |
| Xylolabs gemma-4-E4B-it-MLX-8bit | idem | 128K | MLX safetensors 8-bit | Apache 2.0 | 7,93 GB; KL WikiText-2 0,007859 |
| Xylolabs gemma-4-E4B-it-MLX-4bit | idem | 128K | MLX safetensors 4-bit | Apache 2.0 | 5,28 GB; KL WikiText-2 0,040110 |
| google/gemma-4-E4B-it (BF16) | idem | 128K | safetensors BF16 | Apache 2.0 | Referencia de fidelidad |

No se dispone de datos de benchmarks de capacidad para comparar con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion 6-bit introduce divergencia respecto a BF16 (KL WikiText-2 de 0,012042 y top-1 del 95,60%); en tareas sensibles conviene validar contra el modelo original.
- El recuento de parametros del repo no esta verificado; no deben inferirse tamanos ni VRAM a partir de el.
- No se detallan sesgos conocidos, tasas de alucinacion ni limitaciones por idioma en la informacion disponible.
- La lista concreta de idiomas soportados no se detalla en este repo; la model card del modelo base declara mas de 140.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar los terminos y avisos del modelo base de Google.
- El formato MLX limita el despliegue a hardware Apple; para otros entornos habria que reconvertir los pesos.
- El modelo base es de la gama pequena de la familia; para tareas de maxima exigencia existen variantes mayores (12B, 26B A4B, 31B).
- No se han publicado benchmarks de capacidad para esta release; las metricas disponibles miden fidelidad de cuantizacion, no rendimiento en tareas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E4B-it-MLX-6bit
- Variante 8-bit: https://huggingface.co/Xylolabs/gemma-4-E4B-it-MLX-8bit
- Variante 4-bit: https://huggingface.co/Xylolabs/gemma-4-E4B-it-MLX-4bit
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Coleccion Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion: https://ai.google.dev/gemma/docs/core
- Informe tecnico (arXiv 2607.02770): https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Pagina de modelos Gemma de Google DeepMind: https://deepmind.google/models/gemma/
- Pipeline de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
