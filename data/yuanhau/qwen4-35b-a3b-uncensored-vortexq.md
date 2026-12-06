# yuanhau/Qwen4-35B-A3B-Uncensored-VortexQ

## Resumen

Qwen4-35B-A3B-Uncensored-VortexQ es una compresión de muy bajo bit de un modelo multimodal de la familia Qwen4, concretamente de la variante sin censura `OpenUncensored/Qwen4-35B-A3B-Uncensored`, publicada por el usuario yuanhau en diciembre de 2026. El resultado es un paquete de tres artefactos (backbone de texto MoE de 35B parámetros totales, encoder de visión ViT de 27 capas y una tabla N-gram PLE) que se ejecuta mediante un motor nativo propio en C++17/CUDA llamado VortexQ, sin dependencia de PyTorch, vLLM, llama.cpp ni cuBLAS.

El interés del modelo no reside en la arquitectura base (heredada de Qwen4, con mezcla de expertos y capacidades de visión) sino en el esquema de compresión VortexQ v2 Turbo: cuantización vectorial con rotación de Hadamard que reduce el backbone de texto a 7,50 GiB (1,625 bits por peso en los expertos, 2,125 bpw en embeddings y bordes, 4,25 bpw en atención y cabeza) y el encoder visual a 430 MiB en INT8. Esto permite servir un modelo de 35B parámetros con visión y dos contextos de 64K en una GPU consumer de 12 GB, algo que con cuantizaciones convencionales de 4 bits no sería viable.

La relevancia actual es doble: por un lado demuestra que la compresión extrema por cuantización vectorial puede llevar modelos MoE multimodales a hardware de gama media; por otro, la variante "Uncensored" implica que el modelo base ha sido desalineado deliberadamente, con las implicaciones de seguridad que ello conlleva. La licencia declarada es Apache 2.0 y los idiomas soportados son inglés y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (backbone de texto Qwen4 + encoder ViT de 27 capas); compresión VortexQ v2 Turbo con cuantización vectorial y rotación de Hadamard |
| Parametros totales | 35B (backbone de texto) + encoder ViT + tabla N-gram PLE de 160M filas |
| Parametros activos | 3B (nomenclatura A3B del modelo base) |
| Longitud de contexto | Hasta 65.536 tokens por slot, con 2 slots simultáneos (`--slots 2 -c 65536`); modo texto por defecto 4.096 tokens |
| Tipos de cuantizacion | VortexQ v2 Turbo: 1,625 bpw (H8-VQ15) en expertos, 2,125 bpw en embeddings y bordes, 4,25 bpw en atención/HC/cabeza; ViT en INT8; tabla N-gram en INT4; KV cache INT4 |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Propietario VortexQ: `.vxq` (backbone de texto, 7,50 GiB), `.vxv` (encoder de visión, 430 MiB), `.int4` (tabla N-gram, 10,13 GiB) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) de la familia Qwen4 con 35B parámetros totales y 3B activos, al que se añade un encoder de visión ViT de 27 capas con merger para dar soporte image-text-to-text. Sobre esa base, el autor aplica el esquema VortexQ v2 Turbo: cuantización vectorial (vector quantization) combinada con una transformación de Hadamard para redistribuir la energía de los pesos antes de cuantizar, lo que permite bajar a 1,625 bits por peso en las capas de expertos manteniendo una calidad declarada utilizable. La atención, la cabeza de salida y las capas de conexión se mantienen a mayor precisión (4,25 bpw) por su sensibilidad.

Un elemento arquitectónico destacable es la tabla N-gram PLE (probablemente "Positional Language Embedding" o un mecanismo de lookup de n-gramas) de 160M filas en INT4, que se mapea en memoria del host (host-mmap) y no consume VRAM en GPU. El motor VortexQ es un binario nativo de 1,6 MB en C++17/CUDA que implementa toda la inferencia, incluyendo decodificación con KV cache INT4 y soporte de múltiples slots de contexto. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base; la model card no detalla el proceso de alineación (más allá de la etiqueta "uncensored", que indica la ausencia deliberada de él).

