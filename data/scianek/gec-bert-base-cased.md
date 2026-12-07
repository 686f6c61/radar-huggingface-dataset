# scianek/gec-bert-base-cased

## Resumen

`gec-bert-base-cased` es un modelo encoder-only especializado en corrección gramatical (Grammatical Error Correction, GEC) mediante etiquetado de secuencias. Lo desarrolla el usuario scianek como parte de una tesis de ingeniería en la Universidad AGH de Cracovia, y se construye afinando `google-bert/bert-base-cased` en una única etapa sobre el corpus destilado cLANG-8. El modelo no genera texto libre: predice una transformación de edición sobre cada token (mantener, borrar, añadir, reemplazar o transformar), siguiendo el paradigma GECToR.

La relevancia del modelo está en su enfoque de eficiencia: con 111 millones de parámetros y una arquitectura BERT estándar, alcanza un F0.5 de 62,86 en CoNLL-2014 y 53,57 en BEA-2019, con un throughput de 5.544 tokens por segundo. Esto lo hace adecuado para integrarse en pipelines de corrección a gran escala donde un modelo generativo sería demasiado costoso en latencia o VRAM.

El modelo está publicado con licencia MIT, solo soporta inglés y su uso previsto es la corrección de errores gramaticales en texto escrito por aprendices de inglés (L2), aunque también puede aplicarse a texto general. Su integración se realiza a través del paquete `gec-tagger`, que gestiona la tokenización con etiquetas de edición y la reconstrucción del texto corregido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only (BERT base) con cabeza de etiquetado de secuencias para transformaciones de edición |
| Parametros totales | 111.568.524 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 80 tokens (`max_length=80` en entrenamiento); contexto nativo de BERT base: 512 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Modelo base | google-bert/bert-base-cased |
| Corpus de entrenamiento | cLANG-8 (~2,4 M de pares, keep_ratio=0,1) |
| Vocabulario de ediciones | 5.000 transformaciones ($KEEP, $DELETE, $APPEND_*, $REPLACE_*, $TRANSFORM_*) |
| Metrica principal | F0.5 (M2 en CoNLL-2014, ERRANT en BEA-2019) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura GECToR: un encoder BERT base que produce una representación contextual por token, sobre la que se aplica una cabeza de clasificación que predice una de las 5.000 transformaciones de edición del vocabulario. La corrección se obtiene aplicando secuencialmente esas ediciones sobre la secuencia original, sin generar texto token a token como haría un modelo seq2seq.

El entrenamiento se realizó en una sola etapa sobre cLANG-8, un corpus destilado de pares erróneos-corregidos con una ratio de retención de 0,1 (aproximadamente 2,4 millones de pares). El schedule combina una época en frío con `lr=1e-3` y el encoder congelado, seguida de un ajuste fino con `lr=3.0e-5`, batch efectivo de 256, precisión `bf16` y `max_length=80`. Se aplicó early stopping con paciencia 4 sobre el F0.5 de BEA-2019 dev. No se documenta el uso de RLHF ni DPO; el entrenamiento es supervisado sobre pares de edición.

## Capacidades

- Corrección gramatical de texto en inglés mediante etiquetado de ediciones (no generación libre).
- Detección y corrección de errores de ortografía, puntuación, concordancia, preposiciones, artículos y orden de palabras.
- Predicción de transformaciones tipadas: mantener, borrar, añadir, reemplazar y transformar.
- Procesamiento por lotes con throughput alto (5.544 tokens/s según la model card).
- Integración vía API de Python del paquete `gec-tagger` (`Predictor.from_pretrained`).
- No soporta tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.
- Capacidad multilingüe limitada al inglés; no se documentan otros idiomas.

## Casos de uso

- Corrección de redacciones de estudiantes de inglés como L2: el modelo está entrenado sobre cLANG-8, un corpus de aprendices, por lo que detecta errores típicos de transferencia lingüística (preposiciones, artículos, tiempos verbales) y devuelve la frase corregida con las ediciones aplicadas.
- Preprocesado de corpus para entrenamiento de modelos: se puede pasar un corpus ruidoso por el corrector antes de usarlo como datos de entrenamiento, reduciendo errores ortográficos y gramaticales con un coste computacional bajo gracias a sus 111 M de parámetros y 5.544 tok/s.
- Integración en editores de texto y correctores en línea: al ser un modelo de etiquetado con latencia baja, puede ejecutarse en servidor para sugerir correcciones token a token en tiempo real sin generar texto nuevo.
- Filtrado de calidad en plataformas de contenido generado por usuarios: detectar y normalizar texto con errores antes de indexarlo o publicarlo, usando el F0.5 como criterio de precisión para evitar falsos positivos.
- Evaluación automática de exámenes de idiomas: aplicar el corrector sobre respuestas escritas y usar las ediciones detectadas como señal cuantitativa de errores gramaticales por categoría.
- Investigación en diagnóstico de transferencia L1: el modelo se desarrolló en el contexto de una tesis sobre diagnóstico automatizado de transferencia lingüística, por lo que sirve como componente base para analizar patrones de error por lengua materna.
- Normalización de texto en pipelines de NLP: corregir entradas antes de tareas downstream (clasificación, extracción de entidades) para reducir el ruido gramatical.

