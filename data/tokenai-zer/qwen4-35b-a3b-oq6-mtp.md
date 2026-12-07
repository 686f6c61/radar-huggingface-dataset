# TokenAI-zer/Qwen4-35B-A3B-oQ6-mtp

## Resumen

Qwen4-35B-A3B-oQ6-mtp es una cuantización no oficial en formato MLX del modelo Qwen4-35B-A3B del equipo Qwen (Alibaba), publicada por el usuario TokenAI-zer para su ejecución en Apple Silicon. Se trata de una cuantización oQ6 (6 bits) realizada con la herramienta oMLX sobre la release BF16 original, que conserva tanto el codificador de visión como la cabeza MTP (multi-token prediction) empleada para decodificación especulativa. El resultado es un repositorio de safetensors MLX de 48,72 GB, no compatible con GGUF ni con PyTorch.

El modelo base es un transformer MoE multimodal con arquitectura Qwen4MoeForConditionalGeneration: 40 capas que alternan Gated DeltaNet y Qwen Sparse Attention en proporción 3:1, tamaño oculto de 2048, 256 expertos enrutados con top-8 más un experto compartido, y una tabla de embeddings n-gram en la capa 2. El checkpoint cuantizado declara 56.823 millones de parámetros lógicos totales, de los cuales 35.038B corresponden al modelo de lenguaje, 20.480B a la tabla de embeddings n-gram, 0.859B a la cabeza MTP y 0.447B al codificador de visión.

Su relevancia práctica es acotada pero concreta: permite ejecutar un modelo MoE multimodal de gran tamaño en hardware Apple Silicon con memoria unificada abundante, manteniendo decodificación especulativa vía MTP y una ventana de contexto declarada de 1.048.576 tokens. La licencia Apache 2.0 del modelo base facilita su uso comercial, aunque la cuantización es lossy y no se han publicado resultados de benchmarks tras la cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4MoeForConditionalGeneration (MoE híbrido Gated DeltaNet + Qwen Sparse Attention 3:1, 40 capas) |
| Parametros totales | 56.823.261.843 lógicos (35.038B LM + 20.480B n-gram + 0.859B MTP + 0.447B visión) |
| Parametros activos | top-8 de 256 expertos enrutados más un experto compartido (número exacto de parámetros activos no disponible) |
| Longitud de contexto | 1.048.576 tokens en config; contexto usable depende de la memoria disponible |
| Tipos de cuantizacion | oMLX oQ6 (Affine 6-bit grupo 64, 6-bit grupo 32, 8-bit grupo 64 y 128, BF16 para visión); 6,859 bits/peso efectivos |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors MLX (10 shards, 45,37 GiB); no GGUF, no PyTorch |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 40 capas que combinan dos mecanismos de atención en proporción 3:1: Gated DeltaNet (atención lineal con estado recurrente) y Qwen Sparse Attention. El tamaño oculto es de 2048 y el enrutamiento MoE usa 256 expertos con top-8 más un experto compartido. Incluye además una tabla de embeddings n-gram de 20.480B parámetros en la capa 2, un componente de gran tamaño y bajo coste computacional que la cuantización trata con un presupuesto de bits independiente (7,00 bits/peso, grupo 32) por ser mucho menos sensible que el decodificador.

La cuantización oQ6 se construyó a partir de la release BF16 (revisión `849378c`) con grupo por defecto de 64. La distribución de almacenamiento es: 58,11% de los pesos lógicos en Affine 6-bit grupo 64, 36,04% en Affine 6-bit grupo 32, 4,80% en Affine 8-bit grupo 64, 0,83% en BF16 (codificador de visión) y 0,23% en Affine 8-bit grupo 128. La cabeza MTP se preservó con la opción preserve-MTP de oQ en Affine 6-bit grupo 64, lo que habilita decodificación especulativa. No se dispone de información sobre el dataset de entrenamiento, el número de tokens ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento multimodal: pipeline image-text-to-text, con codificador de visión conservado en BF16.
- Razonamiento multi-paso con modo de razonamiento configurable (`reasoning_effort`, con valor bajo en las pruebas del autor).
- Decodificación especulativa mediante cabeza MTP de 1 capa, con profundidad adaptativa gestionada por oMLX.
- Capacidades multilingües limitadas a inglés y chino según la model card.
- Contexto largo declarado de hasta 1.048.576 tokens (sujeto a memoria disponible).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Asistencia de código en local sobre Apple Silicon: el modelo genera funciones completas con type hints, docstring y tests (el autor lo probó con un prompt de fusión de intervalos en Python); la decodificación MTP acelera respuestas largas de código.
- Análisis de documentos extensos con contexto de hasta 1M tokens: útil para resumir o consultar repositorios completos o expedientes largos, siempre que la memoria unificada del equipo lo permita.
- Procesamiento de imágenes con texto asociado (image-text-to-text): descripción de capturas, extracción de información de diagramas o preguntas sobre imágenes, gracias al codificador de visión conservado en BF16.
- Prototipado de investigación en arquitecturas MoE híbridas: el checkpoint permite estudiar el comportamiento de Gated DeltaNet y Qwen Sparse Attention en un entorno MLX reproducible.
- Evaluación de decodificación especulativa: la cabeza MTP preservada permite medir tasas de aceptación de drafts (77-88% en las pruebas del autor) y ajustar la profundidad adaptativa.
- Flujos de trabajo con idioma chino o inglés en escritorio: atención al cliente o generación de contenido bilingüe en local sin depender de la nube.
- Docencia y experimentación con cuantización: comparar oQ4, oQ6 y oQ8 del mismo modelo base para estudiar el compromiso entre calidad y memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor indica explícitamente que estas variantes no tienen resultados de benchmarks posteriores a la cuantización.