## Capacidades

- Generación de texto en inglés y chino.
- Razonamiento y respuesta a instrucciones, heredado del modelo base Qwen4.
- Comprensión de imágenes (image-text-to-text) mediante el encoder ViT de 27 capas: descripción de imágenes, respuesta a preguntas visuales y tareas multimodales.
- Procesamiento de contexto largo: hasta 65.536 tokens por slot con dos slots concurrentes, útil para documentos extensos o conversaciones multi-turno.
- Ejecución en hardware consumer de 12 GB gracias a la compresión extrema.
- Inferencia nativa sin dependencias de frameworks pesados (sin PyTorch, vLLM, llama.cpp ni cuBLAS).
- El modelo base es una variante "uncensored", por lo que no aplica rechazo de peticiones ni filtros de seguridad predefinidos.
- No se documenta soporte de tool calling, function calling ni modo de razonamiento explícito (thinking mode) en la información disponible.

## Casos de uso

- **Asistente multimodal en GPU consumer**: desplegar un modelo de 35B con visión en una RTX 3060 de 12 GB para tareas de descripción de imágenes, OCR asistido o respuesta a preguntas sobre capturas y fotografías, aprovechando los 9,00 GiB de VRAM en modo visión con dos contextos de 64K.
- **Procesamiento de documentos largos**: analizar contratos, informes o artículos de hasta 64K tokens por slot con dos flujos simultáneos, útil para pipelines de extracción y resumen en los que el contexto largo evita el troceado agresivo.
- **Atención al cliente automatizada**: gestionar conversaciones multi-turno con contexto extenso en inglés o chino, con la ventaja de que el motor VortexQ mantiene dos sesiones independientes en paralelo en la misma GPU.
- **Investigación en compresión de modelos**: servir como banco de pruebas reproducible para estudiar el impacto de la cuantización vectorial a 1,625 bpw en la calidad de un MoE de 35B, comparando contra el modelo base sin comprimir.
- **Despliegue en entornos con restricciones de dependencias**: el binario nativo de 1,6 MB sin PyTorch ni cuBLAS facilita su integración en sistemas embebidos, contenedores mínimos o entornos donde instalar el stack de ML completo no es viable.
- **Generación de contenido sin filtros**: la variante uncensored permite trabajar con temáticas que los modelos alineados rechazan (ficción adulta, análisis de contenido sensible, investigación sobre sesgos), siempre bajo responsabilidad del operador y con las salvaguardas externas que este implemente.
- **Prototipado rápido de aplicaciones de visión**: con 430 MiB de encoder visual y arranque ligero, es adecuado para demos y pruebas de concepto de clasificación y descripción de imágenes en local.

## Benchmarks y rendimiento

La model card solo publica métricas de rendimiento de inferencia medidas en una NVIDIA RTX 3060 de 12 GB (sm_86), no resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.):

| Modo | VRAM GPU | Prefill | Decode |
|---|---|---|---|
| Visión multimodal + dos contextos de 64K (KV INT4) | 9,00 / 11,63 GiB (2,63 GiB libres) | 106,6 tok/s | 64,38 tok/s |
| Solo texto (`-c 4096`) | 7,88 / 11,63 GiB (3,75 GiB libres) | 104,3 tok/s | 69,02 tok/s |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, MMMU, etc.) en la información disponible.

## Requisitos de hardware

