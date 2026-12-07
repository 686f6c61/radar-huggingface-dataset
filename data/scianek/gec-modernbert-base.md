# scianek/gec-modernbert-base

## Resumen

gec-modernbert-base es un modelo de corrección gramatical del inglés (Grammatical Error Correction, GEC) desarrollado por scianek como parte de una tesis de ingeniería en la Universidad AGH de Cracovia. Se trata de un encoder de tipo sequence tagger construido sobre answerdotai/ModernBERT-base (152,8 millones de parámetros) y afinado en una sola etapa sobre el corpus destilado cLANG-8. En lugar de generar la frase corregida token a token como un modelo encoder-decoder, el modelo etiqueta cada token con una de 5.000 transformaciones de edición (mantener, borrar, añadir, reemplazar o transformar), siguiendo el paradigma GECToR.

El modelo resuelve el problema de detectar y corregir errores gramaticales en texto en inglés con un coste computacional muy inferior al de los modelos generativos equivalentes: al ser encoder-only y trabajar por etiquetado, alcanza un throughput de 7.156 tokens por segundo. Su relevancia actual radica en que ofrece una alternativa eficiente y ligera (0,6 GB en el repositorio) para tareas de corrección en producción, donde los modelos generativos de gran tamaño resultan caros en latencia y VRAM.

La arquitectura es un transformer encoder-only con atención bidireccional y sin componente generativo. El modelo está publicado con licencia MIT y solo soporta inglés. No se han publicado datos sobre cuantizaciones oficiales ni sobre el pipeline de Hugging Face asociado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only (ModernBERT-base) con cabeza de sequence tagging |
| Parametros totales | 152.863.116 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenado con max_length=80) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se apoya en ModernBERT-base, un transformer encoder-only con atención bidireccional, y le añade una cabeza de etiquetado secuencial que predice una transformación de edición por token. El vocabulario de ediciones contiene 5.000 transformaciones: `$KEEP`, `$DELETE`, `$APPEND_*`, `$REPLACE_*` y `$TRANSFORM_*`, siguiendo el esquema GECToR. La corrección se obtiene aplicando secuencialmente las ediciones predichas sobre la frase original, sin generación autorregresiva.

El entrenamiento se realizó en una sola etapa sobre el corpus destilado cLANG-8, con aproximadamente 2,4 millones de pares y una `keep_ratio` de 0,1. El schedule consistió en una época en frío con el encoder congelado y `lr=1e-3`, seguida de un ajuste fino con `lr=3.0e-5`, batch efectivo de 256, precisión `bf16` y `max_length=80`. Se aplicó early stopping con paciencia 4 sobre la F0.5 del split de desarrollo de BEA-2019. No se menciona el uso de RLHF ni DPO, algo coherente con un modelo de etiquetado y no generativo.

## Capacidades

- Corrección gramatical del inglés mediante etiquetado de ediciones token a token.
- Detección y aplicación de errores de ortografía, morfología, sintaxis y preposiciones (por ejemplo, "depends from" → "depends on").
- Corrección de errores de uso de artículos, preposiciones, tiempos verbales y concordancia.
- Procesamiento por lotes con alto throughput (7.156 tok/s según la model card).
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No tiene capacidades de visión, audio ni modo thinking.
- Capacidad multilingüe limitada al inglés; no se reportan otros idiomas.

## Casos de uso

- Corrección de textos académicos y profesionales: el modelo puede integrarse en un editor o en un pipeline de revisión para detectar errores gramaticales en inglés antes de publicar, con un coste de inferencia bajo gracias a su naturaleza encoder-only.
- Preprocesado de datasets para entrenamiento: al corregir gramática en corpus de texto en inglés (reseñas, foros, transcripciones), mejora la calidad del dato de entrada para otros modelos sin añadir latencia significativa.
- Herramientas de aprendizaje de inglés: integrado en una aplicación de escritura, el modelo señala y corrige errores típicos de aprendices (L1 transfer), que es precisamente el foco de la tesis en la que se desarrolló.
- Moderación y normalización de contenido generado por usuarios: corregir automáticamente texto enviado por usuarios antes de almacenarlo o mostrarlo, con throughput de miles de tokens por segundo en hardware modesto.
- Evaluación automática de sistemas de GEC: el modelo puede usarse como baseline o componente en pipelines de comparación de correctores, dado que reporta métricas M2 y ERRANT reproducibles.
- Servicio de corrección en tiempo real: al ser un modelo de 152,8 M de parámetros, puede desplegarse en una GPU de consumo o incluso en CPU para corregir frases cortas con baja latencia, algo inviable con modelos generativos de mayor tamaño.

