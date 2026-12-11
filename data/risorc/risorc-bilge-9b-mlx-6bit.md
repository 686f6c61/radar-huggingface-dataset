# risorc/risorc-Bilge-9B-MLX-6bit

## Resumen

risorc-Bilge-9B-MLX-6bit es una cuantización no oficial en formato MLX de 6 bits del modelo base Bilge-9B-base, desarrollado por TÜBİTAK BİLGEM (el centro de investigación tecnológica del estado turco). El modelo original es un transformer de tipo decoder-only con 9.031.693.312 parámetros (aproximadamente 9B), y esta variante ha sido convertida y cuantizada por el usuario independiente risorc mediante `mlx-lm` 0.32.2 para su ejecución en Apple Silicon. No se ha realizado entrenamiento ni fine-tuning adicional: solo conversión de formato y cuantización.

La relevancia de esta ficha es doble. Por un lado, permite ejecutar un modelo de 9B en Macs con 16 GB de memoria unificada, algo imposible con los pesos en precisión completa. Por otro, es un ejemplo de cuantización comunitaria de un modelo con licencia restrictiva (Bilge Community License 1.0, basada en Apache-2.0 con términos adicionales), lo que introduce consideraciones legales importantes para uso comercial. El modelo es de tipo base: no tiene plantilla de chat ni está alineado para diálogo; su función es la continuación de texto.

El contexto de esta ficha es limitado: no se dispone de información sobre la longitud de contexto del modelo original, la composición del dataset de entrenamiento ni resultados de benchmarks completos. La model card indica que las métricas de las variantes MLX están "pendientes" (pending) y que las que se muestran se midieron sobre subconjuntos de 150 ítems, por lo que no son comparables con las cifras de conjunto completo de otros formatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (según la familia Qwen3, etiqueta `qwen3` en Hugging Face; no confirmado en la model card) |
| Parametros totales | 9.031.693.312 (≈9B) |
| Parametros activos | no disponible (no es MoE según los datos disponibles) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 6-bit (esta variante); existen variantes 3-bit, 4-bit, 5-bit, 8-bit y mixed-4-6 del mismo autor |
| Idiomas soportados | Turco (tr) e inglés (en) |
| Licencia | Bilge Community License 1.0 (`bilge-community-1.0`, Apache-2.0 con términos adicionales) |
| Formato de pesos | safetensors en formato MLX (librería `mlx`, `mlx-lm`) |
| Tamano del repo | 7,3 GB |
| Modelo base | BILGEM-AI/Bilge-9B-base |
| Relacion con el base | Quantized (solo conversión y cuantización, sin entrenamiento) |
| Memoria mínima recomendada | 16 GB (Mac) |
| Tokens especiales | BOS `<|im_start|>` (id 0); EOS `<|im_end|>` (id 1) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo original más allá de la etiqueta `qwen3` en Hugging Face, que sugiere una arquitectura de la familia Qwen3 (transformer decoder-only con atención estándar y posibles mejoras de eficiencia de esa familia). No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO. El modelo es de tipo base, lo que implica que no ha pasado por un proceso de alineación conversacional: no tiene plantilla de chat y su comportamiento esperado es la continuación de texto.

Esta variante concreta no introduce ninguna innovación arquitectónica: es una conversión de formato (de safetensors originales a formato MLX) y una cuantización a 6 bits realizada con `mlx_lm convert -q` sobre `mlx-lm` 0.32.2. La cuantización reduce el tamaño de los pesos de forma significativa (repo de 7,3 GB frente a los aproximadamente 18 GB que ocuparían los pesos en bf16/fp16) a costa de una posible pérdida de precisión, especialmente en tareas numéricas y de código, como advierte la propia model card.

## Capacidades