- **VRAM estimada**: 7,88 GiB en modo solo texto con contexto de 4K; 9,00 GiB en modo visión con dos contextos de 64K y KV cache INT4. La tabla N-gram de 10,13 GiB se mapea en RAM del host y no consume VRAM.
- **GPU recomendadas**: el benchmark oficial usa una NVIDIA RTX 3060 de 12 GB (sm_86). Cualquier GPU con al menos 10-12 GiB de VRAM y soporte CUDA debería ser suficiente; GPUs de gama alta (RTX 4090, A100, H100) permitirían mayor contexto, más slots o mayor throughput.
- **Cabe en GPU consumer**: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 y equivalentes con 12 GiB o más.
- **Opciones de despliegue**: exclusivamente el motor VortexQ (`https://github.com/hpware/vortexq`), compilado con `make qwen4 ARCH=sm_XX`. No hay soporte para vLLM, llama.cpp, Ollama ni TGI, ya que el formato `.vxq` es propietario.
- **Latencia y throughput**: 106,6 tok/s de prefill y 64,38 tok/s de decode en modo visión con dos contextos de 64K; 104,3 tok/s de prefill y 69,02 tok/s de decode en modo texto, medidos en RTX 3060.
- **Almacenamiento**: el repo ocupa 19,4 GB; los tres artefactos suman aproximadamente 18,06 GiB (7,50 + 0,43 + 10,13).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / despliegue | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-VortexQ | 35B totales / 3B activos | 64K por slot, 2 slots | Apache 2.0 | `.vxq` / motor VortexQ | Compresión extrema a 1,625 bpw; visión INT8; cabe en 12 GB |
| OpenUncensored/Qwen4-35B-A3B-Uncensored (base) | 35B totales / 3B activos | No disponible | Apache 2.0 (según modelo derivado) | Safetensors (presumiblemente) | Modelo sin comprimir; requiere mucha más VRAM; referencia de calidad |
| Qwen4-35B-A3B (oficial) | 35B totales / 3B activos | No disponible | No disponible | Safetensors, GGUF vía conversión | Variante alineada; rechaza contenido sensible |
| Cuantizaciones GGUF Q4 de MoE de ~30-35B | ~30-35B | Variable | Según modelo base | GGUF / llama.cpp | Ocupan ~18-20 GB en Q4, no caben en 12 GB con contexto largo |

La comparativa directa con alternativas de la misma categoría es limitada porque no se han publicado datos de calidad del modelo comprimido frente al base. La ventaja diferencial de VortexQ es el tamaño en disco y VRAM (7,50 GiB para el backbone frente a los ~18-20 GB de una cuantización Q4 convencional de un modelo de este tamaño).

## Limitaciones y advertencias

- **Modelo sin alinear**: la variante "Uncensored" elimina deliberadamente los filtros de seguridad del modelo base; puede generar contenido ofensivo, ilegal o peligroso sin restricciones. Requiere salvaguardas externas en cualquier despliegue público.
- **Riesgo de alucinación**: no hay datos publicados sobre la tasa de alucinación ni sobre el deterioro de calidad introducido por la compresión a 1,625 bpw; es esperable cierta pérdida de precisión frente al modelo sin comprimir, especialmente en tareas de razonamiento y matemáticas.
- **Idiomas limitados**: solo inglés y chino; el rendimiento en castellano no está garantizado ni documentado.
- **Ecosistema cerrado**: el formato `.vxq` y el motor VortexQ son propietarios; no hay integración con vLLM, llama.cpp, Ollama, TGI ni herramientas estándar, lo que limita la portabilidad y el soporte comunitario.
- **Madurez y tracción**: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el motor VortexQ es un proyecto de un único autor; no hay evidencia de uso en producción ni de auditorías independientes.
- **Licencia**: Apache 2.0 permite uso comercial, pero el operador asume toda la responsabilidad legal sobre el contenido generado por un modelo sin alinear.
- **Trazabilidad del modelo base**: no se detalla el proceso de entrenamiento ni la composición del dataset del modelo original, lo que dificulta evaluar sesgos heredados.
- **Contexto efectivo**: los 64K tokens por slot están medidos en prefill/decode, pero no hay evaluación de calidad de recuperación en contextos largos (long-context retrieval).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yuanhau/Qwen4-35B-A3B-Uncensored-VortexQ
- Modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Motor VortexQ (GitHub): https://github.com/hpware/vortexq
