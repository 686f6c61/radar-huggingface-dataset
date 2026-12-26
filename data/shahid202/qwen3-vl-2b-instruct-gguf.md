# shahid202/Qwen3-VL-2B-Instruct-GGUF

## Resumen

Qwen3-VL-2B-Instruct-GGUF es una cuantizacion en formato GGUF del modelo multimodal Qwen3-VL-2B-Instruct, desarrollado por Alibaba Qwen y redistribuido por el usuario shahid202 en el Hub de Hugging Face. El modelo acepta imagenes y texto como entrada y genera texto (pipeline image-text-to-text), con unas 1.720.574.976 decenas de parametros totales segun los metadatos del Hub (1,72 mil millones) y una licencia Apache 2.0.

La relevancia de esta ficha radica en el formato: al estar en GGUF y dividido en dos componentes (modelo de lenguaje y codificador de vision o `mmproj`), permite ejecutar un modelo de vision-lenguaje de ~2B en CPU, GPU NVIDIA (CUDA), Apple Silicon (Metal) e Intel (SYCL) mediante llama.cpp, Ollama y herramientas compatibles, algo inviable con los pesos originales en safetensors para equipos sin GPU de gran capacidad.

El repositorio ocupa 7,7 GB e incluye varias precisiones: FP16, Q8_0 y Q4_K_M para el LLM, y FP16 y Q8_0 para el codificador de vision, lo que permite mezclar niveles de cuantizacion segun el hardware disponible. El modelo base anuncia 256K de contexto nativo ampliable a 1M, aunque las figuras de rendimiento del fabricante no se pueden extraer como cifras verificables de la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (encoder de vision ViT + LLM); arquitectura Qwen3-VL con Interleaved-MRoPE, DeepStack y alineacion texto-timestamp |
| Parametros totales | 1.720.574.976 (~1,72 mil millones, segun metadatos del Hub) |
| Parametros activos | no disponible (el modelo base es denso, no MoE, segun la model card; el tamano 2B no figura como MoE) |
| Longitud de contexto | 256K nativa, ampliable a 1M (segun la model card del modelo base) |
| Tipos de cuantizacion | LLM: FP16, Q8_0, Q4_K_M; vision encoder (mmproj): FP16, Q8_0 |
| Idiomas soportados | no disponible en metadatos; la model card menciona OCR en 32 idiomas (dato del modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (transformers, gguf); repo de 7,7 GB |

## Arquitectura y entrenamiento

El modelo base Qwen3-VL-2B-Instruct es un transformer multimodal de la familia Qwen3-VL, que combina un codificador de vision con un LLM para tareas image-text-to-text. La model card del base cita tres innovaciones de arquitectura: Interleaved-MRoPE, que reparte toda la frecuencia posicional sobre tiempo, ancho y altura para mejorar el razonamiento en video de largo alcance; DeepStack, que fusiona caracteristicas ViT de varios niveles para alinear con mas precision imagen y texto; y alineacion texto-timestamp, orientada a modelar eventos de video con localizacion temporal. El tamaño 2B es la variante densa y pequena de una familia que incluye variantes Dense y MoE, y ediciones Instruct y Thinking.

No se dispone de datos sobre numero de tokens de entrenamiento, composicion del dataset ni si el base se ajusto con RLHF o DPO: la model card aqui provided es una ficha de redistribucion GGUF que remite a la del base. En cuanto al proceso de cuantizacion, el repositorio presenta FP16, Q8_0 y Q4_K_M para el LLM y FP16/ Q8_0 para el `mmproj`, con la opcion indicada de re-cuantizar desde FP16 con `llama-quantize` (por ejemplo, `iq2_xxs`). Los parametros de generacion sugeridos incluyen temperature 0.7, top_k 20, top_p 0.8, repetition_penalty 1.0 y presence_penalty 1.5 para el modo vision-lenguaje.

## Capacidades

- Generacion de texto y comprension de imagen: pipeline image-text-to-text, con capacidades OCR, reconocimiento visual y respuesta a preguntas sobre imagenes.
- OCR ampliado: la model card cita soporte para 32 idiomas, con robustez en baja luz, desenfoque e inclinacion, caracteres raros o antiguos y mejor analisis de estructura de documentos largos.
- Percepcion espacial: juicio de posiciones de objetos, puntos de vista y oclusiones; 2D grounding y 3D grounding para razonamiento espacial.
- Comprension de video de largo alcance: contexto nativo de 256K ampliable a 1M, indexacion por segundos para videos de varias horas.
- Visual coding: generacion de salidas Draw.io, HTML, CSS y JavaScript a partir de imagenes o videos.
- Agente visual: reconocimiento de elementos de interfaz en GUIs de PC y movil, comprension de funciones, invocacion de herramientas y ejecucion de tareas.
- Razonamiento multimodal: enfasis en STEM y matematicas, con analisis causal y respuestas logicas basadas en evidencia.
- Capacidad multimodal unificada: la model card afirma paridad con LLM puros en comprension de texto.
- No se confirman en la informacion disponible capacidades de audio, modo thinking propio de esta variante, ni tool calling especifico del 2B-Instruct.

## Casos de uso

- Extraccion de texto de documentos escaneados: usando el componente `mmproj` en FP16 o Q8_0 y el LLM en Q4_K_M, el modelo puede procesar facturas o formularios en CPU y devolver texto estructurado, aprovechando el OCR multilingue de 32 idiomas y la tolerancia a inclinacion y baja calidad.
- Asistente de GUI automatizado: el modelo puede reconocer botones y campos de interfaces de escritorio o movil y proponer acciones, lo que encaja con su capacidad de agente visual; en produccion se integraria como paso de percepcion de un bucle de agentes.
- Prototipado de generacion de codigo a partir de mockups: convertir capturas de interfaces en HTML/CSS/JS o diagramas Draw.io es un caso directo de su visual coding, util en herramientas de diseno para desarrolladores.
- Analisis de video en local: con 256K de contexto se pueden consultar videos de horas en equipos sin GPU dedicada usando llama.cpp, aunque la latencia sera alta y la indexacion de segundos depende de la calidad del marco de cuantizacion.
- Clasificacion y moderacion de imagenes en edge computing: por su tamano (~1,7B) y cuantizacion Q4_K_M, cabe en dispositivos con poca memoria para tareas de etiquetado o revision de contenido, reduciendo coste de API en volumen alto.
- Razonamiento STEM asistido con evidencia visual: resolver problemas de matematicas o fisica a partir de fotografias de enunciados o graficos, con respuestas paso a paso y comprobacion de evidencia visual.
- Automatizacion de soporte con imagenes: en atencion al cliente, interpretar capturas de error y responder en varios idiomas; se limitaria a entornos con latencias no criticas por el coste de imagen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos en la informacion disponible. La model card referencia dos imagenes de rendimiento (multimodal y texto puro) para las variantes 2B a 32B, pero las cifras no estan transcritas en el texto accesible y no deben inventarse.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma precisa en la informacion; por tamano (~1,72B) y formatos del repo, FP16 del LLM rondaria 3,4 GB, Q8_0 ~1,8 GB y Q4_K_M ~1 GB, a lo que se suma el `mmproj` (FP16 o Q8_0) y el KV cache segun la longitud de contexto.
- GPU recomendadas: no hay recomendaciones del autor; llama.cpp soporta NVIDIA (CUDA), Apple Silicon (Metal) e Intel (SYCL), y tambien CPU.
- Cabe en GPU consumer: si, por el tamano del modelo, es esperable en GPU con memoria suficiente para el formato elegido; no hay datos de pruebas concretas en la informacion disponible.
- Opciones de despliegue: llama.cpp (`llama-mtmd-cli`, `llama-server`), Ollama y otras herramientas basadas en GGUF; la model card advierte de usar la ultima version de llama.cpp (referencia release b6907) y muestra ejemplos de mezclar `mmproj` FP16 con LLM Q8_0.
- Latencia y throughput estimados: no disponibles. Se recomienda usar `--temp 0.7 --top-k 20 --top-p 0.8 -n 1024` para el ejemplo de CLI, pero no se aportan mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-VL-2B-Instruct-GGUF (este repo) | ~1,72B | 256K (ampliable a 1M, segun model card base) | Apache 2.0 | GGUF (LLM + mmproj) | Repo Hub shahid202 |
| Qwen3-VL-2B-Instruct (base) | ~1,72B | 256K (ampliable a 1M) | Apache 2.0 | safetensors (transformers) | Repo Hub Qwen/Qwen3-VL-2B-Instruct |
| Qwen3-VL-4B-Instruct | no disponible | 256K (ampliable a 1M) | Apache 2.0 | safetensors | Repo Hub Qwen (segun familia) |
| Qwen3-VL-235B-A22B-Instruct | 235B totales, 22B activos (MoE) | 256K (ampliable a 1M) | Apache 2.0 | GGUF y safetensors | Referenciado en la model card |

Las alternativas se limitan a la propia familia Qwen3-VL, ya que la informacion disponible no incluye otros modelos comparables con datos verificables.

## Limitaciones y advertencias

- Riesgo de alucinacion: no hay informacion sobre tasas de alucinacion; al ser un modelo de 2B y multimodal, la fiabilidad en tareas complejas de OCR o razonamiento debe validarse en el dominio concreto.
- Sesgos conocidos: no disponibles; la model card no describe sesgos ni evaluaciones de seguridad.
- Contexto e idioma: los idiomas soportados no figuran en los metadatos del Hub; solo se cita OCR en 32 idiomas en la model card del base. Otros idiomas distintos de los cubiertos pueden degradar el rendimiento.
- Cuantizacion: al ser un repo de terceros (shahid202), la calidad de las cuantizaciones no esta validada por el fabricante; conviene verificar el rendimiento frente a los pesos originales en tareas sensibles.
- Licencia: Apache 2.0 permite uso comercial con obligacion de mantener avisos y atribucion; no se detectan clausulas adicionales en la informacion disponible, pero debe revisarse la licencia del modelo base completo.
- Produccion: el repo tiene 0 descargas y 0 likes y fue creado el 2026-12-26, por lo que no hay evidencia comunitaria de estabilidad ni mantenimiento; ademas, la recomendacion de usar la ultima version de llama.cpp implica riesgo de cambios incompatibles en formatos GGUF/mmproj.
- Viñetas de uso no verificadas: capacidades de agente visual o visual coding provienen de la model card del base, no de pruebas del 2B-Instruct cuantizado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/shahid202/Qwen3-VL-2B-Instruct-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Demo en Spaces: https://huggingface.co/spaces/akhaliq/Qwen3-VL-2B-Instruct
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Instrucciones de compilacion de llama.cpp: https://github.com/ggml-org/llama.cpp/blob/master/docs/build.md
- Release de llama.cpp citada (b6907): https://github.com/ggml-org/llama.cpp/releases/tag/b6907
- Documentacion del servidor llama.cpp: https://github.com/ggml-org/llama.cpp/blob/master/tools/server/README.md
- Documentacion de cuantizacion de llama.cpp: https://github.com/ggml-org/llama.cpp/blob/master/tools/quantize/README.md
- Paper Qwen2-VL (arxiv 2409.12191): https://arxiv.org/abs/2409.12191
- Paper Qwen (arxiv 2308.12966): https://arxiv.org/abs/2308.12966
- Otros papers citados en tags: arxiv:2505.09388 y arxiv:2502.13923 (no se dispone de titulo ni URL directa en la informacion proporcionada)
