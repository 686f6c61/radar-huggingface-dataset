# scianek/gec-roberta-large

## Resumen

gec-roberta-large es un modelo de corrección gramatical automática (GEC, por sus siglas en inglés) desarrollado por scianek, publicado en Hugging Face con licencia MIT. Se trata de un encoder de tipo RoBERTa-large afinado para una tarea de etiquetado de secuencias (sequence tagging) siguiendo el paradigma GECToR, en el que el modelo no genera texto libre sino que predice un conjunto de transformaciones de edición sobre la frase original. El modelo se entrenó en una sola etapa sobre el corpus destilado cLANG-8.

El modelo parte del backbone FacebookAI/roberta-large (359.440.268 parámetros) y se especializa en inglés. Su relevancia práctica es acotada pero concreta: ofrece una alternativa ligera y desplegable (1,4 GB en el repo) para tareas de corrección gramatical en pipelines de producción, sin necesidad de un decoder generativo. Los resultados reportados por el autor son un F0.5 de 64,60 en CoNLL-2014 (test, métrica M2) y de 57,11 en BEA-2019 (dev, ERRANT).

El modelo se desarrolló en el marco de una tesis de ingeniería en la Universidad AGH de Cracovia (Facultad de Informática), centrada en diagnósticos automáticos de transferencia L1 (influencia de la lengua materna en el aprendizaje de una segunda lengua). Es, por tanto, un modelo de nicho con documentación escasa y sin métricas adicionales publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only (RoBERTa-large) con cabeza de etiquetado de secuencias para transformaciones de edición |
| Parametros totales | 359.440.268 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el entrenamiento usó max_length=80 tokens) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors) |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Modelo base | FacebookAI/roberta-large |
| Vocabulario de ediciones | 5.000 transformaciones ($KEEP, $DELETE, $APPEND_*, $REPLACE_*, $TRANSFORM_*) |
| Métrica objetivo | F0.5 |

## Arquitectura y entrenamiento

El modelo sigue el paradigma GECToR: en lugar de un modelo encoder-decoder que regenera la frase, se emplea un encoder (RoBERTa-large) con una cabeza de clasificación token a token que predice una transformación de edición por cada token de entrada. El vocabulario de ediciones contiene 5.000 transformaciones, incluyendo operaciones de mantener, borrar, insertar, reemplazar y transformar. La frase corregida se reconstruye aplicando secuencialmente las ediciones predichas.

El entrenamiento se realizó en una sola etapa sobre el corpus destilado cLANG-8 (aproximadamente 2,4 millones de pares, con keep_ratio=0,1). El esquema de entrenamiento consistió en una época en frío con el encoder congelado y learning rate 1e-3, seguida de un ajuste fino con learning rate 1e-5, batch efectivo de 256, precisión bf16 y longitud máxima de 80 tokens. Se aplicó early stopping con paciencia 4 sobre el F0.5 de BEA-2019 dev. No se documenta el uso de RLHF ni DPO, algo esperable en una tarea de etiquetado supervisado.

## Capacidades

- Corrección gramatical automática en inglés mediante predicción de ediciones token a token.
- Detección y corrección de errores de ortografía, gramática, puntuación y colocación.
- Reconstrucción de la frase corregida a partir de las transformaciones predichas.
- Procesamiento por lotes con throughput reportado de 3.508 tokens por segundo.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Corrección de textos en inglés en herramientas de escritura: el modelo puede integrarse en un corrector ortográfico y gramatical que procese frases de hasta 80 tokens y devuelva la versión corregida, con un throughput de 3.508 tok/s adecuado para uso interactivo.
- Preprocesado de corpus para entrenamiento de modelos: aplicar la corrección gramatical a textos ruidosos (por ejemplo, reseñas o foros) antes de usarlos en pipelines de NLP, reduciendo el ruido ortográfico y gramatical.
- Diagnóstico de transferencia L1 en aprendizaje de idiomas: el modelo se desarrolló en el contexto de una tesis sobre diagnóstico automático de errores atribuibles a la lengua materna, por lo que puede emplearse para señalar patrones de error sistemáticos en aprendices de inglés.
- Evaluación automática de redacciones: integrar el modelo en un sistema de corrección de exámenes o tareas escritas en inglés, usando las ediciones predichas como señal de errores cometidos.
- Normalización de texto en pipelines de búsqueda o indexación: corregir consultas y documentos antes de indexarlos para mejorar la coincidencia léxica.
- Filtrado de calidad en datasets: detectar y corregir frases con errores gramaticales en grandes colecciones de texto en inglés antes de su publicación o uso downstream.
- Asistencia a correctores humanos: generar sugerencias de edición que un revisor humano pueda aceptar o rechazar, dado el carácter interpretable de las transformaciones predichas.

