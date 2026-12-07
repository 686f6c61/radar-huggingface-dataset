# TokenAI-zer/Qwen4-35B-A3B-oQ4-mtp

## Resumen

Qwen4-35B-A3B-oQ4-mtp es una cuantización no oficial del modelo Qwen4-35B-A3B del equipo Qwen (Alibaba), publicada por el usuario TokenAI-zer y orientada específicamente a Apple Silicon mediante la librería MLX. El modelo base es un transformer MoE multimodal (image-text-to-text) con 56.823 millones de parámetros totales, de los cuales aproximadamente 3.000 millones se activan por token (top-8 de 256 expertos enrutados más un experto compartido), lo que explica el sufijo "A3B" del nombre. Esta variante aplica cuantización oMLX oQ4 con un presupuesto efectivo de 4,958 bits por peso sobre el checkpoint completo, reduciendo el repositorio a 32,80 GiB (35,22 GB) en 7 ficheros safetensors.

La relevancia de esta ficha radica en que permite ejecutar un modelo MoE de 56.000 millones de parámetros en hardware de consumo de Apple con un contexto declarado de 1.048.576 tokens en la configuración, manteniendo el codificador de visión y la cabeza MTP (multi-token prediction) que oMLX Lightning MTP emplea para decodificación especulativa. No es un repositorio GGUF ni PyTorch: requiere la librería MLX y la versión 0.8.5 o superior de oMLX, con Trust Remote Code activado porque el tokenizador y el renderizado de chat ejecutan código Python incluido en el repositorio.

El modelo está pensado para desarrolladores que trabajan en macOS sobre chips M-series y necesitan un modelo multimodal con capacidades de razonamiento, código y contexto largo sin depender de GPUs NVIDIA. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4MoeForConditionalGeneration (MoE multimodal con Gated DeltaNet y Qwen Sparse Attention en proporción 3:1, 40 capas, hidden size 2048) |
| Parametros totales | 56.823.261.843 (56,823B) |
| Parametros activos | Aproximadamente 3B por token (top-8 de 256 expertos enrutados más 1 experto compartido) |
| Longitud de contexto | 1.048.576 tokens en config; el contexto usable depende de la memoria disponible |
| Tipos de cuantizacion | oQ4 (esta variante), oQ6, oQ8; mezcla interna de Affine 4-bit grupo 64, Affine 4-bit grupo 32, Affine 8-bit grupo 64, Affine 6-bit grupo 64, Affine 8-bit grupo 128 y BF16 |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 7 shards; no GGUF ni PyTorch |

Datos adicionales de la variante: bits efectivos por peso 4,958 en el checkpoint completo (4,80 en el modelo de lenguaje, 5,00 en la tabla de embeddings n-gram), tamaño del directorio 32,80 GiB (35,22 GB), construida a partir de la revisión BF16 `849378c`. Distribución por componente: modelo de lenguaje 35,038B lógicos a 4,80 bits/peso; tabla de embeddings n-gram 20,480B a 5,00 bits/peso; cabeza MTP 0,859B a 4,75 bits/peso; codificador de visión 0,447B en BF16 a 16 bits/peso.

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE multimodal con 40 capas que combina dos mecanismos de atención en proporción 3:1: Gated DeltaNet y Qwen Sparse Attention, con un tamaño oculto de 2048. La capa MoE contiene 256 expertos enrutados con activación top-8 más un experto compartido, lo que da los aproximadamente 3.000 millones de parámetros activos por token. Incluye una tabla de embeddings n-gram en la capa 2 (20,480B de pesos lógicos) y una cabeza MTP de una capa que permite decodificación especulativa. El pipeline declarado es image-text-to-text, con un codificador de visión de 0,447B de parámetros.

Esta variante concreta no aporta entrenamiento nuevo: es una cuantización del checkpoint BF16 del modelo base. La cuantización oMLX oQ4 asigna anchos de bits distintos por componente, con un presupuesto separado para la tabla de embeddings n-gram (grupo 32, 5,00 bits/peso) porque es una tabla de búsqueda grande y menos sensible que el decodificador. La cabeza MTP se preserva con la opción preserve-MTP de oQ en Affine 4-bit grupo 64, y el codificador de visión se mantiene en BF16 sin cuantizar. No se documentan en la información disponible detalles sobre el dataset de entrenamiento del modelo base, el número de tokens vistos ni si hubo RLHF o DPO; la model card de esta variante no los reproduce.

