# psychometrics-ai/seedling-124m-llama

## Resumen

Seedling-124m-llama es un modelo de lenguaje de 124,8 millones de parámetros desarrollado por psychometrics-ai, diseñado como parte de la suite Seedling: un conjunto de modelos de arquitecturas distintas entrenados bajo condiciones controladas (mismos 20.000 millones de tokens, mismo orden, mismo tokenizador y misma semilla aleatoria, 1974) para investigar cómo emergen patrones de respuesta a ítems de tests psicológicos durante el preentrenamiento.

El modelo emplea una arquitectura decoder-only de estilo Llama con atención de consultas agrupadas (GQA), embeddings posicionales rotatorios (RoPE), RMSNorm y SwiGLU. Cuenta con 12 capas, dimensión de embedding de 768, 12 cabezas de atención y 4 cabezas clave/valor, con una longitud de contexto de 1.024 tokens. Se entrenó sobre una mezcla al 50% de FineWeb y FineWeb-Edu.

Su relevancia es fundamentalmente académica: ofrece 11 checkpoints intermedios (desde inicialización hasta 20B tokens) para estudiar la evolución del comportamiento del modelo a lo largo del entrenamiento, y sirve como referencia reproducible de bajo coste (70,03 USD en una A100 de 80 GB durante 31,54 horas) para investigación en psicometría computacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Llama (GQA, RoPE, RMSNorm, SwiGLU) |
| Parametros totales | 124.766.976 (124,8M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | No disponible (pesos en safetensors; compatible con cuantizacion estandar de transformers) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |

Especificaciones arquitectonicas adicionales:

| Parametro | Valor |
|---|---|
| Capas del decoder | 12 |
| Dimension de embedding | 768 |
| Cabezas de atencion | 12 |
| Cabezas clave/valor | 4 |
| Tamano del repo | 5,5 GB |
| Checkpoints disponibles | 11 (ramas: 0, 10M, 30M, 100M, 300M, 1B, 3B, 7B, 10B, 15B, 20B) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de estilo Llama con atención de consultas agrupadas (12 cabezas de consulta y 4 de clave/valor), embeddings posicionales rotatorios, RMSNorm y activación SwiGLU. La arquitectura sigue el patrón estándar de los modelos Llama pequeños, sin innovaciones específicas más allá de la configuración descrita.

El entrenamiento consumió 20.000 millones de tokens en 76.293 pasos de 262.144 tokens cada uno, sobre una mezcla al 50% de FineWeb y FineWeb-Edu (ambos bajo licencia ODC-By 1.0). El tokenizador, compartido por toda la suite Seedling, es un BPE a nivel de byte entrenado sobre OpenWebText. Se usó AdamW con weight decay de 0,1 y betas de 0,9 y 0,95; el learning rate subió linealmente hasta 0,0006 en 200 pasos y luego siguió un schedule coseno hasta 0,00006. El entrenamiento se realizó en una única NVIDIA A100-SXM4-80GB durante 31,54 horas, con un coste estimado de 70,03 USD (68,79 USD correspondientes solo a los pasos de entrenamiento). No se menciona RLHF ni DPO: es un modelo únicamente preentrenado.

## Capacidades

- Generación de texto autoregresiva en inglés (modelo preentrenado, sin instruction tuning).
- Razonamiento básico de secuencias: 84,8% de acierto en la tarea "Next in a sequence" (3-shot).
- Conocimiento gramatical: 80,5% en BLiMP (0-shot).
- Comprensión lectora limitada: 31,8% en LAMBADA y 43,2% en HellaSwag (0-shot).
- Sentido físico: 66,8% en PIQA (0-shot).
- Ciencia elemental: 49,2% en ARC-Easy (0-shot).
- Capacidades matemáticas muy limitadas: 11,7% en matemáticas escritas y 33,3% en matemáticas con opciones (3-shot); 0% en la tabla del 9.
- No soporta tool calling ni function calling (no hay instruction tuning ni formato de herramientas).
- No soporta agentes ni razonamiento multi-paso estructurado.
- Multilingüismo: solo inglés.
- No dispone de modo de razonamiento (thinking mode), visión ni audio.

## Casos de uso

- Investigación en psicometría computacional: el modelo permite estudiar en qué momento del preentrenamiento emergen patrones de respuesta a ítems de tests psicológicos, comparando los 11 checkpoints disponibles (desde inicialización hasta 20B tokens) con los de otras arquitecturas de la suite Seedling entrenadas con los mismos datos y semilla.
- Análisis de dinámica de entrenamiento: los checkpoints intermedios permiten trazar curvas de pérdida de validación, perplejidad y rendimiento en tareas concretas a lo largo de 20.000 millones de tokens, útil para estudiar leyes de escalado y fases de aprendizaje.
- Reproducibilidad de experimentos: al compartir tokenizador, datos, orden y semilla con el resto de la suite, sirve como línea base controlada para comparar arquitecturas (Llama, GPT-2, etc.) en igualdad de condiciones.
- Evaluación de métricas de bajo nivel: con 0,951 bits por byte en WikiText-2, es adecuado como banco de pruebas para validar pipelines de evaluación de perplejidad y bits por byte en modelos pequeños.
- Educación y docencia: su tamaño (124,8M parámetros) y coste de entrenamiento (70 USD) lo hacen apto para demostraciones prácticas de preentrenamiento, tokenización BPE y arquitecturas Llama en cursos de aprendizaje automático.
- Experimentos de continuación de entrenamiento: el repositorio hermano seedling-124m-llama-training conserva el estado final para reanudar el entrenamiento y estudiar ajuste fino o continuación con nuevos datos.
- Generación de texto de baja latencia en entornos con recursos muy limitados: al caber en CPU y en GPUs de gama baja, puede usarse para prototipos de generación de texto en inglés sin requisitos de calidad altos.

## Benchmarks y rendimiento

Resultados del checkpoint final (20B), que obtuvo la menor pérdida de validación:

| Metrica | Valor |
|---|---|
| Pérdida de validación | 3,128 |
| Perplejidad de validación | 22,828 |
| WikiText-2 (bits por byte, 0-shot, 62 artículos) | 0,951 (menor es mejor) |

Precisión en tareas (mayor es mejor):

| Tarea | Shots | Items | Precision |
|---|---:|---:|---:|
| Tabla del 9 | 3 | 12 | 0,0% |
| Matemáticas escritas | 3 | 60 | 11,7% |
| Matemáticas con opciones | 3 | 60 | 33,3% |
| Siguiente en una secuencia | 3 | 33 | 84,8% |
| Siguiente primo | 3 | 21 | 4,8% |
| Gramática (BLiMP) | 0 | 3.350 | 80,5% |
| Última palabra (LAMBADA) | 0 | 500 | 31,8% |
| Final de historia (HellaSwag) | 0 | 500 | 43,2% |
| Sentido físico (PIQA) | 0 | 500 | 66,8% |
| Ciencia (ARC-Easy) | 0 | 500 | 49,2% |

Notas: BLiMP cubre 50 pares de frases por subtest en 67 subtests. LAMBADA, HellaSwag, PIQA y ARC-Easy usan los primeros 500 ítems. HellaSwag cubre solo ActivityNet. HellaSwag y PIQA usan precisión normalizada por longitud.

La model card incluye una figura comparativa con seis modelos abiertos (dos tamaños cada uno de GPT-2, SmolLM2 y Pythia) en WikiText-2 y nueve tests de precisión, pero los valores numéricos de esa comparación no se detallan en el texto.

## Requisitos de hardware

- VRAM estimada para inferencia: en float32, los 124,8M de parámetros ocupan aproximadamente 500 MB; en float16/bfloat16, unos 250 MB; en cuantización de 8 bits, unos 125 MB; en 4 bits, unos 62 MB (estimaciones calculadas a partir del número de parámetros, no publicadas por el autor).
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; el modelo se verificó cargando en CPU con Transformers 5.12.0.
- Cabe holgadamente en GPUs de consumo: RTX 4090, RTX 3090, RTX 3060, e incluso GPUs integradas o CPU.
- Opciones de despliegue: Transformers (AutoModelForCausalLM y AutoTokenizer, con remote code desactivado), text-generation-inference (etiqueta text-generation-inference en el Hub) y endpoints compatibles. No se mencionan integraciones específicas con vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

La model card menciona una comparación gráfica con dos tamaños de GPT-2, SmolLM2 y Pythia en WikiText-2 y nueve tests de precisión, pero no publica los valores numéricos de esos modelos en el texto. La siguiente tabla recoge únicamente los datos disponibles del modelo evaluado y marca como no disponibles los del resto:

| Modelo | Parametros | Contexto | Licencia | Datos de rendimiento |
|---|---|---|---|---|
| Seedling-124m-llama | 124,8M | 1.024 | MIT | WikiText-2 0,951 bpb; BLiMP 80,5%; HellaSwag 43,2% |
| GPT-2 (tamanos comparados) | No disponible | No disponible | No disponible | No disponible en el texto |
| SmolLM2 (tamanos comparados) | No disponible | No disponible | No disponible | No disponible en el texto |
| Pythia (tamanos comparados) | No disponible | No disponible | No disponible | No disponible en el texto |

## Limitaciones y advertencias

- Es un modelo únicamente preentrenado, sin instruction tuning: no sigue instrucciones ni mantiene conversaciones de forma fiable.
- Puede generar texto inexacto o sesgado; no se han documentado sesgos específicos, pero el entrenamiento sobre datos web (FineWeb) implica los sesgos habituales de ese tipo de corpus.
- Las respuestas del modelo no establecen que tenga rasgos psicológicos humanos y no ha sido validado para evaluar a personas.
- Ventana de contexto muy corta (1.024 tokens), lo que limita tareas que requieran contexto extenso.
- Solo inglés; no hay soporte multilingüe.
- Rendimiento muy bajo en matemáticas y tareas numéricas (0% en la tabla del 9, 4,8% en siguiente primo).
- Cada arquitectura de la suite tiene una única semilla de entrenamiento, por lo que los resultados no permiten cuantificar la variación entre semillas.
- Licencia MIT: permite uso comercial, pero el modelo carece de garantías de calidad para producción.
- El tamaño del repositorio (5,5 GB) se debe a los 11 checkpoints en ramas; cargar una revisión concreta requiere especificar el parámetro revision.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/psychometrics-ai/seedling-124m-llama
- Repositorio de estado final para continuación de entrenamiento: https://huggingface.co/psychometrics-ai/seedling-124m-llama-training
- Colección de la suite Seedling: https://huggingface.co/collections/psychometrics-ai/the-seedling-suite
- Sitio del autor: https://psychometrics.ai/
- Código fuente y de entrenamiento: https://github.com/mistr3ated/ai-psychometrics/tree/main/part2-how-llms-learn/seedling/llama
- Dataset FineWeb: https://huggingface.co/datasets/HuggingFaceFW/fineweb
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Corpus OpenWebText: http://Skylion007.github.io/OpenWebTextCorpus
- Referencia arXiv (etiqueta del Hub): arxiv:2406.17557
