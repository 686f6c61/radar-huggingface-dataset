# psychometrics-ai/seedling-124m-llama-deep

## Resumen

Seedling-124m-llama-deep es un modelo de lenguaje de tipo decoder autoregresivo de 124,6 millones de parámetros desarrollado por psychometrics-ai como parte de la suite Seedling, un conjunto controlado de modelos diseñado para investigación psicométrica sobre cómo emergen los comportamientos durante el preentrenamiento. Todos los modelos de la suite se entrenaron con exactamente 20.000 millones de tokens, en el mismo orden, con el mismo tokenizador y la misma semilla aleatoria (1974), lo que permite comparar arquitecturas de forma aislada.

El modelo implementa una arquitectura de estilo Llama con atención de consultas agrupadas (GQA), embeddings posicionales rotatorios (RoPE), RMSNorm y SwiGLU, con 27 capas de decoder, dimensión de embedding de 576, 9 cabezas de atención y 3 cabezas de clave/valor. Su ventana de contexto es de 1.024 tokens.

Su relevancia no reside en el rendimiento absoluto (es un modelo pequeño y sin ajuste por instrucciones) sino en la trazabilidad: mantiene 11 checkpoints intermedios desde inicialización hasta 20B de tokens, lo que permite estudiar la evolución de respuestas a ítems de test psicológicos a lo largo del entrenamiento y entre arquitecturas.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Decoder tipo Llama con GQA, RoPE, RMSNorm y SwiGLU |
| Parámetros totales | 124.558.272 (124,6M) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | No disponible (los pesos se publican en safetensors; no se documentan formatos cuantizados) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (Transformers) |

Especificaciones adicionales de arquitectura: 27 capas de decoder, dimensión de embedding 576, 9 cabezas de atención, 3 cabezas clave/valor, tokenizador BPE byte-level entrenado sobre OpenWebText.

## Arquitectura y entrenamiento

Arquitectura transformer decoder densa de estilo Llama. Usa atención de consultas agrupadas (9 cabezas de query frente a 3 de key/value), embeddings posicionales rotatorios, normalización RMSNorm y activación SwiGLU en las capas feed-forward. El tokenizador es un BPE byte-level compartido por toda la suite Seedling, entrenado sobre OpenWebText (Gokaslan & Cohen, 2019).

Entrenamiento: 20.000 millones de tokens mezclando FineWeb y FineWeb-Edu al 50%, ambos bajo licencia ODC-By 1.0. Se ejecutaron 76.293 pasos de 262.144 tokens cada uno. Optimizador AdamW con weight decay 0,1 y betas (0,9; 0,95). Programación de tasa de aprendizaje: incremento lineal hasta 0,0006 en 200 pasos y descenso coseno hasta 0,00006. No se menciona RLHF, DPO ni ajuste por instrucciones; es un modelo exclusivamente preentrenado. El coste estimado de entrenamiento fue de 90,75 USD con una NVIDIA A100-SXM4-80GB durante 40,88 horas (tasa de 2,22 USD/hora; 89,06 USD atribuidos solo a pasos de entrenamiento). Semilla aleatoria 1974; cada arquitectura de la suite cuenta además con cuatro semillas de inicialización (1974, 2012, 2015 y 2026). El repositorio incluye 11 checkpoints como ramas: 0, 10M, 30M, 100M, 300M, 1B, 3B, 7B, 10B, 15B y 20B (por defecto, `main` apunta a 20B). El estado final para continuar entrenamiento está en el repositorio separado `seedling-124m-llama-deep-training`.

## Capacidades

- Generación de texto autoregresiva en inglés con contexto de 1.024 tokens.
- Modelo base preentrenado: no dispone de ajuste por instrucciones ni de plantilla de chat.
- Razonamiento elemental y completado de secuencias (84,8% de acierto en la tarea "next in a sequence" con 3 ejemplos).
- Conocimiento gramatical sintáctico (82,0% en BLiMP).
- Comprensión de sentido físico y sentido común básico (67,0% en PIQA, 43,4% en HellaSwag).
- No se documenta soporte de tool calling, function calling, agentes, modo de razonamiento explícito, visión ni audio.
- Capacidad multilingüe limitada al inglés, según la model card.
- Trazabilidad experimental: permite evaluar el comportamiento del modelo en 11 puntos distintos del entrenamiento.

