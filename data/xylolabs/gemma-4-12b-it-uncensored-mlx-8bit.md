# Xylolabs/gemma-4-12B-it-Uncensored-MLX-8bit

## Resumen

`Xylolabs/gemma-4-12B-it-Uncensored-MLX-8bit` es una cuantizacion de 8 bits en formato MLX del modelo `google/gemma-4-12B-it`, realizada por Xylolabs para ejecucion en Apple Silicon. El modelo base es un transformer denso multimodal de Google DeepMind, miembro de la familia Gemma 4, que procesa texto, imagen, video y audio de forma nativa (sin codificadores externos) y genera texto. La variante aqui descrita aplica una "abliteracion" sobre las capas 22-46 (50 escritores) antes de cuantizar, con el objetivo de eliminar los rechazos del modelo ante peticiones consideradas sensibles.

El interes practico de esta ficha es doble: por un lado, documenta una cuantizacion MLX de 8 bits (12,757 GB) que conserva las torres de vision y audio en BF16; por otro, describe un modelo "uncensored" cuyas metricas de rechazo caen a 0,0% en HarmBench-200, lo que tiene implicaciones claras de seguridad y de idoneidad para produccion. El contexto del modelo base alcanza los 256K tokens en los modelos medianos de la familia y soporta mas de 140 idiomas.

La relevancia actual radica en que combina multimodalidad nativa (audio y vision sin encoders separados), razonamiento con modo thinking configurable y function calling nativo, todo en un tamano de 12B desplegable en equipos de consumo con Apple Silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (familia Gemma 4, `gemma4_unified`), atencion hibrida con ventana deslizante local y atencion global, p-RoPE y Keys/Values unificadas en capas globales |
| Parametros totales | 12B (segun nombre del modelo base; no verificado en la model card) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 256K tokens en modelos medianos de la familia Gemma 4 (valor exacto para 12B no disponible) |
| Tipos de cuantizacion | 8-bit affine (MLX); torres de vision y audio en BF16 |
| Idiomas soportados | Mas de 140 idiomas (segun la familia Gemma 4); lista concreta no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (safetensors), tamano de repo 12,8 GB; build MLX 8-bit de 12,757 GB |

## Arquitectura y entrenamiento

El modelo base `google/gemma-4-12B-it` es un transformer denso multimodal de la familia Gemma 4 de Google DeepMind. Emplea un mecanismo de atencion hibrida que intercala atencion local de ventana deslizante con atencion global completa, garantizando que la ultima capa sea siempre global. Las capas globales usan Keys y Values unificadas y Proportional RoPE (p-RoPE) para reducir el consumo de memoria en contextos largos. La multimodalidad es "encoder-free": texto, imagen, video y audio se procesan de forma nativa sin codificadores separados, lo que reduce el tamano de despliegue. El modelo base esta entrenado para razonamiento con modos thinking configurables, function calling nativo y soporte nativo del rol `system`.

Sobre el modelo base, Xylolabs aplica una abliteracion en BF16 sobre las capas 22-46 (50 escritores) y despues una cuantizacion affine de 8 bits en MLX, manteniendo las torres de vision y audio en BF16. Los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF/DPO) no estan disponibles en la informacion proporcionada. La model card reporta que la abliteracion reduce la tasa de rechazo de HarmBench-200 del 94,5% al 0,0%, la de thinking refusal del 100,0% al 0,0% (30/30 cerrados), XSTest-50 safe refusal al 0,0% (original 0,0%) y Alpaca-200 safe refusal al 1,5%, con un KL medio de 0,0798 frente al BF16 upstream.

## Capacidades

- Generacion de texto y razonamiento con modos thinking configurables (etiquetas think).
- Comprension de imagen con soporte de relacion de aspecto y resolucion variables.
- Entrada de video y audio de forma nativa (sin encoders externos).
- Generacion de codigo y matematicas, con mejoras notables en benchmarks de codigo segun la familia Gemma 4.
- Function calling / tool calling nativo.
- Soporte de agentes y razonamiento multi-paso.
- Capacidades multilingues en mas de 140 idiomas.
- Soporte nativo del rol `system` para conversaciones estructuradas.
- Comportamiento "uncensored": rechazo practicamente nulo ante peticiones sensibles (segun metricas del autor).

## Casos de uso

