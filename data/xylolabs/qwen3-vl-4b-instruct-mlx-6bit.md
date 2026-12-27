# Xylolabs/Qwen3-VL-4B-Instruct-MLX-6bit

## Resumen

Qwen3-VL-4B-Instruct-MLX-6bit es una cuantizacion en 6 bits del modelo multimodal Qwen/Qwen3-VL-4B-Instruct, publicada por Xylolabs en formato MLX para su ejecucion en hardware de Apple (silicio M). El modelo original pertenece a la familia Qwen3-VL de Alibaba, disenada para tareas de comprension y generacion de texto e imagen (pipeline image-text-to-text), con arquitectura densa de 4.000 millones de parametros y soporte nativo de contexto de 256K tokens ampliable hasta 1M segun la model card original.

La relevancia de esta release concreta reside en su empaquetado: reduce el peso del repositorio a 3,44 GB frente a los 4,27 GB de la variante 8-bit y los 2,32 GB de la 4-bit del mismo autor, manteniendo una divergencia KL de 0,003875 frente a la referencia BF16 y un 97,84 % de coincidencia top-1 en WikiText-2. Esto la convierte en una opcion intermedia para entornos con memoria unificada limitada en macOS, donde la cuantizacion 8-bit puede resultar excesiva y la 4-bit degrada apreciablemente la fidelidad.

La licencia Apache 2.0 se mantiene, sin restricciones de uso comercial conocidas mas alla de los terminos de dicha licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal vision-language (dense) derivada de Qwen3-VL, con Interleaved-MRoPE, DeepStack y Text-Timestamp Alignment |
| Parametros totales | 4B (segun nombre del modelo base); recuento detallado no disponible |
| Parametros activos | No aplica (arquitectura densa) |
| Longitud de contexto | 256K nativos, ampliable a 1M (segun model card del modelo base) |
| Tipos de cuantizacion | 6-bit (MLX); el autor publica tambien variantes 8-bit y 4-bit |
| Idiomas soportados | Texto: no disponible. OCR: 32 idiomas segun la model card del base |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors para MLX (libreria mlx) |

## Arquitectura y entrenamiento

El modelo base Qwen3-VL-4B-Instruct emplea una arquitectura transformer multimodal densa con mejoras especificas para vision y video: Interleaved-MRoPE (asignacion de frecuencias completas sobre tiempo, ancho y alto), DeepStack (fusion de caracteristicas ViT de multiples niveles para alinear imagen y texto con mayor detalle) y Text-Timestamp Alignment, que sustituye a T-RoPE para localizacion temporal precisa de eventos en video. No es una arquitectura MoE; segun el tag y la nomenclatura del modelo, se trata de una variante densa de 4B parametros.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO en la model card proporcionada. La cuantizacion 6-bit realizada por Xylolabs se apoya en una metodologia descrita como Tensor-BFP-GPTQ (segun el repositorio tensix-bfp-gptq referenciado en los recursos graficos), con evaluacion comparativa frente a la referencia BF16 mediante divergencia KL en WikiText-2, conjunto de chat y conjunto held-out. La model card menciona etiquetas think en referencia a la variante Thinking del modelo base, pero esta release corresponde a la edicion Instruct, sin modo de razonamiento extendido.

## Capacidades

- Generacion de texto e imagen-a-texto (pipeline image-text-to-text).
- Comprension visual avanzada: percepcion espacial, oclusiones y puntos de vista, con grounding 2D y 3D segun la model card del base.
- Actuacion como agente visual: opera interfaces graficas de PC y movil, reconoce elementos, comprende funciones e invoca herramientas.
- Generacion de codigo visual: produce codigo Draw.io, HTML, CSS y JavaScript a partir de imagenes o videos.
- Comprension de video de larga duracion con indexacion a nivel de segundo (segun la model card del base).
- OCR en 32 idiomas, robusto ante baja luminosidad, desenfoque, inclinacion y caracteres raros o antiguos.
- Razonamiento multimodal en STEM y matematicas.
- Capacidades de chat conversacional multi-turno con contexto largo.
- Soporte de function calling y tool calling segun las capacidades atribuidas al modelo base (no detallado en esta release especifica).
- Idiomas de texto: no disponible en la informacion proporcionada.

## Casos de uso

- Automatizacion de atencion al cliente con tolerancia a imagenes: el modelo puede gestionar conversaciones multi-turno en las que el usuario adjunte capturas de pantalla o fotos de productos, gracias a su soporte nativo de entrada image-text-to-text y a la ventana de 256K tokens del modelo base.
- Agente de automatizacion de GUI en macOS: al estar empaquetado en MLX, puede ejecutarse localmente en un Mac para reconocer elementos de interfaz, comprender su funcion e invocar herramientas sobre aplicaciones de escritorio, sin enviar capturas a servicios externos.
- Generacion de diagramas y prototipos web a partir de bocetos: convierte imagenes o capturas en codigo Draw.io, HTML, CSS o JavaScript, integrable en flujos de trabajo de diseno a codigo.
- Procesamiento de documentos con OCR multilingue: extrae texto de documentos escaneados en 32 idiomas, incluidos casos con baja calidad, desenfoque o inclinacion, y reconstruye estructuras de documentos largos.
- Analisis de video con localizacion temporal: aprovecha el alineamiento texto-marca de tiempo del base para responder preguntas sobre eventos en videos de larga duracion con indexacion a nivel de segundo.
- Razonamiento STEM asistido por imagen: interpreta diagramas, graficos y ecuaciones en imagenes para resolver problemas matematicos o fisicos, con la precision numerica suficiente para usos de asistencia educativa.
- Asistente multimodal offline en portatiles Apple: al ocupar 3,44 GB en disco y ejecutarse via mlx_lm, es viable en MacBooks con memoria unificada de 16 GB o superior sin conexion a red.

