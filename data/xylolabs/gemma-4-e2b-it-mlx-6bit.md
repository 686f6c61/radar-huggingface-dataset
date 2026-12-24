# Xylolabs/gemma-4-E2B-it-MLX-6bit

## Resumen

`Xylolabs/gemma-4-E2B-it-MLX-6bit` es una version cuantizada a 6 bits, en formato MLX, del modelo `google/gemma-4-E2B-it` de Google DeepMind. Se trata de una publicacion de terceros (Xylolabs) que convierte los pesos originales de safetensors/BF16 a un formato optimizado para ejecucion en Apple Silicon mediante la libreria `mlx` y `ml-explore/mlx-lm`, con un tamano de repositorio de 3,9 GB.

El modelo base pertenece a la familia Gemma 4, que incluye arquitecturas densas y de mezcla de expertos (MoE) con soporte multimodal: entrada de texto e imagen (y audio en los modelos E2B, E4B y 12B), salida de texto, ventana de contexto de 128K tokens en los modelos pequenos, mas de 140 idiomas, razonamiento con modos de pensamiento configurables y function calling nativo. La variante E2B es la mas pequena de la familia y esta pensada para ejecucion local en portatiles y dispositivos moviles.

La relevancia de esta publicacion concreta radica en que ofrece un equilibrio entre tamano (3,89 GB frente a 4,92 GB de la variante de 8 bits y 3,16 GB de la de 4 bits) y fidelidad respecto a la referencia BF16, con una divergencia KL de 0,015259 en WikiText-2 y un 95,86 % de coincidencia top-1, lo que permite desplegar el modelo en Apple Silicon con una perdida de calidad medible y acotada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con atencion local de ventana deslizante intercalada con atencion global (capa final siempre global); Keys y Values unificados y Proportional RoPE (p-RoPE) en capas globales |
| Parametros totales | 2,3B efectivos (5,1B incluyendo embeddings), segun la model card del modelo base |
| Parametros activos | No disponible (la variante E2B del modelo base se describe como densa) |
| Longitud de contexto | 128K tokens (modelos pequenos de la familia Gemma 4) |
| Tipos de cuantizacion | 6 bits (esta publicacion); el autor ofrece variantes de 4 y 8 bits |
| Idiomas soportados | Mas de 140 idiomas segun la model card de Gemma 4; lista concreta no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (safetensors); libreria `mlx` |

Datos adicionales de la publicacion: tamano del repositorio 3,9 GB (3,89 GB segun la tabla de precision del autor), 217 descargas, 0 likes, creado el 2026-12-08 y actualizado el 2026-12-23. El modelo base es `google/gemma-4-E2B-it` (commit de referencia `4adf15748de9`).

## Arquitectura y entrenamiento

El modelo base Gemma 4 E2B emplea una arquitectura híbrida de atencion que intercala capas de atencion local con ventana deslizante y capas de atencion global, garantizando que la ultima capa sea siempre global. Para reducir el consumo de memoria en contextos largos, las capas globales usan Keys y Values unificados y aplican Proportional RoPE (p-RoPE). La familia Gemma 4 combina variantes densas y MoE; la E2B se describe en la model card como densa, con 2,3B de parametros efectivos y 5,1B incluyendo embeddings.

La familia Gemma 4 se distribuye en versiones preentrenadas y ajustadas por instrucciones. La model card del modelo base menciona avances en razonamiento con modos de pensamiento configurables (etiquetas think), multimodalidad extendida (texto, imagen con relacion de aspecto y resolucion variables, video y audio nativo en E2B, E4B y 12B), soporte nativo de rol `system`, function calling nativo y mejoras en codigo y capacidades agenticas. No se detalla en la informacion disponible el numero exacto de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas concretas de RLHF o DPO.

Esta publicacion concreta no reentrena el modelo: realiza una conversion y cuantizacion de los pesos de `google/gemma-4-E2B-it` a MLX con precision de 6 bits. El autor reporta metricas de fidelidad frente a la referencia BF16: KL de 0,015259 y top-1 del 95,86 % en WikiText-2; KL de 0,013337 y top-1 del 96,27 % en Chat; KL de 0,014224 y top-1 del 95,51 % en conjunto held-out; y 6/7 en una comprobacion de respuestas.

## Capacidades

- Generacion de texto conversacional en modo instrucciones (`-it`).
- Entrada multimodal de imagen y texto (pipeline `image-text-to-text`), con soporte de relacion de aspecto y resolucion variables en el modelo base.
- Entrada de audio en el modelo base E2B (audio nativo en E2B, E4B y 12B segun la model card de Gemma 4).
- Entrada de video segun la model card de la familia Gemma 4.
- Razonamiento con modos de pensamiento configurables (etiquetas think).
- Codigo y matematicas, con mejoras reportadas en benchmarks de programacion para la familia Gemma 4.
- Function calling / tool calling nativo.
- Flujos agenticos y razonamiento multi-paso.
- Soporte nativo del rol `system` para conversaciones estructuradas.
- Multilingue: mas de 140 idiomas segun la model card de Gemma 4.
- Contexto largo de hasta 128K tokens con atencion hibrida optimizada en memoria.