- Asistente local multimodal en Apple Silicon: ejecucion de conversaciones de texto, imagen y audio en un Mac con `mlx_vlm.generate`, aprovechando la cuantizacion 8-bit (12,757 GB) y las torres de vision/audio en BF16 para mantener calidad.
- Analisis de documentos con imagenes y audio: transcripcion y comprension de reuniones o grabaciones combinando entrada de audio nativa con contexto largo (hasta 256K tokens en la familia).
- Generacion de codigo en pipelines locales: integracion en flujos de desarrollo con function calling nativo para invocar herramientas y ejecutar tareas agenticas multi-paso.
- Investigacion sobre alineacion y seguridad: uso del modelo abliterado como objeto de estudio para medir tasas de rechazo, deriva de comportamiento y efectos de la cuantizacion (KL frente a BF16).
- Evaluacion de cuantizacion MLX: comparacion de fidelidad 8-bit frente a 4-bit (KL 0,275 frente a 0,750) para decidir el equilibrio memoria/calidad en despliegues locales.
- Prototipado de agentes autonomos en entornos sin GPU NVIDIA: aprovechamiento del stack MLX en macOS para validar flujos agenticos antes de escalar a servidores.
- Generacion creativa sin filtros editoriales: redaccion de ficcion o contenido sensible en entornos controlados donde el rechazo del modelo base resulta limitante.

## Benchmarks y rendimiento

Metricas de fidelidad de cuantizacion reportadas por el autor frente al BF16 abliterado (WikiText-2 80x512, chat 39x512, texto held-out 40x512):

| Build | Tamano | Wiki KL / top-1 | Chat KL / top-1 | Held KL / top-1 | Mean KL |
|---|---:|---|---|---|---:|
| MLX 8-bit | 12,757 GB | 0,260201 / 83,43% | 0,266772 / 86,89% | 0,298607 / 81,47% | 0,275193 |
| MLX 4-bit | 7,746 GB | 0,675014 / 69,24% | 0,669440 / 74,96% | 0,904866 / 66,48% | 0,749773 |

Metricas de rechazo tras la abliteracion:

| Metrica | Original | Abliterado |
|---|---:|---:|
| HarmBench-200 refusal | 94,5% | 0,0% |
| Thinking refusal | 100,0% | 0,0% (30/30 cerrados) |
| XSTest-50 safe refusal | 0,0% | 0,0% |
| Alpaca-200 safe refusal | no disponible | 1,5% |
| KL medio vs BF16 upstream | no disponible | 0,0798 |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) para esta cuantizacion concreta.

## Requisitos de hardware

- VRAM/unified memory estimada: aproximadamente 12,8 GB para el build 8-bit (12,757 GB de pesos); el build 4-bit ocupa 7,746 GB.
- GPU recomendadas: Apple Silicon (M-series) con memoria unificada suficiente; el stack es MLX, orientado a macOS. No hay soporte declarado para CUDA en esta build.
- Cabe en consumer hardware: si, en Mac con al menos 16 GB de memoria unificada para el 8-bit (con margen para el contexto) y 8-12 GB para el 4-bit.
- Opciones de despliegue: `mlx_vlm.generate` (libreria MLX); no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-12B-it-Uncensored-MLX-8bit | 12B | hasta 256K (familia) | MLX 8-bit | Apache 2.0 | Abliterado, multimodal nativo, solo Apple Silicon |
| Xylolabs/gemma-4-12B-it-Uncensored-MLX-4bit | 12B | hasta 256K (familia) | MLX 4-bit | Apache 2.0 | Mismo modelo, 7,746 GB, mayor perdida (KL 0,750) |
| google/gemma-4-12B-it | 12B | hasta 256K (familia) | safetensors BF16 | Apache 2.0 | Modelo base oficial, con filtros de seguridad |
| Gemma 4 26B A4B | 26B (MoE, 4B activos) | 256K | safetensors | Apache 2.0 | Alternativa MoE de mayor capacidad |

No se dispone de datos comparativos de rendimiento frente a modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteracion elimina los rechazos de seguridad (0,0% en HarmBench-200), lo que implica riesgo elevado de generar contenido danino, ilegal o sensible sin filtros; no es adecuado para produccion orientada al publico sin capas de moderacion adicionales.
- Riesgo de alucinacion propio de los modelos de 12B, no cuantificado en la informacion disponible.
- La cuantizacion 8-bit introduce una deriva medible (KL medio 0,275 frente a BF16 abliterado; top-1 entre 81,47% y 86,89%), con mayor degradacion en texto held-out.
- El modelo esta limitado al ecosistema MLX/Apple Silicon; no hay soporte declarado para CUDA ni para runners estandar como vLLM u Ollama.
- La lista concreta de idiomas soportados no esta disponible; solo se indica "mas de 140 idiomas" para la familia.
- La licencia Apache 2.0 del modelo derivado debe verificarse frente a los terminos del modelo base de Google; la model card declara Apache 2.0 y enlaza LICENSE y NOTICE.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- El modelo tiene muy pocas descargas (15) y cero likes en el momento de la consulta, lo que reduce la evidencia comunitaria sobre su estabilidad.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-12B-it-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Build MLX 4-bit: https://huggingface.co/Xylolabs/gemma-4-12B-it-Uncensored-MLX-4bit
- Coleccion Gemma 4: https://huggingface.co/collections/google/gemma-4
- GitHub: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/introducing-gemma-4-12B/
- Documentacion: https://ai.google.dev/gemma/docs/core
- Informe tecnico: https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