## Capacidades

- Generación de texto y razonamiento multimodal: el pipeline image-text-to-text indica entrada de imagen y texto con salida de texto.
- Razonamiento con modo de esfuerzo configurable: la model card menciona `reasoning_effort` (low en las pruebas) y contabiliza tokens de razonamiento separados de los generados.
- Generación de código: las pruebas de velocidad usan un prompt de programación (función Python con type hints, docstring y tests de pytest) y el modelo produce código funcional.
- Decodificación especulativa mediante cabeza MTP: oMLX Lightning MTP acepta borradores con tasas del 73% al 88% en las pruebas publicadas.
- Capacidades multilingües limitadas a inglés y chino según los metadatos de idioma.
- Soporte de contexto largo: la configuración declara 1.048.576 tokens, aunque el contexto usable depende de la memoria del sistema.
- No se documenta en la información disponible soporte explícito de tool calling, function calling ni flujos de agentes multi-paso.

## Casos de uso

- Asistencia de programación en local sobre Mac: el modelo genera funciones con type hints, docstrings y tests, y la cabeza MTP acelera la decodificación hasta ~185 tok/s en un M5 Max, lo que lo hace viable para autocompletado y generación de código en el editor sin conexión a la nube.
- Análisis de documentos e imágenes en el escritorio: al ser image-text-to-text, puede procesar capturas, diagramas o páginas escaneadas junto con instrucciones de texto, útil para herramientas de extracción de información en macOS.
- Procesamiento de contextos largos: con 1.048.576 tokens declarados en configuración, es adecuado para resumir o consultar repositorios de documentación extensos, siempre que la memoria unificada del equipo lo permita.
- Prototipado de investigación en Apple Silicon: sirve para experimentar con arquitecturas MoE híbridas (Gated DeltaNet más Sparse Attention) y con decodificación especulativa MTP sin acceso a GPUs NVIDIA.
- Generación de código en pipelines de CI locales: puede integrarse en scripts de macOS para revisar diffs o generar tests, aunque sin soporte documentado de tool calling habría que orquestarlo externamente.
- Aplicaciones bilingües inglés-chino: traducción y generación de contenido en esos dos idiomas, que son los únicos declarados en los metadatos.
- Evaluación comparativa de cuantizaciones: las variantes oQ4, oQ6 y oQ8 permiten medir el compromiso entre calidad y memoria en el mismo hardware, con datos de velocidad publicados para las tres.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. La model card indica explícitamente que estas variantes no tienen resultados de benchmark posteriores a la cuantización.

Sí se publican mediciones de velocidad de decodificación en Apple M5 Max (18 núcleos de CPU, 40 de GPU, 128 GB de memoria unificada), macOS 27.2.1, oMLX 0.8.5, con `reasoning_effort` low, temperature 1.0, top_p 0.95, top_k 20, max_tokens 4096 y una petición a la vez:

| Variante | Tokens generados (3 ejecuciones) | Tokens de razonamiento | Velocidad de decodificación | Borradores MTP aceptados |
|---|---|---|---|---|
| oQ4-mtp | 857 / 1.819 / 1.519 | 14 / 869 / 518 | 176,7 / 187,0 / 191,7 tok/s | 80,8% / 77,3% / 77,4% |
| oQ6-mtp | 1.793 / 877 / 1.630 | 897 / 214 / 881 | 215,6 / 165,0 / 177,7 tok/s | 78,8% / 87,8% / 76,6% |
| oQ8-mtp | 853 / 1.270 / 1.821 | 40 / 567 / 1.017 | 136,0 / 154,7 / 182,6 tok/s | 73,2% / 81,4% / 80,0% |

Media de tres ejecuciones cortas: 185,1 tok/s para oQ4 (rango 177-192), 186,1 tok/s para oQ6 (rango 165-216) y 157,8 tok/s para oQ8 (rango 136-183). Son ejecuciones cortas de una sola petición, no una suite de benchmarks; la velocidad depende de la longitud de la respuesta y de los borradores aceptados, y cae a medida que crece el contexto.

