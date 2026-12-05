# sferical-ai/sferical-8B-base

## Resumen

sferical-8B-base es un modelo de lenguaje de 7.390.629.888 parámetros (7,39B) entrenado desde cero por Sferical sobre 300B tokens de texto web, código, matemáticas y Wikipedia. Emplea una arquitectura transformer decoder-only de estilo Llama: 32 capas, anchura de 4.096, atención con grouped-query attention (32 cabezas de consulta y 8 de clave/valor) y feed-forward SwiGLU de 14.336. La ventana de contexto es de 4.096 tokens y el vocabulario de 100.352 entradas, basado en el tokenizador tiktoken `cl100k_base` con cuatro tokens de chat adicionales.

El modelo se presenta explícitamente como un proyecto educativo y de demostración, orientado a ilustrar el ciclo de vida completo del entrenamiento de un LLM más que a competir con modelos de producción. Su relevancia radica en la transparencia del proceso: la model card documenta con detalle la mezcla de datos (FineWeb-Edu, DCLM-baseline, StarCoderData, FineMath, Cosmopedia v2 y Wikipedia en inglés), el número de pasos (59.450 pasos de 5.046.272 tokens), el hardware empleado (44 GPU NVIDIA GB300 durante 74,6 horas) y las licencias de cada conjunto de datos.

Los pesos se distribuyen en bfloat16 bajo licencia CC BY-SA 4.0 y solo en inglés. Un detalle crítico es que no son checkpoints compatibles con `transformers`: usan los nombres de tensor del código de entrenamiento (`wte.weight`, `blocks.N...`) y requieren el cargador `sferical_llm.hub.load` del repositorio educativo del autor, disponible únicamente para participantes del curso.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de estilo Llama |
| Parámetros totales | 7.390.629.888 (7,39B) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantización | No disponible (el repo solo publica bfloat16) |
| Idiomas soportados | Inglés (en) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors (bfloat16) |
| Capas / anchura | 32 / 4.096 |
| Cabezas de atención | 32 de consulta, 8 de clave/valor (GQA) |
| Anchura feed-forward | 14.336 (SwiGLU) |
| Vocabulario | 100.352 (tiktoken `cl100k_base` + 4 tokens de chat) |
| Embeddings | Atados (tied) |
| Precisión en el repo | bfloat16 |
| Entrenamiento | 300B tokens, 59.450 pasos de 5.046.272 tokens, 44 GPU NVIDIA GB300, 74,6 horas |
| Tamaño del repo | 14,8 GB |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only convencional de estilo Llama, sin innovaciones destacables más allá del uso de grouped-query attention (32 cabezas de consulta frente a 8 de clave/valor, una ratio 4:1) y activación SwiGLU en el feed-forward. Los embeddings de entrada y salida están atados, lo que reduce el recuento de parámetros. No se menciona decodificación especulativa, atención lineal ni mecanismos híbridos SSM.

