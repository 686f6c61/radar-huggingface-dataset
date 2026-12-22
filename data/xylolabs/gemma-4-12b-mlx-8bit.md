# Xylolabs/gemma-4-12B-MLX-8bit

## Resumen

`Xylolabs/gemma-4-12B-MLX-8bit` es una conversión cuantizada a 8 bits en formato MLX de `google/gemma-4-12B`, el modelo multimodal de 12.000 millones de parámetros de la familia Gemma 4 desarrollada por Google DeepMind. El modelo original combina comprensión de texto, imagen, audio y vídeo sin codificadores externos (arquitectura "unified", encoder-free) y está pensado para ejecución local en dispositivos de consumo. Esta variante de Xylolabs empaqueta los pesos en MLX para su uso con `mlx-lm` en hardware Apple Silicon, reduciendo el tamaño del repositorio a 12,7 GB.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 12B con capacidad multimodal nativa y ventana de contexto de hasta 256K tokens en equipos con memoria unificada de Apple, sin depender de CUDA ni de infraestructura en la nube. La cuantización a 8 bits mantiene una fidelidad muy alta respecto a los pesos BF16 originales (KL de 0,004251 en WikiText-2 y 97,52 % de acuerdo top-1), lo que la convierte en una opción práctica para prototipado e inferencia local en macOS.

