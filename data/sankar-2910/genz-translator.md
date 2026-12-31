# Sankar-2910/genz-translator

## Resumen

GenZ Translator es un modelo de lenguaje compacto de 29.653.568 parámetros, desarrollado por el usuario Sankar-2910 y publicado en Hugging Face, especializado en una tarea muy concreta: traducir jerga y abreviaturas de la Generación Z a inglés estándar conservando el significado, la emoción y el contexto del mensaje original. Se trata de un transformer decoder-only de estilo Llama, con 7 capas, dimensión oculta de 448 y una ventana de contexto de solo 384 tokens, afinado sobre el dataset `Sankar-2910/genz-to-english` a partir de una base tipo Llama.

Su relevancia actual radica en que demuestra que un modelo de menos de 30 millones de parámetros, con tokenizador propio (BPE a nivel de byte con vocabulario de 8.000 tokens), puede resolver una tarea de normalización de lenguaje informal con latencia muy baja (menos de 50 ms en un móvil con 4 GB de RAM según la demo del autor, y 4,1-4,7 ms por prompt con lote de 32 según su evaluación). No es un asistente generalista: es un traductor especializado de un solo turno, con licencia Apache 2.0 y pesos en safetensors.

El autor documenta una mejora sustancial en su benchmark artesanal entre la versión v1 y la v2 (del 80,2 % al 92,4 % de acierto global), aunque advierte explícitamente de que los resultados de exact-match sobre el conjunto de validación reservado no mejoran de forma correspondiente (15,2 % en v1 frente a 14,5 % en la versión actual).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de estilo Llama |
| Parámetros totales | 29.653.568 |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 384 tokens |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |

Datos adicionales de arquitectura publicados por el autor:

| Parámetro | Valor |
|---|---|
| Capas | 7 |
| Dimensión oculta | 448 |
| Cabezas de atención | 7 |
| Cabezas KV | 7 |
| Tamaño intermedio | 1.792 |
| Vocabulario | 8.000 |
| Tokenizador | BPE a nivel de byte, personalizado |
| Framework | PyTorch / Transformers |
| Tarea prevista | Traducción de jerga en un solo turno |
| Pesos de embedding y cabeza de salida | No compartidos (`tie_word_embeddings=False`) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only con configuración de Llama: 7 capas, dimensión de modelo de 448, 7 cabezas de atención (también 7 cabezas KV, es decir, sin GQA), y dimensión intermedia de 1.792. Usa embeddings de entrada y pesos de la cabeza de salida separados, sin *weight tying*. El tokenizador es un BPE a nivel de byte personalizado con un vocabulario reducido de 8.000 tokens, adaptado al dominio de abreviaturas y jerga.

El entrenamiento se realizó como ajuste fino (fine-tuning) supervisado sobre el dataset `Sankar-2910/genz-to-english`, del mismo autor. No se informa del número de tokens de entrenamiento, de la composición del dataset ni del uso de RLHF, DPO o técnicas similares; tampoco se documentan innovaciones como decodificación especulativa o atención lineal. La versión v2 corresponde a una etapa de fine-tuning continuado orientada a mejorar la traducción de abreviaturas comunes (`WYD`, `tbh`, `omw`, `ty`, `np`) y a responder preguntas sobre el significado de expresiones de jerga. En esa ejecución, la pérdida de validación general pasó de 0,5268 a 0,5241, y la validación curada (82 ejemplos) de 1,3334 a 0,2168; la pérdida combinada pasó de 0,9301 a 0,3704.

## Capacidades

- Traducción de abreviaturas de internet (`WYD`, `tbh`, `omw`, `ty`, `np`) a inglés estándar.
- Reescribir mensajes informales en inglés estándar conservando significado, emoción, actitud y contexto.
- Responder a preguntas directas sobre el significado de expresiones de jerga concretas.
- Procesamiento de pies de foto y mensajes cortos de redes sociales.
- Generación de una sola respuesta por entrada (diseño de un solo turno), con terminación correcta mediante token EOS (100 % de salidas terminadas en EOS según la evaluación del autor).
- No incluye soporte documentado de *tool calling*, uso de agentes, razonamiento multi-paso, visión, audio ni capacidades multilingües más allá del inglés.

## Casos de uso

- Normalización de mensajes en plataformas de mensajería: el modelo reescribe en inglés estándar mensajes escritos en jerga antes de enviarlos a un sistema de moderación o de análisis, lo que permite usar clasificadores entrenados en lenguaje formal.
- Análisis de sentimiento en redes sociales: al traducir previamente textos con abreviaturas y jerga a inglés canónico, los modelos de sentimiento preentrenados trabajan sobre una distribución de entrada más limpia.
- Preprocesado en pipelines de atención al cliente: para servicios que reciben mensajes breves de usuarios jóvenes, el modelo genera una paráfrasis estándar que un operador o un modelo mayor puede interpretar con menos ambigüedad.
- Etiquetado y curación de corpus: los equipos que construyen datasets de conversaciones pueden usar el modelo para anotar el significado canónico de piezas de jerga de forma semi-automática.
- Aplicaciones móviles offline: con menos de 30 millones de parámetros el modelo cabe en dispositivos con poca memoria; la demo del autor muestra ejecución en un móvil con 4 GB de RAM y latencias inferiores a 50 ms, adecuado para traducción asistida sin conexión.
- Educación sobre lenguaje digital: responder a preguntas del tipo "¿qué significa esta expresión?" de forma directa, gracias a la categoría "Meaning questions" (100 % en el benchmark artesanal de v2).
- Búsqueda y recuperación de información: normalizar consultas cortas escritas en jerga antes de lanzarlas contra un índice diseñado para inglés estándar.