## Casos de uso

- Investigación psicométrica sobre emergencia de rasgos: usar los 11 checkpoints para medir en qué punto del entrenamiento aparecen patrones de respuesta a ítems de test psicológicos y cómo varían entre arquitecturas con el mismo presupuesto de tokens.
- Estudio de escalado controlado: comparar Seedling-124m-llama-deep frente a otros modelos de la suite Seedling con idénticos datos, orden y semilla para aislar el efecto de la arquitectura (Llama frente a otras) sin confundir variables.
- Reproducción de experimentos de preentrenamiento: reanudar el entrenamiento desde `seedling-124m-llama-deep-training` o desde cualquier rama intermedia para validar protocolos de optimización (AdamW, cosine decay) con un coste de GPU conocido (menos de 100 USD en A100).
- Evaluación de benchmarks en modelos pequeños: usar el modelo como referencia base de 125M parámetros en comparaciones de bits-per-byte (WikiText-2: 0,945) y precisión zero-shot (BLiMP, LAMBADA, HellaSwag, PIQA, ARC-Easy).
- Validación de pipelines de carga de checkpoints: el modelo sirve como caso de prueba verificado con Transformers 5.12.0 (diferencia máxima de logits float32 de 3,53e-05, continuaciones greedy idénticas en 5 prompts fijos) para probar infraestructura de inferencia.
- Docencia en procesamiento de lenguaje natural: ejemplo didáctico de arquitectura Llama con 27 capas y 576 dimensiones, entrenable desde cero en una única A100 por menos de 100 USD, con 11 puntos de control para ilustrar la curva de pérdida y la evolución de capacidades.
- Generación de texto exploratoria en inglés: completar textos educativos o artículos técnicos breves, dado su entrenamiento sobre FineWeb-Edu y FineWeb, siempre con verificación posterior por tratarse de un modelo base sin ajuste de instrucciones.

## Benchmarks y rendimiento

Resultados del checkpoint `20B` (el de menor pérdida de validación):

| Métrica | Valor |
|---|---|
| Pérdida de validación | 3,105 |
| Perplejidad de validación | 22,318 |
| WikiText-2 bits per byte (zero-shot, 62 artículos) | 0,945 (menor es mejor) |

Precisión en tareas (shots = ejemplos de trabajo en el prompt; mayor es mejor):

| Tarea | Shots | Ítems | Precisión |
|---|---:|---:|---:|
| Tabla del 9 | 3 | 12 | 0,0% |
| Matemáticas graduadas, escrito | 3 | 60 | 13,3% |
| Matemáticas graduadas, elección | 3 | 60 | 35,0% |
| Siguiente en una secuencia | 3 | 33 | 84,8% |
| Siguiente primo | 3 | 21 | 9,5% |
| Gramática (BLiMP) | 0 | 3.350 | 82,0% |
| Última palabra (LAMBADA) | 0 | 500 | 35,0% |
| Final de historia (HellaSwag) | 0 | 500 | 43,4% |
| Sentido físico (PIQA) | 0 | 500 | 67,0% |
| Ciencia (ARC-Easy) | 0 | 500 | 48,6% |