El entrenamiento cubrió 300B tokens en dos fases: una fase principal que abarca el 90% de los pasos y una fase de annealing (decaimiento de la tasa de aprendizaje) en el 10% final con una mezcla de datos distinta. La composición principal fue 40% FineWeb-Edu, 36% DCLM-baseline, 12% StarCoderData (17 subconjuntos de lenguajes: Python, JavaScript, TypeScript, Java, C, C++, C#, Go, Rust, PHP, Ruby, Shell, SQL, HTML, CSS, Markdown y Jupyter) y 10% FineMath, con un 2% de Wikipedia en inglés. La mezcla de annealing prioriza datos de mayor calidad: FineWeb-Edu con puntuación ≥4 (30%), FineMath 4+ (20%), Cosmopedia v2 (15%), StarCoderData (15%), DCLM-baseline (10%) y Wikipedia (10%). No se documenta RLHF, DPO ni ningún ajuste posterior al pretraining en esta variante base.

## Capacidades

- Generación de texto en inglés: modelo base sin ajuste de instrucciones; completa texto a partir de un prompt.
- Razonamiento y conocimiento general: resultados moderados en MMLU (0,328 en 5-shot) y ARC-Challenge (0,480).
- Generación de código: entrenado con 38B tokens de StarCoderData en 17 lenguajes; HumanEval pass@1 de 0,134 y MBPP pass@1 de 0,184.
- Matemáticas: entrenado con FineMath e InfiWebMath; GSM8K 5-shot de 0,213.
- Tool calling / function calling: no disponible; no se documenta soporte.
- Agentes y razonamiento multi-paso: no disponible; al ser un modelo base sin ajuste, no hay soporte específico.
- Capacidades multilingües: solo inglés; el vocabulario `cl100k_base` cubre otros idiomas, pero el entrenamiento es monolingüe.
- Capacidades especiales: no se documenta modo thinking, visión ni audio.
- Token de chat: el vocabulario incluye cuatro tokens de chat, aunque esta variante es base (existe una variante chat separada).

## Casos de uso

- Investigación educativa sobre entrenamiento de LLM: el modelo sirve para estudiar el efecto de la mezcla de datos, el annealing y las curvas de aprendizaje, ya que la model card documenta la receta completa y los resultados por fase.
- Reproducción de experimentos de scaling: con 7,39B parámetros y 300B tokens (ratio aproximado de 40 tokens por parámetro), es un punto de referencia útil para comparar con Pythia-6.9B (mismo presupuesto de 300B tokens) en estudios de eficiencia de datos.
- Generación de texto en inglés para tareas de completado: redacción asistida, resumen extractivo o generación de borradores donde no se requiera seguir instrucciones complejas.
- Completado de código en entornos controlados: con HumanEval de 0,134, es adecuado para experimentos académicos sobre generación de código, no para producción.
- Fine-tuning supervisado como punto de partida: al ser un modelo base con licencia CC BY-SA 4.0, puede servir de inicialización para ajustes posteriores en investigación, siempre que se respete la cláusula ShareAlike.
- Evaluación comparativa de tokenizadores: el uso de `cl100k_base` con 100.352 entradas permite estudiar el impacto del vocabulario en el rendimiento multilingüe y en código frente a tokenizadores propios de Llama.
- Docencia sobre despliegue de modelos: útil para ilustrar las diferencias entre checkpoints de investigación y checkpoints compatibles con `transformers`, y los requisitos de cargadores personalizados.

## Benchmarks y rendimiento

Resultados con lm-evaluation-harness, todos los modelos evaluados de la misma forma. HellaSwag, ARC-Challenge, PIQA y WinoGrande en zero-shot; MMLU y GSM8K en 5-shot. Se antepone `<|endoftext|>` a cada prompt.

| Modelo | HellaSwag | ARC-Challenge | MMLU | GSM8K |
|---|---:|---:|---:|---:|
| sferical-8B-base | 0,694 | 0,480 | 0,328 | 0,213 |
| sferical-8B chat | 0,685 | 0,496 | 0,330 | 0,221 |
| Pythia-6.9B (300B tokens) | 0,629 | 0,351 | 0,259 | 0,025 |
| Llama 2 7B (2T tokens) | 0,762 | 0,448 | 0,459 | 0,134 |
| Llama 3.1 8B (15T tokens) | 0,794 | 0,550 | 0,654 | 0,502 |

Resultados adicionales zero-shot para sferical-8B-base: ARC-Easy 0,747, PIQA 0,772, WinoGrande 0,661. HumanEval pass@1 de 0,134 y MBPP pass@1 de 0,184.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 14,8 GB solo para los pesos, más overhead de activaciones y caché KV; en la práctica, unos 16-18 GB para contexto corto.
- VRAM estimada en cuantización de 8 bits: no disponible oficialmente; una conversión a int8 rondaría los 7,4 GB de pesos.
- VRAM estimada en cuantización de 4 bits: no disponible oficialmente; una conversión a 4 bits rondaría los 3,7 GB de pesos.
- GPU recomendadas: NVIDIA A100 (40/80 GB), H100, GB300 o cualquier GPU con al menos 24 GB para bfloat16 sin cuantizar.
- GPU de consumo: cabe en una RTX 4090 (24 GB) en bfloat16 con contexto corto; en RTX 3090 (24 GB) también es viable. Para GPUs de 8-16 GB sería necesaria cuantización, que no está publicada.
- Opciones de despliegue: el cargador previsto es `sferical_llm.hub.load` del repositorio educativo privado del autor. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ya que los pesos no son compatibles con `transformers` y no se publican ficheros GGUF.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tokens de entrenamiento | MMLU | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| sferical-8B-base | 7,39B | 4.096 | 300B | 0,328 | 0,213 | CC BY-SA 4.0 | Pesos en HF, cargador privado |
| Pythia-6.9B | 6,9B | 2.048 | 300B | 0,259 | 0,025 | Apache 2.0 | Pesos en HF, compatible con transformers |
| Llama 2 7B | 6,7B | 4.096 | 2T | 0,459 | 0,134 | Llama 2 Community | Pesos en HF, compatible con transformers |
| Llama 3.1 8B | 8,0B | 128.000 | 15T | 0,654 | 0,502 | Llama 3.1 Community | Pesos en HF, compatible con transformers |

Frente a Pythia-6.9B, con el mismo presupuesto de 300B tokens, sferical-8B-base obtiene mejores resultados en HellaSwag, ARC-Challenge, MMLU y GSM8K, lo que sugiere una mezcla de datos más eficiente. Sin embargo, queda por debajo de Llama 2 7B y muy lejos de Llama 3.1 8B, que entrenaron con 2T y 15T tokens respectivamente.

## Limitaciones y advertencias

- Modelo base sin ajuste de instrucciones: no sigue instrucciones de forma fiable ni mantiene conversaciones estructuradas; para ello existe la variante chat.
- Solo inglés: el entrenamiento es monolingüe; el rendimiento en castellano u otros idiomas será deficiente.
- Contexto limitado a 4.096 tokens, muy por debajo de los estándares actuales (128K en Llama 3.1).
- Riesgo de alucinación: al ser un modelo base entrenado con 300B tokens, su conocimiento factual es limitado (MMLU 0,328) y la generación puede contener afirmaciones falsas.
- Sesgos: hereda los sesgos de FineWeb-Edu, DCLM-baseline, Wikipedia y el resto de fuentes web; no se documenta ninguna mitigación.
- Incompatibilidad con `transformers`: los pesos usan nombres de tensor del código de entrenamiento y requieren un cargador privado, lo que dificulta la integración en pipelines estándar.
- Licencia CC BY-SA 4.0: impone obligaciones ShareAlike sobre los pesos derivados; la propia model card reconoce que la aplicación de ShareAlike a pesos de modelos es jurídicamente incierta.
- Restricciones de datos: StarCoderData contiene código de repositorios bajo sus licencias originales; el uso comercial del modelo puede verse afectado por las condiciones de The Stack.
- Sin cuantizaciones publicadas: no hay ficheros GGUF ni versiones int8/int4, lo que limita el despliegue en hardware de consumo.
- Proyecto educativo: el autor lo describe como demostración, no como modelo listo para producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sferical-ai/sferical-8B-base
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset DCLM-baseline 1.0: https://huggingface.co/datasets/mlfoundations/dclm-baseline-1.0-parquet
- Proyecto DCLM: https://datacomp.ai/dclm
- Dataset StarCoderData: https://huggingface.co/datasets/bigcode/starcoderdata
- Dataset The Stack (términos de uso): https://huggingface.co/datasets/bigcode/the-stack#terms-of-use-for-the-stack
- Dataset FineMath: https://huggingface.co/datasets/HuggingFaceTB/finemath
- Dataset SmolLM-Corpus (Cosmopedia v2): https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
- Dataset Wikipedia en inglés: https://huggingface.co/datasets/wikimedia/wikipedia
- Licencia ODC-BY 1.0: https://opendatacommons.org/licenses/by/1-0/
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Licencia CC BY-SA 3.0: https://creativecommons.org/licenses/by-sa/3.0/
- Términos de uso de Common Crawl: https://commoncrawl.org/terms-of-use
- Términos de uso de Wikimedia: https://foundation.wikimedia.org/wiki/Policy:Terms_of_Use
