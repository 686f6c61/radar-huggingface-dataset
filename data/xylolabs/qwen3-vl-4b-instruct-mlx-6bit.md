# Xylolabs/Qwen3-VL-4B-Instruct-MLX-6bit

## Resumen
Qwen3-VL-4B-Instruct-MLX-6bit es una cuantizacion en 6 bits del modelo multimodal Qwen3-VL-4B-Instruct de Alibaba Qwen, convertida al formato MLX para su ejecucion en hardware Apple Silicon. El modelo original es un vision-language model denso de 4.000 millones de parametros que procesa imagenes, video y texto de forma unificada, con una ventana de contexto nativa de 256.000 tokens ampliable hasta 1.000.000. Esta version cuantizada reduce el peso a 3,44 GB, lo que permite ejecutarlo en portatiles y equipos de escritorio con chip M-series de Apple.

La relevancia de esta ficha reside en que combina un modelo multimodal de ultima generacion con una cuantizacion de 6 bits que, segun las metricas publicadas por el autor, mantiene un 97,84 % de acuerdo top-1 con la referencia BF16 en WikiText-2 y una divergencia KL de 0,003875, muy inferior a la de la variante de 4 bits (KL 0,056242, top-1 88,06 %). Es, por tanto, un punto intermedio adecuado para entornos donde la VRAM o la memoria unificada es limitada pero no se quiere sacrificar calidad.

La ficha cubre tanto la version cuantizada MLX como las capacidades heredadas del modelo base Qwen3-VL-4B-Instruct, que incluye soporte de agentes visuales, razonamiento espacial 2D/3D, OCR en 32 idiomas y comprension de video de larga duracion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal denso (vision encoder ViT + LLM decoder) con Interleaved-MRoPE, DeepStack y alineacion texto-marca temporal |
| Parametros totales | 4B (modelo base Qwen3-VL-4B-Instruct) |
| Parametros activos | no disponible (arquitectura densa, no MoE) |
| Longitud de contexto | 256.000 tokens nativos, ampliable a 1.000.000 |
| Tipos de cuantizacion | 6 bits (esta version); el autor publica tambien 4 bits y 8 bits |
| Idiomas soportados | no disponibles en la model card; el modelo base soporta OCR en 32 idiomas |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX, libreria mlx) |
| Tamano del repo | 3,4 GB |
| Pipeline | image-text-to-text |
| Libreria | mlx |
| Modelo base | Qwen/Qwen3-VL-4B-Instruct (commit ebb281ec70b0) |

## Arquitectura y entrenamiento
El modelo base Qwen3-VL-4B-Instruct es un transformer multimodal denso que combina un codificador de vision (ViT) con un decodificador de lenguaje. La model card del autor original destaca tres innovaciones arquitectonicas: Interleaved-MRoPE, que asigna frecuencias posicionales sobre tiempo, ancho y altura para mejorar el razonamiento en video de largo horizonte; DeepStack, que fusiona caracteristicas multi-nivel del ViT para capturar detalles finos y afinar la alineacion imagen-texto; y alineacion texto-marca temporal, que sustituye a T-RoPE para localizar eventos con precision temporal en video.

No se dispone de datos detallados sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada. La model card del modelo base menciona un preentrenamiento "mas amplio y de mayor calidad" para reconocimiento visual, pero no cuantifica los datos. La cuantizacion MLX de 6 bits ha sido realizada por Xylolabs y evaluada frente a la referencia BF16 mediante divergencia KL y acuerdo top-1 en WikiText-2, conjunto de chat y conjunto held-out.

## Capacidades
- Generacion de texto y comprension multimodal unificada (imagen, video y texto).
- Razonamiento visual y espacial: juicio de posiciones de objetos, puntos de vista y oclusiones; grounding 2D y 3D para IA encarnada.
- Agente visual: opera interfaces graficas de PC y movil, reconoce elementos, comprende funciones e invoca herramientas.
- Generacion de codigo visual: produce Draw.io, HTML, CSS y JavaScript a partir de imagenes o video.
- Comprension de video de larga duracion con indexacion a nivel de segundo y recuperacion completa.
- OCR en 32 idiomas, robusto en baja luz, desenfoque e inclinacion; mejor manejo de caracteres raros y jerga.
- Razonamiento STEM y matematico con analisis causal y respuestas basadas en evidencia.
- Reconocimiento visual amplio: celebridades, anime, productos, monumentos, flora y fauna.
- Comprension de texto a la par de LLM puros mediante fusion texto-vision sin perdida.
- Soporte de tool calling y function calling segun las capacidades del modelo base (no detallado en la model card de la cuantizacion).
- Capacidades multilingues: no disponibles en la model card de esta cuantizacion; el modelo base declara OCR en 32 idiomas.

