# Omega-Factory/Gemma-4-26B-A4B-Turbo-GGUF

## Resumen

Gemma-4-26B-A4B-Turbo-GGUF es una distribucion comprimida y cuantizada del modelo multimodal google/gemma-4-26b-a4b, publicada por Omega-Factory. Se trata de una arquitectura Mixture of Experts (MoE) con 30 capas, 128 expertos enrutados de los cuales se activan los 8 principales (top-8), y un total de 22.377.041.726 parametros. El paquete incluye pesos en formato GGUF listos para llama.cpp, Ollama y llama-server, junto con un proyector multimodal (mmproj) en BF16 que habilita la entrada de imagenes.

La particularidad de esta build es que no es una simple cuantizacion: el autor declara haber podado expertos del modelo base antes de cuantizar el resultado. El footprint en disco pasa de 50,51 GB en BF16 a 15,08 GB en Q4_K_M (una reduccion del 70,1%), manteniendo el contexto de 262.144 tokens. Se incluyen dos variantes, Q8_0 (23,82 GB) y Q4_K_M (15,08 GB, la recomendada), con verificacion SHA-256 por archivo y evaluaciones pareadas frente al BF16 original.

Es relevante ahora porque permite ejecutar un modelo MoE multimodal de 22B parametros con contexto de 256K en hardware de una sola GPU, algo imposible con los pesos originales, y porque documenta de forma inusualmente transparente el coste de compresion en terminos de precision (con intervalos de confianza y analisis de flips de McNemar).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), transformer con 30 capas |
| Parametros totales | 22.377.041.726 |
| Parametros activos | top-8 expertos enrutados (128 expertos, reducidos a 112 tras poda) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Q8_0, Q4_K_M (recomendada); mmproj en BF16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 (con license_link a Gemma 4 License de Google) |
| Formato de pesos | GGUF (llama.cpp), proyector multimodal GGUF BF16 |

## Arquitectura y entrenamiento

El modelo subyacente es google/gemma-4-26b-a4b, un transformer con arquitectura MoE de 30 capas y 128 expertos enrutados con activacion top-8. Esta build concreta se ha producido en dos fases: primero una poda de expertos (de 128 a 112), y despues una cuantizacion del modelo resultante a GGUF. El autor aclara que el campo `base_model_relation` del Hub solo admite los valores adapter, finetune, merge y quantized, ninguno de los cuales significa "pruned", por lo que se ha usado `quantized` como valor mas cercano y se documenta la derivacion completa en la model card. La revision del modelo base es `24548b62aa02`.

No se detallan en la informacion disponible los datos de entrenamiento del modelo original (numero de tokens, composicion del dataset, si hubo RLHF/DPO) ni innovaciones de atencion especificas. La build incluye un proyector multimodal separado (`Gemma-4-26B-A4B-Turbo-mmproj-BF16.gguf`) que aporta la capacidad de vision. La evaluacion pareada frente al BF16 se realizo con decodificacion greedy (temperature 0.0, seed 42) sobre muestras de 200 items por benchmark.

## Capacidades

- Generacion de texto y razonamiento en ingles.
- Razonamiento matematico y resolucion de problemas (evaluado en GSM8K y MATH-500).
- Comprension de imagenes y respuesta image-text-to-text mediante el proyector mmproj incluido.
- Ejecucion local en llama.cpp, llama-server y Ollama.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Contexto largo de hasta 262.144 tokens.
- Capacidad de function calling / tool calling: no disponible en la informacion proporcionada.
- Modo thinking o etiquetas think: no disponible en la informacion proporcionada.
- Soporte de audio: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentos extensos con imagenes: gracias a los 262.144 tokens de contexto, se puede cargar un informe completo con graficos y hacer preguntas cruzadas sobre texto y figuras usando el proyector mmproj.
- Despliegue local en una sola GPU: la variante Q4_K_M (15,08 GB) permite servir el modelo en un servidor con una GPU de 24 GB o superior, sin necesidad de infraestructura multi-GPU.
- Asistente de codigo y matematicas en estaciones de trabajo: con GSM8K en torno al 73,5% y MATH-500 en torno al 31,5%, es util para resolucion de problemas de nivel medio en un entorno offline con llama-server.
- Prototipado de aplicaciones multimodales: el par de archivos GGUF + mmproj se integra directamente en llama-mtmd-cli para describir imagenes, clasificar contenido visual o extraer informacion de capturas.
- Evaluacion e investigacion de tecnicas de compresion: la model card documenta flips de McNemar e intervalos de confianza, lo que la convierte en un caso de estudio para medir el impacto real de la poda de expertos y la cuantizacion.
- Servicio de inferencia con Ollama: `ollama run hf.co/Omega-Factory/Gemma-4-26B-A4B-Turbo-GGUF` permite levantar un endpoint compatible con la API de Ollama en minutos para pruebas internas.
- Procesamiento por lotes en ingles con contexto largo: resumen y extraccion de entidades sobre corpus de documentacion tecnica que exceden las ventanas tipicas de 8K-32K.

