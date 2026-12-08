# Xylolabs/gemma-4-E2B-it-MLX-6bit

## Resumen

Gemma 4 E2B es un modelo multimodal de Google DeepMind perteneciente a la familia Gemma 4, publicada en 2026. La variante E2B esta disenada para ejecucion en dispositivos, con 2.300 millones de parametros efectivos (5.100 millones incluyendo embeddings). Procesa texto, imagen, video y audio como entrada, y genera texto como salida, con soporte para mas de 140 idiomas y una ventana de contexto de 128.000 tokens.

Esta ficha describe la version cuantizada a 6 bits en formato MLX publicada por Xylolabs bajo el identificador `Xylolabs/gemma-4-E2B-it-MLX-6bit`. Se trata de una conversion de los pesos originales de `google/gemma-4-E2B-it` a MLX con cuantizacion de 6 bits, pensada para inferencia eficiente en Apple Silicon. El repositorio ocupa 3,89 GB y contiene 4.628.569.379 parametros almacenados en safetensors.

La relevancia de esta publicacion radica en que permite ejecutar un modelo multimodal de Google DeepMind con capacidades de razonamiento configurable, function calling y comprension de audio e imagen en hardware de consumo Apple, con una degradacion de calidad medida y documentada frente a la referencia BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con atencion local de ventana deslizante intercalada con atencion global; capa final siempre global; Keys y Values unificadas en capas globales; Proportional RoPE (p-RoPE) |
| Parametros totales | 2.300 millones efectivos (5.100 millones con embeddings); 4.628.569.379 parametros almacenados en safetensors |
| Parametros activos | No aplica (variante densa, no MoE) |
| Longitud de contexto | 128.000 tokens (modelos pequenos de la familia Gemma 4) |
| Tipos de cuantizacion | 6 bits (esta version); el autor publica tambien variantes de 4 y 8 bits |
| Idiomas soportados | Mas de 140 idiomas (segun la model card de Gemma 4); no se detalla lista completa |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en formato MLX (libreria `mlx`) |

## Arquitectura y entrenamiento

Gemma 4 E2B emplea una arquitectura transformer hibrida que intercala capas de atencion local con ventana deslizante y capas de atencion global, garantizando que la capa final sea siempre global. Para reducir el consumo de memoria en contextos largos, las capas globales unifican Keys y Values y aplican Proportional RoPE (p-RoPE). El modelo es denso (no MoE) y esta optimizado para ejecucion en dispositivos, con 2.300 millones de parametros efectivos.

La familia Gemma 4 se distribuye en variantes preentrenadas y ajustadas por instrucciones, con modos de razonamiento configurables y soporte nativo del rol `system` en las conversaciones. La model card original menciona un informe tecnico (arXiv:2607.02770) para los detalles de entrenamiento, pero esta ficha no dispone de datos sobre numero de tokens, composicion del dataset ni uso de RLHF o DPO. La version aqui descrita es una conversion cuantizada a 6 bits realizada por Xylolabs mediante su herramienta `tensix-bfp-gptq`, que preserva la estructura del modelo base.

## Capacidades

- Generacion de texto, razonamiento y codigo, con modos de pensamiento configurables.
- Entrada multimodal: texto, imagen con soporte de relacion de aspecto y resolucion variable, video, y audio nativo en las variantes E2B, E4B y 12B.
- Soporte nativo de function calling y tool calling, orientado a flujos agenticos y razonamiento multi-paso.
- Capacidades multilingues en mas de 140 idiomas.
- Soporte nativo del rol `system` para conversaciones estructuradas y controlables.
- Modo de razonamiento configurable (thinking mode) mediante etiquetas think.
- Salida exclusivamente de texto (la entrada puede ser texto, imagen, video o audio).

## Casos de uso

