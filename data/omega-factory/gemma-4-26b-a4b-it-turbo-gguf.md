# Omega-Factory/Gemma-4-26B-A4B-it-Turbo-GGUF

## Resumen

Gemma-4-26B-A4B-it-Turbo-GGUF es una distribucion cuantizada y comprimida del modelo multimodal google/gemma-4-26B-A4B-it-qat-q4_0-unquantized, publicada por Omega-Factory. El modelo base es un transformer de tipo Mixture of Experts (MoE) de Google orientado a instrucciones, con capacidad de procesar texto e imagenes (pipeline image-text-to-text). Esta build no anade capacidades nuevas: su objetivo es reducir el peso en disco de 50,51 GB a 15,08 GB (un 70,1 por ciento menos) manteniendo el comportamiento del modelo original dentro del error de medida.

La build aplica dos transformaciones sobre el modelo base: primero una poda de expertos enrutados (de 128 a 112, con top-8) y despues una cuantizacion GGUF en tres variantes (Q8_0, Q4_K_M e IQ3_XXS), ademas de un proyector multimodal separado en BF16. La arquitectura declarada consta de 30 capas, 22.377.041.726 parametros en los metadatos del Hub y una longitud de contexto de 262.144 tokens.

Es relevante ahora porque permite ejecutar un MoE multimodal de escala 26B en hardware de una sola GPU con llama.cpp, incluyendo un conjunto de pesos de 15 GB que cabe en GPUs de consumo con suficiente VRAM. La model card incluye verificacion SHA-256 por fichero y evaluaciones pareadas contra el modelo base BF16 con intervalos de confianza y recuento de flips McNemar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), 30 capas, 128 expertos enrutados podados a 112, top-8 |
| Parametros totales | 22.377.041.726 (metadatos Hub); 22.949.833.552 segun repo_description |
| Parametros activos | no disponible (top-8 de 112 expertos enrutados; no se publica el recuento exacto de parametros activos) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Q8_0, Q4_K_M, IQ3_XXS (mas mmproj BF16 para vision) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 (con license_link a la licencia de Gemma 4 de Google) |
| Formato de pesos | GGUF (llama.cpp), proyector multimodal GGUF BF16 |
| Tamano en disco | 50,51 GB (BF16) -> 23,82 GB (Q8_0) / 15,08 GB (Q4_K_M) / 11,44 GB (IQ3_XXS) |
| Modalidades | Texto + imagen (image-text-to-text) |
| Libreria | gguf / llama.cpp |
| Modelo base | google/gemma-4-26B-A4B-it-qat-q4_0-unquantized (rev f1e06dc52098) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de Google con 30 capas y 128 expertos enrutados, de los que se activan los 8 principales por token (top-8). Esta build concreta aplica una poda de expertos que reduce el numero de 128 a 112, seguida de cuantizacion GGUF. El autor indica que el campo base_model_relation del Hub no admite el valor "pruned", por lo que se etiqueta como "quantized" y la derivacion completa se documenta en la model card. El modelo base procede de un proceso QAT (quantization-aware training) con cuantizacion q4_0, segun el nombre del repositorio de origen.

No se detallan en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base. La build incluye un proyector multimodal independiente en BF16 (Gemma-4-26B-A4B-it-Turbo-GGUF-mmproj-BF16.gguf) para el procesamiento de imagenes. Cada fichero esta vinculado a un hash SHA-256 y acompanado de evaluaciones pareadas contra el modelo base BF16.

## Capacidades

- Generacion de texto conversacional en ingles, con ajuste a instrucciones (sufijo -it).
- Procesamiento de imagenes y texto combinados (image-text-to-text) mediante el proyector mmproj incluido.
- Razonamiento matematico y resolucion de problemas tipo GSM8K y MATH-500, segun los benchmarks publicados.
- Razonamiento de sentido comun y preguntas de opcion multiple (ARC-MC).
- Ejecucion local mediante llama.cpp, llama-server y Ollama, con soporte de offload completo a GPU (-ngl 99) y Flash Attention.
- Compatibilidad declarada con endpoints (tag endpoints_compatible).
- Capacidad multimodal en un unico fichero GGUF mas proyector separado, apta para llama-mtmd-cli.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes multi-paso, audio ni modo thinking explicito.

## Casos de uso

- Asistente conversacional local en ingles: el modelo puede mantener dialogos multi-turno con contexto de hasta 262.144 tokens, adecuado para sesiones largas o documentos extensos en una sola GPU.
- Descripcion y analisis de imagenes en local: usando llama-mtmd-cli con el proyector mmproj BF16, se pueden procesar capturas, diagramas o fotografias y generar descripciones o respuestas sobre ellas sin enviar datos a la nube.
- Razonamiento matematico asistido: con los resultados de GSM8K (93 por ciento en Q4_K_M) y MATH-500 (44 por ciento), es util para tutoria o verificacion de problemas de nivel escolar y preuniversitario.
- Despliegue en estaciones de trabajo con una sola GPU: la variante Q4_K_M de 15,08 GB permite servir el modelo con llama-server en GPUs de consumo de gama alta, reduciendo coste frente a servir el BF16 de 50,51 GB.
- Prototipado de pipelines multimodales: al ser compatible con endpoints y con llama.cpp, encaja en entornos de experimentacion donde se necesita texto e imagen en un mismo modelo sin infraestructura dedicada.
- Evaluacion de impacto de cuantizacion: los ficheros con SHA-256 y las tablas McNemar permiten reproducir comparativas BF16 frente a cuantizado en tareas concretas antes de fijar una variante en produccion.
- Analisis de documentos con imagenes embebidas: la ventana de 262.144 tokens y la entrada multimodal permiten procesar informes con figuras y tablas en una sola pasada.