## Benchmarks y rendimiento

| Benchmark | Precision | Recall | F0.5 | Throughput |
|---|---|---|---|---|
| CoNLL-2014 (test), métrica M2 | 71,24 | 47,06 | 64,60 | 3.508 tok/s |
| BEA-2019 (dev), métrica ERRANT | 62,96 | 41,63 | 57,11 | 3.508 tok/s |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 1,4 GB de pesos más overhead de activaciones; en fp16/bf16 aproximadamente 0,7 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; una RTX 3060 o superior es suficiente para inferencia en fp16.
- Cabe en GPU de consumo: sí, en la mayoría de GPU consumer modernas (RTX 20xx, 30xx, 40xx) e incluso en algunas integradas con suficiente memoria compartida.
- Opciones de despliegue: el paquete oficial `gec-tagger` (instalable desde GitHub) es la vía documentada; al ser safetensors y un encoder estándar, también puede cargarse con transformers y adaptarse a vLLM o TGI con trabajo adicional no documentado.
- Latencia y throughput estimados: 3.508 tokens por segundo según el autor; la latencia por frase depende de la longitud, pero con frases de hasta 80 tokens el procesamiento es del orden de milisegundos en GPU moderna.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| scianek/gec-roberta-large | 359 M | no disponible (entrenado a 80 tokens) | GECToR sobre RoBERTa-large | MIT | Hugging Face |
| Modelos GEC basados en T5/BART | variable (decoder) | variable | Encoder-decoder generativo | variable | Hugging Face |
| Modelos GEC comerciales (p. ej. LanguageTool) | no disponible | no disponible | reglas + modelos | propietaria | API/servicio |

No se dispone de datos comparativos de rendimiento con alternativas concretas en la información proporcionada; la comparativa anterior es orientativa por categoría, no por resultados medidos.

## Limitaciones y advertencias

- Solo soporta inglés; no está entrenado para otros idiomas.
- La longitud de entrenamiento fue de 80 tokens, por lo que frases más largas pueden degradar el rendimiento o requerir segmentación.
- El recall reportado es bajo (47,06 en CoNLL-2014 y 41,63 en BEA-2019), lo que implica que el modelo deja pasar una parte significativa de errores.
- Riesgo de alucinación bajo en el sentido generativo (no genera texto libre), pero puede introducir ediciones incorrectas sobre texto ya correcto.
- El modelo se entrenó sobre cLANG-8 destilado, un corpus sintético; puede no generalizar bien a dominios muy específicos.
- Documentación escasa: sin model card extendida, sin demo, sin métricas adicionales ni guía de cuantización.
- Licencia MIT: permite uso comercial, pero conviene verificar las obligaciones de atribución y las licencias del modelo base (RoBERTa-large, también MIT).
- Sin soporte documentado de tool calling, agentes ni otras capacidades más allá de la corrección gramatical.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/scianek/gec-roberta-large
- Repositorio del paquete de inferencia: https://github.com/scianek/gec-tagger
- Modelo base: https://huggingface.co/FacebookAI/roberta-large
