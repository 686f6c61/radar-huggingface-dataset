# TokenAI-zer/Qwen4-35B-A3B-oQ8-mtp

## Resumen

Qwen4-35B-A3B-oQ8-mtp es una cuantización no oficial en formato MLX del modelo Qwen4-35B-A3B desarrollado por el equipo Qwen (Alibaba), publicada por el usuario TokenAI-zer para su ejecución en Apple Silicon. El modelo base es un transformer de tipo mezcla de expertos (MoE) con arquitectura Qwen4MoeForConditionalGeneration, que combina capas Gated DeltaNet y Qwen Sparse Attention en proporción 3:1, con 256 expertos enrutados y top-8 más un experto compartido. Está diseñado para tareas multimodales de imagen-texto a texto.

La relevancia de esta variante radica en que empaqueta el modelo en cuantización Affine de 8 bits (8,736 bits efectivos por peso en el checkpoint completo) manteniendo tanto el codificador de visión como la cabeza MTP (multi-token prediction) que oMLX Lightning MTP utiliza para decodificación especulativa. Esto permite ejecutar un modelo de 56.823 millones de parámetros lógicos en equipos Apple Silicon con memoria unificada amplia, con velocidades de decodificación medidas de entre 136 y 183 tokens por segundo en un M5 Max.

