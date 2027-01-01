# tensorwire/Qwen3-0.6B-proposition-extractor-int5k32

## Resumen

`tensorwire/Qwen3-0.6B-proposition-extractor-int5k32` es una versión cuantizada a 5 bits del modelo `agentlans/Qwen3-0.6B-proposition-extractor`, un fine-tune de Qwen3-0.6B especializado en extraer proposiciones (afirmaciones) de un párrafo y devolverlas en un formato similar a HTML. La cuantización la ha realizado Tensorwire, que no es el autor del modelo original, y está pensada exclusivamente para su propio motor de inferencia (librería `tensorwire`).

El modelo original parte de la arquitectura Qwen3 de 0.6B parámetros, un transformer denso de la familia Qwen3 (Alibaba Cloud), y ha sido ajustado por agentlans sobre `dnotitia/Smoothie-Qwen3-0.6B`. Esta variante reduce el peso de las capas lineales y de la cabeza de salida a un formato propio denominado `int5k32` (5 bits por peso con escalas y mínimos por bloque, estructura similar a Q5_K de llama.cpp), manteniendo embeddings y normas en FP16.

Es relevante porque muestra una tendencia creciente: cuantizaciones ultra-agresivas (5 bits) de modelos pequeños especializados en tareas concretas, empaquetadas en formatos propietarios para motores específicos. No obstante, su utilidad práctica está muy limitada fuera del ecosistema Tensorwire, ya que transformers y vLLM no pueden cargar este layout.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-0.6B), fine-tune especializado en extracción de proposiciones |
| Parametros totales | No disponible de forma verificada (nombre sugiere ~0.6B; el recuento no está verificado) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int5k32 (5.5 bits/peso efectivos), FP16 para embeddings y normas |
| Idiomas soportados | No disponible (etiqueta `base-china` sugiere origen chino; no se especifican idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors por capa (`L00000.safetensors` a `L00027.safetensors`) + `skeleton.safetensors`, con `chain-freeze.json` e índice |

## Arquitectura y entrenamiento

El modelo base es Qwen3-0.6B, un transformer denso de Alibaba Cloud con 28 capas (según el número de ficheros `L00000` a `L00027`). Sobre él, agentlans realizó un fine-tune para la tarea de extracción de proposiciones, y posteriormente dnotitia/Smoothie-Qwen3-0.6B sirvió como base intermedia. Tensorwire no ha entrenado el modelo: solo ha cuantizado los pesos de las capas lineales y la cabeza de salida al formato `int5k32`.

El formato `int5k32` divide cada fila de una matriz de pesos en grupos de 256 pesos, y cada grupo en 8 bloques de 32. Cada peso se almacena como entero de 5 bits; cada bloque incluye una escala de 6 bits y un mínimo de 6 bits, y cada grupo dos factores FP16. El resultado es de 5.5 bits por peso, con estructura de bloques análoga a Q5_K de llama.cpp pero con orden de bytes propio de Tensorwire. Los embeddings y las capas de normalización se mantienen en FP16 (convertidos desde BF16, con posible pérdida de precisión en valores muy pequeños). La matriz combinada de embedding y cabeza de salida del original se ha separado en dos tensores: embedding en FP16 y cabeza de salida cuantizada.

No hay información disponible sobre el dataset de entrenamiento, número de tokens, ni si se usaron técnicas de RLHF o DPO.

## Capacidades

- Extracción de proposiciones: toma un párrafo y devuelve las afirmaciones contenidas en un formato similar a HTML descrito en la model card original.
- Generación de texto y modo conversacional (pipeline `text-generation`, tag `conversational`), aunque el autor advierte que no es un modelo de chat general.
- Capacidad multilingüe: no confirmada explícitamente; el tag `base-china` sugiere posible soporte de chino, pero no se detalla.
- Tool calling / function calling: no disponible en la información proporcionada.
- Razonamiento multi-paso y agentes: no disponible; el modelo está orientado a una tarea concreta.
- Capacidades especiales (visión, audio, thinking mode): no disponible.

## Casos de uso

- Extracción de afirmaciones para bases de conocimiento: dado un texto de un artículo o documento, obtener una lista de proposiciones atómicas en formato estructurado para alimentar un grafo de conocimiento o una base de hechos.
- Preprocesamiento para sistemas de verificación de hechos (fact-checking): dividir párrafos en proposiciones verificables antes de buscar evidencia externa.
- Indexación semántica a nivel de proposición: generar unidades de recuperación granular para motores de búsqueda o RAG, mejorando la precisión frente a fragmentos de longitud fija.
- Anotación lingüística en investigación: generar datos etiquetados de proposiciones para estudios de argumentación, análisis del discurso o evaluación de coherencia.
- Pipeline de destilación de documentos: extraer hechos de informes largos en un paso previo a la extracción de entidades o relaciones.
- Prototipado en entornos con recursos muy limitados: su tamaño de 0.98 GB y cuantización a 5 bits permiten desplegarlo en dispositivos modestos, siempre que se disponga del motor Tensorwire.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card advierte explícitamente de que las puntuaciones del modelo original pertenecen a los pesos originales ejecutados en el software del autor original, no a esta versión cuantizada.

## Requisitos de hardware

- VRAM estimada: el conjunto de pesos ocupa 0.98 GB en disco (0.41 GB en int5k32 + 0.31 GB en FP16, más metadatos). La VRAM necesaria en inferencia depende del motor Tensorwire, no disponible.
- GPU recomendadas: no disponible; el modelo es pequeño y debería caber en cualquier GPU consumer moderna, pero no hay datos oficiales.
- Cabe en consumer GPU: previsiblemente sí (por debajo de 2 GB de pesos), aunque no confirmado.
- Opciones de despliegue: únicamente el motor Tensorwire. transformers y vLLM no pueden cargar este layout; para ellos debe usarse el repositorio original `agentlans/Qwen3-0.6B-proposition-extractor`. No es un GGUF y no funciona en llama.cpp.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tensorwire/Qwen3-0.6B-proposition-extractor-int5k32 | ~0.6B (sin verificar) | No disponible | int5k32 (5.5 bits) | Apache-2.0 | Solo motor Tensorwire |
| agentlans/Qwen3-0.6B-proposition-extractor | ~0.6B | No disponible | BF16/FP16 (original) | Apache-2.0 | transformers, vLLM |
| Qwen/Qwen3-0.6B (base) | ~0.6B | No disponible | múltiples (GGUF, etc.) | Apache-2.0 | Ecosistema amplio |
| dnotitia/Smoothie-Qwen3-0.6B | ~0.6B | No disponible | múltiples | Apache-2.0 | transformers |

La principal diferencia de esta variante es la cuantización a 5 bits y el formato propietario; el resto de características hereda del modelo original.

## Limitaciones y advertencias

- Los pesos de 5 bits son aproximaciones de los originales y las respuestas pueden diferir.
- El modelo está especializado en una única tarea (extracción de proposiciones) y no es un modelo de chat general.
- Layout incompatible con transformers y vLLM; requiere el motor Tensorwire, lo que limita su portabilidad y reproducibilidad.
- La conversión de BF16 a FP16 en embeddings y normas puede perder precisión en valores muy pequeños.
- Riesgo de alucinación: no evaluado; los modelos pequeños tienden a inventar detalles en textos ambiguos.
- Sesgos: heredados del modelo base y del dataset de fine-tune, no documentados.
- Idiomas: no especificados; el tag `base-china` sugiere sesgo hacia chino.
- Licencia Apache-2.0 permite uso comercial, pero el repositorio no incluye fichero LICENSE (solo la declaración en metadatos).
- Esta versión no ha sido revisada por el autor del modelo base (agentlans); es trabajo independiente de Tensorwire.
- El recuento de parámetros no está verificado; no debe inferirse VRAM a partir de él.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tensorwire/Qwen3-0.6B-proposition-extractor-int5k32
- Modelo base: https://huggingface.co/agentlans/Qwen3-0.6B-proposition-extractor
- Modelo base de Smoothie: https://huggingface.co/dnotitia/Smoothie-Qwen3-0.6B
- Modelo original Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
