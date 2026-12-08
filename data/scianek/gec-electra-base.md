# scianek/gec-electra-base

## Resumen

gec-electra-base es un modelo de correccion gramatical automatica (GEC, *grammatical error correction*) desarrollado por scianek como parte de una tesis de ingenieria en la Universidad AGH de Cracovia. Se trata de un codificador de tipo *sequence tagger* construido sobre el backbone google/electra-base-discriminator, afinado en una sola etapa sobre el corpus destilado cLANG-8. En lugar de generar texto libre, el modelo etiqueta cada token con una transformacion de edicion (mantener, borrar, anadir, reemplazar o transformar), siguiendo el paradigma GECToR.

El modelo resuelve el problema de detectar y corregir errores gramaticales en ingles escrito, incluyendo errores de preposiciones, articulos, tiempos verbales y orden de palabras. Con 112,7 millones de parametros y un vocabulario de 5.000 transformaciones de edicion, esta pensado para entornos donde se requiere alto rendimiento por token y bajo coste computacional, mas que para generacion abierta. Su relevancia actual radica en que ofrece una alternativa ligera y rapida (mas de 10.000 tokens por segundo) frente a aproximaciones generativas basadas en modelos de miles de millones de parametros.

La ficha se elabora a partir de la informacion publicada en Hugging Face y en la model card del autor; no se dispone de datos adicionales sobre otros aspectos del entrenamiento o del despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only (ELECTRA-base-discriminator) con cabeza de etiquetado de secuencias |
| Parametros totales | 112.740.492 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 80 tokens (max_length de entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura ELECTRA en su variante *base discriminator*: un transformer encoder de 12 capas y 768 dimensiones ocultas, entrenado originalmente con el objetivo de deteccion de tokens reemplazados. Sobre ese backbone se anade una cabeza de clasificacion por token que predice una de las 5.000 transformaciones de edicion del vocabulario GECToR (`$KEEP`, `$DELETE`, `$APPEND_*`, `$REPLACE_*`, `$TRANSFORM_*`). El paradigma de etiquetado evita la generacion autoregresiva y aplica las ediciones de forma determinista, lo que reduce la latencia y el riesgo de reescrituras no deseadas.

El entrenamiento se realizo en una sola etapa sobre el corpus destilado cLANG-8 (aproximadamente 2,4 millones de pares con `keep_ratio=0.1`), con un esquema de dos fases: una epoca en frio con `lr=1e-3` y encoder congelado, seguida de un afinado con `lr=3.0e-5`, tamano de lote efectivo de 256, precision `bf16` y longitud maxima de 80 tokens. Se aplico *early stopping* con paciencia 4 monitorizando la F0.5 en el split de desarrollo de BEA-2019. No se menciona el uso de RLHF ni DPO, algo coherente con una tarea de etiquetado supervisado.

## Capacidades

- Correccion de errores gramaticales en ingles mediante etiquetado de secuencias y transformaciones de edicion.
- Deteccion de errores de preposiciones, articulos, tiempos verbales, concordancia y orden de palabras.
- Aplicacion determinista de ediciones: cada token recibe una etiqueta y el texto corregido se reconstruye sin generacion libre.
- Inferencia de alto rendimiento: 10.167 tokens por segundo segun la model card.
- Uso mediante la libreria `gec-tagger` con una API de tipo `Predictor`.
- No soporta tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Correccion de textos academicos y profesionales: el modelo puede procesar ensayos o informes en ingles y devolver una version corregida token a token, adecuado por su rapida inferencia y su enfoque determinista que evita reescrituras estilisticas no deseadas.
- Preprocesado de corpus para entrenamiento: util para limpiar grandes volumenes de texto en ingles antes de usarlos en el entrenamiento de otros modelos, gracias a su throughput de mas de 10.000 tokens por segundo.
- Herramientas de escritura asistida: integrable en editores o correctores que necesiten sugerencias gramaticales en tiempo real, ya que el etiquetado por token permite resaltar la edicion concreta aplicada.
- Sistemas de evaluacion de aprendizaje de ingles: el modelo puede emplearse para diagnosticar errores de transferencia L1 en estudiantes, que es precisamente el contexto de la tesis en la que se desarrollo.
- Moderacion y normalizacion de contenido generado por usuarios: correccion de resenas, comentarios o formularios antes de almacenarlos o analizarlos.
- Pipeline de control de calidad en publicacion: verificacion gramatical automatizada de articulos o documentacion tecnica en ingles antes de su publicacion.
- Investigacion en GEC: como linea base ligera y reproducible para comparar con modelos generativos de mayor tamano en tareas de correccion gramatical.

## Benchmarks y rendimiento

Datos publicados en la model card del autor:

| Benchmark | Precision | Recall | F0.5 | Throughput |
|---|---|---|---|---|
| CoNLL-2014 (test), metrica M2 | 72,50 | 45,21 | 64,69 | 10.167 tok/s |
| BEA-2019 (dev), metrica ERRANT | 61,36 | 35,66 | 53,63 | 10.167 tok/s |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,45 GB solo para pesos (112,7 M de parametros); en bf16, unos 0,23 GB. El consumo real anadira memoria para activaciones y el vocabulario de 5.000 etiquetas.
- Cabe holgadamente en cualquier GPU de consumo, incluidas GTX 1650, RTX 3060, RTX 4090 y superiores; tambien puede ejecutarse en CPU para lotes pequenos.
- GPU recomendadas para alto throughput: A100, H100 o L40S si se procesan grandes volumenes; para uso interactivo, cualquier RTX moderna es suficiente.
- Opciones de despliegue: la libreria oficial `gec-tagger` (instalable desde GitHub) es la via documentada. No se especifican integraciones con vLLM, llama.cpp, Ollama o TGI; dado que es un modelo de etiquetado y no generativo, estas herramientas no aplican directamente.
- Latencia y throughput: 10.167 tokens por segundo segun la model card; no se detalla el hardware empleado para esa medicion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gec-electra-base (este modelo) | 112,7 M | 80 tokens | Sequence tagging (GECToR) | MIT | Hugging Face |
| Modelos GEC generativos tipo T5-base afinados | ~220 M | 512 tokens | Seq2seq | variable | Hugging Face |
| Modelos GEC basados en LLM (p. ej. variantes de 7B) | miles de millones | 4k-32k tokens | Generacion | variable | Hugging Face |

No se dispone de datos de benchmarks de los modelos alternativos en la informacion proporcionada, por lo que la comparacion cuantitativa de rendimiento no esta disponible. La comparativa se limita a aspectos estructurales y de licencia.

## Limitaciones y advertencias

- Solo soporta ingles; no debe usarse con otros idiomas.
- Ventana de contexto de 80 tokens, insuficiente para parrafos largos sin troceado previo.
- Riesgo de falsos positivos y negativos: la precision del 72,50 % y el recall del 45,21 % en CoNLL-2014 implican que se escapan errores y se aplican correcciones incorrectas en algunos casos.
- El paradigma de etiquetado aplica ediciones locales; no corrige reescrituras que requieran reordenar fragmentos largos o cambiar el significado de una frase.
- Posibles sesgos heredados del corpus cLANG-8, orientado a aprendices de ingles con distintas lenguas maternas; puede no representar bien otros registros.
- No se han publicado analisis de sesgos ni evaluaciones de robustez fuera de los benchmarks citados.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones del modelo base google/electra-base-discriminator y del corpus cLANG-8.
- El modelo no es generativo: no admite instrucciones en lenguaje natural ni tool calling; su uso esta limitado a la correccion gramatical.
- Para produccion, es recomendable validar el modelo con un conjunto propio del dominio objetivo antes de desplegarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/scianek/gec-electra-base
- Repositorio de la libreria de inferencia: https://github.com/scianek/gec-tagger
- Modelo base: https://huggingface.co/google/electra-base-discriminator