El repositorio ocupa 62,06 GB en 13 archivos safetensors y requiere oMLX 0.8.5 o superior con Trust Remote Code activado, ya que el tokenizador y el renderizado de chat dependen de código Python incluido en el repositorio. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4MoeForConditionalGeneration (MoE con Gated DeltaNet y Qwen Sparse Attention, proporcion 3:1) |
| Parametros totales | 56.823.261.843 (56,823B) |
| Parametros activos | no disponible (256 expertos enrutados, top-8 mas un experto compartido) |
| Longitud de contexto | 1.048.576 tokens en configuracion (contexto usable depende de la memoria disponible) |
| Tipos de cuantizacion | oMLX oQ8 (Affine 8-bit, grupo 64 y grupo 32); variantes oQ4 y oQ6 disponibles en repositorios separados |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors MLX (13 archivos, 57,79 GiB / 62,05 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 40 capas que alternan Gated DeltaNet y Qwen Sparse Attention en una proporción 3:1, con un tamaño oculto de 2048. Incluye 256 expertos enrutados con activación top-8 más un experto compartido, y una tabla de embeddings n-gram en la capa 2 de 20.480B parámetros lógicos. La cabeza MTP consta de una capa adicional de 0,859B parámetros que se conserva en esta cuantización para habilitar decodificación especulativa.

La cuantización oQ8 se construyó a partir de la release BF16 (revisión 849378c) con tamaño de grupo 64 por defecto. La tabla de embeddings n-gram recibe un ancho de bits propio (9,00 bits/peso, grupo 32) separado del presupuesto del resto del modelo, al tratarse de una tabla de búsqueda grande y menos sensible que el decodificador. El codificador de visión (0,447B parámetros) se mantiene en BF16 a 16 bits/peso. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento multimodal imagen-texto a texto (pipeline image-text-to-text).
- Procesamiento de imágenes mediante codificador de visión incluido (0,447B parámetros en BF16).
- Decodificación especulativa mediante cabeza MTP con profundidad adaptativa de oMLX Lightning MTP; las tasas de borradores aceptados medidas oscilan entre el 73,2% y el 87,8%.
- Generación de código: en las pruebas de velocidad se solicitó una función Python con type hints, docstring y tres tests de pytest, y las nueve ejecuciones finalizaron correctamente.
- Modo de razonamiento configurable (reasoning_effort, con valor low en las pruebas).
- Soporte multilingüe limitado a inglés y chino.
- No se documenta soporte de tool calling, function calling ni capacidades de agente en la información disponible.

## Casos de uso

- Asistencia de programación local en Mac: el modelo genera funciones con type hints, docstrings y tests, como se verificó en las pruebas de velocidad, y su velocidad de 136-183 tok/s en M5 Max lo hace viable para autocompletado e iteración interactiva sin conexión a la nube.
- Análisis de imágenes en flujo local: gracias al codificador de visión incluido, puede procesar capturas, diagramas o documentos escaneados y devolver descripciones o extracción de texto, manteniendo los datos en el dispositivo.
- Prototipado de aplicaciones multimodales en Apple Silicon: desarrolladores que necesiten validar pipelines image-text-to-text pueden usar esta cuantización sin infraestructura GPU dedicada, aprovechando la memoria unificada del chip.
- Investigación sobre decodificación especulativa: la inclusión de la cabeza MTP y las métricas de aceptación de borradores publicadas permiten estudiar el comportamiento de Lightning MTP en distintos niveles de cuantización (oQ4, oQ6, oQ8).
- Generación de documentación técnica bilingüe inglés-chino: el soporte de ambos idiomas permite redactar y traducir documentación técnica en entornos donde no se quiere enviar contenido a servicios externos.
- Evaluación comparativa de cuantizaciones: los tres niveles oQ4, oQ6 y oQ8 con el mismo prompt y configuración permiten medir el equilibrio entre calidad, memoria y velocidad en hardware Apple antes de fijar una variante para producción.
- Despliegue en estaciones de trabajo con memoria unificada grande: con 128 GB es posible cargar el checkpoint completo de 62 GB y mantener contexto adicional, útil para procesar documentos largos o conversaciones extensas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor indica explícitamente que no se ejecutó ningún benchmark de precisión sobre estas cuantizaciones y que las variantes no tienen resultados publicados tras la cuantización.

Los únicos datos de rendimiento disponibles son pruebas de velocidad de decodificación en Apple M5 Max (18 núcleos de CPU, 40 núcleos de GPU, 128 GB de memoria unificada), macOS 27.2.1, oMLX 0.8.5:

| Variante | Tokens generados (3 ejecuciones) | Velocidad media | Borradores MTP aceptados |
|---|---|---|---|
| oQ4-mtp | 857 / 1.819 / 1.519 | 185,1 tok/s (177-192) | 77,3%-80,8% |
| oQ6-mtp | 1.793 / 877 / 1.630 | 186,1 tok/s (165-216) | 76,6%-87,8% |
| oQ8-mtp | 853 / 1.270 / 1.821 | 157,8 tok/s (136-183) | 73,2%-81,4% |

Estas cifras corresponden a ejecuciones cortas de una sola petición, no a una suite de benchmarks, y la velocidad disminuye a medida que crece el contexto.

## Requisitos de hardware

- Memoria: el directorio del modelo ocupa 57,80 GiB (62,06 GB); se necesita memoria unificada suficiente para cargar el checkpoint más el contexto. El autor probó con 128 GB en M5 Max.
- Hardware objetivo: Apple Silicon con MLX; las pruebas se realizaron en un Apple M5 Max (18 núcleos CPU, 40 núcleos GPU).
- GPU dedicadas (A100, H100, RTX 4090): no aplicable, ya que el formato es MLX safetensors y no GGUF ni PyTorch; no se documenta soporte para CUDA.
- Cabe en GPU de consumo: solo en equipos Apple Silicon con memoria unificada amplia; las variantes oQ4 (32,80 GiB) y oQ6 (45,38 GiB) reducen el requisito de memoria.
- Despliegue: requiere oMLX 0.8.5 o superior con Trust Remote Code activado; el tokenizador necesita tiktoken, que oMLX incluye. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 136-183 tok/s de decodificación en M5 Max con Lightning MTP y profundidad adaptativa por defecto, en ejecuciones cortas de una sola petición.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ8-mtp | 56,823B | 1.048.576 | oQ8 (8,736 bits/peso) | Apache 2.0 | MLX safetensors, Apple Silicon |
| Qwen4-35B-A3B-oQ6-mtp | mismo modelo base | 1.048.576 | oQ6 (6,859 bits/peso) | Apache 2.0 | MLX safetensors, 48,72 GB |
| Qwen4-35B-A3B-oQ4-mtp | mismo modelo base | 1.048.576 | oQ4 (4,958 bits/peso) | Apache 2.0 | MLX safetensors, 35,22 GB |
| Qwen4-35B-A3B (BF16) | mismo modelo base | 1.048.576 | BF16 | Apache 2.0 | Pesos originales del equipo Qwen |

No se dispone de información sobre modelos de otros fabricantes con los que comparar rendimiento, ya que no hay benchmarks de precisión publicados para estas variantes.

## Limitaciones y advertencias

- Cuantización con pérdida: el autor advierte que la cuantización es lossy y que no hay resultados de benchmarks tras la cuantización, por lo que la degradación de calidad respecto al BF16 no está cuantificada.
- Requiere Trust Remote Code: el tokenizador y el renderizado de chat ejecutan código Python incluido en el repositorio (tokenization_qwen4.py, encoding_qwen4.py), lo que implica riesgos de seguridad si no se audita el código.
- Compatibilidad restringida: solo funciona con oMLX 0.8.5 o superior en Apple Silicon; no es compatible con GGUF, PyTorch, vLLM, llama.cpp ni Ollama.
- Idiomas limitados a inglés y chino; no se documenta soporte de español ni de otras lenguas.
- Contexto efectivo dependiente de la memoria: aunque la configuración declara 1.048.576 tokens, el contexto usable real depende de la memoria unificada disponible.
- Riesgo de alucinación y sesgos: no se documenta información sobre sesgos conocidos ni sobre tasas de alucinación del modelo base.
- Repositorio no oficial: el autor no está afiliado a Qwen ni a Alibaba; el modelo pertenece a ellos y la licencia Apache 2.0 se hereda del modelo base.
- Sin soporte documentado de tool calling ni de agentes multi-paso, lo que limita su uso en pipelines automatizados complejos.
- Las métricas de velocidad provienen de ejecuciones cortas de una sola petición y no de una suite de benchmarks; la velocidad decae con el contexto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/TokenAI-zer/Qwen4-35B-A3B-oQ8-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Variante oQ4-mtp: https://huggingface.co/TokenAI-zer/Qwen4-35B-A3B-oQ4-mtp
- Variante oQ6-mtp: https://huggingface.co/TokenAI-zer/Qwen4-35B-A3B-oQ6-mtp
