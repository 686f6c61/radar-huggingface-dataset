# Xylolabs/Qwen3-VL-4B-Instruct-MLX-3bit

## Resumen

Qwen3-VL-4B-Instruct-MLX-3bit es una cuantizacion de 3 bits en formato MLX del modelo vision-lenguaje Qwen3-VL-4B-Instruct, desarrollado originalmente por el equipo Qwen de Alibaba. La publica el usuario Xylolabs, que aplica su propio pipeline de cuantizacion (tensix-bfp-gptq) para generar pesos ligeros orientados a inferencia en Apple Silicon. El resultado es un repositorio de 2,1 GB que contiene aproximadamente 4.022 millones de parametros en precision reducida, pensado para ejecutar un modelo multimodal en equipos con memoria unificada limitada.

El modelo base es un transformer denso de la familia Qwen3-VL, con capacidades de comprension de imagen, video y texto, contexto nativo de 256K tokens ampliable a 1M, y soporte de agentes visuales, OCR multilingue y generacion de codigo a partir de capturas. La version Instruct prioriza respuestas directas sin modo de razonamiento extendido, a diferencia de las variantes Thinking de la misma familia.

La relevancia de esta ficha concreta esta en la agresividad de la cuantizacion: 3 bits por peso con un tamano de 2,06 GB, lo que permite desplegar un VLM de 4B en Macs con 8-16 GB de memoria unificada. El autor publica metricas de divergencia KL frente a la referencia BF16 en GPU completa, lo que permite evaluar la perdida de calidad de forma objetiva antes de adoptarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso vision-lenguaje (Qwen3-VL), con Interleaved-MRoPE, DeepStack y alineacion texto-timestamp |
| Parametros totales | 4.022.468.096 (4B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 256K tokens nativo, ampliable a 1M (segun model card del modelo base) |
| Tipos de cuantizacion | 3 bits (esta version); el autor publica tambien variantes de 4, 6 y 8 bits |
| Idiomas soportados | no disponible en la informacion proporcionada (el modelo base declara soporte OCR en 32 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx) |

## Arquitectura y entrenamiento

El modelo base Qwen3-VL-4B-Instruct es un transformer denso que combina un codificador visual tipo ViT con un decodificador de lenguaje. Incorpora tres innovaciones arquitectonicas declaradas por el autor original: Interleaved-MRoPE, que asigna frecuencias posicionales completas a las dimensiones temporal, de anchura y de altura para mejorar el razonamiento sobre video de largo horizonte; DeepStack, que fusiona caracteristicas ViT de multiples niveles para afinar el alineamiento imagen-texto; y una alineacion texto-timestamp que sustituye a T-RoPE para localizar eventos con precision temporal en video.

No se dispone en la informacion proporcionada del numero de tokens de entrenamiento, la composicion exacta del dataset ni del detalle del pipeline de RLHF/DPO del modelo base. La model card original menciona un preentrenamiento visual mas amplio y de mayor calidad que generaciones anteriores, con mejoras en reconocimiento de celebridades, anime, productos, lugares y flora/fauna, y una expansion del OCR de 19 a 32 idiomas.

La cuantizacion la realiza Xylolabs con su pipeline tensix-bfp-gptq, que produce pesos MLX de 3 bits. El autor reporta metricas de divergencia KL frente a una referencia BF16 ejecutada en GPU completa, con un control de auto-KL de 0.000000, lo que indica que las cifras se miden contra el modelo sin cuantizar y no contra otra cuantizacion.

## Capacidades

- Generacion de texto y comprension lectora con calidad declarada equiparable a LLMs puros de similar tamano, segun el autor del modelo base.
- Comprension de imagenes: reconocimiento de objetos, escenas, productos, lugares, personajes y especies.
- Comprension de video con indexacion a nivel de segundo y recuperacion de informacion en videos de varias horas.
- OCR robusto en 32 idiomas, con tolerancia a baja iluminacion, desenfoque, inclinacion y caracteres raros o antiguos.
- Razonamiento espacial 2D y 3D: posiciones de objetos, puntos de vista, oclusiones y grounding para IA encarnada.
- Agente visual: reconocimiento de elementos de interfaz en GUI de PC y movil, comprension de su funcion e invocacion de herramientas.
- Generacion de codigo a partir de imagenes o video (Draw.io, HTML, CSS, JS).
- Razonamiento STEM y matematicas con analisis causal y respuestas basadas en evidencia.
- Soporte de conversacion multi-turno con contexto largo (256K nativo).
- Capacidad de tool calling / function calling heredada del modelo base (no detallada en la informacion disponible para esta cuantizacion).

## Casos de uso

- Automatizacion de interfaces en macOS: el modelo puede analizar capturas de pantalla de aplicaciones nativas, identificar botones y campos, y decidir la siguiente accion en un flujo de agente visual. Su tamano de 2,06 GB permite mantenerlo residente en memoria unificada mientras se ejecuta el resto del pipeline.
- Extraccion de datos de documentos escaneados: con OCR en 32 idiomas y contexto de 256K, se puede procesar un PDF largo o un lote de facturas en una sola pasada, manteniendo la estructura del documento y devolviendo JSON con los campos extraidos.
- Asistente de accesibilidad en local: descripcion de imagenes y video en tiempo real para usuarios con discapacidad visual, ejecutandose en un Mac sin enviar datos a la nube, lo que reduce el riesgo de privacidad.
- Analisis de video de vigilancia o grabaciones largas: la indexacion a nivel de segundo y el contexto de 256K permiten localizar eventos concretos ("cuando aparece el vehiculo rojo") en grabaciones de horas, con marcas temporales.
- Generacion de maquetas a partir de bocetos: dado un wireframe o una captura de una web, el modelo puede producir HTML/CSS/JS o ficheros Draw.io, util para prototipado rapido en equipos de diseno.
- Razonamiento sobre graficos y tablas en articulos cientificos: combinando vision y contexto largo, se pueden introducir figuras y el texto completo de un paper para obtener resumenes con referencias a los datos visuales.
- Prototipado de agentes encarnados o robotica de bajo coste: el grounding 3D y la comprension espacial permiten experimentar con planificacion basada en imagenes en un portatil Apple Silicon antes de pasar a hardware mayor.

## Benchmarks y rendimiento

La model card de esta cuantizacion proporciona metricas de fidelidad frente al modelo BF16 de referencia, no benchmarks de tareas estandar. Se reproducen a continuacion:

| Metrica | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | Answer check | Tamano |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX 3-bit (esta version) | 0.102170 | 87.72% | 0.095687 | 88.61% | 0.080917 | 86.22% | 6/7 | 2.06 GB |
| MLX 4-bit | 0.056242 | 88.06% | 0.054782 | 89.84% | 0.057289 | 88.00% | no disponible | 2.32 GB |
| MLX 6-bit | 0.003875 | 97.84% | 0.002506 | 97.84% | 0.002732 | 97.43% | no disponible | 3.44 GB |
| MLX 8-bit | 0.002275 | 98.22% | 0.001722 | 98.20% | 0.003709 | 97.69% | no disponible | 4.27 GB |

La model card del modelo base incluye graficos de rendimiento multimodal y de texto puro para las variantes 4B y 8B, pero no se proporcionan los valores numericos en la informacion disponible. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, MMMU) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 2,06 GB de pesos; con overhead de activaciones y cache KV, se recomienda al menos 4-6 GB de memoria unificada para contexto moderado, y mas para contexto de 256K.
- GPU compatibles: exclusivamente Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante MLX. No es compatible con CUDA ni con GPUs NVIDIA/AMD de forma nativa.
- Cabe en consumer: si, en cualquier Mac con 8 GB o mas de memoria unificada; en 16 GB se puede usar contexto largo con holgura.
- Opciones de despliegue: runtime MLX (mlx-lm / mlx-vlm), con soporte de carga de safetensors MLX. No es compatible con vLLM, llama.cpp, Ollama ni TGI en su forma actual.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-VL-4B-Instruct-MLX-3bit (esta ficha) | 4B | 256K (1M ampliable) | 3 bits MLX | Apache 2.0 | Hugging Face, MLX |
| Qwen3-VL-4B-Instruct-MLX-4bit (mismo autor) | 4B | 256K (1M ampliable) | 4 bits MLX | Apache 2.0 | Hugging Face, MLX |
| Qwen3-VL-4B-Instruct (original) | 4B | 256K (1M ampliable) | BF16 | Apache 2.0 | Hugging Face, Transformers |
| Qwen3-VL-8B-Instruct (original) | 8B | 256K (1M ampliable) | BF16 | Apache 2.0 | Hugging Face, Transformers |

