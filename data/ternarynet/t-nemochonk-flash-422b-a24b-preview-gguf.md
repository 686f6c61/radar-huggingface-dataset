# TernaryNet/T-NemoChonk-Flash-422B-A24B-Preview-GGUF

## Resumen

T-NemoChonk-Flash-422B-A24B-Preview-GGUF es una cuantización ternaria del modelo mistralai/NemoChonk-Flash-422B-A24B-Preview, publicada por TernaryNet para su uso con llama.cpp. El modelo base es un MoE de Mistral con 422.395.253.291 parámetros totales y 24B de parámetros activos (según el sufijo A24B del identificador). La compresión reduce el modelo a 105,2 GB, es decir, 1,99 bits por peso, manteniendo el 87,3 % de los pesos en formato ternario.

El interés de esta ficha es doble: por un lado, demuestra que es viable ejecutar un modelo MoE de 422B en un servidor con dos GPU RTX PRO 6000 (unos 192 GB de VRAM combinada) sin recurrir a cuantizaciones de 1 bit convencionales, con una pérdida media de solo 1,1 puntos frente al modelo original en seis benchmarks. Por otro lado, requiere un fork específico de llama.cpp (TernaryNet/llama.cpp) para leer los formatos empaquetados de expertos enrutados.

La licencia es mistral-5-ecosystem-open-weight-license, por lo que el uso comercial está sujeto a las condiciones de la licencia open weight de Mistral. El repositorio se publicó el 23 de diciembre de 2026 y acumula 8.691 descargas y 14 likes en el Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (modelo base Mistral NemoChonk-Flash-422B-A24B-Preview) |
| Parametros totales | 422.395.253.291 |
| Parametros activos | ~24B (según sufijo A24B) |
| Longitud de contexto | 131.072 tokens (respuestas evaluadas hasta esa longitud) |
| Tipos de cuantizacion | Ternaria (87,3 % de los pesos) mas pesos de 9 niveles para expertos enrutados; 1,99 bits por peso |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (other) |
| Formato de pesos | GGUF empaquetado, compatible con TernaryNet/llama.cpp |

## Arquitectura y entrenamiento

El modelo subyacente es un MoE de Mistral de 422B de parámetros totales y aproximadamente 24B activos. TernaryNet aplica una compresión específica: el 87,3 % de los pesos se almacena en formato ternario y los expertos enrutados se guardan como pesos ternarios y de nueve niveles en formatos empaquetados exactos. El resultado es un fichero GGUF de 105,2 GB (1,99 bits por peso), frente a los 258,3 GB del original de Mistral con expertos enrutados a 4 bits.

La inferencia requiere el fork TernaryNet/llama.cpp (release `t-nemochonk-v1.0-ce0c72e`), que añade lectores para estos formatos empaquetados y una corrección de plantilla de chat; el commit `6c80e60c2` es el padre de esa release y no incluye cambios de kernel. No se dispone de información sobre tokens de entrenamiento, composición del dataset ni fases de RLHF/DPO más allá de lo indicado. El original de Mistral incluye un codificador de visión y una capa draft (decodificación especulativa) que no están presentes en este GGUF.

## Capacidades

- Generación de texto conversacional multirrondo, marcada como `conversational` en las etiquetas del Hub.
- Razonamiento de tipo think activado por defecto, con esfuerzo de razonamiento alto según la plantilla de chat del modelo original.
- Razonamiento matemático competitivo (AIME 2025, HMMT febrero 2026).
- Resolución de preguntas de conocimiento científico (GPQA Diamond, MMLU-Pro).
- Generación y evaluación de código (LiveCodeBench v6).
- Seguimiento de instrucciones a nivel de prompt (IFEval en modo strict).
- Respuestas de hasta 131.072 tokens, con continuación desde los 65.536 tokens cuando la respuesta no ha terminado.
- No dispone de visión: el codificador de visión del original no está incluido en este fichero.
- Capacidad de tool calling y de agentes: no disponible en la información proporcionada.
- Idiomas: no disponible.

## Casos de uso