- Asistentes locales en Mac: el modelo puede ejecutarse en Apple Silicon gracias al formato MLX de 6 bits (3,89 GB), ofreciendo conversaciones multimodales sin conexion a la nube.
- Analisis de imagenes y documentos: al aceptar imagen con resolucion y relacion de aspecto variables, sirve para extraer informacion de capturas, diagramas o documentos escaneados en aplicaciones de escritorio.
- Transcripcion y comprension de audio: la variante E2B soporta audio de forma nativa, lo que permite construir asistentes de voz o resumen de reuniones en local.
- Agentes automatizados con function calling: su soporte nativo de tool calling y razonamiento multi-paso lo hace adecuado para orquestar herramientas y APIs en pipelines de automatizacion.
- Generacion de codigo asistida: con contexto de 128.000 tokens puede manejar repositorios y archivos extensos para autocompletado, revision o generacion de tests.
- Procesamiento de video: la entrada de video permite tareas de descripcion, resumen o busqueda de eventos en clips, util en herramientas de analisis de medios.
- Atencion al cliente multilingue: los mas de 140 idiomas y el contexto largo permiten conversaciones multi-turno con historial extenso en entornos de soporte.

## Benchmarks y rendimiento

La model card de la version cuantizada incluye metricas de fidelidad frente a la referencia BF16 en GPU completa (control de auto-KL de 0,000000):

| Metrica | MLX 6-bit (3,89 GB) | MLX 8-bit (4,92 GB) | MLX 4-bit (3,16 GB) |
|---|---:|---:|---:|
| WikiText-2 KL | 0,015259 | 0,011198 | 0,074310 |
| WikiText-2 top-1 | 95,86% | 96,35% | 89,26% |
| Chat KL | 0,013337 | 0,007131 | 0,062272 |
| Chat top-1 | 96,27% | 97,20% | 91,67% |
| Held-out KL | 0,014224 | 0,008520 | 0,071292 |
| Held-out top-1 | 95,51% | 96,82% | 89,96% |
| Answer check | 6/7 | no disponible | no disponible |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) para esta version cuantizada.

## Requisitos de hardware

- VRAM/espacio en disco: el repositorio ocupa 3,89 GB; la inferencia en MLX requiere memoria unificada suficiente para cargar los pesos mas el contexto (los 128.000 tokens de contexto incrementan el uso de memoria).
- GPU recomendadas: hardware Apple Silicon (serie M) con memoria unificada; el formato MLX no esta pensado para GPUs NVIDIA.
- Cabe en consumer hardware: si, en equipos Apple Silicon con al menos 8-16 GB de memoria unificada, dependiendo de la longitud de contexto.
- Opciones de despliegue: runtime MLX (libreria `mlx`); no aplica vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato |
|---|---|---:|---|---|---|
| Xylolabs/gemma-4-E2B-it-MLX-6bit | 2,3B efectivos (4,63B almacenados) | 128K | 6 bits | Apache 2.0 | MLX safetensors |
| Xylolabs/gemma-4-E2B-it-MLX-8bit | 2,3B efectivos (4,63B almacenados) | 128K | 8 bits | Apache 2.0 | MLX safetensors |
| Xylolabs/gemma-4-E2B-it-MLX-4bit | 2,3B efectivos (4,63B almacenados) | 128K | 4 bits | Apache 2.0 | MLX safetensors |
| google/gemma-4-E2B-it | 2,3B efectivos (5,1B con embeddings) | 128K | BF16 | Apache 2.0 | safetensors |

La comparativa con modelos de otros fabricantes de tamano similar no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 6 bits introduce una degradacion medible frente a BF16 (KL de 0,015 en WikiText-2 y top-1 del 95,86%), inferior a la variante de 8 bits pero notablemente mejor que la de 4 bits.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan tasas especificas.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- El modelo esta limitado al ecosistema MLX y Apple Silicon; no es directamente desplegable en GPUs NVIDIA ni en runtimes como vLLM o llama.cpp.
- La ventana de 128.000 tokens es menor que la de los modelos medianos de la familia (256K).
- Aunque la licencia es Apache 2.0, conviene revisar los terminos de uso de Gemma 4 de Google para produccion.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que su validacion por la comunidad es practicamente nula.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E2B-it-MLX-6bit
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Variante 8 bits: https://huggingface.co/Xylolabs/gemma-4-E2B-it-MLX-8bit
- Variante 4 bits: https://huggingface.co/Xylolabs/gemma-4-E2B-it-MLX-4bit
- Coleccion Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion: https://ai.google.dev/gemma/docs/core
- Informe tecnico (arXiv): https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Herramienta de cuantizacion Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