- Generación y continuación de texto libre en turco e inglés.
- Razonamiento básico y respuesta a preguntas en formato few-shot (la model card recomienda incluir ejemplos en el prompt para tareas de pregunta-respuesta).
- Capacidad matemática limitada: la model card reporta un resultado de GSM8K-TR de 57,5 en la variante MLX (subconjunto de 150 ítems), que colapsa por debajo de 1 si se aplica `repetition_penalty` 1.1, por lo que se recomienda desactivar esa penalización en tareas numéricas.
- Generación de código: no confirmada explícitamente en la información disponible; el modelo base Qwen3 suele tener capacidad de código, pero no hay datos para esta variante.
- Multilingüismo: limitado a turco e inglés según los metadatos.
- No soporta tool calling ni function calling de forma nativa (modelo base sin alineación).
- No soporta agentes ni razonamiento multi-paso estructurado (sin modo thinking ni plantilla de chat).
- Sin capacidades de visión, audio ni multimodalidad.
- Ejecución en Apple Silicon mediante MLX, con integración en `mlx-lm`.

## Casos de uso

- Continuación de texto en turco para generación de documentos: el modelo puede recibir un fragmento de texto y continuarlo de forma coherente, aprovechando su naturaleza de modelo base y su entrenamiento principal en turco. Adecuado para borradores, resúmenes extractivos o generación de contenido estructurado con few-shot.
- Prototipado e investigación en Mac: investigadores que necesiten experimentar con un modelo de 9B en turco sin GPU dedicada pueden ejecutarlo en un Mac con 16 GB de memoria unificada, con un throughput de aproximadamente 14,9 tokens/s en un Mac mini M4.
- Evaluación de cuantizaciones: este repo forma parte de una colección de variantes (3, 4, 5, 6, 8 bits y mixed) con scripts y datos de benchmark publicados, lo que lo convierte en un caso de estudio para medir el impacto de la cuantización MLX en un modelo turco.
- Generación de texto aumentada con recuperación (RAG) en turco: aunque el modelo no tiene plantilla de chat, se puede construir un pipeline que inserte documentos recuperados en el prompt y pida al modelo que continúe con una respuesta, usando few-shot para guiar el formato.
- Tareas de clasificación y etiquetado mediante prompting few-shot: el modelo puede completar patrones del tipo "Texto: ... Etiqueta:" si se le proporcionan ejemplos suficientes en el prompt.
- Educación e investigación lingüística en turco: útil para estudiar el comportamiento de modelos base entrenados en turco, analizar sesgos o generar corpus sintéticos, siempre con revisión humana.
- Desarrollo de aplicaciones locales sin conexión: al ejecutarse con MLX en Apple Silicon, permite construir herramientas de escritorio que procesen texto en turco sin enviar datos a la nube, relevante por privacidad.

## Benchmarks y rendimiento

La model card solo proporciona datos parciales de rendimiento para las variantes MLX, medidos sobre subconjuntos de 150 ítems en un Mac mini M4 con 16 GB. Las métricas de calidad (ARC-TR, HellaSwag-TR, PIQA-TR, GSM8K-TR, PPL tr) figuran como "pending" para esta variante. Solo se dispone de throughput y memoria:

| Metrica | Valor (MLX-6bit) |
|---|---|
| Generacion (tok/s, Mac mini M4 16 GB) | 14,9 |
| Memoria pico (GB) | 7,4 |
| ARC-TR | pendiente |
| HellaSwag-TR | pendiente |
| PIQA-TR | pendiente |
| GSM8K-TR | pendiente (la card menciona 57,5 en un subconjunto de 150 items para la variante MLX, sin especificar cual) |
| PPL tr | pendiente |

No se han publicado resultados de benchmarks completos en la información disponible. No se deben comparar estas cifras parciales con las de conjuntos completos de otros formatos.

## Requisitos de hardware

- VRAM/memoria unificada: mínimo 16 GB en Mac; memoria pico medida de 7,4 GB durante la generación en un Mac mini M4 de 16 GB.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra). No es compatible con CUDA de forma nativa en este formato; para GPU NVIDIA habría que usar los pesos originales en safetensors con vLLM, TGI o llama.cpp (no disponibles en este repo).
- Cabe en GPU de consumo: sí, en Macs con al menos 16 GB de memoria unificada. No está pensado para GPUs de consumo NVIDIA en este formato MLX.
- Opciones de despliegue: `mlx-lm` (librería oficial de MLX para LLMs). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este repo concreto; para esos runtimes habría que convertir los pesos a GGUF u otros formatos.
- Latencia y throughput: 14,9 tokens/s de generación en Mac mini M4 con 16 GB (dato medido por el autor). La latencia de primer token no se reporta.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Se puede comparar con las otras variantes del mismo autor, que sí están documentadas:

| Variante | Tamano (GB) | Tokens/s (Mac mini M4) | Memoria pico (GB) |
|---|---:|---:|---:|
| MLX-3bit | 3,70 | 26,3 | 4,0 |
| MLX-4bit | 4,80 | 20,7 | 5,1 |
| MLX-5bit | 5,80 | 17,3 | 6,3 |
| MLX-6bit | 6,90 | 14,9 | 7,4 |
| MLX-8bit | pendiente | pendiente | pendiente |
| MLX-mixed-4-6 | pendiente | pendiente | pendiente |

Para comparar con modelos de otros autores (por ejemplo, Qwen3-8B, Llama-3.1-8B o Gemma-2-9B) no hay datos en la información disponible, y además el enfoque en turco de Bilge-9B hace que la comparación directa no sea trivial.

## Limitaciones y advertencias

- Modelo base sin alineación: no mantiene conversaciones, no sigue instrucciones de sistema y no tiene plantilla de chat. Usarlo como asistente requiere few-shot o fine-tuning.
- Cuantización agresiva: la reducción a 6 bits puede degradar tareas numéricas y de código; la model card documenta que GSM8K-TR colapsa si se aplica `repetition_penalty` 1.1, lo que sugiere fragilidad en la generación de números.
- Benchmarks incompletos: las métricas de calidad están pendientes y las que existen se midieron sobre subconjuntos de 150 ítems, por lo que no son concluyentes.
- Licencia restrictiva: Bilge Community License 1.0 incluye términos adicionales de uso aceptable sobre Apache-2.0. Es imprescindible revisar `LICENSE`, `NOTICE` y `TRADEMARK.md` antes de un uso comercial. "Tübitak Bilge" es una marca registrada de TÜBİTAK BİLGEM y no se puede usar de forma que sugiera respaldo oficial.
- Cuantización no oficial: el autor declara explícitamente que no está creada, probada ni respaldada por TÜBİTAK ni por TÜBİTAK BİLGEM. No hay garantía de calidad ni soporte.
- Idiomas limitados: solo turco e inglés; el rendimiento en castellano no está documentado y probablemente sea deficiente.
- Riesgo de alucinación: como todo modelo base, puede generar texto plausible pero falso, especialmente en dominios especializados.
- Sesgos: no hay información disponible sobre sesgos evaluados; al ser un modelo entrenado principalmente en turco, puede reflejar sesgos culturales y lingüísticos de ese corpus.
- Contexto desconocido: no se conoce la longitud de contexto, lo que limita el diseño de pipelines que dependan de ventanas largas.
- Fecha de creación futura (2026-12-11): el repositorio tiene marcas temporales posteriores a la fecha actual de muchos entornos; conviene verificar la integridad y procedencia de los archivos antes de usarlos en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/risorc/risorc-Bilge-9B-MLX-6bit
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Variante MLX-3bit: https://huggingface.co/risorc/risorc-Bilge-9B-MLX-3bit
- Variante MLX-4bit: https://huggingface.co/risorc/risorc-Bilge-9B-MLX-4bit
- Variante MLX-5bit: https://huggingface.co/risorc/risorc-Bilge-9B-MLX-5bit
- Variante MLX-8bit: https://huggingface.co/risorc/risorc-Bilge-9B-MLX-8bit
- Variante MLX-mixed-4-6: https://huggingface.co/risorc/risorc-Bilge-9B-MLX-mixed-4-6
- Colección de cuantizaciones del autor: https://huggingface.co/risorc
- Datos y scripts de benchmark: https://huggingface.co/datasets/risorc/risorc-Bilge-9B-quantization-benchmarks
- Licencia Bilge: https://bilge.gov.tr/license
- Librería MLX-LM: https://github.com/ml-explore/mlx-lm
