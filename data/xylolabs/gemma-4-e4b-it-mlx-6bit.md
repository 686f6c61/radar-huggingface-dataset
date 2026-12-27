# Xylolabs/gemma-4-E4B-it-MLX-6bit

## Resumen

`Xylolabs/gemma-4-E4B-it-MLX-6bit` es una version cuantizada a 6 bits del modelo multimodal `google/gemma-4-E4B-it` de Google DeepMind, convertida y publicada por Xylolabs en formato MLX para su ejecucion en hardware de Apple (Apple Silicon) mediante la libreria `mlx-lm`. El modelo original pertenece a la familia Gemma 4, que procesa texto e imagen como entrada (y audio de forma nativa en los tamanos E2B, E4B y 12B) y genera texto, con soporte de ventanas de contexto de 128K tokens en los modelos pequenos y hasta 256K en los medianos.

La contribucion principal de esta ficha es la cuantizacion: los pesos originales en BF16 se comprimen a 6 bits, reduciendo el tamano del repositorio a 6,28 GB de archivos de pesos, con una degradacion medida frente a la referencia BF16 muy contenida (KL de 0,012042 en WikiText-2 y 95,60 % de acuerdo top-1). Es relevante ahora porque permite desplegar un modelo multimodal de la gama E4B en portatiles Apple con memoria unificada moderada, manteniendo una fidelidad de salida cercana al modelo de precision completa.

El modelo hereda las capacidades de Gemma 4: modos de razonamiento configurables, function calling nativo, soporte del rol `system`, y comprension multilingue en mas de 140 idiomas. El repositorio tiene 265 descargas y 0 likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con atencion local por ventana deslizante intercalada con atencion global, capas globales con Keys y Values unificados y Proportional RoPE (p-RoPE); la ultima capa es siempre global. El modelo base E4B es de la familia Gemma 4 (variante E4B; no se especifica en la informacion disponible si es densa o MoE) |
| Parametros totales | No disponible (el recuento de parametros de la model card no esta verificado; no se infiere del tamano de pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | 128K tokens (los modelos pequenos de Gemma 4); 256K en los medianos de la familia, no aplicable al E4B |
| Tipos de cuantizacion | 6 bits (MF/MLX); el autor publica tambien variantes de 4 y 8 bits |
| Idiomas soportados | Mas de 140 idiomas (segun la documentacion de la familia Gemma 4); la model card de esta cuantizacion no lista idiomas especificos |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX, libreria `mlx`) |

## Arquitectura y entrenamiento

El modelo base `google/gemma-4-E4B-it` es un transformer multimodal de la familia Gemma 4 de Google DeepMind. Emplea un mecanismo de atencion hibrido que alterna atencion local de ventana deslizante con atencion global completa, garantizando que la ultima capa sea global; las capas globales usan Keys y Values unificados y Proportional RoPE (p-RoPE) para optimizar memoria en contextos largos. El modelo procesa texto e imagen (con soporte de relacion de aspecto y resolucion variable) y audio de forma nativa en los tamanos E2B, E4B y 12B. No se dispone de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO concretas en la informacion proporcionada.

Esta publicacion concreta no reentrena el modelo: es una conversion de pesos BF16 a MLX con cuantizacion a 6 bits realizada por Xylolabs. La evaluacion de fidelidad frente a la referencia BF16 reporta KL de 0,012042 en WikiText-2 (95,60 % top-1), KL de 0,006540 en chat (96,78 % top-1) y KL de 0,009959 en held-out (95,45 % top-1), con un chequeo de respuestas de 7/7. La comparacion con las variantes del mismo autor muestra el compromiso tamano-fidelidad: 8 bits (7,93 GB) llega a KL 0,007859 en WikiText-2, mientras que 4 bits (5,28 GB) sube a KL 0,040110.

## Capacidades

- Generacion de texto conversacional en modo instruccion (`-it`).
- Comprension de imagen con soporte de relacion de aspecto y resolucion variable (pipeline `image-text-to-text`).
- Comprension de audio de forma nativa en el tamano E4B del modelo base.
- Razonamiento con modos de pensamiento configurables (etiquetas think gestionadas por el modelo base).
- Soporte de function calling / tool calling nativo.
- Capacidades agenticas y de razonamiento multi-paso segun la documentacion de Gemma 4.
- Soporte nativo del rol `system` para conversaciones estructuradas.
- Multilingue en mas de 140 idiomas.
- Generacion de codigo y matematicas (mejoras de coding y capacidades agenticas declaradas para la familia).
- Ejecucion local en Apple Silicon via `mlx-lm`.

## Casos de uso

