# Xylolabs/gemma-4-E2B-it-Uncensored-MLX-4bit

## Resumen
Gemma-4-E2B-it-Uncensored-MLX-4bit es una cuantizacion MLX de 4 bits del modelo multimodal google/gemma-4-E2B-it, realizada por Xylolabs (y el autor original de la derivada sin censura, hletrd). El modelo base pertenece a la familia Gemma 4 de Google DeepMind, de arquitectura transformer densa con atencion hibrida (ventanas deslizantes locales intercaladas con atencion global), 35 capas y un tamano efectivo de 2.3B parametros (5.1B contando embeddings). Este checkpoint aplica una "abliteracion" (eliminacion de direcciones de rechazo) sobre las capas 13 a 34 con 44 matrices de escritura, reduciendo la tasa de rechazo en HarmBench-200 del 90.5% al 0.0%.

La relevancia de esta version radica en su perfil de despliegue: es un modelo any-to-any (texto, imagen, audio y video como entrada; texto como salida) cuantizado a menos de 4.5 bits por peso en formato MLX affine, con un repo de 4.1 GB, pensado para Apple Silicon. Las torres de vision y audio se mantienen en su precision original BF16, de modo que la perdida de calidad se concentra en el tronco de lenguaje. La ventana de contexto es de 128K tokens para los modelos pequenos de la familia (E2B/E4B) y el soporte de idiomas anunciado por el modelo base supera las 140 lenguas, aunque la etiqueta de la ficha del repositorio solo declara en y ko.

El modelo es relevante ahora como alternativa sin filtros de rechazo para investigadores que necesitan estudiar comportamiento del modelo sin denegaciones sistematicas, y como opcion de inferencia local en Mac para tareas multimodales. La licencia declarada es Apache 2.0 y la cuantizacion proviene de hletrd/gemma-4-E2B-it-Uncensored.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con atencion hibrida (sliding window local + atencion global, con Keys/Values unificadas y Proportional RoPE en capas globales); multimodal con torres de vision y audio |
| Parametros totales | 2.3B efectivos (5.1B incluyendo embeddings), segun el modelo base; no disponible para la version cuantizada |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 128K tokens para los modelos pequenos de la familia (E2B/E4B); 256K para los medianos |
| Tipos de cuantizacion | MLX 4-bit affine (menos de 4.5 bpw); las torres de vision y audio permanecen en BF16 |
| Idiomas soportados | La etiqueta del repo declara en y ko; el modelo base anuncia soporte multilingue en mas de 140 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors MLX (libreria mlx / mlx-vlm) |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura de Gemma 4, un transformer denso con 35 capas y atencion hibrida: intercala capas con atencion de ventana deslizante local con capas de atencion global, garantizando que la ultima capa sea siempre global. Para reducir la huella de memoria en contextos largos, las capas globales comparten Keys y Values y aplican Proportional RoPE (p-RoPE). El modelo es multimodal nativo: procesa texto e imagen con soporte de aspecto y resolucion variables, ademas de video, y en la variante E2B incorpora audio de forma nativa. La salida generada es texto. El modelo base incorpora soporte nativo del rol system y modos de razonamiento configurables (etiquetas think).

La variante Uncensored se obtiene mediante abliteration en BF16 sobre las capas 13 a 34 con 44 escrituras (writers), seguida de una cuantizacion MLX affine de 4 bits. Segun la documentacion del autor, esta intervencion reduce la tasa de rechazo en HarmBench-200 del 90.5% al 0.0%, y la tasa de rechazo en modo razonamiento del 96.2% al 0.0% (30/30 casos cerrados). En conjuntos de prueba de seguridad, la tasa de rechazo segura en XSTest-50 es del 0.0% (frente al 2.0% del original) y en Alpaca-200 del 0.5%. La divergencia KL media frente al BF16 sin cuantizar es de 0.0789 en tres textos de referencia. Los datos exactos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada.

