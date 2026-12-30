# Omega-Factory/Qwen3-4B-Instruct-2507-Turbo-GGUF

## Resumen

Qwen3-4B-Instruct-2507-Turbo-GGUF es una recopilacion de pesos GGUF cuantizados del modelo denso Qwen/Qwen3-4B-Instruct-2507 (revision `cdbee75f17c0`), publicada por el usuario Omega-Factory. El modelo base tiene 4.022.468.096 parametros y 36 capas, y esta orientado a generacion de texto conversacional. La publicacion no introduce un modelo nuevo: empaqueta tres cuantizaciones (Q8_0, Q4_K_M e IQ2_XXS) generadas con imatrix y las acompana de verificacion de plantilla de chat y evaluaciones emparejadas frente a BF16.

La relevancia practica de esta ficha esta en la matriz de precision y velocidad que acompana a los artefactos. La variante recomendada, Q4_K_M, ocupa 2,50 GB en disco (3,22x de compresion respecto a los 8,05 GB del BF16) y conserva 94,20% en ARC-MC, 86,80% en GSM8K y 46,40% en MATH-500, con una perdida maxima de 1,40 puntos porcentuales frente al modelo sin cuantizar. La variante IQ2_XXS, en cambio, cae por debajo del umbral declarado por el propio autor y se marca como no recomendada.

El modelo esta publicado con licencia Apache 2.0 y solo declara el idioma ingles, aunque hereda el soporte multilingue del base Qwen3. La ficha es util para desarrolladores que despliegan llama.cpp u Ollama en GPU de consumo o de gama profesional y quieren elegir el compromiso entre tamano, precision y velocidad con datos medidos en lugar de estimaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (dense), 36 capas, ancho FFN 9728 sin recortar |
| Parametros totales | 4.022.468.096 (según metadatos del Hub) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens (segun la descripcion del repositorio); evaluacion emparejada realizada con ctx=16384 |
| Tipos de cuantizacion | Q8_0 (4,28 GB), Q4_K_M (2,50 GB, recomendada), IQ2_XXS (1,25 GB); todas generadas con imatrix |
| Idiomas soportados | ingles declarado en la model card; idiomas adicionales heredados de Qwen3-4B-Instruct-2507 no documentados aqui |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Modelo base | Qwen/Qwen3-4B-Instruct-2507 (rev cdbee75f17c0) |
| Relacion con el base | quantized |
| Tamano del repositorio | 8,0 GB (tres archivos GGUF) |
| Libreria / pipeline | gguf / text-generation |
| Etiquetas destacadas | imatrix, dense, compressed, quantized, llama-cpp, ollama-compatible, endpoints_compatible |

## Arquitectura y entrenamiento

El artefacto es una cuantizacion del modelo denso Qwen3-4B-Instruct-2507, que emplea una arquitectura transformer densa de 36 capas con ancho de red feed-forward de 9728 sin recortar. Ollama Factory conserva la estructura completa del modelo y aplica compresion sobre los pesos, calibrando las cuantizaciones con imatrix. El modelo base pertenece a la familia Qwen3 en su variante Instruct-2507, que es la version instructiva sin modo de razonamiento explicito de las generaciones previas; la model card no documenta el proceso de entrenamiento del base (numero de tokens, composicion del dataset, uso de RLHF o DPO), por lo que esos datos quedan como no disponibles.

La innovacion aportada por esta publicacion es metodologica mas que arquitectonica. Cada archivo GGUF esta ligado a un hash SHA-256 y emparejado con su benchmark en BF16, de modo que el usuario puede comprobar la degradacion exacta que introduce cada nivel de cuantizacion. El proceso de cuantizacion con imatrix y la verificacion de paridad de la plantilla de chat (resultado PASS) forman parte del protocolo del autor. La cuantizacion Q4_K_M se obtiene de 8,05 GB y se reduce a 2,50 GB sin perder mas de 1,40 puntos en ninguna de las tres pruebas publicadas; la volatilidad de la precision en IQ2_XXS (descensos de 19,6 a 35,2 puntos) indica que el modelo es sensible a compresiones agresivas.

## Capacidades

- Generacion de texto conversacional en ingles, con resultados verificados en ARC-MC, GSM8K y MATH-500.
- Razonamiento matematico de varias iteraciones: 86,80% en GSM8K con Q4_K_M, solo 1,40 puntos por debajo del BF16.
- Resolucion de problemas de conocimiento general medidos por ARC-MC, con 94,20% de precision en Q4_K_M.
- Soporte de plantilla de chat verificada: la paridad con la plantilla upstream esta marcada como PASS.
- Uso como backend de generacion de texto en llama.cpp, llama-server y Ollama.
- Integracion en entornos de despliegue a traves de la libreria gguf y llama-cpp.
- Cuantizacion seleccionable que permite ajustar memoria frente a precision (Q8_0, Q4_K_M, IQ2_XXS).
- Capacidades adicionales del base no documentadas en esta model card (vision, tool calling, agentes, modo thinking, audio): no disponibles en la informacion proporcionada.

## Casos de uso