- Asistente local en portatil Apple: ejecutar el modelo con `mlx_lm.generate` o `mlx_lm.server` sobre un Mac con memoria unificada de 16-32 GB, aprovechando el formato MLX y el peso de 6,28 GB para mantener el modelo residente en memoria con margen para el contexto.
- Atencion al cliente multimodal multi-turno: el modelo acepta imagenes ademas de texto y soporta el rol `system`, lo que permite fijar instrucciones de negocio persistentes y gestionar conversaciones con contexto de hasta 128K tokens.
- Extraccion de informacion de documentos escaneados o capturas: enviar imagenes y pedir transcripcion, resumen o extraccion estructurada, aprovechando la comprension visual del modelo base.
- Generacion y revision de codigo asistida: el soporte de function calling nativo permite integrar el modelo en un bucle de agente que invoque herramientas (ejecucion de tests, linters) dentro de un flujo de desarrollo local.
- Prototipado de agentes en Mac sin GPU dedicada: usar `mlx-lm` como backend para validar flujos agenticos y de razonamiento multi-paso antes de migrar a un despliegue en servidor.
- Transcripcion y analisis de audio en local: dado el soporte nativo de audio del E4B, procesar notas de voz o reuniones en dispositivo sin enviar datos a la nube.
- Evaluacion de cuantizaciones: servir de referencia para comparar la fidelidad de 6 bits frente a 4 y 8 bits del mismo autor en tareas propias, usando las metricas KL y top-1 publicadas como punto de partida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor publica unicamente metricas de fidelidad de la cuantizacion frente a la referencia BF16:

| Variante | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 6-bit | 6,28 GB | 0,012042 | 95,60 % | 0,006540 | 96,78 % | 0,009959 | 95,45 % | 7/7 |
| Xylolabs MLX 8-bit | 7,93 GB | 0,007859 | 96,41 % | 0,007557 | 97,24 % | 0,006249 | 96,75 % | no disponible |
| Xylolabs MLX 4-bit | 5,28 GB | 0,040110 | 91,70 % | 0,029162 | 93,96 % | 0,036326 | 91,98 % | no disponible |

## Requisitos de hardware

- VRAM / memoria unificada estimada: los archivos de pesos ocupan 6,28 GB; para inferencia hay que sumar la cache KV del contexto, por lo que se recomienda un minimo de 12-16 GB de memoria unificada en Apple Silicon.
- Hardware objetivo: equipos Apple Silicon (M1/M2/M3/M4 y variantes Pro/Max/Ultra) con `mlx-lm`. No esta pensado para GPUs NVIDIA/AMD.
- Cabe en portatiles consumer Apple de 16 GB y superiores; con 8 GB de memoria unificada el margen es muy ajustado.
- Opciones de despliegue: `mlx-lm` (CLI `mlx_lm.generate` y servidor compatible con OpenAI), ecosistema MLX de Apple. No es compatible directamente con vLLM, llama.cpp, Ollama o TGI al estar en formato MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tamano de pesos | Cuantizacion | Contexto | Fidelidad vs BF16 | Licencia | Disponible |
|---|---:|---|---:|---|---|---|
| Xylolabs MLX 6-bit (este) | 6,28 GB | 6 bits | 128K (heredado de Gemma 4 E4B) | KL WikiText-2 0,012042; top-1 95,60 % | Apache 2.0 | Si |
| Xylolabs MLX 8-bit | 7,93 GB | 8 bits | 128K | KL WikiText-2 0,007859; top-1 96,41 % | Apache 2.0 | Si |
| Xylolabs MLX 4-bit | 5,28 GB | 4 bits | 128K | KL WikiText-2 0,040110; top-1 91,70 % | Apache 2.0 | Si |
| google/gemma-4-E4B-it (base) | no disponible (BF16) | BF16 | 128K | Referencia | Apache 2.0 | Si |

No se dispone de comparativas con cuantizaciones GGUF o de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- La model card de esta cuantizacion no lista sesgos conocidos; el modelo hereda los sesgos de los datos de entrenamiento de Gemma 4, no detallados en la informacion disponible.
- Riesgo de alucinacion habitual en modelos de la gama E4B: conviene validar salidas en tareas de alta criticidad.
- La cuantizacion a 6 bits introduce una pequena degradacion respecto a BF16 (KL 0,012042 en WikiText-2, acuerdo top-1 del 95,60 %), no equivalente al modelo original.
- No se documentan idiomas concretos soportados por esta cuantizacion; el dato de "mas de 140 idiomas" proviene de la documentacion de la familia Gemma 4 y puede no reflejar el comportamiento exacto de esta conversion.
- Solo compatible con el ecosistema MLX (Apple Silicon); no se puede cargar con vLLM, llama.cpp, Ollama ni TGI.
- Licencia Apache 2.0 heredada; conviene revisar los terminos del modelo base de Google para confirmar condiciones de uso comercial en el contexto de aplicaciones concretas.
- El recuento de parametros no esta verificado y no debe inferirse del tamano del repositorio.
- El modelo se publico el 8 de diciembre de 2026 y se actualizo el 26 de diciembre de 2026; con 265 descargas, el historial de validacion en produccion es limitado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E4B-it-MLX-6bit
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Variante 8 bits del mismo autor: https://huggingface.co/Xylolabs/gemma-4-E4B-it-MLX-8bit
- Variante 4 bits del mismo autor: https://huggingface.co/Xylolabs/gemma-4-E4B-it-MLX-4bit
- Guia de ejecucion en el Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/gemma-4-e4b-it-mlx-6bit/
- ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- Informe tecnico de Gemma 4 (arXiv): https://arxiv.org/abs/2607.02770
- Coleccion Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento de Gemma 4: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion de Gemma 4: https://ai.google.dev/gemma/docs/core
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Pagina de Gemma en Google DeepMind: https://deepmind.google/models/gemma/
