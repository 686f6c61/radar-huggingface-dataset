# nkthebass/tinybrainbot-25m-v5.1-base

## Resumen

TinyBrainBot-25M-v5.1-Base es un modelo de lenguaje de tipo base (pretrained, sin ajuste por instrucciones) entrenado desde cero por el desarrollador independiente nkthebass. Con 30.554.496 parámetros totales (25,2M en el transformer más 5,4M en un embedding atado para un vocabulario de 14k tokens), se posiciona en la categoría de modelos ultrapequeños orientados a investigación, experimentación con recetas de entrenamiento y despliegue en entornos con recursos mínimos. La versión 5.1 continúa la línea v4 e introduce un decaimiento final del learning rate sobre datos de ciencia, libros de texto escolares, texto denso en hechos y matemáticas reales.

El modelo se entrena sobre 12.600 millones de tokens procedentes de una mezcla amplia de corpus educativos y de razonamiento (FineWeb-Edu, DCLM, Wikipedia, Cosmopedia, SmolLM-Corpus, FineMath, MegaMath, FinePDFs-Edu, The Stack Smol, OpenMathInstruct-2, entre otros). Emplea Grouped Query Attention (GQA) y se distribuye en formatos safetensors y GGUF, con licencia Apache 2.0. Su relevancia actual reside en servir como banco de pruebas reproducible de recetas de preentrenamiento a escala muy reducida: permite validar estrategias de mezcla de datos, decaimiento final y evaluación en lm-eval-harness sin necesidad de infraestructura de GPU de gama alta.

