# Xylolabs/Qwen3-VL-4B-Instruct-MLX-3bit

## Resumen

Qwen3-VL-4B-Instruct-MLX-3bit es una cuantizacion en 3 bits en formato MLX del modelo Qwen3-VL-4B-Instruct de Alibaba Qwen, preparada por Xylolabs para ejecucion en Apple Silicon mediante la libreria `mlx-lm`. El modelo original es un vision-language model de 4.000 millones de parametros en arquitectura densa que procesa imagenes, video y texto, con una ventana de contexto nativa de 256.000 tokens ampliable a 1 millon.

Esta variante reduce el peso del checkpoint a 2,06 GB, lo que permite ejecutar un modelo multimodal en equipos con memoria unificada limitada (Mac con 8-16 GB de RAM unificada, por ejemplo). Es relevante porque las cuantizaciones de 3 bits por debajo de 4,5 bits por peso degradan la fidelidad numerica: la propia model card documenta una divergencia KL de 0,102 frente a la referencia BF16 y una tasa de acuerdo top-1 del 87,72 % en WikiText-2, muy inferior a las variantes de 4, 6 y 8 bits del mismo autor.

La ficha describe el modelo empaquetado y, cuando la informacion lo permite, las caracteristicas heredadas del modelo base Qwen3-VL-4B-Instruct. Los datos no disponibles se senalan explicitamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer denso con encoder ViT (Interleaved-MRoPE, DeepStack, Text-Timestamp Alignment) |
| Parametros totales | 4B (modelo base Qwen3-VL-4B-Instruct; recuento de parametros del repo sin verificar) |
| Parametros activos | No aplica (arquitectura densa, no MoE) |
| Longitud de contexto | 256K nativos, ampliable a 1M (segun model card del modelo base) |
| Tipos de cuantizacion | 3 bits (MLX), pesos de 2,06 GB; el autor publica tambien 4, 6 y 8 bits |
| Idiomas soportados | No disponible en la metadata del repo (el modelo base declara OCR en 32 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (`library_name: mlx`), repo de 2,1 GB |

## Arquitectura y entrenamiento

El modelo base Qwen3-VL-4B-Instruct es un transformer multimodal denso de la familia Qwen3-VL. El encoder visual integra tres innovaciones declaradas por el autor: Interleaved-MRoPE, que reparte las frecuencias de los embeddings posicionales entre tiempo, anchura y altura para modelar video de largo horizonte; DeepStack, que fusiona caracteristicas de varios niveles del ViT para alinear imagen y texto con mayor detalle; y Text-Timestamp Alignment, que sustituye al esquema T-RoPE para localizar eventos con marcas temporales precisas. El modelo base se distribuye en variantes Instruct y Thinking, y la ficha cubre la Instruct.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplico RLHF o DPO: no disponible en la informacion proporcionada. Respecto a la cuantizacion, Xylolabs convirtio y cuantizo los pesos desde Qwen/Qwen3-VL-4B-Instruct (commit `ebb281ec70b0`) a 3 bits en formato MLX, sin informar del algoritmo de cuantizacion, del grupo de cuantizacion ni de si se aplicaron tecnicas de recuperacion de precision (QAT, GPTQ, destilacion) mas alla de la referencia a un repositorio `tensix-bfp-gptq` en los enlaces de la model card.

## Capacidades

- Generacion de texto y razonamiento multimodal sobre imagenes, video y texto de entrada.
- Comprension de video de larga duracion con indexacion a nivel de segundo (heredado del modelo base, segun su model card).
- Percepcion espacial 2D y 3D: posiciones de objetos, puntos de vista y oclusiones, con grounding espacial orientado a IA encarnada.
- OCR en 32 idiomas, con robustez declarada ante baja iluminacion, desenfoque e inclinacion, incluyendo caracteres raros y vocabulario tecnico.
- Generacion de codigo visual: diagramas Draw.io, HTML, CSS y JavaScript a partir de imagenes o video.
- Capacidades de agente visual: reconocimiento de elementos en interfaces de PC y movil, invocacion de herramientas y ejecucion de tareas en varios pasos.
- Razonamiento STEM y matematico con justificacion causal y basada en evidencia.
- Capacidades multilingues y de entendimiento de texto equivalentes a las de un LLM de texto, segun el autor del modelo base.
- Tasa de acuerdo top-1 medida frente a BF16 en esta cuantizacion: 87,72 % en WikiText-2, 88,61 % en el conjunto de chat y 86,22 % en held-out (divergencia KL de 0,102170, 0,095687 y 0,080917 respectivamente).

## Casos de uso

- Automatizacion de interfaces de escritorio y movil en macOS: el modelo reconoce controles y elementos de UI, interpreta iconografia y puede emitir acciones de herramienta como parte de un agente local, aprovechando su cuantizacion de 2,06 GB para ejecutarse en un Mac sin servidor externo.
- Extraccion y estructura de documentos escaneados: OCR en 32 idiomas con soporte declarado para iluminacion baja, desenfoque e inclinacion, util para digitalizar facturas, formularios y archivos con caracteres poco frecuentes en un flujo local.
- Analisis de video de seguridad o grabaciones largas: el contexto nativo de 256K y la alineacion por marcas temporales permiten localizar eventos a nivel de segundo en clips extensos, aunque con la precision reducida propia de los 3 bits.
- Accesibilidad en macOS: descripcion de pantallas, lectura de imagenes en voz alta y respuesta a preguntas sobre capturas, integrable en aplicaciones Swift o Python que usen `mlx-lm`.
- Prototipado rapido de agentes visuales en equipos de desarrollo: coste de memoria muy bajo (2,06 GB) permite iterar sobre prompts y flujos multimodales en un portatil con memoria unificada de 8-16 GB.
- Clasificacion y etiquetado de imagenes a escala moderada en el propio equipo: la cuantizacion de 3 bits en formato MLX evita costes de API y permite procesar lotes por la noche en Apple Silicon.
- Generacion asistida de interfaces: dado un wireframe o captura, el modelo base puede producir HTML/CSS/JS o ficheros Draw.io; util como primer borrador en pipelines de prototipado.
- Percepcion espacial para robotica de bajo coste: el grounding 2D/3D heredado del modelo base permite prototipar tareas de manipulacion sin GPU dedicada, asumiendo la merma de precision de la cuantizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible para esta cuantizacion. La model card solo publica metricas de fidelidad numerica frente a la referencia BF16, que se recogen a continuacion.

| Variante | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| MLX 3-bit (esta) | 2,06 GB | 0,102170 | 87,72 % | 0,095687 | 88,61 % | 0,080917 | 86,22 % |
| MLX 4-bit | 2,32 GB | 0,056242 | 88,06 % | 0,054782 | 89,84 % | 0,057289 | 88,00 % |
| MLX 6-bit | 3,44 GB | 0,003875 | 97,84 % | 0,002506 | 97,84 % | 0,002732 | 97,43 % |
| MLX 8-bit | 4,27 GB | 0,002275 | 98,22 % | 0,001722 | 98,20 % | 0,003709 | 97,69 % |

La propia model card advierte que la variante de 3 bits esta por debajo de 4,5 bits por peso y se recomienda para entornos con memoria limitada.

## Requisitos de hardware

- VRAM/RAM unificada estimada para inferencia: el checkpoint ocupa 2,06 GB; con copias de trabajo en contexto corto, se puede estimar un uso total en torno a 4-6 GB, aunque no hay cifra oficial publicada. No disponible el consumo exacto.
- GPU recomendadas: Apple Silicon unicamente (M1, M2, M3, M4 y variantes Pro/Max/Ultra), ya que el formato MLX no funciona en CUDA.
- Cabida en GPU de consumo: si en Mac con memoria unificada de 8 GB o superior; la cuantizacion de 3 bits permite cargar el modelo en equipos de 8 GB con margen para contexto modesto. No es ejecutable en GPUs NVIDIA/AMD sin conversion previa a otro formato.
- Opciones de despliegue: `mlx-lm` (libreria oficial del autor y referenciada en la model card), runtime MLX. Para otro formato (GGUF, vLLM, TGI, Ollama) seria necesario reconvertir desde el modelo base.
- Latencia y throughput: no disponibles. El modelo base de 4B soporta contextos de 256K, pero a 3 bits y en Apple Silicon conviene medir en el equipo objetivo antes de fijar expectativas de produccion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs MLX 3-bit (esta) | 4B | 256K en base | MLX, 2,06 GB | Apache 2.0 | Hugging Face |
| Xylolabs MLX 4-bit | 4B | 256K en base | MLX, 2,32 GB | Apache 2.0 | Hugging Face |
| Xylolabs MLX 6-bit | 4B | 256K en base | MLX, 3,44 GB | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-VL-4B-Instruct | 4B | 256K nativos, 1M ampliable | safetensors BF16 | Apache 2.0 | Hugging Face |

No se han identificado en la informacion disponible comparativas frente a otros VLM de tamano similar (Llama 3.2 Vision 11B, Gemma 3, InternVL, etc.).

## Limitaciones y advertencias

- Compromiso fidelidad/memoria: la variante de 3 bits degrada la precision respecto a BF16 (tasa de acuerdo top-1 del 87,72 % en WikiText-2) y de forma muy sustancial frente a las variantes de 6 y 8 bits, que superan el 97 % en top-1. No se recomienda para tareas sensibles a errores de detalle en OCR, grounding o matematicas.
- Requiere Apple Silicon: es un artefacto MLX, no compatible con CUDA, ROCm ni CPU x86, lo que limita su despliegue a infraestructura Apple.
- Sesgos del modelo base: no se han documentado sesgos especificos en la informacion disponible, aunque el modelo hereda los del checkpoint Qwen3-VL-4B-Instruct, no analizados aqui.
- Alucinacion: la cuantizacion agresiva aumenta el riesgo de respuestas incorrectas, sobre todo en razonamiento visual detallado y OCR; conviene validar en piloto.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin restricciones copyleft relevantes; mantener los avisos de licencia y el aviso de origen de los pesos.
- Metadata incompleta: los idiomas soportados por el repo no estan declarados; el modelo base declara OCR en 32 idiomas y comprension multilingue de texto, pero no se ofrece lista de idiomas.
- Recuento de parametros sin verificar por el repositorio; el tamano declarado (4B) procede del nombre del modelo base.
- Sin datos oficiales de latencia, throughput ni consumo de memoria en contexto largo; en 256K o 1M tokens el uso de memoria crece de forma significativa y la cuantizacion de 3 bits puede no ser suficiente para mantener el contexto completo en memoria.
- Repositorio con pocas descargas (314) y cero likes en el momento de la consulta: menor validacion comunitaria que las variantes oficiales de Qwen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Variante MLX 4-bit: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-MLX-4bit
- Variante MLX 6-bit: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-MLX-6bit
- Variante MLX 8-bit: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-MLX-8bit
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-vl-4b-instruct-mlx-3bit/
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de cuantizacion del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Chat de Qwen: https://chat.qwenlm.ai/
- Papers citados en las etiquetas del repo: arxiv:2505.09388, arxiv:2502.13923, arxiv:2409.12191, arxiv:2308.12966