La licencia declarada es Apache 2.0, heredada del modelo base, lo que facilita su uso comercial y su redistribución con atribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 4 "unified" (multimodal encoder-free, transformer); variante densa de 12B |
| Parametros totales | 12B (según nombre del modelo base; recuento no verificado) |
| Parametros activos | No aplica (variante densa; la familia incluye también MoE 26B A4B) |
| Longitud de contexto | Hasta 256K tokens (modelos medios de la familia Gemma 4) |
| Tipos de cuantizacion | 8-bit (esta variante); el autor publica además 6-bit, 4-bit y 3-bit |
| Idiomas soportados | Más de 140 idiomas (según model card del modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (librería `mlx-lm`) |
| Tamano del repo | 12,7 GB |
| Modalidades de entrada | Texto, imagen, audio y vídeo (nativo, sin encoders separados) |
| Modalidades de salida | Texto |

## Arquitectura y entrenamiento

El modelo base `google/gemma-4-12B` pertenece a la familia Gemma 4 de Google DeepMind, que incluye variantes densas y Mixture-of-Experts (E2B, E4B, 12B, 26B A4B y 31B). La característica diferencial de la versión 12B es su enfoque multimodal "unified" y encoder-free: procesa texto, imagen, audio y vídeo de forma nativa sin codificadores independientes, lo que reduce el tamaño de despliegue y simplifica la ejecución local. El modelo incorpora modos de razonamiento configurables (etiquetas think) y soporte nativo del rol `system` en las conversaciones.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card del modelo base menciona mejoras en benchmarks de código y capacidades agénticas, así como function calling nativo, pero no se incluyen cifras concretas de entrenamiento.

La conversión de Xylolabs aplica cuantización a 8 bits sobre los pesos MLX BF16 del modelo original. Según las métricas publicadas por el autor, la pérdida de fidelidad es mínima: KL de 0,004251 y 97,52 % de acuerdo top-1 en WikiText-2, y KL de 0,002580 y 98,00 % en el conjunto de chat.

## Capacidades

- Generación de texto en más de 140 idiomas.
- Razonamiento con modos de pensamiento configurables (etiquetas think).
- Comprensión de imagen con soporte de relación de aspecto y resolución variables.
- Comprensión de audio y vídeo de forma nativa (sin encoders externos).
- Generación de código y matemáticas, con mejoras declaradas en benchmarks de programación.
- Soporte nativo de function calling y tool calling.
- Capacidades agénticas y razonamiento multi-paso para agentes autónomos.
- Soporte nativo del rol `system` para conversaciones estructuradas.
- Contexto largo de hasta 256K tokens para documentos extensos y conversaciones multi-turno.

## Casos de uso

- **Asistente local en macOS**: ejecución con `mlx-lm` en Apple Silicon para un asistente de texto y razonamiento que no envía datos a la nube, aprovechando la ventana de 256K tokens para mantener contexto de conversaciones largas.
- **Análisis de documentos extensos**: resumen y extracción de información de contratos, informes o expedientes de hasta 256K tokens, con preguntas y respuestas sobre el contenido.
- **Procesamiento de audio y transcripción semántica**: al aceptar audio de forma nativa, el modelo puede analizar grabaciones de reuniones o llamadas para generar resúmenes y extraer acciones sin un pipeline ASR separado.
- **Comprensión de vídeo para revisión de contenido**: análisis de clips para etiquetado, descripción o detección de escenas, útil en flujos de moderación o archivado.
- **Generación de código en entornos de desarrollo locales**: con function calling nativo, puede integrarse en asistentes de IDE o scripts de automatización que invocan herramientas y APIs.
- **Agentes autónomos multi-paso**: construcción de agentes que planifican, llaman a herramientas y razonan sobre resultados intermedios gracias al modo de pensamiento configurable y al soporte de `system`.
- **Atención al cliente multilingüe**: gestión de conversaciones multi-turno en más de 140 idiomas con contexto largo para historiales de cliente.
- **Prototipado de aplicaciones multimodales en Apple Silicon**: validación rápida de ideas que combinan texto, imagen y audio en un único modelo sin infraestructura GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí publica métricas de fidelidad de la cuantización frente a los pesos MLX BF16 del modelo base:

| Variante | Tamano (GB) | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 12,652 | 0,004251 | 97,52 % | 0,002580 | 98,00 % | 0,006829 | 97,16 % |
| Xylolabs MLX 6-bit | 10,107 | 0,005160 | 96,69 % | 0,003740 | 97,55 % | 0,008998 | 96,33 % |
| Xylolabs MLX 4-bit | 6,896 | 0,054240 | 91,54 % | 0,036347 | 92,49 % | 0,075444 | 88,82 % |
| Xylolabs MLX 3-bit | 5,978 | 0,179380 | 85,35 % | 0,119189 | 87,04 % | 0,208921 | 83,25 % |

La variante de 8 bits es la que menor divergencia presenta respecto a BF16, con un acuerdo top-1 superior al 97 % en los tres conjuntos evaluados.

## Requisitos de hardware

- **VRAM/memoria unificada estimada**: el repositorio ocupa 12,7 GB; se recomienda al menos 16 GB de memoria unificada para cargar los pesos y dejar margen para el contexto KV (que crece con la ventana de 256K tokens).
- **GPU recomendadas**: hardware Apple Silicon (series M1, M2, M3 y M4, con preferencia por configuraciones Pro/Max/Ultra). No es compatible con CUDA; para GPU NVIDIA sería necesario usar los pesos originales o una conversión GGUF/safetensors estándar.
- **¿Cabe en GPU de consumo?**: sí, en equipos Apple con 16 GB o más de memoria unificada. En GPUs NVIDIA de consumo no aplica este formato.
- **Opciones de despliegue**: `mlx-lm` (versión 0.32.2 recomendada por el autor) mediante `mlx_lm.generate`. Para otros entornos habría que recurrir al modelo base `google/gemma-4-12B` con vLLM, TGI o llama.cpp.
- **Latencia y throughput**: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodalidad | Licencia | Formato |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-12B-MLX-8bit | 12B | 256K | Texto, imagen, audio, vídeo | Apache 2.0 | MLX 8-bit |
| Xylolabs/gemma-4-12B-MLX-6bit | 12B | 256K | Texto, imagen, audio, vídeo | Apache 2.0 | MLX 6-bit |
| Xylolabs/gemma-4-12B-MLX-4bit | 12B | 256K | Texto, imagen, audio, vídeo | Apache 2.0 | MLX 4-bit |
| google/gemma-4-12B (base) | 12B | 256K | Texto, imagen, audio, vídeo | Apache 2.0 | Safetensors BF16 |

Las variantes de 6, 4 y 3 bits del mismo autor ofrecen un compromiso entre tamaño y fidelidad: la de 6 bits reduce el tamaño a 10,1 GB con un acuerdo top-1 del 96,69 %, mientras que la de 4 bits baja a 6,9 GB pero con un acuerdo top-1 del 91,54 %. La versión de 8 bits es la más fiel de las cuantizadas y la más adecuada cuando la memoria lo permite.

## Limitaciones y advertencias

- **Sesgos**: no se documentan sesgos específicos en la información disponible; como todo modelo entrenado con datos web, puede reflejar sesgos de género, culturales o lingüísticos.
- **Alucinación**: riesgo presente en tareas de generación abierta, especialmente con contexto muy largo; conviene validar salidas en producción.
- **Idiomas**: aunque se declaran más de 140 idiomas, el rendimiento puede variar significativamente entre ellos; no se aportan métricas por idioma.
- **Restricciones de licencia**: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; debe conservarse el archivo `LICENSE` y el `NOTICE` del autor.
- **Compatibilidad**: los pesos están en formato MLX y solo funcionan con `mlx-lm` en Apple Silicon; no son directamente utilizables en CUDA, vLLM o llama.cpp.
- **Contexto largo**: la ventana de 256K tokens consume memoria KV considerable; en equipos con 16 GB puede ser necesario limitar el contexto efectivo.
- **Recuento de parámetros**: el tamaño de 12B proviene del nombre del modelo base y no ha sido verificado; no debe inferirse VRAM exacta a partir de él.
- **Modelo derivado**: al ser una cuantización, cualquier limitación del modelo base `google/gemma-4-12B` se hereda, y la cuantización a 8 bits introduce una pequeña pérdida de precisión (KL de 0,004251).

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-12B-MLX-8bit
- Modelo base: https://huggingface.co/google/gemma-4-12B
- Guía de ejecución del Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/gemma-4-12b-mlx-8bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Variante 6-bit: https://huggingface.co/Xylolabs/gemma-4-12B-MLX-6bit
- Variante 4-bit: https://huggingface.co/Xylolabs/gemma-4-12B-MLX-4bit
- Variante 3-bit: https://huggingface.co/Xylolabs/gemma-4-12B-MLX-3bit
- Colección Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/introducing-gemma-4-12B/
- Documentación de Gemma: https://ai.google.dev/gemma/docs/core
- Informe técnico (arXiv): https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
