# Xylolabs/Qwen3-VL-8B-Instruct-MLX-6bit

## Resumen

Qwen3-VL-8B-Instruct-MLX-6bit es una version cuantizada a 6 bits en formato MLX del modelo vision-lenguaje Qwen3-VL-8B-Instruct, desarrollado originalmente por el equipo Qwen de Alibaba. La conversion y cuantizacion corre a cargo de Xylolabs, que publica una familia de variantes (3, 4, 6 y 8 bits) orientadas a la inferencia eficiente en Apple Silicon mediante el framework MLX. El modelo resuelve tareas de image-text-to-text: comprension de imagenes y video combinada con generacion de texto, razonamiento y codigo.

El modelo base es un transformer denso de 8B parametros con arquitectura vision-lenguaje que incorpora innovaciones como Interleaved-MRoPE, DeepStack para fusion de caracteristicas ViT multinivel y alineacion texto-marca temporal para video. Soporta contexto nativo de 256K tokens ampliable a 1M, lo que lo hace adecuado para documentos largos y video de varias horas. La version cuantizada a 6 bits ocupa 7,09 GB en disco, frente a los 8,70 GB de la variante de 8 bits, manteniendo una fidelidad muy alta respecto al BF16 de referencia.

La relevancia de esta publicacion radica en que permite ejecutar un modelo vision-lenguaje de 8B en equipos con memoria unificada de Apple (MacBook Pro, Mac Studio) con perdida de calidad minima: la divergencia KL media frente a BF16 es de 0,002354 en WikiText-2 y el top-1 de acuerdo es del 97,72%. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso vision-lenguaje (Qwen3-VL), con Interleaved-MRoPE, DeepStack y alineacion texto-marca temporal |
| Parametros totales | 8B (modelo base Qwen3-VL-8B-Instruct) |
| Parametros activos | no aplica (arquitectura densa) |
| Longitud de contexto | 256K tokens nativos, ampliable a 1M |
| Tipos de cuantizacion | 6 bits (MLX); la familia incluye tambien 3, 4 y 8 bits |
| Idiomas soportados | no disponible (OCR soporta 32 idiomas segun la model card del base) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), libreria mlx |

## Arquitectura y entrenamiento

El modelo base Qwen3-VL-8B-Instruct es un transformer denso con un codificador visual ViT acoplado a un decodificador de lenguaje. Incorpora tres innovaciones tecnicas destacadas: Interleaved-MRoPE, que asigna frecuencias completas a lo largo de tiempo, anchura y altura para mejorar el razonamiento sobre video de horizonte largo; DeepStack, que fusiona caracteristicas ViT de multiples niveles para capturar detalles finos y mejorar la alineacion imagen-texto; y alineacion texto-marca temporal, que sustituye a T-RoPE para localizar eventos con precision temporal en video. La version cuantizada conserva la arquitectura intacta y solo modifica la precision de los pesos.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada. La model card del base menciona un pretraining visual mas amplio y de mayor calidad que permite "reconocerlo todo" (celebridades, anime, productos, puntos de referencia, flora y fauna). La cuantizacion de Xylolabs se valido midiendo divergencia KL y acuerdo top-1 frente a la referencia BF16 en WikiText-2, un conjunto de chat y un conjunto held-out, con resultados documentados en BENCHMARKS.md.

## Capacidades

- Generacion de texto y comprension lectora a nivel de LLM puro, con fusion texto-vision sin perdida.
- Percepcion y razonamiento visual: descripcion de imagenes, respuesta a preguntas visuales, analisis de escenas.
- Comprension de video de varias horas con indexacion de segundo nivel y recall completo.
- Percepcion espacial avanzada: posiciones de objetos, puntos de vista, oclusiones, grounding 2D y 3D para razonamiento espacial y IA encarnada.
- OCR ampliado a 32 idiomas, robusto en condiciones de poca luz, desenfoque e inclinacion, con mejor manejo de caracteres raros o antiguos y jerga.
- Generacion de codigo visual: produce Draw.io, HTML, CSS y JS a partir de imagenes o video.
- Agente visual: opera interfaces graficas de PC y movil, reconoce elementos, entiende funciones e invoca herramientas.
- Razonamiento STEM y matematico con analisis causal y respuestas basadas en evidencia.
- Soporte de tool calling y function calling (heredado del base Instruct).
- Capacidades de agente y razonamiento multi-paso.
- Modo thinking disponible en la edicion Thinking del base (esta variante es Instruct).

## Casos de uso

- Analisis de documentos escaneados en macOS: el modelo procesa facturas, contratos o formularios con OCR en 32 idiomas y contexto de 256K, extrayendo estructura y datos en un Mac Studio con memoria unificada suficiente para los 7,09 GB del checkpoint.
- Asistente de accesibilidad visual: descripcion en tiempo real de imagenes y video capturados por la camara, con grounding espacial 2D para indicar posiciones de objetos, ejecutable localmente en un MacBook Pro sin enviar datos a la nube.
- Automatizacion de tareas GUI: como agente visual que reconoce elementos de interfaz, entiende su funcion e invoca herramientas para completar flujos en aplicaciones de escritorio o moviles.
- Generacion de prototipos de interfaz: a partir de una captura o video de una app, produce codigo Draw.io, HTML, CSS o JS para reconstruir la UI, util en equipos de diseno que trabajan en entornos Apple.
- Analisis de video de vigilancia o deportivo: localizacion de eventos con marcas temporales precisas gracias a la alineacion texto-marca temporal y al contexto largo, con recall completo sobre horas de metraje.
- Procesamiento offline y privado de imagenes medicas o industriales: al ejecutarse localmente via MLX, los datos no salen del dispositivo, lo que facilita el cumplimiento de normativas de privacidad en entornos con requisitos estrictos.
- Investigacion en IA encarnada: uso del grounding 3D y la percepcion espacial para razonamiento espacial en robots o simuladores, con inferencia en hardware de consumo.

