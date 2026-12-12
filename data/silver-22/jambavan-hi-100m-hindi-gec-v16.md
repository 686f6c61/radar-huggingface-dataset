# silver-22/jambavan-hi-100m-hindi-gec-v16

## Resumen

`silver-22/jambavan-hi-100m-hindi-gec-v16` es un modelo de corrección gramatical de hindi (GEC, *grammatical error correction*) de 100 millones de parámetros, publicado por el usuario silver-22. Se trata de un ajuste fino incremental de parámetros completos sobre el modelo base `silver-22/jambavan-hi-100m-hindi-gec-v8`, que a su vez deriva de los pesos preentrenados Jambavan. La tarea objetivo es recibir una frase en hindi con errores y devolver la versión corregida, con una política de decisión (gate) que decide si aplicar la edición o mantener el texto original.

El modelo es relevante porque aborda una tarea concreta y difícil en un idioma con menos recursos como el hindi, con un tamaño reducido que permite ejecución en CPU o GPU de gama baja. La arquitectura es un transformer tipo Llama con 100.092.672 parámetros, empaquetado en formato safetensors y compatible con la librería transformers. El repositorio ocupa 1,2 GB e incluye el tokenizador SentencePiece (`spm.model`), un fichero de gate (`gate.json`) y una librería auxiliar (`gec_lib.py`).