La comparativa directa con alternativas de otros fabricantes (p. ej. Llama 3.2 Vision, Gemma 3, InternVL) no esta disponible en la informacion proporcionada. La eleccion entre la variante de 3 y 4 bits depende del presupuesto de memoria: la de 4 bits ocupa 2,32 GB y mejora el top-1 en WikiText-2 de 87,72% a 88,06%, con una KL aproximadamente la mitad.

## Limitaciones y advertencias

- La cuantizacion a 3 bits degrada la calidad de forma notable: la KL en WikiText-2 es 0.102 frente a 0.002 del 8-bit, y el top-1 cae por debajo del 88%. El propio autor la etiqueta como "below 4.5 bits per weight: for memory-limited use", es decir, para escenarios con restriccion de memoria, no como opcion por defecto.
- El "answer check" de 6/7 indica que al menos una respuesta de control falla en esta cuantizacion, lo que sugiere riesgo de errores en tareas sensibles a la precision.
- Riesgo de alucinacion inherente a los VLM de 4B, especialmente en OCR de documentos densos, tablas complejas y razonamiento matematico de varios pasos.
- Sesgos: no se documentan sesgos especificos en la informacion disponible; el modelo base hereda los sesgos de su dataset de preentrenamiento, no detallado.
- Limitaciones de idioma: la lista de idiomas soportados no esta disponible para esta cuantizacion; el modelo base declara OCR en 32 idiomas, pero el rendimiento fuera de ingles y chino puede ser inferior.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene conservar los avisos de licencia y verificar las condiciones del modelo base y del pipeline de cuantizacion.
- Compatibilidad: solo funciona en Apple Silicon con MLX; no se puede desplegar en servidores con GPU NVIDIA sin reconvertir los pesos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026; no hay evidencia de uso en produccion ni validacion independiente de las metricas del autor.
- No se dispone de informacion sobre el proceso de calibracion del pipeline tensix-bfp-gptq ni sobre posibles sesgos introducidos por la cuantizacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Variante 4-bit del mismo autor: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-MLX-4bit
- Variante 6-bit del mismo autor: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-MLX-6bit
- Variante 8-bit del mismo autor: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-MLX-8bit
- Repositorio del pipeline de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Chat oficial de Qwen: https://chat.qwenlm.ai/
- Paper Qwen3-VL (arxiv:2505.09388): https://arxiv.org/abs/2505.09388
- Paper Qwen2.5-VL (arxiv:2502.13923): https://arxiv.org/abs/2502.13923
- Paper Qwen2-VL (arxiv:2409.12191): https://arxiv.org/abs/2409.12191
- Paper Qwen-VL (arxiv:2308.12966): https://arxiv.org/abs/2308.12966