- Chat de asistencia tecnica en ingles con contexto largo: el modelo sirve para conversaciones multi-turno sobre documentacion o tickets previos. La ventana declarada de 262.144 tokens permite incluir historial extenso, aunque la evaluacion publicada se realizo con 16.384 tokens, por lo que conviene dimensionar el KV cache en funcion del contexto real de despliegue.
- Resolucion de problemas matematicos de nivel escolar: con 86,80% en GSM8K en Q4_K_M, es adecuado para tutoria automatizada, correccion de ejercicios y generacion de explicaciones paso a paso en productos educativos que toleren una tasa de error del 13%.
- Preguntas y respuestas sobre conocimiento general mediante ARC-MC: el 94,20% de precision en esta prueba lo hace viable para clasificacion de preguntas, generacion de cuestionarios y asistencia sobre dominios factuales cerrados.
- Despliegue local en estaciones de trabajo con GPU de gama profesional: la speed mediana de 251,8 tokens/s en Q4_K_M sobre una NVIDIA RTX 6000 Ada Generation convierte al modelo en una opcion para asistentes integrados en IDE, nodos de automatizacion o servicios internos con una sola peticion concurrente.
- Servicio de generacion de texto en contenedores con llama-server: la variante Q4_K_M de 2,50 GB permite empaquetar el modelo en imagenes Docker sin superar limites estrictos de capa, exponiendo un endpoint HTTP compatible con el protocolo de llama.cpp.
- Prototipado rapido en Ollama: la model card incluye el comando `ollama run hf.co/Omega-Factory/Qwen3-4B-Instruct-2507-Turbo-GGUF`, lo que permite levantar un servidor conversacional en curacion de pruebas y demos sin integracion adicional.
- Evaluacion comparativa de cuantizaciones en pipelines de investigacion: los tres archivos con hash SHA-256 y sus benchmarks emparejados sirven de base para medir el impacto de Q8_0, Q4_K_M e IQ2_XXS en tareas propias antes de adoptar un nivel de precision.
- Despliegue en entornos con VRAM limitada seleccionando Q8_0: con 4,28 GB de disco y un resultado practicamente indistinguible del BF16 en ARC-MC y MATH-500, es la opcion tactica cuando la memoria permite mas de 4 GB y la exactitud matematica es prioritaria.

## Benchmarks y rendimiento

Los datos siguientes proceden de la model card del autor y comparan cada cuantizacion con el modelo base BF16 sobre el mismo conjunto de items.

| Variante | Tamano en disco | Compresion | ARC-MC | GSM8K | MATH-500 | Estado |
|---|---:|---:|---:|---:|---:|---|
| Base BF16 | 8,05 GB | 1,00x | 94,00% | 88,20% | 46,60% | Referencia |
| Q8_0 | 4,28 GB | 1,88x | 94,40% (+0,40 pp) | 87,20% (-1,00 pp) | 46,60% (+0,00 pp) | Casi sin perdida |
| Q4_K_M | 2,50 GB | 3,22x | 94,20% (+0,20 pp) | 86,80% (-1,40 pp) | 46,40% (-0,20 pp) | Recomendada |
| IQ2_XXS | 1,25 GB | 6,46x | 74,40% (-19,60 pp) | 53,00% (-35,20 pp) | 27,00% (-19,60 pp) | Fuera de rango, no recomendada |

Velocidad medida en un host en silencio, una peticion cada vez, prompt fijo, 128 tokens generados por ensayo, 5 ensayos, GPU NVIDIA RTX 6000 Ada Generation:

| Archivo | Mediana en tokens/s |
|---|---:|
| Qwen3-4B-Instruct-2507-Turbo-Q4_K_M.gguf | 251,8 |
| Qwen3-4B-Instruct-2507-Turbo-Q8_0.gguf | 168,5 |
| Qwen3-4B-Instruct-2507-Turbo-IQ2_XXS.gguf | 366,3 |

Comparacion emparejada frente a Unsloth UD-IQ2_XXS (500 items por benchmark, 1500 en total, temperatura 0, semilla 42, ctx 16384, llama.cpp `0b144e87cc5a`, RTX 6000 Ada Generation):

| Benchmark | Omega Factory | Unsloth UD-IQ2_XXS | Diferencia | IC 95% |
|---|---:|---:|---:|---|
| ARC-MC | 74,40% | 63,80% | +10,60 pp | [+5,93, +15,30] |
| GSM8K | 53,00% | 12,40% | +40,60 pp | [+36,07, +45,16] |
| MATH-500 | 27,00% | 8,60% | +18,40 pp | [+14,51, +22,51] |
| Agregado | 51,47% | 28,27% | +23,20 pp | no disponible |

Huella de memoria y velocidad de la comparacion anterior frente a Unsloth:

| Build | Archivo | Disco | VRAM | Prompt tok/s | Decode tok/s |
|---|---|---:|---:|---:|---:|
| Omega Factory | Turbo-IQ2_XXS.gguf | 1.246,6 MB | 4.054 MiB | 3.171,4 | 357,2 |
| Unsloth | UD-IQ2_XXS.gguf | 1.255,3 MB | 4.509 MiB | 3.084,7 | 356,8 |

## Requisitos de hardware