La versión v16 se seleccionó tras 1200 actualizaciones de entrenamiento, quedándose con la actualización 700 como mejor candidata según una métrica compuesta de F0,5 sobre varios conjuntos de validación, penalización de tasa de cambios arriesgados y tasa de sobreedición. La licencia declarada es Apache 2.0 para los pesos, aunque la model card advierte que esto no relicencia los datos de entrenamiento subyacentes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (causal, decoder-only) |
| Parámetros totales | 100.092.672 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el código de inferencia limita la entrada a 512 tokens combinados prompt+copy) |
| Tipos de cuantización | no disponible (pesos exportados en fp32; entrenamiento en fp16) |
| Idiomas soportados | hindi (hi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer causal decoder-only de la familia Llama, con 100 millones de parámetros, ajustado mediante *continued fine-tuning* de parámetros completos sobre el checkpoint v8. No se trata de un entrenamiento desde los pesos originales de Jambavan: el optimizador y el schedule se reinicializaron. Los pesos maestros y exportados están en fp32, mientras que la precisión de entrenamiento fue fp16, con registro de desbordamientos fp16 omitidos.

El dataset utilizado es `hindi_gec_release_v2`, cargado una sola vez desde `hindi_gec_all_train.jsonl`. Tras aplicar controles de fuga (*leakage*), *probe* y tokenizador, quedaron 36.089 pares. La composición por fuente es: 5236 pares de hiwiki, 18985 de wikisyn2 y 11868 de wikisyn, con 4781 pares sin cambios. El entrenamiento usó batch efectivo 64, microbatch global 8, learning rate 3e-6, warm-up 75 pasos, decaimiento coseno hasta 0,1x, AdamW con weight decay 0,01 y clipping de gradiente 1,0. La pérdida se calculó solo sobre el objetivo y EOS, con los tokens objetivo modificados ponderados por 3,0.

La selección del checkpoint se hizo con una métrica compuesta: 0,30 F0,5 en HiWiki-valid, 0,30 F0,5 en IndiGEC-dev, 0,20 F0,5 en synthetic-dev, menos 0,15 de tasa de cambios arriesgados y menos 0,05 de tasa de sobreedición en válidos limpios. Además, se reajustó un gate que solo aplica la edición si la diferencia de log-probabilidad entre la ruta de edición y la de copia supera 1,0 nats. El prompt de inferencia usa etiquetas especiales `<hi>` y un formato fijo con las secciones "अशुद्ध" (incorrecto) y "शुद्ध" (correcto), terminando la generación en el token EOS con ID 3.

## Capacidades

- Corrección gramatical de hindi: recibe una frase con errores y devuelve la versión corregida, incluyendo cambios de concordancia, flexión y ortografía.
- Decisión de edición conservadora: el gate basado en log-probabilidades evita sobreeditar frases ya correctas.
- Generación de texto causal: al ser un modelo Llama, puede generar texto libre, aunque está especializado en la tarea GEC.
- Manejo de entradas cortas: el código de inferencia exige que la suma de tokens de prompt y copia no supere 512, por lo que trabaja con frases o fragmentos, no documentos largos.
- Tokenizador SentencePiece propio: incluye `spm.model` y no requiere configuración de AutoTokenizer ni BOS automático.
- Compatibilidad con text-generation-inference y endpoints compatibles, según los tags del repositorio.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo *thinking*.

## Casos de uso

- Corrección de textos académicos en hindi: el modelo puede revisar frases de estudiantes o investigadores y proponer correcciones de concordancia y flexión, con la ventaja de que el gate reduce el riesgo de reescribir frases ya correctas.
- Preprocesado de corpus para NLP: antes de entrenar otros modelos en hindi, se puede pasar cada frase por el corrector para normalizar errores tipográficos y gramaticales, dado su bajo coste computacional (100M parámetros).
- Herramientas de escritura asistida: integrado en un editor, el modelo puede sugerir correcciones frase a frase; su tamaño permite desplegarlo en servidores modestos o incluso en CPU con cuantización.
- Moderación y limpieza de contenido generado por usuarios: foros y comentarios en hindi pueden pasar por el corrector para mejorar la legibilidad antes de publicarse.
- Evaluación de sistemas GEC: sirve como baseline reproducible de 100M parámetros para comparar con modelos mayores en la tarea de corrección gramatical de hindi.
- Investigación en ajuste fino incremental: el repositorio documenta el proceso de selección de checkpoint, el gate y las métricas, lo que lo convierte en un caso de estudio para técnicas de *continued fine-tuning* con control de sobreedición.
- Enseñanza de hindi como lengua extranjera: el par incorrecto/correcto generado puede usarse para crear ejercicios o materiales didácticos con correcciones automáticas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye métricas internas de selección (F0,5 aproximado a nivel de palabra sobre HiWiki-valid, IndiGEC-dev y synthetic-dev, más tasas de cambio y sobreedición), pero advierte explícitamente que no deben tratarse como puntuaciones de benchmark frescas: los subconjuntos de validación ya se habían usado en decisiones del modelo v8, el perfil de errores sintéticos se diseñó tras inspeccionar errores de test, y los scorers F0,5/GLEU son aproximaciones del notebook original, no ERRANT/M2 oficiales.

## Requisitos de hardware

- VRAM estimada: al tratarse de 100M parámetros, en fp32 los pesos ocupan unos 0,4 GB; en fp16, unos 0,2 GB. Con overhead de activaciones y KV cache para entradas de hasta 512 tokens, la inferencia cabe holgadamente en 1-2 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 3060, RTX 4060 o superior ejecuta el modelo sin problemas. También es viable en CPU para volúmenes moderados.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con al menos 2 GB de VRAM; también en CPU.
- Opciones de despliegue: transformers con `LlamaForCausalLM` (método documentado), text-generation-inference y endpoints compatibles según los tags. No se documenta soporte explícito de llama.cpp, Ollama o vLLM, aunque al ser un Llama estándar en safetensors podría convertirse.
- Latencia y throughput: no disponibles. El código de ejemplo usa decodificación greedy con `max_extra=24` y batch 1, lo que sugiere latencias bajas por frase en GPU, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jambavan-hi-100m-hindi-gec-v16 | 100M | no disponible (entrada limitada a 512 tokens en el código) | GEC hindi | Apache 2.0 | Hugging Face |
| jambavan-hi-100m-hindi-gec-v8 (modelo base) | 100M | no disponible | GEC hindi | Apache 2.0 | Hugging Face |
| Modelos GEC multilingües de mayor tamaño (p. ej. mT5 o ByT5 ajustados) | no disponible en la información | no disponible | GEC multilingüe | variable | Hugging Face |

No se dispone de datos de benchmarks comparativos en la información proporcionada, por lo que la comparación se limita a parámetros, licencia y disponibilidad. El modelo base v8 es el referente directo, y la v16 se presenta como una mejora incremental seleccionada mediante la métrica compuesta descrita.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos, pero al entrenarse sobre datos derivados de Wikipedia (HiWikiEdits) y corpus sintéticos, puede heredar sesgos de cobertura y estilo de esas fuentes.
- Riesgo de alucinación: aunque la tarea es de corrección, el modelo es generativo y puede introducir cambios no justificados; el gate mitiga la sobreedición, pero no la elimina. La model card recomienda revisar las correcciones por sobreedición y cambios de significado.
- Limitaciones de contexto e idioma: solo soporta hindi y trabaja con frases o fragmentos; el código de inferencia lanza error si la entrada combinada supera 512 tokens, por lo que no procesa documentos largos de una vez.
- Restricciones de licencia: Apache 2.0 se aplica a los pesos, pero no relicencia los datos de entrenamiento. HiWikiEdits deriva de Wikipedia; IndiGEC es CC BY-SA 4.0; los objetivos sintéticos heredan atribución y share-alike de Wikipedia. Hay que revisar los términos upstream antes de distribuir pesos o texto.
- Evaluación no fiable como benchmark: las métricas internas usan subconjuntos ya vistos en decisiones del modelo v8 y scorers aproximados, no ERRANT/M2 oficiales.
- Dependencia de código auxiliar: el uso requiere descargar `gec_lib.py` y revisarlo antes de importarlo, además de `spm.model` y `gate.json`; no hay configuración de AutoTokenizer.
- Terminación por EOS ID 3, no por el literal `</s>`: integrar el modelo con pipelines que esperen el token textual puede fallar.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en producción ni validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/silver-22/jambavan-hi-100m-hindi-gec-v16
- Modelo base v8: https://huggingface.co/silver-22/jambavan-hi-100m-hindi-gec-v8
- Dataset de entrenamiento: https://filebin.net/hindi-gec-release-v2-f636c91b/hindi_gec_release_v2.zip (SHA-256 `5c5c27051f9b443048fc190f78dd4bdea6ef2f6196ade961e9039d8283380ce4`)
- Repositorio de pesos Jambavan originales: no disponible en la información proporcionada
- Paper o blog del modelo: no disponible en la información proporcionada