## Benchmarks y rendimiento

| Benchmark | Precision | Recall | F0.5 | Throughput |
|---|---|---|---|---|
| CoNLL-2014 (test), métrica M2 | 70,49 | 42,86 | 62,44 | 7.156 tok/s |
| BEA-2019 (dev), métrica ERRANT | 64,81 | 36,99 | 56,34 | 7.156 tok/s |

No se han publicado en la información disponible resultados comparativos con otros modelos en MMLU, HumanEval, GSM8K ni benchmarks de conocimiento general, ya que el modelo no está orientado a esas tareas.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 0,3 GB solo para pesos (152,8 M de parámetros), más activaciones y overhead del runtime; en la práctica cabe holgadamente en cualquier GPU con 2 GB o más.
- GPU recomendadas: cualquier GPU moderna, desde una RTX 3060 o RTX 4090 hasta A100/H100; el modelo no requiere hardware de gama alta.
- Cabe en GPU de consumo sin problema; también puede ejecutarse en CPU para volúmenes moderados.
- Opciones de despliegue: el paquete oficial `gec-tagger` (instalable desde GitHub) es la vía documentada. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI; al ser un encoder de etiquetado, estos runtimes generativos no son el entorno natural.
- Throughput reportado: 7.156 tok/s en el hardware de evaluación del autor (no especificado).
- Latencia: no disponible de forma explícita; con ese throughput, una frase de 80 tokens se procesaría en torno a decenas de milisegundos en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | Contexto | F0.5 CoNLL-2014 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| gec-modernbert-base | 152,8 M | Encoder + sequence tagging (GECToR) | no disponible (entrenado a 80) | 62,44 | MIT | Hugging Face |
| Modelos GECToR originales (BERT-base) | ~110 M | Encoder + sequence tagging | 512 | no disponible en esta ficha | MIT/Apache según variante | GitHub / Hugging Face |
| Modelos GEC generativos tipo T5-base | ~220 M | Encoder-decoder generativo | 512 | no disponible en esta ficha | Apache 2.0 (T5) | Hugging Face |

No se dispone en la información proporcionada de resultados de benchmarks de los modelos alternativos, por lo que la comparación numérica de rendimiento no está disponible. La comparación se limita a arquitectura, tamaño y licencia.

## Limitaciones y advertencias

- Solo soporta inglés; no corrige otros idiomas.
- El recall es bajo en relación con la precisión (42,86 frente a 70,49 en CoNLL-2014), lo que implica que deja pasar bastantes errores; la F0.5 prioriza precisión sobre exhaustividad.
- Al ser un modelo de etiquetado con un vocabulario cerrado de 5.000 ediciones, puede no cubrir errores que requieran reescrituras largas o transformaciones fuera de ese conjunto.
- Entrenado con `max_length=80`, por lo que frases o párrafos más largos pueden degradar el rendimiento o requerir segmentación.
- Riesgo de correcciones espurias en texto ya correcto o en dominios alejados de cLANG-8 (por ejemplo, jerga técnica o texto muy informal).
- No se han publicado evaluaciones de sesgos; al derivar de ModernBERT-base y cLANG-8, puede heredar sesgos del corpus de entrenamiento.
- Licencia MIT: permite uso comercial sin restricciones significativas, pero conviene verificar las condiciones de la licencia del modelo base ModernBERT-base.
- El modelo tiene 0 descargas y 0 likes en Hugging Face en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- No se documentan cuantizaciones oficiales ni soporte en runtimes de inferencia estándar; el uso en producción depende del paquete `gec-tagger` del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/scianek/gec-modernbert-base
- Repositorio del paquete de inferencia: https://github.com/scianek/gec-tagger
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