## Benchmarks y rendimiento

Resultados pareados publicados por el autor (muestras de 200 items, decodificacion greedy):

| Variante | Tamano en disco | Compresion | ARC-MC | GSM8K | MATH-500 |
|---|---:|---|---:|---:|---:|
| Base-BF16 | 50,51 GB | 1,00x | 19,00% | 73,50% | 34,00% |
| Q8_0 | 23,82 GB | 2,12x | 20,00% (+1,00 pp) | 73,00% (-0,50 pp) | 29,00% (-5,00 pp) |
| Q4_K_M (recomendada) | 15,08 GB | 3,35x | 17,50% (-1,50 pp) | 73,50% (+0,00 pp) | 31,50% (-2,50 pp) |

Intervalos de confianza al 95% para Q4_K_M: ARC-MC [-6,00, 3,00], GSM8K [-4,39, 4,39], MATH-500 [-7,96, 2,96]. Todos cruzan cero, por lo que la build no se separa estadisticamente del BF16 a ese tamano de muestra. Detalle de flips (Q4_K_M): ARC 12 rotos / 9 arreglados; GSM8K 10 / 10; MATH-500 18 / 13.

## Requisitos de hardware

- VRAM estimada: el tamano en disco no equivale a VRAM. Q4_K_M ocupa 15,08 GB en disco; el consumo real depende del backend, el batch y la longitud de contexto (la KV cache con 262K tokens es significativa). El autor indica que la build fue evaluada en una NVIDIA H200.
- GPU recomendadas: NVIDIA H200 (entorno de evaluacion del autor); para Q4_K_M es razonable una GPU con 24 GB o mas (RTX 4090, L40S, A10G) con contexto moderado; para contexto completo de 262K se necesita memoria muy superior.
- Cabe en GPU de consumo: Q4_K_M (15,08 GB) puede caber en RTX 4090 (24 GB) y en GPUs de 16 GB con contexto reducido; Q8_0 (23,82 GB) queda al limite en 24 GB.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), Ollama, `llama-mtmd-cli` para vision. vLLM y TGI no estan confirmados en la informacion disponible.
- Parametros de ejecucion recomendados: `-ngl 99 -fa on` (offload total con Flash Attention); temperatura 0,6-0,7 con `min_p = 0.01` para chat interactivo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Formato |
|---|---|---|---|---|---|
| Gemma-4-26B-A4B-Turbo Q4_K_M (esta build) | 22,4B (MoE top-8) | 262.144 | Si (mmproj BF16) | apache-2.0 | GGUF |
| google/gemma-4-26b-a4b (BF16) | 22,4B (MoE top-8) | 262.144 | Si | apache-2.0 | safetensors |
| Otras cuantizaciones GGUF del mismo base | 22,4B | 262.144 | Depende del proyector | apache-2.0 | GGUF |

La ventaja frente al BF16 es el tamano (15,08 GB frente a 50,51 GB) con diferencias de precision dentro del error de medida. Frente a cuantizaciones GGUF estandar del mismo base, esta build anade la poda de expertos (128 a 112) y verificacion SHA-256 con benchmarks pareados. No se dispone de datos de benchmarks de terceros para una comparacion independiente.

## Limitaciones y advertencias

- Solo soporta ingles segun el campo `language`; el rendimiento en castellano no esta garantizado ni evaluado.
- La poda de expertos (128 a 112) es una modificacion estructural respecto al modelo base; los benchmarks pareados son sobre 200 items por tarea, con intervalos que cruzan cero, lo que no prueba equivalencia en todos los prompts.
- Riesgo de alucinacion inherente al modelo base; no se documentan mitigaciones adicionales.
- El tamano en disco no es un requisito de VRAM: la KV cache a 262K tokens puede exceder con creces los 15 GB en funcion del backend.
- La licencia apache-2.0 enlaza a la Gemma 4 License de Google; conviene revisar los terminos especificos de uso comercial del modelo base.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- La build tiene 0 likes y ~1.089 descargas, por lo que la validacion por parte de la comunidad es limitada.
- No se confirma soporte de tool calling ni de modo thinking; verificar antes de usarla en pipelines de agentes.

## Enlaces

- Hugging Face: https://huggingface.co/Omega-Factory/Gemma-4-26B-A4B-Turbo-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-26b-a4b
- Pagina del modelo en Omega Factory: https://omega-factory.ai/models/gemma-4-26b-a4b-turbo-gguf-v1
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