## Benchmarks y rendimiento

Benchmark artesanal del autor (porcentaje de aciertos según reglas por categoría):

| Categoría | Ejemplos | v1 | v2 (actual) |
|---|---:|---:|---:|
| Abreviaturas | 39 | 82 % | 100 % |
| Abreviaturas contextuales | 16 | 88 % | 94 % |
| Preguntas de significado | 11 | 27 % | 100 % |
| Desbordamiento (overflow) | 1 | 100 % | 100 % |
| Párrafos | 5 | 100 % | 100 % |
| Passthrough | 8 | 75 % | 75 % |
| Polaridad | 10 | 90 % | 90 % |
| Preservación del significado | 7 | 57 % | 71 % |
| Robustez | 37 | 86 % | 92 % |
| Jerga | 34 | 91 % | 88 % |
| **Global ponderado** | — | **80,2 %** | **92,4 %** |

El autor advierte que estos resultados miden reglas de evaluación por categoría y no deben interpretarse como una tasa de precisión universal de traducción.

Benchmark sobre dataset reservado (*held-out*):

| Métrica | v1 | v2 (actual) |
|---|---:|---:|
| Exact match | 15,2 % | 14,5 % |
| Token F1 | 0,701 | 0,699 |
| Salidas terminadas en EOS | 100 % | 100 % |
| Jerga restante en la salida | 0,0 % | 0,1 % |
| Salidas en estilo "definición" | 0,1 % | 0,0 % |
| Latencia (lote de 32) | 4,1 ms/prompt | 4,7 ms/prompt |

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K, BLEU, CHRF) en la información disponible.

## Requisitos de hardware

- Inferencia en VRAM: el modelo tiene 29,65 millones de parámetros; en fp32 ocupa aproximadamente 119 MB solo de pesos, y el repositorio declara 3,4 GB, lo que sugiere que este contiene otros artefactos además de los pesos. En la práctica cabe en cualquier GPU con una cantidad mínima de memoria (incluso 1 GB).
- GPU recomendadas: no requiere GPU de datacenter; es utilizable en CPU, GPUs integradas, Apple Silicon y GPUs de consumo como RTX 3060, RTX 4060 o superiores. No se indica compatibilidad ni rendimiento específico en A100 o H100 porque no aportan ventaja relevante a este tamaño.
- Cabe en GPU de consumo: sí, con margen amplio en cualquier modelo actual y en muchos dispositivos móviles; la demo del autor lo ejecuta en un móvil con 4 GB de RAM compartida con otras aplicaciones.
- Opciones de despliegue: `transformers` (librería declarada) y `text-generation-inference` por los tags, además de compatibilidad con *endpoints* de Hugging Face. No se documenta soporte de llama.cpp, Ollama, vLLM o TGI en la información disponible.
- Latencia y throughput: el autor reporta 4,1 ms/prompt (v1) y 4,7 ms/prompt (v2) con tamaño de lote 32, y menos de 50 ms por interacción en móvil. No se reporta throughput en tokens por segundo.

## Comparativa con modelos similares

No se han publicado comparativas con modelos de la misma categoría en la información disponible. Los modelos de traducción de jerga de tamaño comparable (por debajo de 100 millones de parámetros) que se usan habitualmente en esta tarea no aparecen referenciados en la documentación del autor. Como referencia de orden de magnitud, este modelo es dos órdenes de magnitud más pequeño que un Llama 3 8B y uno de los más ligeros de la librería `transformers` para tareas de generación.

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GenZ Translator (Sankar-2910) | 29,65 M | 384 tokens | Traducción de jerga | Apache 2.0 | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Es un traductor especializado de un solo turno; no es un asistente generalista ni está pensado para conversación multi-turno, código, matemáticas o recuperación de conocimiento.
- La ventana de contexto es de solo 384 tokens, por lo que textos largos deben dividirse en fragmentos; no hay gestión de conversación con memoria.
- El autor reconoce limitaciones con ortografías inusuales, caracteres repetidos, texto mezclado con otros idiomas, URL y la preservación de todos los detalles del original.
- Riesgo de alucinación: en una tarea generativa de reescritura, el modelo puede introducir matices que no estaban en el original; la preservación exacta del significado se mide con una exactitud del 14,5 % en el conjunto reservado.
- Cobertura de jerga: la evaluación no cubre de forma fiable todas las variantes regionales ni la evolución rápida del lenguaje juvenil; la categoría de jerga cae del 91 % al 88 % entre v1 y v2.
- Sesgos: no se documentan estudios de sesgo; al estar entrenado sobre un dataset curado por un único autor, la distribución puede ser estrecha y poco representativa.
- Comercial: la licencia Apache 2.0 permite uso comercial, pero la documentación no garantiza calidad suficiente para producción sin evaluación propia.
- Los resultados del benchmark artesanal (92,4 %) no equivalen a precisión real de traducción; deben complementarse con una evaluación sobre datos propios.

## Enlaces

- Hugging Face: https://huggingface.co/Sankar-2910/genz-translator
- Dataset de entrenamiento: https://huggingface.co/datasets/Sankar-2910/genz-to-english
- Vídeo de demostración móvil: https://huggingface.co/Sankar-2910/genz-translator/resolve/main/vid.mp4
- Referencia arXiv citada en los tags: https://arxiv.org/abs/2302.13971 (Llama)
- No se han encontrado más enlaces (blog, paper propio, repositorio de código) en la información disponible.
