# Nexiquar/Nexiquar-LLM-Zero-Model

## Resumen

NexiAgent v2 (ID de Hugging Face: Nexiquar/Nexiquar-LLM-Zero-Model) es un modelo de lenguaje desarrollado por Nexiquar, entrenado íntegramente desde cero sin partir de pesos de terceros. Según la model card, la arquitectura, el tokenizador BPE y el autograd están escritos en NumPy puro: un transformer decoder con atención causal multi-head, MLP, LayerNorm y weight tying.

Con 863.872 parámetros, vocabulario BPE de 2.000 tokens y una ventana de contexto de 112 tokens, el modelo se sitúa muy por debajo de los LLM convencionales: no compite en capacidades generales, sino que se presenta como un ejercicio transparente de entrenamiento desde cero. El corpus declarado cubre ejemplos originales de HTML, CSS, JavaScript y Python, modelado 3D con Blender y Three.js, gramática italiana, nociones de chino y material parafraseado de Wikipedia.

Su relevancia es limitada para producción, pero puede resultar de interés didáctico para quienes quieran reproducir un pipeline completo de tokenización BPE, arquitectura transformer y entrenamiento con AdamW en CPU a coste cero. El repositorio ocupa 0.0 GB y no incluye resultados de benchmarks validados para v2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder con atención causal multi-head, MLP, LayerNorm y weight tying |
| Parametros totales | 863.872 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 112 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Italiano y chino (según la model card; el campo de idiomas de la ficha de Hugging Face figura como no disponible) |
| Licencia | Apache-2.0 |
| Formato de pesos | No disponible (el tamaño del repositorio es de 0.0 GB; la card menciona NumPy puro) |

## Arquitectura y entrenamiento

NexiAgent v2 es un transformer decoder de 863.872 parámetros con vocabulario BPE de 2.000 tokens, atención causal multi-head, capas MLP, normalización LayerNorm y weight tying entre la capa de entrada y la de salida. No se emplea ningún modelo base ni权重 de terceros: la propia model card afirma que arquitectura, tokenizador y autograd están implementados en NumPy puro.

El entrenamiento se realizó en CPU gratuita con el optimizador AdamW y coste declarado de 0 €. El corpus combina ejemplos originales de código (HTML, CSS, JavaScript y Python), modelado 3D con Blender y Three.js, mini-sitios HTML verificados ejecutando el código y corrigiendo errores, gramática italiana y nociones de chino redactadas con palabras propias, títulos o índices de libros de programación gratuitos (sin copiar su contenido) y hechos parafraseados de Wikipedia IT/EN bajo CC BY-SA con atribución. No se declara datos de RLHF, DPO ni ajuste por instrucciones en la información disponible.

## Capacidades

- Generación de texto breve, en estilo de apuntes o curso, según los datos declarados en la model card.
- Generación de código en HTML, CSS, JavaScript y Python a partir de ejemplos del corpus.
- Contenido relacionado con modelado 3D (Blender y Three.js).
- Gramática y fases del italiano y nociones básicas de chino.
- Respuestas de tipo pregunta/respuesta derivadas de Wikipedia parafraseada.
- Soporte de tool calling: no declarado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas a italiano y chino según la model card.
- Capacidades de visión, audio o modo de razonamiento explícito: no disponibles.

## Casos de uso

- Docencia de transformadores desde cero: el modelo sirve como ejemplo reproducible para explicar tokenización BPE, atención causal multi-head, weight tying y entrenamiento con AdamW sobre CPU.
- Generación de fragmentos cortos de código HTML, CSS o JavaScript en laboratorios introductorios, siempre que el contexto no exceda los 112 tokens.
- Pruebas de pipelines de evaluación de modelos pequeños: su tamaño (863.872 parámetros) permite ejecutar ciclos completos de generación y validación en hardware doméstico.
- Elaboración de apuntes gramaticales breves de italiano o nociones de chino, revisando siempre la salida por la tendencia a errores esperable en este tamaño.
- Comparación didáctica de calidad por número de parámetros: puede usarse frente a modelos de miles de millones de parámetros para ilustrar la brecha en razonamiento y generación de código.
- Prototipado de proyectos personales con licencia Apache-2.0: sirve para validar la integración de un pipeline de inferencia propio antes de sustituir el modelo por uno de mayor tamaño.

## Benchmarks y rendimiento

La model card declara únicamente un benchmark interno: v1 obtuvo 0/20. Para v2 el resultado figura como "da misurare" (pendiente de medir), y el autor indica explícitamente que no se publicará puntuación hasta ejecutarlo y validarlo.

| Benchmark | v1 | v2 |
|---|---|---|
| Benchmark interno (código, 3D, corrección de errores, generación y verificación de sitios) | 0/20 | No declarado |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: mínima; el repositorio ocupa 0.0 GB y el modelo tiene 863.872 parámetros, por lo que cabe en CPU y en cualquier GPU de consumo incluso en memoria compartida.
- GPU recomendadas: no requiere GPU específica; la model card indica entrenamiento en CPU gratuita.
- Cabe en cualquier GPU de consumo actual (RTX 3060, RTX 4090, etc.) y también en hardware sin GPU dedicada.
- Opciones de despliegue: la model card no especifica integración con vLLM, llama.cpp, Ollama ni TGI; el pipeline de inferencia parece ligado a la implementación propia en NumPy.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| NexiAgent v2 (Nexiquar) | 863.872 | 112 tokens | Apache-2.0 | Hugging Face | Entrenado desde cero en NumPy puro |
| GPT-2 (small) | 124 M | 1.024 tokens | MIT/OpenAI | Hugging Face | Punto de comparación por tamaño, no por método |
| TinyLlama 1.1B | 1.100 M | 2.048 tokens | Apache-2.0 | Hugging Face | Referencia de modelos ligeros instruidos |
| smolLM-135M | 135 M | No disponible en la información proporcionada | Apache-2.0 | Hugging Face | Alternativa pequeña con corpus más amplio |

Las comparaciones anteriores se incluyen como referencia de categoría; la model card no ofrece datos de benchmarks que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- Tamaño muy reducido (863.872 parámetros): no razona como modelos de miles de millones y genera respuestas breves en estilo de apuntes.
- Ventana de contexto de 112 tokens: insuficiente para diálogos multi-turno, documentos largos o tareas de razonamiento encadenado.
- Riesgo alto de alucinación y de generar código no funcional; el autor advierte explícitamente de que puede equivocarse.
- Idiomas limitados a italiano y chino según la model card; el campo de idiomas de la ficha de Hugging Face aparece vacío.
- Sin benchmarks validados en v2: la única referencia es un 0/20 en v1, lo que impide estimar su rendimiento real.
- Licencia Apache-2.0: permite uso comercial, pero al no existir pesos ni pipeline documentados en la ficha (tamaño 0.0 GB), la disponibilidad real del artefacto debe verificarse antes de integrarlo.
- Formato de pesos no especificado: no hay confirmación de pesos en safetensors ni GGUF, así que runners estándar (llama.cpp, vLLM) podrían no cargarlo sin adaptación.
- Autoría y documentación en italiano; la reproducción del entrenamiento requiere ler la implementación en NumPy del autor, no publicada en la ficha.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/Nexiquar/Nexiquar-LLM-Zero-Model)
- Paper, blog, repositorio y demos: no disponibles en la información proporcionada.