- Razonamiento matemático de alta dificultad: el modelo resuelve preguntas de AIME 2025 con un 98,8 % de acierto y de HMMT con un 96,8 %, útil para sistemas de tutoría matemática o verificación de soluciones en pipelines de evaluación.
- Generación de código con verificación: con un 89,9 % en LiveCodeBench v6 y respuestas de hasta 131.072 tokens, es adecuado para tareas de programación con razonamiento largo, como reparación de bugs o generación de tests, desplegando llama-server en una máquina con 2 RTX PRO 6000.
- Atención al cliente con contexto largo: la ventana de 131.072 tokens permite mantener conversaciones multirrondo con historiales extensos y documentos adjuntos, y el formato GGUF reduce el coste de infraestructura frente al modelo original en 4 H100.
- Evaluación de conocimiento científico: el 90,7 % en GPQA Diamond y el 88,1 % en MMLU-Pro lo hacen apto para prototipos de asistentes de investigación que responden sobre dominios científicos con razonamiento explícito.
- Cumplimiento de instrucciones en producción: el 93,3 % en IFEval strict sugiere un buen ajuste a formatos y restricciones de salida, útil para generación de informes estructurados o extracción con plantillas.
- Despliegue en clústeres pequeños: con 105,2 GB de fichero y 68 tokens/s en decodificación con una petición en dos RTX PRO 6000, permite servir un MoE de 422B en hardware de 2 GPU en lugar de 4 H100.
- Laboratorio de cuantización: el fichero sirve como referencia para estudiar cuantizaciones ternarias en llama.cpp, con 13,8 puntos de media sobre IQ1_M y solo 1,1 puntos por debajo del original.

## Benchmarks y rendimiento

Resultados sobre seis benchmarks con prompts, semillas y evaluadores idénticos. Las puntuaciones son porcentaje de acierto. "Original" se evaluó con una muestra por pregunta (2.180 respuestas); las diferencias frente al original se emparejan por pregunta y semilla.

| Benchmark | Muestras | T-NemoChonk-Flash | IQ1_M | vs IQ1_M | Original | vs original |
|---|---|---|---|---|---|---|
| AIME 2025 | 16 | 98,8 | 85,6 | +13,1 (5,1) | 100,0 | 0,0 |
| HMMT febrero 2026 | 16 | 96,8 | 80,5 | +16,3 (4,9) | 100,0 | -3,0 (3,0) |
| GPQA Diamond | 4 | 90,7 | 59,0 | +31,7 (2,9) | 92,9 | -2,5 (1,8) |
| LiveCodeBench v6 | 4 | 89,9 | 81,0 | +8,9 (2,0) | 90,3 | +0,6 (1,7) |
| IFEval (strict) | 1 | 93,3 | 91,5 | +1,8 (1,0) | 93,3 | 0,0 (1,0) |
| MMLU-Pro (subconjunto 1.203) | 1 | 88,1 | 77,3 | +10,8 (1,1) | 89,6 | -1,5 (0,7) |
| Media de los 6 | | 92,9 | 79,2 | +13,8 (1,3) | 94,4 | -1,1 (0,7) |

Respuestas sin terminar a 131.072 tokens (% de cada benchmark, contadas como incorrectas):

| | AIME 2025 | HMMT | GPQA | LiveCodeBench | IFEval | MMLU-Pro |
|---|---|---|---|---|---|---|
| T-NemoChonk-Flash | 0,0 | 0,0 | 0,5 | 0,4 | 0,0 | 0,0 |
| IQ1_M | 1,5 | 5,3 | 1,4 | 5,9 | 2,0 | 0,4 |

Datos adicionales de rendimiento (llama-batched-bench, prompt de 512 tokens y 256 generados, 2 x RTX PRO 6000 Blackwell, flash attention en auto, KV cache F16):

| Metrica | T-NemoChonk-Flash | IQ1_M |
|---|---|---|
| Tamano de descarga | 105,17 GB (1,99 bits/peso) | 104,62 GB |
| Decodificacion, 1 petición | 68 tokens/s | 65 tokens/s |
| GPU por servidor | 2 x RTX PRO 6000 | 2 x RTX PRO 6000 |
| Servidor de inferencia | llama-server (TernaryNet/llama.cpp) | llama-server (upstream) |

El original se ejecutó en vLLM con 4 x NVIDIA H100. No hay resultado de velocidad publicado para el original en la información disponible.

## Requisitos de hardware