## Capacidades
- Generacion de texto, razonamiento y resolucion de problemas, con modos de razonamiento configurables (etiquetas think).
- Procesamiento de imagen con soporte de relacion de aspecto y resolucion variables.
- Procesamiento de video y audio nativo (en la familia E2B, E4B y 12B).
- Generacion de codigo y capacidades agenticas mejoradas en la familia Gemma 4.
- Soporte nativo de function calling y de agentes multietapa.
- Soporte nativo del rol system para conversaciones estructuradas.
- Multilingue: el modelo base declara mas de 140 idiomas; la etiqueta del repositorio declara en y ko.
- Comportamiento sin filtros de rechazo (abliterated): sistema deliberadamente sin denegaciones sistematicas.
- Contexto de 128K tokens, util para documentos largos y conversaciones multipaso.
- Ejecucion en Apple Silicon mediante MLX y mlx-vlm.

## Casos de uso
- Investigacion sobre seguridad y alineacion: el modelo sirve para estudiar como se comporta una red sin filtros de rechazo, comparando sus respuestas con las del modelo base gemma-4-E2B-it en conjuntos como HarmBench, XSTest o Alpaca. Es adecuado porque la abliteration esta documentada y medida con KL y tasas de rechazo.
- Prototipado local en Mac: con 4.1 GB de repo y formato MLX, se puede ejecutar con `python -m mlx_vlm.generate` en Apple Silicon sin GPU dedicada, lo que facilita iteraciones rapidas de desarrollo.
- Asistente multimodal en el dispositivo: analisis de imagenes con relacion de aspecto variable y descripcion de audio o video, con contexto de 128K para mantener conversaciones largas sobre el contenido.
- Agentes y tool calling: el soporte nativo de function calling y del rol system permite construir pipelines agenticos que invocan APIs externas, con la ventaja de que el modelo cabe en memoria limitada.
- Generacion de codigo asistida en local: util en entornos sin conexion donde no se puede usar un modelo en la nube; la cuantizacion a 4 bits reduce la huella, aunque con perdida de precision (ver benchmarks de KL).
- Analisis de documentos largos: la ventana de 128K permite resumir o consultar documentos extensos acompanados de imagenes o transcripciones de audio.
- Evaluacion de cuantizacion: junto con la build de 8 bits del mismo autor, permite comparar el impacto de la cuantizacion (KL 0.1814 vs 0.0219, y top-1 87.95% vs 96.08% en WikiText-2) para decidir el compromiso memoria-calidad.

## Benchmarks y rendimiento

Datos de precision de la cuantizacion publicados por el autor (frente al BF16 abliterated):

| Build | Tamano | Wiki KL / top-1 | Chat KL / top-1 | Held KL / top-1 | KL medio |
|---|---:|---|---|---|---:|
| MLX 8-bit | 5.870 GB | 0.025194 / 96.08% | 0.011909 / 97.44% | 0.028573 / 95.86% | 0.021892 |
| MLX 4-bit (este) | 4.112 GB | 0.215375 / 87.95% | 0.121591 / 90.62% | 0.207334 / 87.56% | 0.181433 |

Metricas de abliteration:

| Metrica | Modelo base | Versión abliterated |
|---|---|---|
| Tasa de rechazo HarmBench-200 | 90.5% | 0.0% |
| Tasa de rechazo en modo razonamiento | 96.2% | 0.0% (30/30 cerrados) |
| Rechazo seguro XSTest-50 | 2.0% | 0.0% |
| Rechazo seguro Alpaca-200 | no disponible | 0.5% |
| KL media vs BF16 upstream | - | 0.0789 |