## Benchmarks y rendimiento

Datos publicados en la model card:

| Benchmark | Precision | Recall | F0.5 | Throughput |
|---|---|---|---|---|
| CoNLL-2014 (test, M2) | 73,86 | 39,38 | 62,86 | 5.544 tok/s |
| BEA-2019 (dev, ERRANT) | 63,11 | 33,39 | 53,57 | 5.544 tok/s |

No se han publicado resultados comparativos con otros modelos GEC en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,45 GB solo para pesos (111,6 M de parámetros × 4 bytes); en bf16/fp16, unos 0,22 GB. Con activaciones y overhead de runtime, el consumo real se sitúa típicamente por debajo de 2 GB.
- Cabe en cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) e incluso en CPU para lotes pequeños, dado el reducido tamaño del modelo.
- GPU recomendadas para throughput alto: A100, H100 o L4 para servir por lotes; RTX 4090 para desarrollo y despliegue en una sola máquina.
- Opciones de despliegue: el paquete oficial `gec-tagger` (PyTorch); al ser un BERT base estándar con cabeza de clasificación, también puede servirse con TorchServe, FastAPI o exportarse a ONNX. No se documenta soporte nativo para vLLM, llama.cpp, Ollama ni TGI.
- Throughput declarado: 5.544 tokens/s (condiciones de hardware no especificadas en la model card).
- Latencia: no disponible de forma explícita; con 80 tokens de longitud máxima y un modelo de 111 M de parámetros, la latencia por frase es del orden de milisegundos en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| scianek/gec-bert-base-cased | 111,6 M | 80 tokens (entrenamiento) | Etiquetado de ediciones (GECToR) | MIT | Hugging Face |
| GECToR (modelo original, roberta-base) | ~125 M | 512 tokens | Etiquetado de ediciones | MIT (repo) | GitHub / checkpoints |
| BART-based GEC (p. ej. seq2seq) | 400 M+ | 1024 tokens | Seq2seq generativo | variable | Hugging Face |
| T5-base GEC | ~220 M | 512 tokens | Seq2seq generativo | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos directos entre estos modelos en la información proporcionada; la comparación se limita a parámetros, contexto y enfoque arquitectónico.

## Limitaciones y advertencias

- Solo soporta inglés; no se ha entrenado ni evaluado en otros idiomas.
- La longitud de contexto de entrenamiento es de 80 tokens, por lo que frases largas pueden truncarse o requerir segmentación previa.
- El recall es bajo (39,38 en CoNLL-2014 y 33,39 en BEA-2019): el modelo prioriza precisión sobre cobertura, por lo que dejará pasar errores con frecuencia.
- Es un modelo de etiquetado de ediciones, no un generador: no puede reescribir libremente ni producir texto nuevo, solo aplicar transformaciones del vocabulario de 5.000 ediciones.
- Riesgo de falsos positivos en texto ya correcto, especialmente en dominios distintos al corpus de aprendices (cLANG-8).
- No se documentan sesgos específicos, pero al derivar de BERT base puede heredar sesgos de género y culturales del corpus original.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantías ni soporte; el modelo se publicó en el contexto de una tesis y tiene 0 descargas y 0 likes en el momento de la ficha.
- No se documenta cuantización ni formato GGUF, lo que limita su despliegue en entornos sin PyTorch.
- La fecha de creación del repositorio (2026-12-07) es posterior a la fecha actual en muchos contextos; conviene verificar la integridad y procedencia del checkpoint antes de usarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/scianek/gec-bert-base-cased
- Repositorio del paquete de inferencia: https://github.com/scianek/gec-tagger
- Modelo base: https://huggingface.co/google-bert/bert-base-cased
- Corpus cLANG-8: no disponible en la información proporcionada
- Paper GECToR: no disponible en la información proporcionada
- Demo: no disponible en la información proporcionada