- VRAM estimada: el fichero pesa 105,17 GB, por lo que la inferencia requiere aproximadamente 110-120 GB de VRAM con KV cache F16 y contexto moderado; el contexto de 131.072 tokens aumenta la memoria de la KV cache.
- GPU recomendadas: el benchmark se ejecutó con 2 x NVIDIA RTX PRO 6000 Blackwell Server Edition (192 GB combinados) y el original con 4 x NVIDIA H100.
- No cabe en GPU de consumo: 105 GB excede la VRAM de una RTX 4090 (24 GB); sería necesario al menos cinco RTX 4090 o hardware profesional de 100+ GB.
- Opciones de despliegue: llama-server con el fork TernaryNet/llama.cpp (release `t-nemochonk-v1.0-ce0c72e` o commit `6c80e60c2`); no es compatible con vLLM ni con builds upstream de llama.cpp, que sí leen IQ1_M.
- Rendimiento: 68 tokens/s en decodificación con una petición y 65 tokens/s para IQ1_M en las mismas GPU; no se han publicado cifras de throughput para 4, 16 y 32 peticiones simultáneas en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano del fichero | Media 6 benchmarks | Licencia | Servidor |
|---|---|---|---|---|---|---|
| T-NemoChonk-Flash-422B (este) | 422B totales / ~24B activos | 131.072 | 105,17 GB (1,99 bits/peso) | 92,9 | mistral-5-ecosystem-open-weight-license | llama-server (fork) |
| IQ1_M (Xylolabs) | 422B totales / ~24B activos | 131.072 | 104,62 GB | 79,2 | similar (derivado del original) | llama-server (upstream) |
| Original (mistralai/NemoChonk-Flash-422B-A24B-Preview) | 422B totales / ~24B activos | 131.072 | 258,3 GB (expertos a 4 bits) | 94,4 | mistral-5-ecosystem-open-weight-license | vLLM |

Frente a IQ1_M, este fichero gana en los seis benchmarks, con una media de +13,8 puntos y un intervalo de confianza del 95 % de 11,1 a 16,4. Frente al original, la media queda 1,1 puntos por debajo, con intervalo del 95 % de -2,4 a +0,3; solo la diferencia en MMLU-Pro (-1,5) supera dos errores estándar.

## Limitaciones y advertencias

- La comparación frente al original usa una muestra por pregunta, por lo que no es directamente equivalente a la diferencia entre columnas de puntuación.
- Una pregunta de GPQA, repetida cuatro veces, no pudo enviarse a ninguno de los dos GGUF porque su prompt tiene un token más con el tokenizador de llama.cpp (150 frente a 149); esas cuatro respuestas se contaron como incorrectas.
- No incluye el codificador de visión ni la capa draft del original, por lo que no soporta entrada de imágenes ni decodificación especulativa nativa.
- Requiere el fork TernaryNet/llama.cpp; las builds upstream de llama.cpp no leen los formatos empaquetados del fichero (aunque sí IQ1_M).
- Riesgo de alucinación: no disponible en la información proporcionada; el modelo no se ha evaluado con benchmarks de factualidad en esta ficha.
- Idiomas soportados: no disponible; no se ha publicado cobertura multilingüe.
- Sesgos conocidos: no disponible en la información proporcionada.
- Licencia restrictiva: mistral-5-ecosystem-open-weight-license; revisar las condiciones antes de uso comercial.
- La cuantización ternaria introduce una pérdida de precisión medible (1,1 puntos de media frente al original, 1,5 en MMLU-Pro).
- La evaluación se hizo con razonamiento activado (esfuerzo alto), temperatura 1,0, sin top-p, top-k ni min-p; el comportamiento con otros parámetros de muestreo no está documentado.

## Enlaces

- [Hugging Face: TernaryNet/T-NemoChonk-Flash-422B-A24B-Preview-GGUF](https://huggingface.co/TernaryNet/T-NemoChonk-Flash-422B-A24B-Preview-GGUF)
- [Modelo base: mistralai/NemoChonk-Flash-422B-A24B-Preview](https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview)
- Fork de llama.cpp: TernaryNet/llama.cpp, release `t-nemochonk-v1.0-ce0c72e` (enlace no proporcionado en la información disponible)