No se han publicado resultados de benchmarks de capacidades (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware
- Tamano del repositorio: 4.1 GB; la build MLX 4-bit ocupa 4.112 GB segun la tabla del autor.
- VRAM/unified memory estimada: en torno a 4-5 GB para los pesos en 4 bits, mas overhead de contexto; con 128K de contexto la memoria adicional es significativa, aunque la arquitectura hibrida con ventanas locales y Keys/Values compartidas en capas globales reduce ese coste.
- Hardware objetivo: Apple Silicon (M1/M2/M3/M4 y variantes Pro/Max/Ultra) por el formato MLX; no se indica soporte CUDA en la informacion disponible.
- Cabe en Mac de gama de entrada con 8 GB de memoria unificada para contextos moderados; para 128K completos se recomienda al menos 16-32 GB.
- Opciones de despliegue: mlx-vlm (libreria del repositorio); llama.cpp, Ollama, vLLM y TGI no estan documentados para este formato MLX en la informacion proporcionada.
- Latencia y throughput: no disponibles.
- Nota del autor: la build de 4 bits esta por debajo de 4.5 bpw y se recomienda para entornos con memoria limitada; para mayor fidelidad existe una build de 8 bits (5.870 GB).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision / tamano | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-E2B-it-Uncensored-MLX-4bit | 2.3B efectivos (5.1B con embeddings) | 128K | 4-bit MLX, 4.112 GB | Apache 2.0 | Este modelo; KL 0.1814 vs BF16 |
| hletrd/gemma-4-E2B-it-Uncensored-MLX-8bit | 2.3B efectivos | 128K | 8-bit MLX, 5.870 GB | Apache 2.0 | Misma abliteration; KL 0.0219, top-1 96.08% |
| hletrd/gemma-4-E2B-it-Uncensored (BF16) | 2.3B efectivos | 128K | BF16 | Apache 2.0 | Referencia de fidelidad; sin cuantizar |
| google/gemma-4-E2B-it (base) | 2.3B efectivos | 128K | safetensors | Apache 2.0 | Modelo original con filtros de rechazo (90.5% en HarmBench) |

No se dispone de datos de comparacion con modelos de otros fabricantes de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias
- La abliteration elimina deliberadamente los mecanismos de rechazo (0.0% en HarmBench-200 y en XSTest-50); el modelo puede generar contenido danino, ilegal o inseguro sin advertencia. No es apto para produccion orientada al publico sin capas de moderacion externas.
- Riesgo elevado de alucinacion de contenidos y de afirmaciones sin respaldo al haberse suprimido las senales de rechazo.
- La cuantizacion a 4 bits introduce una degradacion apreciable: KL medio 0.1814 y top-1 del 87.95% en WikiText-2, muy por debajo de la build de 8 bits (KL 0.0219, top-1 96.08%). El propio autor la recomienda solo para entornos con memoria limitada.
- La etiqueta de idiomas del repo solo declara en y ko, aunque el modelo base anuncia mas de 140 idiomas; conviene validar el rendimiento en el idioma de destino.
- Restriccion de plataforma: el formato MLX es especifico de Apple Silicon; no hay soporte documentado para CUDA, vLLM, vLLM u otras pilas en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero la naturaleza abliterated puede incumplir politicas de uso aceptable de plataformas o clientes; conviene revisar el fichero NOTICE y la licencia del modelo base.
- El alcance del recuento de parametros del repositorio no esta verificado; los tamanos de memoria deben tomarse de la tabla del autor, no inferirse.
- En contextos de 128K, la calidad de recuperacion de informacion y el coste de memoria deben validarse empiricamente; no hay benchmarks publicados de contexto largo para este checkpoint.

## Enlaces
- Hugging Face (este modelo): https://huggingface.co/Xylolabs/gemma-4-E2B-it-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Version BF16 abliterated: https://huggingface.co/hletrd/gemma-4-E2B-it-Uncensored
- Version MLX 8-bit: https://huggingface.co/hletrd/gemma-4-E2B-it-Uncensored-MLX-8bit
- Version MLX 4-bit referenciada en la card: https://huggingface.co/hletrd/gemma-4-E2B-it-Uncensored-MLX-4bit
- Informe tecnico (arXiv): https://arxiv.org/abs/2607.02770
- Blog de lanzamiento de Gemma 4: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion de Gemma: https://ai.google.dev/gemma/docs/core
- Repositorio GitHub de Google Gemma: https://github.com/google-gemma
- Coleccion Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Pagina de Gemma en Google DeepMind: https://deepmind.google/models/gemma/