Es importante subrayar que se trata de un modelo base en inglés, sin alineamiento por RLHF ni DPO, y con un rendimiento absoluto bajo en términos generales (MMLU 24,46 %). Su interés es comparativo y metodológico, no de producción generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con Grouped Query Attention (GQA) |
| Parametros totales | 30.554.496 (25,2M transformer + 5,4M embedding atado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF disponible (variantes concretas no especificadas); safetensors en float32 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 25,2M de parámetros en el cuerpo, con un embedding atado de 5,4M parámetros para un vocabulario de 14.000 tokens, lo que suma 30,6M totales. Incorpora Grouped Query Attention (GQA), una elección que reduce el coste de memoria de la caché KV respecto a la atención multi-cabeza completa, algo especialmente útil en modelos pequeños que se despliegan en contextos con recursos limitados. No se especifica el número de capas, dimensiones ocultas ni número de cabezas en la información disponible.

El preentrenamiento se realizó desde cero sobre 12.600 millones de tokens, una ratio de aproximadamente 412 tokens por parámetro, muy por encima de la regla de Chinchilla. La mezcla de datos combina corpus web filtrados por calidad educativa (FineWeb-Edu, FinePDFs-Edu, DCLM y variantes como DCLM-Ultra-1.1 y FactBase-DCLM), enciclopedias (Wikipedia), datos sintéticos y de razonamiento (Cosmopedia, SmolLM-Corpus, OpenMathInstruct-2, orca-math), matemáticas (FineMath, MegaMath-Web-Pro-Max), código (The Stack Smol), libros (Project Gutenberg, BookCorpusOpen) y QA (gooaq, eli5, FinePhrase). La receta v5.1 aplica un decaimiento final del learning rate sobre ciencia, libros de texto escolares, texto denso en hechos y matemáticas reales. No se menciona RLHF ni DPO; es un modelo puramente base. La model card indica que los pesos se reemplazaron el 27 de noviembre de 2026 para reducir un top-up aritmético previo que no se confirmó en conjuntos ocultos del Open SLM Leaderboard.

## Capacidades

- Generación de texto autoregresiva en inglés, sin ajuste por instrucciones.
- Razonamiento de sentido común y QA científico a nivel básico (resultados por encima del azar en PIQA, SciQ y ARC-Easy).
- Aritmética ligera: la receta incluye datos matemáticos y el autor reporta ArithMark-3 en 39,20 (acc_norm).
- Capacidad de continuación de texto y modelado de lenguaje (LAMBADA OpenAI 24,30 % de accuracy).
- No soporta tool calling ni function calling de forma nativa.
- No dispone de modo de razonamiento explícito (thinking mode) ni etiquetas think.
- Sin capacidades multimodales (ni visión ni audio).
- Sin capacidades de agente ni razonamiento multi-paso entrenado.
- Multilingüismo limitado al inglés; no se declaran otros idiomas.

## Casos de uso

- Investigación en recetas de preentrenamiento: sirve como banco de pruebas reproducible para medir el impacto de mezclas de datos, decaimiento final del learning rate y top-ups específicos (por ejemplo, aritmética) sobre un modelo de 25M, con coste de cómputo mínimo y evaluación estandarizada en lm-eval-harness.
- Educación y docencia: permite ilustrar en clase el funcionamiento interno de un transformer entrenado desde cero, inspeccionando pesos, atención y curvas de entrenamiento sin necesidad de infraestructura pesada.
- Evaluación comparativa de modelos pequeños: al publicar resultados completos en 13 benchmarks, es útil como baseline para contrastar nuevas arquitecturas o recetas de modelos de menos de 50M de parámetros.
- Generación de texto exploratoria y completado de frases: puede emplearse para estudiar el comportamiento de un modelo base en tareas de continuación, análisis de perplejidad y experimentos de prompting sin esperar respuestas alineadas.
- Despliegue en dispositivos de borde y entornos con recursos mínimos: con 30,6M de parámetros y pesos GGUF, cabe en CPU, Raspberry Pi o microcontroladores de gama alta, útil para demos de inferencia local y pruebas de latencia en hardware restringido.
- Filtrado y clasificación ligera de texto: mediante scoring de verosimilitud (perplejidad) puede usarse como componente auxiliar en pipelines de filtrado de datos, detección de texto anómalo o ranking de candidatos, aprovechando su bajo coste de inferencia.
- Experimentación con cuantización: al ofrecerse en GGUF, sirve para estudiar la degradación de calidad al cuantizar modelos ultrapequeños y comparar esquemas de cuantización en un régimen donde el ruido numérico pesa más.

## Benchmarks y rendimiento

Resultados declarados por el autor (0-shot, float32, conjuntos de test completos, lm-eval-harness v0.4.13; no verificados de forma independiente):

| Benchmark | v5.1 | v4 |
|---|--:|--:|
| ARC-Easy (acc_norm) | 46,89 | 42,09 |
| ARC-Challenge (acc_norm) | 30,12 | 24,91 |
| HellaSwag (acc_norm) | 29,78 | 28,86 |
| PIQA (acc_norm) | 62,02 | 60,23 |
| OpenBookQA (acc_norm) | 32,00 | 31,20 |
| SciQ (acc_norm) | 64,10 | 65,90 |
| WinoGrande (acc) | 52,96 | 52,57 |
| BoolQ (acc) | 52,26 | 57,77 |
| LAMBADA OpenAI (acc) | 24,30 | 22,78 |
| MMLU (acc) | 24,46 | 23,69 |
| CommonsenseQA (acc) | 22,69 | 20,31 |
| Social IQa (acc) | 37,05 | 37,15 |
| ArithMark-3 (acc_norm) | 39,20 | 35,20 |
| Open SLM Leaderboard Intelligence Index | 16,64 | 12,54 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en float32 (30,6M parámetros × 4 bytes ≈ 122 MB de pesos, más caché KV y activaciones); en cuantización GGUF de 4 bits el peso ronda los 15-20 MB.
- GPU recomendadas: cualquier GPU moderna es sobredimensionada; una RTX 4090 o A100 no aportan ventaja práctica. Funciona en GPUs de gama baja (GTX 1050, T4) y en CPU.
- Cabe en cualquier GPU consumer, incluida una Raspberry Pi 4/5 y placas con 2 GB de RAM.
- Opciones de despliegue: transformers (referencia), llama.cpp y Ollama mediante los pesos GGUF, y text-generation-inference (el modelo está etiquetado como endpoints_compatible y text-generation-inference).
- Latencia y throughput: no se publican cifras oficiales; por tamaño, la inferencia en CPU es viable en tiempo real para secuencias cortas y el throughput en GPU es muy alto (miles de tokens por segundo en hardware moderno), aunque no hay mediciones verificadas disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU (0-shot) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TinyBrainBot-25M-v5.1-Base | 30,6M | No disponible | 24,46 | Apache 2.0 | HF (safetensors + GGUF) |
| TinyBrainBot-25M-v4-Base | ~30,6M | No disponible | 23,69 | Apache 2.0 | HF |
| SmolLM-135M (HuggingFaceTB) | 135M | 2.048 tokens | No disponible en esta ficha | Apache 2.0 | HF |
| TinyLlama-1.1B | 1,1B | 2.048 tokens | No disponible en esta ficha | Apache 2.0 | HF |

La comparación directa con SmolLM-135M o TinyLlama-1.1B no es homogénea: son modelos entre 4 y 36 veces mayores, y sus cifras de MMLU no se han consultado para esta ficha. El competidor natural del TinyBrainBot-25M es su propia versión v4, frente a la que mejora en 10 de los 13 benchmarks reportados.

## Limitaciones y advertencias

- Modelo base sin alineamiento: no sigue instrucciones, no mantiene diálogos y no rechaza peticiones dañinas; requiere ajuste fino para cualquier uso conversacional.
- Rendimiento absoluto bajo: MMLU 24,46 % y LAMBADA 24,30 % indican conocimiento factual y de mundo muy limitado; el riesgo de alucinación es alto y esperable.
- Solo inglés: no hay soporte declarado para castellano ni otros idiomas.
- Longitud de contexto no documentada: no se especifica la ventana máxima, lo que impide planificar usos con contexto largo.
- Sesgos: al entrenarse sobre corpus web y educativos mayoritariamente en inglés, hereda sesgos de esas fuentes; no se ha realizado auditoría de sesgos.
- Resultados no verificados: todos los benchmarks los declara el autor (verified: false); la model card reconoce que un top-up aritmético previo no se confirmó en conjuntos ocultos, lo que aconseja tratar las cifras con cautela.
- Licencia Apache 2.0: permite uso comercial, pero la ausencia de garantías y el bajo rendimiento desaconsejan su uso en producción generalista.
- Sin soporte de tool calling, agentes ni multimodalidad: no apto para pipelines que requieran estas capacidades.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nkthebass/tinybrainbot-25m-v5.1-base
- Versión anterior v4: https://huggingface.co/nkthebass/tinybrainbot-25m-v4-base
- EleutherAI lm-eval-harness: https://github.com/EleutherAI/lm-evaluation-harness
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset DCLM-Baseline: https://huggingface.co/datasets/mlfoundations/dclm-baseline-1.0
- Dataset Cosmopedia: https://huggingface.co/datasets/HuggingFaceTB/cosmopedia
- Dataset SmolLM-Corpus: https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
- Dataset OpenMathInstruct-2: https://huggingface.co/datasets/nvidia/OpenMathInstruct-2