## Benchmarks y rendimiento

Resultados publicados en la model card (evaluacion pareada de 200 preguntas por tarea):

| Variante | ARC-MC | GSM8K | MATH-500 | Tamano en disco | Compresion |
|---|---:|---:|---:|---:|---:|
| Base-BF16 | 98,00% | 94,00% | 41,50% | 50,51 GB | 1,00x |
| Q8_0 | 98,00% (+0,00 pp) | 95,00% (+1,00 pp) | 45,50% (+4,00 pp) | 23,82 GB | 2,12x |
| Q4_K_M (recomendada) | 97,00% (-1,00 pp) | 93,00% (-1,00 pp) | 44,00% (+2,50 pp) | 15,08 GB | 3,35x |
| IQ3_XXS | 95,50% (-2,50 pp) | 90,00% (-4,00 pp) | 41,00% (-0,50 pp) | 11,44 GB | 4,42x |

Detalle de flips McNemar para Q4_K_M:

| Categoria | Correctas quant | Correctas base | Total | Broke | Fixed | Delta neto |
|---|---:|---:|---:|---:|---:|---:|
| arc_challenge | 194 | 196 | 200 | 3 | 1 | -1,00 pp |
| gsm8k | 186 | 188 | 200 | 6 | 4 | -1,00 pp |
| math500 | 88 | 83 | 200 | 5 | 10 | +2,50 pp |

El autor advierte que los intervalos de confianza al 95 por ciento cruzan cero en varias comparaciones, por lo que las diferencias no son estadisticamente separables del BF16 con 200 items. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el autor indica que el tamano del artefacto es uso de disco, no VRAM medida; el consumo real depende de arquitectura, backend, batch y longitud de contexto. Como referencia, Q4_K_M ocupa 15,08 GB en disco y el KV cache para 262.144 tokens anadira una cantidad significativa de memoria.
- GPU recomendadas: la model card menciona que el host evaluado es una NVIDIA H200; el offload completo (-ngl 99) es la configuracion sugerida.
- GPU de consumo: Q4_K_M (15,08 GB) e IQ3_XXS (11,44 GB) pueden caber en GPUs de consumo de gama alta con VRAM suficiente, siempre que se ajuste el contexto para el KV cache.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), llama-mtmd-cli para multimodal, Ollama (ollama run hf.co/...) y descarga via huggingface-cli.
- Parametros de muestreo recomendados: temperature 0,0 y seed 42 para evaluacion determinista; temperature 0,6-0,7 con min_p 0,01 para chat interactivo; -ngl 99 -fa on para offload completo con Flash Attention.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Formato |
|---|---|---|---|---|---|
| Gemma-4-26B-A4B-it-Turbo-GGUF (esta build) | 22,38B (MoE, top-8 de 112 expertos) | 262.144 | Texto + imagen | apache-2.0 | GGUF |
| google/gemma-4-26B-A4B-it-qat-q4_0-unquantized (base) | 22,95B (MoE, 128 expertos) | 262.144 | Texto + imagen | licencia Gemma 4 | safetensors (sin cuantizar) |
| Otras builds GGUF del mismo modelo base | no disponible | no disponible | no disponible | no disponible | GGUF |

No se dispone en la informacion proporcionada de datos de rendimiento de modelos alternativos de la misma categoria para una comparacion cuantitativa. La comparativa se limita al modelo base y a builds derivadas.

## Limitaciones y advertencias

- Idioma: la model card declara unicamente ingles (en); el rendimiento en castellano no esta documentado.
- Alucinacion: no se documentan tasas de alucinacion ni evaluaciones de fidelidad; como modelo generativo, existe riesgo en tareas factuales.
- Sesgos: no se detallan sesgos conocidos en la informacion disponible.
- Cuantizacion: IQ3_XXS pierde 2,50 pp en ARC-MC y 4,00 pp en GSM8K respecto al BF16; para produccion se recomienda Q4_K_M o Q8_0.
- Poda de expertos: la reduccion de 128 a 112 expertos puede alterar el comportamiento en dominios poco representados, aunque las evaluaciones publicadas no muestran degradacion estadisticamente significativa en las tareas medidas.
- Contexto largo: el KV cache para 262.144 tokens puede exceder la VRAM disponible en GPUs de consumo; es necesario perfilar memoria en el despliegue real.
- Licencia: apache-2.0 en el repositorio, pero con license_link a la licencia de Gemma 4 de Google; conviene revisar los terminos de uso comercial del modelo base antes de produccion.
- Verificacion: los benchmarks se basan en 200 items por tarea y los intervalos de confianza cruzan cero en varias comparaciones; no deben interpretarse como prueba de equivalencia exacta con el BF16.
- Fecha de creacion del repositorio: 2026-12-14, con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Omega-Factory/Gemma-4-26B-A4B-it-Turbo-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it-qat-q4_0-unquantized
- Pagina del modelo en Omega Factory: https://omega-factory.ai/models/gemma-4-26b-a4b-it-turbo-gguf-v1
- Benchmarks y receipts: https://omega-factory.ai/models/gemma-4-26b-a4b-it-turbo-gguf-v1
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