## Benchmarks y rendimiento

La model card de la version cuantizada proporciona metricas de fidelidad frente a BF16 (no benchmarks de tareas como MMLU o HumanEval):

| Variante | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX 6-bit | 7,09 GB | 0,002354 | 97,72% | 0,002118 | 97,98% | 0,001506 | 98,06% | 7/7 |
| MLX 8-bit | 8,70 GB | 0,001815 | 98,00% | 0,001494 | 98,39% | 0,001720 | 98,16% | - |
| MLX 4-bit | 4,72 GB | 0,024397 | 93,12% | 0,023631 | 93,02% | 0,019273 | 93,75% | - |
| MLX 3-bit | 4,315 GB | 0,085923 | 88,31% | 0,075547 | 88,67% | 0,065867 | 88,39% | 6/7 |

La model card del base incluye graficas de rendimiento multimodal y de texto puro (qwen3vl_4b_8b_vl_instruct.jpg y qwen3vl_4b_8b_text_instruct.jpg), pero no se proporcionan los valores numericos en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el checkpoint ocupa 7,09 GB en disco; en memoria unificada se requiere espacio adicional para el contexto KV y el codificador visual. Con contexto de 256K el consumo de KV crece de forma significativa y puede superar los 20-30 GB en funcion de la configuracion.
- GPU recomendadas: el formato MLX esta disenado para Apple Silicon (series M1, M2, M3, M4). No es compatible directamente con CUDA sin conversion a otro formato.
- Cabe en consumer GPU de Apple: si, en equipos con memoria unificada de 16 GB o superior para contextos moderados; para contexto largo se recomienda 32 GB o mas (Mac Studio, MacBook Pro M3/M4 Max).
- Opciones de despliegue: MLX (mlx_lm.generate), con posibilidad de convertir a GGUF para llama.cpp/Ollama o a safetensors para vLLM/TGI si se requiere otro backend, aunque no se documenta en la model card.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Xylolabs Qwen3-VL-8B-Instruct-MLX-6bit | 8B | 256K (1M expandible) | Apache 2.0 | MLX safetensors | Cuantizado 6 bits, 7,09 GB, optimizado para Apple Silicon |
| Xylolabs Qwen3-VL-8B-Instruct-MLX-8bit | 8B | 256K (1M expandible) | Apache 2.0 | MLX safetensors | 8,70 GB, mayor fidelidad (KL 0,001815), mas memoria |
| Xylolabs Qwen3-VL-8B-Instruct-MLX-4bit | 8B | 256K (1M expandible) | Apache 2.0 | MLX safetensors | 4,72 GB, menor fidelidad (KL 0,024397), top-1 93,12% |
| Qwen/Qwen3-VL-8B-Instruct (BF16) | 8B | 256K (1M expandible) | Apache 2.0 | safetensors | Referencia sin cuantizar, mayor requisito de memoria |

## Limitaciones y advertencias

- La cuantizacion a 6 bits introduce una divergencia pequena pero no nula frente a BF16 (KL 0,002354 en WikiText-2, top-1 97,72%); en tareas sensibles a la precision puede ser preferible la variante de 8 bits.
- El formato MLX limita el despliegue a hardware Apple Silicon; no es ejecutable directamente en GPUs NVIDIA o AMD sin conversion.
- Riesgo de alucinacion inherente al modelo base, especialmente en descripciones visuales de imagenes ambiguas o de baja calidad y en OCR de documentos deteriorados.
- El contexto de 256K consume memoria KV considerable; en equipos con 16 GB de memoria unificada puede ser necesario reducir la ventana efectiva.
- No se dispone de informacion sobre sesgos especificos del modelo base ni sobre evaluaciones de seguridad en la informacion proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los terminos del modelo base Qwen3-VL-8B-Instruct y las condiciones de uso de Qwen.
- El recuento de descargas (57) y likes (0) es bajo, lo que sugiere poca validacion comunitaria de esta variante concreta; conviene validar en el caso de uso propio antes de produccion.

## Enlaces

- Hugging Face (variante 6 bits): https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Variante 8 bits: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-MLX-8bit
- Variante 4 bits: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-MLX-4bit
- Variante 3 bits: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-MLX-3bit
- Benchmarks detallados: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-MLX-6bit/blob/main/BENCHMARKS.md
- Repositorio de cuantizacion Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Qwen Chat: https://chat.qwenlm.ai/
- Paper Qwen3-VL (referencia arXiv 2505.09388): https://arxiv.org/abs/2505.09388
- Paper Qwen2.5-VL (referencia arXiv 2502.13923): https://arxiv.org/abs/2502.13923
- Paper Qwen2-VL (referencia arXiv 2409.12191): https://arxiv.org/abs/2409.12191
- Paper Qwen-VL (referencia arXiv 2308.12966): https://arxiv.org/abs/2308.12966