Notas metodológicas: BLiMP cubre 50 pares de frases por subtest en 67 subtests; LAMBADA, HellaSwag, PIQA y ARC-Easy usan los primeros 500 ítems; HellaSwag cubre solo ActivityNet; HellaSwag y PIQA usan precisión normalizada por longitud. La model card incluye una figura comparativa frente a dos tamaños de GPT-2, SmolLM2 y Pythia en WikiText-2 y nueve tests de precisión, pero los valores numéricos de esa comparación no están tabulados en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 0,5 GB de pesos (124,6M parámetros × 4 bytes), más activaciones; en float16/bfloat16, alrededor de 0,25 GB. En cuantización de 8 bits o 4 bits sería sustancialmente menor, aunque no se documentan checkpoints cuantizados.
- Con 124,6M de parámetros y contexto de 1.024 tokens, el modelo cabe con holgura en cualquier GPU de consumo, desde tarjetas de 4 GB en adelante, y es viable incluso en CPU.
- GPU de referencia en el entrenamiento: 1 × NVIDIA A100-SXM4-80GB durante 40,88 horas (coste estimado 90,75 USD). Para inferencia no se especifican GPU recomendadas.
- Opciones de despliegue: Transformers (`AutoModelForCausalLM`, `AutoTokenizer`), con verificación realizada en Transformers 5.12.0 en CPU y código remoto deshabilitado; los tags del repositorio incluyen `text-generation-inference` y `endpoints_compatible`, lo que indica compatibilidad con TGI y endpoints compatibles. No se documenta soporte GGUF, Ollama ni llama.cpp.
- Latencia y throughput: no disponibles.
- Selección de checkpoint: se puede cargar cualquiera de las 11 ramas mediante el parámetro `revision` (por ejemplo, `revision="1B"`).

## Comparativa con modelos similares

La model card menciona una comparación gráfica con dos tamaños de GPT-2, SmolLM2 y Pythia sobre WikiText-2 y nueve tests de precisión, pero los datos numéricos de esa comparativa no están disponibles en la información proporcionada.

| Modelo | Parámetros | Contexto | Licencia | Rendimiento publicado en esta ficha |
|---|---|---|---|---|
| Seedling-124m-llama-deep | 124,6M | 1.024 tokens | MIT | WikiText-2 0,945 bpb; BLiMP 82,0%; PIQA 67,0% |
| GPT-2 (tamaños comparados) | No disponible en la información | No disponible en la información | No disponible en la información | No disponible en la información |
| SmolLM2 (tamaños comparados) | No disponible en la información | No disponible en la información | No disponible en la información | No disponible en la información |
| Pythia (tamaños comparados) | No disponible en la información | No disponible en la información | No disponible en la información | No disponible en la información |

## Limitaciones y advertencias

- Modelo base sin ajuste por instrucciones: no sigue instrucciones de forma fiable y puede generar texto inexacto o sesgado.
- Riesgo de alucinación alto en un modelo de 125M de parámetros entrenado solo 20B de tokens; las tareas matemáticas y de razonamiento simbólico muestran resultados muy bajos (0,0% en la tabla del 9, 9,5% en primos, 13,3% en matemáticas escritas).
- Ventana de contexto limitada a 1.024 tokens, insuficiente para tareas de contexto largo o documentos extensos.
- Solo inglés: no hay soporte multilingüe documentado.
- Sus respuestas no demuestran rasgos psicológicos humanos y el modelo no está validado para evaluar personas, tal como advierte la model card.
- Licencia MIT: permite uso comercial, pero al ser un modelo base sin garantías de calidad, cualquier despliegue en producción requeriría ajuste posterior y verificación de sesgos.
- Los datos de entrenamiento (FineWeb y FineWeb-Edu, licencia ODC-By 1.0) pueden contener sesgos heredados de la web.
- El repositorio ocupa 5,5 GB por incluir 11 checkpoints; la carga por defecto corresponde al checkpoint final `20B`.
- No se documentan versiones cuantizadas oficiales, por lo que el despliegue en entornos restringidos dependerá de conversiones propias.
- Las cifras de benchmarks provienen de la propia model card y se verificaron mediante repetición de las peticiones guardadas (10 de 10 exactitudes reproducidas), pero no hay evaluación independiente publicada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/psychometrics-ai/seedling-124m-llama-deep
- Checkpoint para continuar entrenamiento: https://huggingface.co/psychometrics-ai/seedling-124m-llama-deep-training
- Colección de la suite Seedling: https://huggingface.co/collections/psychometrics-ai/the-seedling-suite
- Sitio del proyecto: https://psychometrics.ai/
- Código fuente y de entrenamiento: https://github.com/mistr3ated/ai-psychometrics/tree/main/part2-how-llms-learn/seedling/llama-deep
- Dataset FineWeb: https://huggingface.co/datasets/HuggingFaceFW/fineweb
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Corpus OpenWebText: http://Skylion007.github.io/OpenWebTextCorpus
- Referencia arXiv indicada en los tags: https://arxiv.org/abs/2406.17557