- VRAM estimada: la model card advierte que el tamano del archivo es uso de disco y no VRAM medida; la memoria en tiempo de ejecucion depende de arquitectura, backend, tamano de batch y contexto. Como referencia, la medicion de la variante IQ2_XXS reporta 4.054 MiB de VRAM con llama.cpp y contexto de 16.384 tokens.
- GPU recomendadas por idiom: para Q4_K_M, cualquier GPU con 6 GB o mas de VRAM; para Q8_0, GPU con 8 GB o mas; para IQ2_XXS, GPU con 4-5 GB. El autor verifico el despliegue en una NVIDIA RTX 6000 Ada Generation.
- En GPU de consumo: Q4_K_M cabe con holgura en GTX 1660 Ti (6 GB), RTX 3060 12 GB, RTX 4060 8 GB y RTX 4090 24 GB. Q8_0 requiere al menos RTX 3060 12 GB o RTX 4060 Ti 16 GB para operar con contexto moderado. IQ2_XXS puede caber en GPUs de 4 GB, aunque su precision no esta recomendada.
- Opciones de despliegue: llama-cli, llama-server, Ollama (`ollama run hf.co/Omega-Factory/Qwen3-4B-Instruct-2507-Turbo-GGUF`), y cualquier runtime compatible con GGUF e imatrix. Para uso en produccion con alta concurrencia, llama-server o vLLM (si soporta GGUF) son las opciones habituales; no se ha documentado compatibilidad con TGI.
- Latencia y throughput medidos: en una RTX 6000 Ada Generation, 251,8 tokens/s con Q4_K_M, 168,5 tokens/s con Q8_0 y 366,3 tokens/s con IQ2_XXS, siempre con una peticion unica y 128 tokens generados. La comparacion frente a Unsloth reporta 357,2 tokens/s de decode y 3.171,4 tokens/s de prompt para IQ2_XXS.
- Parametros de offload recomendados: `-ngl 99 -fa on` (todas las capas en GPU con Flash Attention).
- Los datos de latencia no constituyen una promesa para otros hardware, batch o longitudes de prompt.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (referencia) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-Instruct-2507-Turbo-GGUF (este) | 4,02B densos | 262.144 (declarado); evaluado con 16.384 | Q4_K_M: ARC-MC 94,2%, GSM8K 86,8%, MATH-500 46,4% | Apache 2.0 | Hugging Face, llama.cpp, Ollama |
| Qwen/Qwen3-4B-Instruct-2507 (BF16) | 4,02B densos | 262.144 (heredado) | 94,0% / 88,2% / 46,6% | Apache 2.0 | Hugging Face; base del anterior, 8,05 GB en BF16 |
| Unsloth Qwen3-4B-Instruct-2507 (UD-IQ2_XXS) | 4,02B densos | evaluado a 16.384 | IQ2_XXS: ARC-MC 63,8%, GSM8K 12,4%, MATH-500 8,6% (medido por Omega Factory) | Apache 2.0 | Hugging Face; 1,26 GB en disco |
| No se han documentado otras alternativas de la misma categoria en la informacion proporcionada | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La compresion agresiva IQ2_XXS degrada severamente la exactitud: -19,6 pp en ARC-MC, -35,2 pp en GSM8K y -19,6 pp en MATH-500 respecto al BF16. El propio autor la marca como no recomendada.
- La longitud de contexto declarada (262.144 tokens) no esta respaldada por evaluaciones a esa longitud: las pruebas emparejadas se realizaron a 16.384 tokens.
- El idioma declarado en la model card es solo ingles; el comportamiento multilingue heredado del base no esta verificado para esta cuantizacion.
- El rendimiento medido corresponde a una sola peticion concurrente sobre un prompt fijo en RTX 6000 Ada; el throughput con lotes concurrentes o prompts largos no esta documentado.
- La model card advierte de que el tamano del archivo es uso de disco y no un requisito de VRAM; en produccion hay que perfilar el pico de memoria segun backend y contexto.
- Riesgo de alucinacion derivado del base Qwen3-4B-Instruct-2507: la model card no documenta mitigaciones especificas para la cuantizacion.
- Sesgos: no documentados en la informacion proporcionada.
- La licencia Apache 2.0 permite uso comercial, siempre que se conserve la atribucion y los avisos; conviene revisar el fichero LICENSE del repositorio base enlazado por el autor.
- El numero de descargas y likes del repositorio es 0 en el momento de consulta; no existe validacion comunitaria publica adicional.
- El repositorio agrupa tres archivos GGUF en 8,0 GB; hay que seleccionar la variante correcta en llama.cpp u Ollama, porque no cargar el archivo explicito puede descargar el conjunto completo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Omega-Factory/Qwen3-4B-Instruct-2507-Turbo-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Licencia del base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507/blob/main/LICENSE
- Pagina de verificacion y benchmarks del autor: https://omega-factory.ai/models/qwen3-4b-instruct-2507-turbo
- Model card verificada: https://omega-factory.ai/models/qwen3-4b-instruct-2507-turbo
- Benchmarks y receipts: https://omega-factory.ai/models/qwen3-4b-instruct-2507-turbo
