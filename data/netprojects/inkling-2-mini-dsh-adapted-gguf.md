# netprojects/Inkling-2-Mini-dsh-adapted-GGUF

## Resumen

Inkling-2-Mini-dsh-adapted-GGUF es una cuantizacion en formato GGUF del modelo multimodal Inkling 2 Mini, desarrollado originalmente por Thinking Machines Lab y adaptado por Harness Hub mediante una fusion (merge) de su adaptador DeepSeek Harness. El repositorio, publicado por el usuario netprojects, ofrece los pesos cuantizados Q3_K_M, Q4_K_M y Q5_K_M junto con un proyector de vision en BF16 sin modificar, lo que permite ejecutar el modelo en entornos de inferencia local basados en llama.cpp.

El modelo resuelve el problema de desplegar un modelo de vision y lenguaje de aproximadamente 26.000 millones de parametros en hardware de consumo o en infraestructura limitada, manteniendo el proyector visual en BF16 para preservar la calidad de la senal de imagen. La cuantizacion Q4_K_M es la variante principal documentada y ha superado una prueba de humo (smoke test) con una imagen.

Es relevante ahora porque combina tres piezas: la base multimodal de Inkling 2 Mini, la adaptacion DeepSeek Harness orientada a uso agente y un formato GGUF ampliamente soportado por herramientas locales. El autor advierte explicitamente de que el tool calling en GGUF y la decodificacion especulativa no se han probado, por lo que la ficha debe leerse como una evaluacion de disponibilidad y arquitectura, no como una certificacion de rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles de atencion no disponibles |
| Parametros totales | 26.070.385.152 (aprox. 26,07 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q3_K_M (13,72 GB), Q4_K_M, Q5_K_M (19,91 GB); proyector de vision en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (pesos principales) + mmproj BF16 para vision |
| Modelo base | harness-hub/Inkling-2-Mini-dsh-adapted (fusion del adaptador DeepSeek Harness) |
| Tamano del repositorio | 51,7 GB |
| Pipeline | image-text-to-text |
| Libreria | gguf |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de que se trata de un modelo multimodal de tipo image-text-to-text con aproximadamente 26.000 millones de parametros. El modelo base es una fusion del adaptador DeepSeek Harness sobre Inkling 2 Mini de Thinking Machines Lab, lo que implica que la adaptacion esta integrada en los pesos y no requiere cargar un adaptador separado. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

La innovacion tecnica documentada en esta publicacion es el proceso de cuantizacion: se parte de una fusion fijada (pinned) y sin cuantizar, y se generan variantes GGUF manteniendo el proyector multimodal en BF16 para no degradar la representacion visual. El autor menciona decodificacion especulativa como capacidad del modelo base, pero indica que no fue probada en esta build GGUF. Tampoco se certifica el tool calling en formato GGUF.

## Capacidades

- Generacion de texto conversacional en formato multimodal image-text-to-text.
- Comprension de imagenes mediante el proyector BF16, con soporte de preguntas y descripciones sobre la imagen.
- Capacidad de razonamiento y codigo inferida del modelo base, aunque no verificada en esta cuantizacion.
- Soporte de tool calling y function calling: no probado en GGUF segun el autor.
- Soporte de agentes y razonamiento multi-paso: no probado en esta build.
- Capacidades multilingues: no disponibles en la informacion.
- Modo thinking (etiquetas think): no confirmado en esta cuantizacion.
- Integracion con llama.cpp mediante `llama-mtmd-cli` con plantilla Jinja (`--jinja`).

## Casos de uso

- Descripcion y analisis de imagenes en local: usar `llama-mtmd-cli` con el modelo Q4_K_M y el proyector BF16 para generar descripciones o responder preguntas sobre capturas, diagramas o fotografias sin depender de la nube.
- Prototipado de asistentes multimodales en estaciones de trabajo: el formato GGUF permite iterar con llama.cpp u Ollama en equipos con GPU de consumo, validando flujos de vision antes de escalar a infraestructura mayor.
- Procesamiento por lotes de documentos escaneados: el modelo puede recibir imagenes de paginas y generar texto estructurado, aprovechando la ventana de contexto del modelo base (no documentada aqui) para encadenar varias paginas.
- Evaluacion de adaptaciones DeepSeek Harness: investigadores pueden comparar la variante fusionada frente al modelo original para medir el efecto del adaptador en tareas de vision y texto.
- Despliegue en entornos con requisitos de soberania de datos: al ser Apache 2.0 y ejecutarse en local, encaja en organizaciones que no pueden enviar imagenes a APIs externas.
- Base para experimentos de cuantizacion: las variantes Q3, Q4 y Q5 permiten estudiar el compromiso entre tamano, VRAM y calidad de salida visual en un mismo modelo.
- Integracion en pipelines de agentes (con cautela): el modelo base esta orientado a uso agente, aunque el tool calling en GGUF no esta verificado, por lo que requiere validacion propia antes de produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta una prueba de humo con una imagen para Q4_K_M y menciona que Q3_K_M y Q5_K_M tambien pasaron pruebas de vision, sin metricas cuantitativas.

## Requisitos de hardware

- VRAM estimada para Q4_K_M: el archivo de pesos ocupa aproximadamente entre 15 y 16 GB (no se indica el tamano exacto en la model card), mas el proyector BF16; se recomienda al menos 20-24 GB de VRAM para margen de contexto.
- VRAM estimada para Q3_K_M: 13,72 GB de pesos mas proyector; cabe en GPUs de 16-24 GB.
- VRAM estimada para Q5_K_M: 19,91 GB de pesos mas proyector; requiere 24 GB o mas.
- GPUs recomendadas: RTX 4090 (24 GB) para Q4_K_M y Q5_K_M; A100 40/80 GB o H100 para despliegues con contexto largo o lotes mayores.
- Cabe en GPU de consumo: si, en RTX 3090/4090 (24 GB) para Q3_K_M y Q4_K_M; Q5_K_M al limite.
- Opciones de despliegue: llama.cpp (`llama-mtmd-cli` con `--jinja`), y por formato GGUF es compatible con otros runners de llama.cpp; no se documenta soporte verificado en vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-dsh-adapted-GGUF (este) | ~26,07 B | no disponible | GGUF + mmproj BF16 | Apache 2.0 | Fusion DeepSeek Harness, vision, tool calling no verificado |
| Inkling 2 Mini (base, Thinking Machines Lab) | ~26 B (inferido) | no disponible | safetensors (presumible) | no disponible | Modelo original sin adaptador |
| Variantes LayerFit MLX del mismo autor | ~26 B | no disponible | MLX 2/2,5/3/4 bits | Apache 2.0 | Alternativa para Apple Silicon |

No se dispone de datos de benchmarks ni de otros modelos comparables en la informacion proporcionada para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- El tool calling en formato GGUF no fue probado; no debe asumirse que funciona en produccion sin validacion propia.
- La decodificacion especulativa y el cliente DeepSeek Harness no fueron probados en esta build.
- Solo se realizo una prueba de humo con una imagen; no hay evaluacion sistematica de calidad tras la cuantizacion.
- No se documentan sesgos conocidos, pero al no haber informacion sobre el dataset de entrenamiento no es posible evaluarlos.
- Riesgo de alucinacion inherente a modelos generativos, agravado por la falta de benchmarks que permitan calibrar la fiabilidad.
- Idiomas soportados no disponibles; no se garantiza un rendimiento adecuado en castellano.
- Longitud de contexto no disponible, lo que impide planificar cargas con documentos largos.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay evidencia de uso comunitario ni de validacion externa.
- Aunque la licencia es Apache 2.0, conviene revisar el archivo LICENSE del repositorio y la licencia del modelo base por si hubiera condiciones adicionales.
- El autor advierte que las pruebas de humo locales no constituyen una certificacion del cliente DeepSeek Harness.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/netprojects/Inkling-2-Mini-dsh-adapted-GGUF
- Modelo base: https://huggingface.co/harness-hub/Inkling-2-Mini-dsh-adapted
- Guia de ejecucion de Inkling: https://huggingface.co/spaces/netprojects/README/blob/main/guides/inkling-2-mini.md
- Comparativa de builds: https://huggingface.co/spaces/netprojects/README/blob/main/guides/inkling-2-mini.md#pick-a-build
- Variante LayerFit MLX 4-bit: https://huggingface.co/netprojects/Inkling-2-Mini-dsh-adapted-LayerFit-MLX-4bit
- Variante LayerFit MLX 3-bit: https://huggingface.co/netprojects/Inkling-2-Mini-dsh-adapted-LayerFit-MLX-3bit
- Variante LayerFit MLX 2.5-bit con vision 4-bit: https://huggingface.co/netprojects/Inkling-2-Mini-dsh-adapted-LayerFit-MLX-2.5bit
- Variante LayerFit MLX 2-bit solo texto: https://huggingface.co/netprojects/Inkling-2-Mini-dsh-adapted-LayerFit-MLX-2bit
