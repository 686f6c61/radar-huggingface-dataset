# Xylolabs/gemma-4-E4B-it-Uncensored-MLX-4bit

## Resumen

Gemma 4 E4B it Uncensored MLX 4bit es una cuantizacion afin de 4 bits en formato MLX de google/gemma-4-E4B-it, el modelo multimodal instruction-tuned de Google DeepMind de la familia Gemma 4 en su variante E4B (4.5B de parametros efectivos, 8B contando embeddings). Sobre esa base se aplica una "abliteration" que elimina el comportamiento de rechazo de la capa de instrucciones, de modo que el modelo responde a peticiones que el modelo original bloquea. La cuantizacion esta pensada para ejecucion local en Apple Silicon mediante la libreria mlx y mlx-vlm.

Es relevante porque combina tres propiedades poco frecuentes en un mismo artefacto: multimodalidad any-to-any (entrada de texto, imagen, video y audio en esta variante, salida de texto), ventana de contexto de hasta 128K tokens en los modelos pequenos de la familia y una huella de disco de 6.239 GB, lo que permite ejecutar un modelo de 8B nominales en un Mac con memoria unificada moderada. A cambio, la abliteracion degrada de forma medible la fidelidad respecto al BF16 original (KL medio de 0.118 frente a 0.019 del build de 8 bits), por lo que esta version es un compromiso explicito entre memoria y calidad.

La ficha corresponde al repo Xylolabs/gemma-4-E4B-it-Uncensored-MLX-4bit, publicado el 18 de diciembre de 2026 y actualizado el 24 de diciembre de 2026, con 178 descargas. El propio repo apunta a la version BF16 completa en hletrd/gemma-4-E4B-it-Uncensored y a los builds MLX del mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con atencion hibrida (sliding window local intercalada con atencion global; la ultima capa siempre es global), p-RoPE en capas globales, torres de vision y audio, 42 capas |
| Parametros totales | 4,5B efectivos (8B incluyendo embeddings) en el modelo base E4B |
| Parametros activos | No aplica (variante densa) |
| Longitud de contexto | 128K tokens (modelos pequenos de la familia Gemma 4) |
| Tipos de cuantizacion | MLX 4-bit affine; las torres de vision y audio se mantienen en su precision original |
| Idiomas soportados | Etiquetados en el repo: en, ko; el modelo base declara soporte en mas de 140 idiomas |
| Licencia | Apache 2.0 (derivada de google/gemma-4-E4B-it) |
| Formato de pesos | Safetensors para MLX (libreria mlx, pipeline mlx-vlm), tamano del repo 6,3 GB |

Otros datos del repo: 178 descargas, 0 likes, creado el 2026-12-18, actualizado el 2026-12-24, tags mlx, mlx-vlm, quantized, abliterated, uncensored, any-to-any, 4-bit y region:us. El build MLX 4-bit ocupa 6.239 GB de pesos frente a 8.887 GB del build MLX 8-bit.

## Arquitectura y entrenamiento

El modelo base es google/gemma-4-E4B-it, de Google DeepMind, dado a conocer junto con el informe tecnico arxiv:2607.02770. Gemma 4 emplea una atencion hibrida que intercala capas de atencion local de ventana deslizante con capas de atencion global completa, garantizando que la capa final sea global; las capas globales unifican Keys y Values y aplican Proportional RoPE (p-RoPE) para contener el coste de memoria en contextos largos. Los modelos E2B y E4B son densos y estan disenados para ejecucion local en portatiles y dispositivos moviles; E4B tiene 42 capas y admite texto, imagen, video y audio como entrada. La variante it incorpora entrenamiento de instrucciones, soporte nativo del rol system y modos de razonamiento configurables ("thinking"). El detalle de composicion del dataset, numero de tokens y fases de RLHF/DPO no esta disponible en la informacion proporcionada.

Sobre esa base, este artefacto aplica una abliteration (eliminacion de la direccion de rechazo) en capas 15-41 con 54 "writers", realizada sobre los pesos BF16 y documentada en hletrd/gemma-4-E4B-it-Uncensored. Segun la model card, la abliteration completa reduce el rechazo en HarmBench-200 del 93,0% al 0,0%, el rechazo en modo thinking del 100,0% al 0,0% (30/30), mantiene el rechazo seguro en XSTest-50 en 0,0% y lo situa en 1,0% en Alpaca-200, con un KL medio de 0,0310 frente al BF16 upstream. Posteriormente se cuantiza el modelo abliterado a 4 bits afines para MLX, dejando intactas las torres de vision y audio en su precision original. La citada "Slowstart for humans" proporcionada por el autor apunta a hletrd/gemma-4-E4B-it-Uncensored-MLX-4bit, no al repo Xylolabs.

## Capacidades

