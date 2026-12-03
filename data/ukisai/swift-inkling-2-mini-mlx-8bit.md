# ukisai/Swift-Inkling-2-Mini-MLX-8bit

## Resumen

Swift Inkling 2 Mini es un modelo multimodal de tipo image-text-to-text desarrollado por UkisAI, derivado del modelo Inkling 2 Mini de Thinking Machines. Su propuesta central es la eficiencia en el razonamiento: reduce el numero de tokens de pensamiento en un 58,6% manteniendo una perdida de rendimiento inferior al 1%, lo que se traduce en aceleraciones de hasta x2,4 en varias tareas. El modelo resuelve el problema del "sobrepensamiento" patologico en modelos de razonamiento, donde el modelo entra en bucles de razonamiento sin salida o genera trazas innecesariamente largas.

La ficha que nos ocupa corresponde concretamente a la version cuantizada a 8 bits en formato MLX nativo de Apple, con pesos no-expertos cuantizados de forma afina con group size 64. El modelo base cuenta con 26.388.559.360 parametros (aproximadamente 26,4 mil millones), lo que lo situa en la gama media-alta de modelos multimodales. Esta pensado para ejecutarse en hardware Apple Silicon mediante el framework MLX, lo que lo hace relevante para desarrolladores que trabajan en ecosistema macOS y quieren desplegar un modelo de razonamiento multimodal de forma local.