## Casos de uso

- Ejecucion local en Mac con Apple Silicon: el formato MLX y el tamano de 3,89 GB permiten cargar el modelo con `mlx_lm.generate` en portatiles y equipos de escritorio con memoria unificada, sin GPU dedicada ni servidores.
- Asistente multimodal de escritorio: el pipeline `image-text-to-text` permite analizar capturas de pantalla, documentos escaneados o fotografias desde una aplicacion local, manteniendo los datos en el dispositivo.
- Atencion al cliente automatizada: con 128K tokens de contexto y soporte nativo del rol `system` puede gestionar conversaciones multi-turno largas con instrucciones persistentes y politicas de negocio.
- Generacion de codigo asistida en el editor: el soporte de function calling y las mejoras en codigo de la familia Gemma 4 permiten integrarlo en asistentes de IDE o scripts de refactorizacion locales.
- Agentes autonomos de proposito general: el function calling nativo y el razonamiento multi-paso con modos de pensamiento configurables facilitan orquestar herramientas locales (calendario, ficheros, APIs) en un bucle agentico.
- Procesamiento de documentos con imagenes: extraccion y resumen de informacion de recibos, formularios o articulos mediante la entrada de imagen combinada con razonamiento textual.
- Transcripcion y analisis de audio en local: la entrada de audio nativa del modelo base E2B permite construir asistentes de voz o resumen de reuniones sin salida de datos a la nube (sujeto a la compatibilidad del runtime MLX con la ruta multimodal).
- Prototipado e investigacion: la variante de 6 bits sirve para evaluar la familia Gemma 4 en Mac con una perdida de calidad medida (KL de 0,015259 en WikiText-2) antes de pasar a la variante de 8 bits o al modelo sin cuantizar.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad de la cuantizacion frente a la referencia BF16 del modelo base, no benchmarks de tareas estandar (MMLU, HumanEval, GSM8K). No se han publicado resultados de benchmarks de tareas en la informacion disponible.

| Variante | Tamano | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 6-bit (esta) | 3,89 GB | 0,015259 | 95,86 % | 0,013337 | 96,27 % | 0,014224 | 95,51 % | 6/7 |
| Xylolabs MLX 8-bit | 4,92 GB | 0,011198 | 96,35 % | 0,007131 | 97,20 % | 0,008520 | 96,82 % | - |
| Xylolabs MLX 4-bit | 3,16 GB | 0,074310 | 89,26 % | 0,062272 | 91,67 % | 0,071292 | 89,96 % | - |

Lectura de los datos: la variante de 6 bits reduce el tamano un 21 % respecto a la de 8 bits (3,89 GB frente a 4,92 GB) y multiplica por 4,9 la divergencia KL en WikiText-2 (0,015259 frente a 0,011198). Frente a la de 4 bits, ocupa un 23 % mas (3,89 GB frente a 3,16 GB) pero reduce la KL en WikiText-2 un 80 % (0,015259 frente a 0,074310) y sube la coincidencia top-1 del 89,26 % al 95,86 %. El autor enlaza a un fichero `BENCHMARKS.md` con todos los ficheros y rivales comparados.

## Requisitos de hardware

- Inferencia en Apple Silicon exclusivamente: la libreria `mlx` y `mlx-lm` estan disenadas para ejecucion en chips Apple M-series; no hay soporte de CUDA en este formato.
- Memoria unificada estimada: el repositorio ocupa 3,9 GB, por lo que se necesita un Mac con al menos 16 GB de memoria unificada para cargar pesos y ejecutar con margen suficiente en contextos largos. El aviso del repositorio indica que el recuento de parametros no esta verificado y no debe usarse para inferir el tamano de pesos ni la VRAM.
- GPUs recomendadas: no disponibles para este formato; para NVIDIA (A100, H100, RTX 4090) habria que usar el modelo base en safetensors o una cuantizacion GGUF/AWQ equivalente, no publicada por este autor en la informacion disponible.
- Opciones de despliegue: `mlx_lm.generate` (comando documentado por el autor), la libreria `mlx` y `ml-explore/mlx-lm`; la model card enlaza a una guia de ejecucion en Model Zoo de Xylolabs. vLLM, llama.cpp, Ollama y TGI no soportan directamente este formato MLX.
- Latencia y throughput: no disponibles; el autor no publica mediciones de velocidad, solo de fidelidad respecto a BF16.
- Contexto largo: las capas globales con Keys y Values unificados y p-RoPE reducen el coste de memoria a 128K tokens, pero no se publica una curva de memoria por longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Fidelidad o rendimiento |
|---|---|---|---|---|---|
| Xylolabs gemma-4-E2B-it-MLX-6bit | 2,3B efectivos (5,1B con embeddings) | 128K | MLX, 6 bits, 3,89 GB | Apache 2.0 | KL 0,015259 / top-1 95,86 % en WikiText-2 |
| Xylolabs gemma-4-E2B-it-MLX-8bit | 2,3B efectivos (5,1B con embeddings) | 128K | MLX, 8 bits, 4,92 GB | Apache 2.0 | KL 0,011198 / top-1 96,35 % en WikiText-2 |
| Xylolabs gemma-4-E2B-it-MLX-4bit | 2,3B efectivos (5,1B con embeddings) | 128K | MLX, 4 bits, 3,16 GB | Apache 2.0 | KL 0,074310 / top-1 89,26 % en WikiText-2 |
| google/gemma-4-E2B-it (BF16) | 2,3B efectivos (5,1B con embeddings) | 128K | Safetensors BF16 | Apache 2.0 | Referencia frente a la que se miden las cuantizaciones |