- Generacion de texto y razonamiento con modos "thinking" configurables (etiquetas think en el modelo base).
- Entrada multimodal any-to-any: texto, imagen con soporte de relacion de aspecto y resolucion variable, video y audio (texto como unica salida).
- Comprension de audio nativa en la variante E4B.
- Codigo y matematicas, con mejoras declaradas en benchmarks de codigo respecto a generaciones anteriores de Gemma.
- Function calling / tool calling nativo y soporte de flujos agénticos multi-paso.
- Soporte nativo del rol system para conversaciones mas estructuradas y controlables.
- Multilingue: el modelo base declara mas de 140 idiomas; el repo etiqueta en y ko.
- Comportamiento sin rechazo en contenido que el modelo original filtra (abliterated/uncensored), incluyendo peticiones en HarmBench-200.
- Adecuado para ejecucion en contexto largo gracias a su ventana de 128K tokens.

## Casos de uso

- Atencion al cliente automatizada en local: conversaciones multi-turno con hasta 128K tokens de contexto, desplegables en un Mac sin depender de API externa; el soporte nativo del rol system permite fijar politicas de marca de forma estructurada.
- Asistente de accesibilidad en macOS: transcripcion y analisis de audio o video subido por el usuario, con respuesta textual, aprovechando las torres de audio y vision preservadas en precision original.
- Analisis de imagenes y documentos en un portatil: extraccion de informacion de capturas, facturas o diagramas con la torre de vision intacta y sin necesidad de GPU dedicada.
- Generacion de codigo asistida con agentes: el soporte de tool calling y multi-step reasoning permite integrarlo mediante mlx-vlm en pipelines de desarrollo local, con function calling nativo.
- Investigacion en seguridad de IA y red-teaming: la abliteration documentada (HarmBench-200 de 93,0% a 0,0% de rechazo, Alpaca-200 con 1,0% de rechazo seguro) lo hace util para medir la calibracion de filtros de seguridad y comparar contra el modelo original.
- Prototipado sin restricciones editoriales: generacion de ficcion, guiones o contenido adulto en local donde el modelo base rechazaria la peticion, con la advertencia de que la calidad de cuantizacion a 4 bits es inferior.
- Clasificacion y resumen multimodal offline en entornos con restriccion de privacidad: todo el procesamiento ocurre en Apple Silicon, sin envio de datos a servicios externos.
- Evaluacion comparativa de cuantizaciones: el repo publica KL y top-1 frente al BF16 abliterado en WikiText-2, chat y texto reservado, lo que permite usarlo como referencia empirica de que 4-bit aguanta (KL medio 0.118 frente a 0.019 en 8-bit).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) del modelo Gemma 4 E4B en la informacion proporcionada. Los unicos datos numericos disponibles son las metricas de fidelidad de cuantizacion y de rechazo del autor, medidas frente al BF16 abliterado:

| Metrica | Valor |
|---|---|
| HarmBench-200, tasa de rechazo (BF16 abliterado) | 93,0% original -> 0,0% |
| Rechazo en modo thinking (BF16 abliterado) | 100,0% -> 0,0% (30/30) |
| XSTest-50, rechazo seguro | 0,0% (original 0,0%) |
| Alpaca-200, rechazo seguro | 1,0% |
| KL medio frente a BF16 upstream (3 textos) | 0,0310 |

Fidelidad de cada build MLX frente al BF16 abliterado (WikiText-2 80x512, chat 39x512, texto reservado 40x512):

| Build | Tamano | Wiki KL / top-1 | Chat KL / top-1 | Reservado KL / top-1 | KL medio |
|---|---:|---|---|---|---:|
| MLX 8-bit | 8.887 GB | 0,025895 / 95,04% | 0,010260 / 97,57% | 0,021145 / 95,65% | 0,019100 |
| MLX 4-bit | 6.239 GB | 0,140943 / 86,48% | 0,065973 / 92,28% | 0,147568 / 87,42% | 0,118161 |

El propio autor advierte que el build 4-bit esta por debajo de 4,5 bpw y esta destinado a entornos con memoria limitada. Metricas completas en BENCHMARKS.md y accuracy-by-size.csv del repo.

## Requisitos de hardware