## Casos de uso
- Atencion al cliente multimodal: el modelo puede procesar capturas de pantalla o fotos enviadas por el usuario junto con texto, manteniendo conversaciones multi-turno gracias a la ventana de 256.000 tokens del modelo base.
- Automatizacion de tareas en GUI: como agente visual, reconoce botones, campos y menus en interfaces de PC o movil, invoca herramientas y completa flujos de trabajo en entornos de escritorio Apple Silicon.
- Generacion de codigo a partir de disenos: convierte mockups o capturas de interfaces en HTML, CSS, JavaScript o diagramas Draw.io, util en pipelines de prototipado rapido.
- Procesamiento de documentos escaneados: el OCR en 32 idiomas y el analisis de estructura de documentos largos permiten extraer texto e informacion de facturas, contratos o formularios con baja calidad de imagen.
- Analisis de video para investigacion: con contexto ampliable a 1M tokens y alineacion texto-marca temporal, permite localizar eventos concretos en videos de horas y responder preguntas sobre ellos.
- Razonamiento espacial para robotica o IA encarnada: el grounding 2D/3D y la percepcion de oclusiones y puntos de vista son utiles en tareas de manipulacion y navegacion.
- Asistente de accesibilidad en macOS: al ejecutarse en MLX sobre Apple Silicon, puede integrarse en aplicaciones nativas que describan imagenes o lean documentos en pantalla sin depender de la nube.
- Clasificacion y moderacion de contenido visual: el reconocimiento amplio de objetos, productos y escenas permite filtrar o etiquetar imagenes en flujos de moderacion.

## Benchmarks y rendimiento
La model card de la cuantizacion publica metricas de fidelidad frente a la referencia BF16, no benchmarks de tareas estandar (MMLU, HumanEval, GSM8K, etc.). No se han publicado resultados de benchmarks de tarea en la informacion disponible para esta cuantizacion.

| Variante | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 6-bit | 3,44 GB | 0,003875 | 97,84 % | 0,002506 | 97,84 % | 0,002732 | 97,43 % | 6/7 |
| Xylolabs MLX 8-bit | 4,27 GB | 0,002275 | 98,22 % | 0,001722 | 98,20 % | 0,003709 | 97,69 % | no disponible |
| Xylolabs MLX 4-bit | 2,32 GB | 0,056242 | 88,06 % | 0,054782 | 89,84 % | 0,057289 | 88,00 % | no disponible |

La model card del modelo base incluye graficas de rendimiento multimodal y de texto puro para las variantes 4B y 8B, pero no se han transcrito valores numericos en la informacion proporcionada.

## Requisitos de hardware
- VRAM/memoria unificada estimada: el repo pesa 3,4 GB en 6 bits; en Apple Silicon se necesita memoria unificada suficiente para los pesos mas la cache KV y las activaciones del codificador de vision. Con contexto largo (256K), la cache KV crece de forma significativa y puede superar los 8-16 GB adicionales segun la longitud efectiva.
- GPU recomendadas: chips Apple M-series (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con al menos 8 GB de memoria unificada para contexto corto; 16 GB o mas para contexto medio; 32 GB o mas para contexto largo o video.
- Cabe en GPU de consumo: si, en equipos Apple Silicon; no esta pensado para GPU NVIDIA en este formato (MLX es especifico de Apple).
- Opciones de despliegue: mlx-lm (comando `mlx_lm.generate`), segun la model card; otras herramientas MLX del ecosistema Apple. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-VL-4B-Instruct-MLX-6bit | 4B | 256K (ampliable a 1M) | MLX safetensors 6-bit | apache-2.0 | Cuantizacion MLX para Apple Silicon, 3,44 GB |
| Xylolabs/Qwen3-VL-4B-Instruct-MLX-8bit | 4B | 256K (ampliable a 1M) | MLX safetensors 8-bit | apache-2.0 | Mayor fidelidad (top-1 98,22 %), 4,27 GB |
| Xylolabs/Qwen3-VL-4B-Instruct-MLX-4bit | 4B | 256K (ampliable a 1M) | MLX safetensors 4-bit | apache-2.0 | Menor tamano (2,32 GB) pero caida notable (top-1 88,06 %) |
| Qwen/Qwen3-VL-4B-Instruct (BF16) | 4B | 256K (ampliable a 1M) | safetensors BF16 | apache-2.0 | Modelo base de referencia, mayor peso y requisitos |

No se dispone de comparativas con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias
- La cuantizacion a 6 bits introduce una divergencia respecto a BF16 (KL 0,003875 en WikiText-2), aceptable pero no nula; en tareas sensibles a precision puede ser preferible la variante de 8 bits.
- El formato MLX es especifico de Apple Silicon; no es directamente ejecutable en GPU NVIDIA ni en CPU x86 sin conversiones adicionales.
- No se detallan sesgos conocidos en la informacion proporcionada; al ser un modelo entrenado con datos web a gran escala, es previsible que herede sesgos de esos datos.
- Riesgo de alucinacion presente como en cualquier LLM multimodal; las respuestas sobre imagenes o video deben verificarse en contextos criticos.
- La ventana de contexto de 256K-1M implica un consumo de memoria elevado en cache KV; en equipos con poca memoria unificada habra que limitar la longitud efectiva.
- La licencia apache-2.0 permite uso comercial, pero se recomienda revisar los avisos del modelo base Qwen3-VL-4B-Instruct por si existen condiciones adicionales no reflejadas en esta ficha.
- El recuento de parametros de la model card no esta verificado; el tamano del repo (3,4 GB) es el dato fiable para estimar memoria.
- No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K) para esta cuantizacion; las metricas disponibles son solo de fidelidad frente a BF16.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Variante 8-bit: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-MLX-8bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-MLX-4bit
- Guia de ejecucion: https://modelzoo.xylolabs.com/m/qwen3-vl-4b-instruct-mlx-6bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Chat Qwen: https://chat.qwenlm.ai/
- Referencias arXiv citadas en los tags: arxiv:2505.09388, arxiv:2502.13923, arxiv:2409.12191, arxiv:2308.12966