Alternativas de otros autores o de otras familias con menos de 3B parametros y soporte multimodal: no disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Solo compatible con MLX y Apple Silicon: no se puede desplegar en servidores con GPU NVIDIA sin convertir o buscar otra cuantizacion del modelo base.
- La cuantizacion a 6 bits introducen una perdida medible: KL de 0,015259 en WikiText-2 y top-1 del 95,86 %; una de cada veinte predicciones top-1 no coincide con la referencia BF16 en ese conjunto.
- La comprobacion de respuestas obtiene 6/7, por lo que se detecta al menos un fallo en la bateria de verificacion del autor; el detalle de esa bateria no esta disponible.
- Riesgo de alucinacion inherente a los modelos de lenguaje de 2,3B de parametros efectivos; no se publican tasas de alucinacion.
- Idiomas: la familia Gemma 4 declara mas de 140 idiomas, pero no hay lista ni evaluacion por idioma en la informacion disponible, por lo que el rendimiento en castellano o en idiomas minoritarios no esta cuantificado.
- Limitaciones en contexto muy largo: aunque la arquitectura hibrida mitiga el coste de memoria, no se publican evaluaciones de recuperacion a 128K tokens.
- La licencia Apache 2.0 se aplica a esta conversion y al modelo base segun la model card, pero conviene revisar los terminos de uso de Gemma 4 en la documentacion de Google por si hubiera condiciones adicionales de atribucion o uso aceptable.
- el repositorio tiene 217 descargas y 0 likes, con un unico commit de publicacion reciente (2026-12-08); no es una cuantizacion ampliamente validada por la comunidad.
- El aviso del repositorio indica que el recuento de parametros no esta verificado, por lo que las cifras de tamano y VRAM deben tratarse como orientativas.
- La model card no documenta el proceso de cuantizacion (calibracion, granularidad, tratamiento de capas sensibles), lo que dificulta reproducir la receta.

## Enlaces

- [Hugging Face: Xylolabs/gemma-4-E2B-it-MLX-6bit](https://huggingface.co/Xylolabs/gemma-4-E2B-it-MLX-6bit)
- [Modelo base: google/gemma-4-E2B-it](https://huggingface.co/google/gemma-4-E2B-it)
- [Variante MLX 8-bit](https://huggingface.co/Xylolabs/gemma-4-E2B-it-MLX-8bit)
- [Variante MLX 4-bit](https://huggingface.co/Xylolabs/gemma-4-E2B-it-MLX-4bit)
- [Guia de ejecucion Model Zoo (Xylolabs)](https://modelzoo.xylolabs.com/m/gemma-4-e2b-it-mlx-6bit/)
- [ml-explore/mlx-lm](https://github.com/ml-explore/mlx-lm)
- [Coleccion Gemma 4 en Hugging Face](https://huggingface.co/collections/google/gemma-4)
- [GitHub google-gemma](https://github.com/google-gemma)
- [Blog de lanzamiento de Gemma 4](https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/)
- [Documentacion de Gemma](https://ai.google.dev/gemma/docs/core)
- [Informe tecnico, arXiv 2607.02770](https://arxiv.org/abs/2607.02770)
- [Pagina de Gemma en Google DeepMind](https://deepmind.google/models/gemma/)
- [Licencia Gemma 4 / Apache 2.0](https://ai.google.dev/gemma/docs/gemma_4_license)
- [BENCHMARKS.md del repositorio](https://huggingface.co/Xylolabs/gemma-4-E2B-it-MLX-6bit/blob/main/BENCHMARKS.md)