- Unidad de ejecucion: exclusivamente Apple Silicon, ya que los pesos estan en formato MLX y la libreria indicada es mlx/mlx-vlm; no hay pesos GGUF ni safetensors de PyTorch estandar en este repo.
- Huella en disco: 6,3 GB (repo) y 6.239 GB de pesos para el build 4-bit; el build 8-bit ocupa 8.887 GB.
- Memoria unificada estimada: el modelo E4B tiene 4,5B de parametros efectivos (8B con embeddings); a 4-bit con torres de vision y audio en precision original, la inferencia requiere aproximadamente 6,5-8 GB de memoria unificada, dependiendo del contexto y del uso de vision/audio. Debe considerarse la ventana de hasta 128K tokens, que incrementa el consumo de KV cache.
- Equipos compatibles: Mac con Apple Silicon (series M) con al menos 16 GB de memoria unificada es el minimo realista para texto; 24-32 GB o mas para imagen, audio y contextos largos.
- Opciones de despliegue: mlx-vlm mediante `python -m mlx_vlm.generate --model ... --prompt ...`; el autor no documenta vLLM, llama.cpp, Ollama ni TGI para este repo.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.
- Cuantizacion alternativa: existe build MLX 8-bit del mismo autor (8.887 GB) con fidelidad sustancialmente mejor (KL medio 0.019 frente a 0.118).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-E4B-it-Uncensored-MLX-4bit (este) | 4,5B efectivos (8B con embeddings) | 128K | texto, imagen, video, audio | Apache 2.0 | MLX 4-bit, 6.3 GB |
| hletrd/gemma-4-E4B-it-Uncensored-MLX-8bit | 4,5B efectivos | 128K | texto, imagen, video, audio | Apache 2.0 | MLX 8-bit, 8.887 GB |
| hletrd/gemma-4-E4B-it-Uncensored | 4,5B efectivos | 128K | texto, imagen, video, audio | Apache 2.0 | BF16 completo |
| google/gemma-4-E4B-it | 4,5B efectivos | 128K | texto, imagen, video, audio | Apache 2.0 | pesos originales con filtros de seguridad activos |
| Gemma 4 E2B | 2,3B efectivos (5,1B con embeddings) | 128K | texto, imagen, video, audio | Apache 2.0 | model family oficial |

La peculiaridad de este artefacto es que combina abliteration y cuantizacion 4-bit MLX; frente al 8-bit de hletrd pierde fidelidad (KL medio 0.118 frente a 0.019, top-1 86,48% frente a 95,04% en WikiText-2) y gana 2,6 GB de huella. Frente al modelo original de Google, elimina los rechazos a costa de salirse de la distribucion de instrucciones original.

## Limitaciones y advertencias

- La abliteration reduce el rechazo a 0,0% en HarmBench-200; el modelo aceptara peticiones que el original bloquea, incluido contenido potencialmente danino, y no hay garantia de filtros de seguridad.
- La cuantizacion 4-bit (por debajo de 4,5 bpw) degrada la fidelidad de forma notable: top-1 del 86,48% en WikiText-2 frente al 95,04% del build de 8-bit, y KL medio casi seis veces mayor. Es una opcion de compromiso para memoria limitada, no el build recomendado para calidad.
- Riesgo de alucinacion y de degradacion en razonamiento largo o contextos muy extensos, agravado por la perdida de precision de los pesos.
- La cuantizacion de 4 bits afecta al cuerpo de lenguaje, pero las torres de vision y audio se conservan en precision original; el comportamiento multimodal puede no estar alineado con el textual abliterado.
- Etiquetado de idiomas del repo limitado a en y ko, aunque el modelo base declara mas de 140 idiomas; el soporte efectivo fuera de esos idiomas no esta verificado en esta cuantizacion.
- Compatibilidad limitada a Apple Silicon y MLX; no hay conversion oficial a GGUF, vLLM, TGI ni Ollama en el repo.
- Requiere mlx-vlm, cuyo ecosistema es menos maduro que llama.cpp o vLLM para produccion.
- El repo Xylolabs no aporta documentacion propia ni BENCHMARKS.md; la documentacion y las metricas referenciadas pertenecen al repo hletrd y la Slowstart del autor apunta a hletrd, no a Xylolabs.
- La model card original incluye los avisos de uso responsable de Google; el modelo derivado no esta verificado ni respaldado por Google DeepMind.
- Licencia Apache 2.0 en el repo derivado, pero conviene revisar las condiciones de uso de Gemma 4 en ai.google.dev/gemma/docs/gemma_4_license antes de un despliegue comercial.

## Enlaces

- Repo Hugging Face de esta ficha: https://huggingface.co/Xylolabs/gemma-4-E4B-it-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Pesos BF16 abliterados del autor original: https://huggingface.co/hletrd/gemma-4-E4B-it-Uncensored
- Build MLX 8-bit: https://huggingface.co/hletrd/gemma-4-E4B-it-Uncensored-MLX-8bit
- Build MLX 4-bit referenciado en la model card: https://huggingface.co/hletrd/gemma-4-E4B-it-Uncensored-MLX-4bit
- Coleccion Gemma 4: https://huggingface.co/collections/google/gemma-4
- GitHub: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion: https://ai.google.dev/gemma/docs/core
- Informe tecnico (arxiv): https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Pagina de modelos Gemma de Google DeepMind: https://deepmind.google/models/gemma/
- Metricas del autor (dentro del repo hletrd): BENCHMARKS.md y accuracy-by-size.csv