## Requisitos de hardware

- Memoria: el directorio del modelo ocupa 32,80 GiB (35,22 GB), por lo que se necesita memoria unificada suficiente para los pesos más el contexto y el estado de inferencia; las pruebas se hicieron con 128 GB en un M5 Max.
- Hardware objetivo: Apple Silicon exclusivamente (tags `mlx` y `apple-silicon`); no es compatible con CUDA ni con GPUs NVIDIA.
- Cabe en equipos Apple de gama alta con memoria unificada amplia; en configuraciones de 32 GB o 64 GB el margen para contexto será muy reducido o inexistente, aunque la model card no publica cifras mínimas oficiales.
- Despliegue: requiere oMLX 0.8.5 o superior con Trust Remote Code activado; el tokenizador necesita `tiktoken`, que oMLX incluye. No es compatible con vLLM, llama.cpp, Ollama ni TGI, al ser un repositorio MLX safetensors.
- Throughput medido: ~185 tok/s de decodificación en M5 Max con MTP activo y profundidad adaptativa por defecto, sobre prompts cortos.
- Alternativas de menor tamaño en el mismo formato: oQ6 (45,38 GiB) y oQ8 (57,80 GiB).

## Comparativa con modelos similares

| Modelo | Parámetros totales | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ4-mtp (esta ficha) | 56,823B (≈3B activos) | 1.048.576 en config | MLX safetensors, Apple Silicon | Apache 2.0 | Hugging Face, 136 descargas |
| Qwen4-35B-A3B-oQ6-mtp | 56,823B (≈3B activos) | 1.048.576 en config | MLX safetensors, Apple Silicon | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-oQ8-mtp | 56,823B (≈3B activos) | 1.048.576 en config | MLX safetensors, Apple Silicon | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B (base BF16) | 56,823B (≈3B activos) | 1.048.576 en config | safetensors BF16, GPU | Apache 2.0 | Hugging Face |

La comparación con modelos de otros fabricantes no está disponible en la información proporcionada. Las tres variantes oQ comparten arquitectura y contexto; difieren en tamaño (32,80 / 45,38 / 57,80 GiB), bits efectivos (4,958 / 6,859 / 8,736) y velocidad medida, siendo oQ8 la más lenta en las pruebas publicadas.

## Limitaciones y advertencias

- Es una cuantización no oficial: el autor declara no estar afiliado a Qwen ni a Alibaba, y la cuantización es con pérdida sin benchmarks de calidad publicados.
- Solo funciona en Apple Silicon con MLX y oMLX 0.8.5 o superior; no hay soporte para CUDA, vLLM, llama.cpp, Ollama ni TGI.
- Requiere Trust Remote Code activado, ya que el tokenizador y el renderizado de chat ejecutan código Python incluido en el repositorio (`tokenization_qwen4.py`, `encoding_qwen4.py`); esto implica revisar el código antes de cargarlo en entornos sensibles.
- Idiomas limitados a inglés y chino según los metadatos; no se declara soporte de español.
- El contexto usable real depende de la memoria disponible y no equivale al millón de tokens de la configuración; la velocidad de decodificación cae con contextos largos.
- Riesgo de alucinación inherente a los modelos generativos; no se documentan evaluaciones de fiabilidad en la información disponible.
- No se documentan sesgos conocidos ni medidas de mitigación en la model card.
- No hay evidencia publicada de soporte de tool calling, function calling o flujos de agentes; conviene validarlo antes de usarlo en producción con esas funciones.
- Las tasas de aceptación MTP (73-88%) y las velocidades medidas corresponden a ejecuciones cortas en un único equipo (M5 Max, 128 GB); no deben extrapolarse a otros chips o cargas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/TokenAI-zer/Qwen4-35B-A3B-oQ4-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Variante oQ6: https://huggingface.co/TokenAI-zer/Qwen4-35B-A3B-oQ6-mtp
- Variante oQ8: https://huggingface.co/TokenAI-zer/Qwen4-35B-A3B-oQ8-mtp