Los únicos datos de rendimiento publicados son de velocidad, medidos el 2026-12-04 en un Apple M5 Max (18 núcleos de CPU, 40 de GPU, 128 GB de memoria unificada), macOS 27.2.1 y oMLX 0.8.5, con `reasoning_effort` bajo, temperatura 1.0, top_p 0.95, top_k 20, max_tokens 4096 y MTP activo:

| Variante | Tokens generados (3 ejecuciones) | Tokens de razonamiento | Velocidad de decodificación | Drafts MTP aceptados |
|---|---|---|---|---|
| oQ4-mtp | 857 / 1.819 / 1.519 | 14 / 869 / 518 | 176,7 / 187,0 / 191,7 tok/s | 80,8% / 77,3% / 77,4% |
| oQ6-mtp | 1.793 / 877 / 1.630 | 897 / 214 / 881 | 215,6 / 165,0 / 177,7 tok/s | 78,8% / 87,8% / 76,6% |
| oQ8-mtp | 853 / 1.270 / 1.821 | 40 / 567 / 1.017 | 136,0 / 154,7 / 182,6 tok/s | 73,2% / 81,4% / 80,0% |

Media de tres ejecuciones cortas: 185,1 tok/s (oQ4), 186,1 tok/s (oQ6) y 157,8 tok/s (oQ8). El autor advierte que son ejecuciones cortas de una sola petición, no una suite de benchmarks, y que la velocidad cae a medida que crece el contexto.

## Requisitos de hardware

- Memoria: el directorio del modelo ocupa 45,38 GiB (48,72 GB); se necesita memoria unificada suficiente para cargar los pesos más el contexto y el estado de inferencia. En la práctica, un equipo con 128 GB de memoria unificada es el entorno probado por el autor.
- GPU recomendadas: Apple Silicon con memoria unificada amplia; el autor validó en un M5 Max de 40 núcleos de GPU. No hay soporte para GPUs NVIDIA o AMD en este formato.
- ¿Cabe en GPU de consumo? Solo en equipos Apple Silicon con memoria unificada suficiente (el formato MLX no está pensado para GPUs dedicadas). No cabe en GPUs de consumo de 24 GB o menos.
- Despliegue: exclusivamente mediante oMLX 0.8.5 o posterior (el soporte de Qwen4 MoE llegó en 0.8.5), con Trust Remote Code activado y `tiktoken` disponible. No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 165-216 tok/s de decodificación en el M5 Max con MTP activo; la velocidad disminuye con contextos largos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ6-mtp (este) | 56,8B lógicos (MoE top-8 de 256) | 1.048.576 tokens | safetensors MLX, oQ6 | apache-2.0 | Hugging Face, 114 descargas |
| Qwen4-35B-A3B-oQ4-mtp | 56,8B lógicos | 1.048.576 tokens | safetensors MLX, oQ4 | apache-2.0 | Hugging Face |
| Qwen4-35B-A3B-oQ8-mtp | 56,8B lógicos | 1.048.576 tokens | safetensors MLX, oQ8 | apache-2.0 | Hugging Face |
| Qwen4-35B-A3B (base BF16) | 56,8B lógicos | 1.048.576 tokens | safetensors BF16 | apache-2.0 | Hugging Face (Qwen) |

No se dispone de datos de benchmarks de calidad para comparar el rendimiento entre estas variantes ni frente a modelos de otros fabricantes. La comparación se limita a tamaño, formato, licencia y velocidad de decodificación publicada.

## Limitaciones y advertencias

- Cuantización lossy: no hay resultados de benchmarks posteriores a la cuantización; la calidad puede degradarse respecto al BF16 original, especialmente en tareas sensibles.
- Requiere Trust Remote Code: el tokenizador y el renderizado de chat ejecutan código Python incluido en el repositorio (`tokenization_qwen4.py`, `encoding_qwen4.py`), lo que implica riesgos de seguridad al cargar el modelo.
- Dependencia de oMLX 0.8.5 o superior: no funciona con otras herramientas de inferencia ni en GPUs no Apple.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está documentado.
- Contexto usable real menor que el declarado (1.048.576 tokens): depende de la memoria disponible y la velocidad cae con contextos largos.
- Riesgo de alucinación y sesgos: no documentados en la información proporcionada; se aplican los del modelo base, no evaluados aquí.
- Licencia Apache 2.0 del modelo base, pero el autor no está afiliado a Qwen ni a Alibaba; la atribución debe mantenerse.
- Modelo no oficial: no hay garantía de mantenimiento ni soporte por parte de Qwen.
- Sin soporte documentado de tool calling ni de flujos de agentes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/TokenAI-zer/Qwen4-35B-A3B-oQ6-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Variante oQ4: https://huggingface.co/TokenAI-zer/Qwen4-35B-A3B-oQ4-mtp
- Variante oQ8: https://huggingface.co/TokenAI-zer/Qwen4-35B-A3B-oQ8-mtp