La licencia Apache 2.0 y la disponibilidad en multiples formatos (safetensors, GGUF, GSQ-RCO y MLX) facilitan su adopcion tanto en investigacion como en produccion. El modelo se publico en diciembre de 2026 y acumula 103 descargas, lo que indica una adopcion temprana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles internos no disponibles |
| Parametros totales | 26.388.559.360 (26,4 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit affine (group size 64) en esta version; el modelo base ofrece safetensors, GGUF y GSQ-RCO |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo base Inkling 2 Mini es un transformer multimodal que procesa entradas de imagen y texto, segun indica su pipeline tag image-text-to-text. La innovacion principal de Swift Inkling 2 Mini reside en el proceso de entrenamiento: UkisAI identifico los tokens asociados al sobrepensamiento patologico y los penalizo sin recompensar directamente una longitud de razonamiento mas corta. El modelo resultante se uso como profesor para una destilacion on-policy contextual, lo que produjo trazas de razonamiento comprimidas manteniendo la precision. Los detalles sobre el numero de tokens de entrenamiento, la composicion del dataset y el uso de RLHF o DPO no estan disponibles en la informacion proporcionada.

La version MLX-8bit aplica cuantizacion afina de 8 bits a los pesos no-expertos con un tamano de grupo de 64, lo que reduce el peso del repositorio a 18,1 GB. Esta cuantizacion esta optimizada para el framework MLX de Apple, que explota la memoria unificada de los chips Apple Silicon. No se dispone de informacion sobre innovaciones arquitectonicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto y razonamiento multimodal: procesa entradas conjuntas de imagen y texto para producir respuestas.
- Razonamiento eficiente: genera trazas de pensamiento mas cortas que el modelo base, con menos errores de sobrepensamiento (bucles de razonamiento sin salida).
- Procesamiento de imagenes: pipeline image-text-to-text, lo que permite tareas de comprension visual y respuesta a preguntas sobre imagenes.
- Conversacion multi-turno: el tag "conversational" indica soporte para dialogos.
- Capacidades de codigo: la demo del modelo utiliza un prompt de LiveCodeBench v6, lo que sugiere competencia en generacion y razonamiento sobre codigo.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explicitamente, aunque el modo de razonamiento con trazas sugiere capacidad para tareas multi-paso.
- Capacidades multilingues: no disponible.
- Capacidades especiales: modo de razonamiento con trazas comprimidas; no se mencionan vision, audio ni otras modalidades mas alla de imagen-texto.

## Casos de uso

- Razonamiento sobre codigo en local: el modelo puede resolver problemas de programacion (la demo usa LiveCodeBench v6) ejecutandose en un Mac con Apple Silicon gracias al formato MLX, lo que permite un flujo de trabajo sin dependencia de la nube y con latencia baja.
- Asistente multimodal de escritorio: al procesar imagen y texto, puede integrarse en aplicaciones macOS para tareas como describir capturas de pantalla, interpretar diagramas o responder preguntas sobre documentos escaneados.
- Atencion al cliente con contexto visual: un chatbot que recibe capturas de pantalla o fotos de productos y responde en conversacion multi-turno, aprovechando la eficiencia de tokens para reducir costes de inferencia.
- Generacion de codigo en pipelines de CI/CD: la reduccion del 58,6% en tokens de pensamiento y la aceleracion de x2,4 lo hacen adecuado para entornos donde la latencia importa, como revisiones automatizadas de codigo o generacion de tests.
- Investigacion en eficiencia de razonamiento: sirve como referencia para estudiar destilacion on-policy y penalizacion de tokens patologicos, al ser un derivado documentado de un modelo base con protocolos de evaluacion publicos.
- Prototipado rapido en entornos Apple: desarrolladores que trabajan exclusivamente en macOS pueden desplegar el modelo con MLX sin necesidad de GPUs NVIDIA, usando la memoria unificada de los chips M-series.
- Educacion y tutoria multimodal: un tutor que recibe imagenes de ejercicios (matematicas, diagramas) y guia al estudiante paso a paso con razonamiento comprimido para respuestas mas agiles.

## Benchmarks y rendimiento

La model card incluye una tabla comparativa entre el modelo base (Inkling 2 Mini) y Swift Inkling 2 Mini, con resultados en BF16 promediados sobre cinco semillas (0-4). Sin embargo, los datos numericos concretos de la tabla no estan disponibles en la informacion proporcionada (la tabla aparece truncada). Los datos cualitativos confirmados son:

| Metrica | Base | Swift | Cambio |
|---|---|---|---|
| Perdida de rendimiento | referencia | <1% | mantenida |
| Tokens de pensamiento | referencia | -58,6% | reduccion |
| Aceleracion en varias tareas | referencia | x2,4 | mejora |
| Errores de sobrepensamiento | referencia | menos | mejora |

No se han publicado en la informacion disponible los valores absolutos de benchmarks como MMLU, HumanEval o GSM8K. Los protocolos de evaluacion estan publicados en el repositorio de GitHub de UkisAI.

## Requisitos de hardware

- VRAM estimada: el repositorio MLX-8bit ocupa 18,1 GB, por lo que se necesita al menos esa cantidad de memoria unificada o VRAM para cargar los pesos. En BF16 el modelo base requeriria aproximadamente 52,8 GB (26,4 B x 2 bytes).
- GPU recomendadas: al ser formato MLX, esta optimizado para Apple Silicon (chips M1, M2, M3, M4 y variantes Pro, Max y Ultra). Para la version BF16 o GGUF se requeririan GPUs con 48-80 GB de VRAM (A100 80GB, H100).
- Cabe en consumer GPU: la version MLX-8bit de 18,1 GB puede ejecutarse en Macs con 24 GB o 32 GB de memoria unificada (M-series Pro/Max). En GPUs de consumo NVIDIA, la version GGUF cuantizada podria caber en RTX 4090 (24 GB) con cuantizacion adicional.
- Opciones de despliegue: MLX (nativo para esta version), llama.cpp y Ollama para la version GGUF, vLLM y TGI para los safetensors BF16.
- Latencia y throughput: no disponibles de forma numerica; la model card reporta una aceleracion de x2,4 en varias tareas frente al modelo base.

## Comparativa con modelos similares

No se dispone de datos de benchmarks absolutos ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. La comparacion mas directa es con su modelo base:

| Modelo | Parametros | Contexto | Tokens de pensamiento | Licencia | Formatos |
|---|---|---|---|---|---|
| Swift Inkling 2 Mini (este) | 26,4 B | no disponible | -58,6% vs base | Apache 2.0 | MLX, safetensors, GGUF, GSQ-RCO |
| Inkling 2 Mini (base) | no disponible | no disponible | referencia | no disponible | safetensors, GGUF |
| Otros modelos multimodales de ~26 B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se conocen en la informacion disponible alternativas de la misma categoria con datos verificables para comparar parametros, contexto y rendimiento.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion proporcionada; como modelo entrenado con datos web, es probable que herede sesgos de esos datos.
- Riesgo de alucinacion: no cuantificado en la model card; los modelos de razonamiento con trazas comprimidas pueden reducir errores de sobrepensamiento pero no eliminan la alucinacion.
- Limitaciones de contexto o idioma: la longitud de contexto no esta disponible y los idiomas soportados no se especifican, lo que impide garantizar un rendimiento multilingue.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no obstante, conviene verificar el archivo LICENSE del repositorio por si hubiera terminos adicionales.
- Caveats para produccion: la version MLX-8bit esta ligada al ecosistema Apple; para despliegue en servidores NVIDIA hay que usar otras variantes (GGUF, safetensors). La cuantizacion a 8 bits puede introducir una degradacion adicional no cuantificada en la model card. La tabla de benchmarks esta truncada en la informacion disponible, por lo que no se pueden verificar los resultados absolutos.
- Madurez: el modelo es reciente (diciembre de 2026) y tiene pocas descargas (103), lo que implica escasa validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ukisai/Swift-Inkling-2-Mini-MLX-8bit
- Modelo base (safetensors): https://huggingface.co/ukisai/Swift-Inkling-2-Mini
- Version GGUF: https://huggingface.co/ukisai/Swift-Inkling-2-Mini-GGUF
- Version GSQ-RCO GGUF: https://huggingface.co/ukisai/Swift-Inkling-2-GSQ-RCO-GGUF
- Modelo original Inkling 2 Mini: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Web de UkisAI: https://ukisai.com
- Pagina de producto Swift: https://ukisai.com/products/swift
- Repositorio de configuraciones de benchmark: https://github.com/UkisAI/Benchmark_configs
- Licencia: https://huggingface.co/ukisai/Swift-Inkling-2-Mini-MLX-8bit/blob/main/LICENSE