## Benchmarks y rendimiento

Resultados de fidelidad frente a la referencia BF16 publicados por Xylolabs:

| Variante | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 6-bit | 3,44 GB | 0,003875 | 97,84 % | 0,002506 | 97,84 % | 0,002732 | 97,43 % | 6/7 |
| Xylolabs MLX 8-bit | 4,27 GB | 0,002275 | 98,22 % | 0,001722 | 98,20 % | 0,003709 | 97,69 % | no disponible |
| Xylolabs MLX 4-bit | 2,32 GB | 0,056242 | 88,06 % | 0,054782 | 89,84 % | 0,057289 | 88,00 % | no disponible |

No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la informacion disponible para esta release. La model card del modelo base incluye graficas de rendimiento multimodal y de texto puro, pero sin valores numericos extraibles.

## Requisitos de hardware

- Peso en disco de la cuantizacion 6-bit: 3,44 GB (tamano del repositorio: 3,4 GB).
- VRAM o memoria unificada estimada para inferencia: entorno a 4 a 5 GB en funcion del overhead del runtime y la longitud de contexto, no confirmado en la informacion disponible.
- Hardware objetivo: Apple Silicon (series M1, M2, M3, M4) mediante el framework MLX. No es ejecutable en GPUs NVIDIA o AMD sin reconversion a otro formato.
- Cabe en MacBooks con 8 GB de memoria unificada para prompts cortos; 16 GB o mas recomendable para contexto largo o entrada de imagen de alta resolucion.
- Opciones de despliegue: `mlx_lm.generate` y la libreria ml-explore/mlx-lm. No es compatible directamente con vLLM, llama.cpp, Ollama o TGI en su formato actual, ya que requiere los pesos MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Rendimiento relativo frente a BF16 |
|---|---|---|---|---|---|
| Xylolabs Qwen3-VL-4B-Instruct-MLX-6bit | 4B (dense) | 256K (1M expandible) | MLX safetensors | Apache 2.0 | KL WikiText-2 0,003875; top-1 97,84 % |
| Xylolabs Qwen3-VL-4B-Instruct-MLX-8bit | 4B (dense) | 256K (1M expandible) | MLX safetensors | Apache 2.0 | KL 0,002275; top-1 98,22 %; 4,27 GB |
| Xylolabs Qwen3-VL-4B-Instruct-MLX-4bit | 4B (dense) | 256K (1M expandible) | MLX safetensors | Apache 2.0 | KL 0,056242; top-1 88,06 %; 2,32 GB |
| Qwen/Qwen3-VL-4B-Instruct (BF16 original) | 4B (dense) | 256K (1M expandible) | safetensors | Apache 2.0 | Referencia |

La comparativa natural de esta release son las otras cuantizaciones MLX del mismo autor: la 6-bit ocupa un punto intermedio de tamano (3,44 GB) con una perdida de fidelidad significativamente menor que la 4-bit y solo ligeramente superior a la 8-bit, a cambio de un 20 % menos de peso en disco.

## Limitaciones y advertencias

- Es una cuantizacion intencionada: la divergencia KL de 0,003875 y la coincidencia top-1 del 97,84 % implican degradacion no nula frente al modelo BF16, perceptible en tareas de precision extrema como razonamiento matematico o codigo complejo.
- La cuantizacion 4-bit del mismo linaje cae a 88,06 % de top-1: la eleccion de 6-bit evita ese salto, pero no elimina el riesgo de alucinacion en tareas sensibles.
- Restriccion de plataforma: los pesos en formato MLX solo se ejecutan con el framework MLX en Apple Silicon. No hay garantia de equivalencia funcional en otros runtimes sin reconversion.
- El modelo es de tipo Instruct, no Thinking: no dispone del modo de razonamiento extendido de la variante Qwen3-VL-Thinking.
- Sesgos del modelo base: no se describen en la informacion proporcionada, pero cualquier modelo entrenado sobre datos web hereda sesgos de esos datos; conviene auditar en aplicaciones de produccion.
- Comportamiento multilingue de texto: no disponible; solo se documenta OCR en 32 idiomas.
- Licencia Apache 2.0: permite uso comercial, con obligacion de conservar avisos de licencia y sin garantias.
- El autor indica que el recuento de parametros de meta no esta verificado; no conviene inferir tamano de pesos ni VRAM a partir de ese dato sin verificacion adicional.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-MLX-6bit
- Modelo base Qwen/Qwen3-VL-4B-Instruct: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Variante 8-bit del mismo autor: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-MLX-8bit
- Variante 4-bit del mismo autor: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-MLX-4bit
- Guia de ejecucion en Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/qwen3-vl-4b-instruct-mlx-6bit/
- Libreria ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de cuantizacion tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Chat Qwen: https://chat.qwenlm.ai/
- Papeles referenciados en los tags (arXiv): 2505.09388, 2502.13923, 2409.12191, 2308.12966
