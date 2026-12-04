# temp-anon/glotlid-v3-sinhala-script-lid-rehearsal

## Resumen

GlotLID v3 Sinhala-script LID (rehearsal) es un modelo de identificacion de idioma (LID) basado en fastText, afinado a partir de `cis-lmu/glotlid` para resolver un problema concreto: separar sinhala, pali y sanscrito cuando aparecen escritos en alfabeto sinhala (`sin_Sinh`, `pli_Sinh`, `san_Sinh`), tres clases que el modelo base tiende a colapsar bajo la etiqueta unica de sinhala. Lo desarrolla el autor anonimo `temp-anon` y se publica bajo licencia `other`, heredada del checkpoint base.

El modelo no es un generador de texto: es un clasificador de texto que devuelve etiquetas de idioma con probabilidad asociada. Su interes practico esta en pipelines de filtrado y curaduria de corpus multilingues, donde confundir pali o sanscrito en escritura sinhala con sinhala moderno contamina datasets de entrenamiento y evaluacion. El entrenamiento sigue un regimen de "rehearsal" multilingue: los datos objetivo se mezclan con ocho idiomas de replay procedentes de OpenLID-v2 para evitar el olvido catastrofico de las clases originales.

El repositorio ocupa 1,7 GB y contiene pesos en formato fastText (`model.bin`). La model card reporta una metrica de seleccion `macro_all` de 0,9938 en validacion y una precision muy alta en el conjunto de test objetivo (0,9993 de accuracy con 18.982 filas). Es un modelo pequeno, de inferencia en CPU, pensado para clasificacion masiva de texto, no para generacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | fastText (clasificador lineal con embeddings de subpalabras) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (clasificacion por linea/segmento, no modelado de contexto largo) |
| Tipos de cuantizacion | no disponible (formato fastText binario; no requiere cuantizacion) |
| Idiomas soportados | si, pi, sa, en, ta, hi, bn, ar, fr, de (etiquetas de salida: `sin_Sinh`, `pli_Sinh`, `san_Sinh` y las etiquetas de replay `san_Deva`, `eng_Latn`, `tam_Taml`, `hin_Deva`, `ben_Beng`, `arb_Arab`, `fra_Latn`, `deu_Latn`) |
| Licencia | other (heredada de `cis-lmu/glotlid`) |
| Formato de pesos | fastText (`model.bin`), cargable con `fasttext.load_model` |

## Arquitectura y entrenamiento

El modelo es un clasificador fastText: representacion de texto por bolsa de n-gramas de caracteres y de palabras, seguida de una capa lineal de clasificacion. No es un transformer ni un modelo generativo; su coste computacional es minimo y la inferencia se ejecuta en CPU con latencia de orden de microsegundos a milisegundos por segmento. El checkpoint se obtiene por fine-tuning del modelo base `cis-lmu/glotlid` (revision `85cd6716494360367b75f642b5bc78667605d0b4`).

El regimen de entrenamiento es "rehearsal": los datos objetivo (sinhala, pali y sanscrito en escritura sinhala) se mezclan con ocho idiomas de replay de OpenLID-v2 (`san_Deva`, `eng_Latn`, `tam_Taml`, `hin_Deva`, `ben_Beng`, `arb_Arab`, `fra_Latn`, `deu_Latn`) para preservar las clases del modelo base. Los hiperparametros seleccionados fueron learning rate 0,2 (rejilla [0,02; 0,05; 0,2]), 3 epocas de un maximo de 3 y semilla 42, con criterio de seleccion de maxima metrica de validacion `macro_all` (0,9938) y desempate por menor learning rate y epoca mas temprana. El conjunto de entrenamiento tuvo 231.979 filas y el de validacion 28.999. El modelo conserva las etiquetas de salida originales del base y anade las que le faltaban.

## Capacidades

- Identificacion de idioma a nivel de segmento de texto, con etiqueta y probabilidad de salida.
- Distincion de sinhala, pali y sanscrito escritos en alfabeto sinhala, tarea que el modelo base no resuelve correctamente.
- Mantenimiento de las ocho clases de replay del modelo base gracias al regimen de rehearsal.
- Clasificacion multilingue sobre textos en escrituras latina, tamil, devanagari, bengali y arabe para las clases de replay.
- Inferencia en CPU sin GPU, adecuada para procesamiento por lotes de grandes volumenes de texto.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision ni audio: es un clasificador, no un modelo generativo.
- No dispone de modo "thinking" ni de etiquetas think; la model card no menciona capacidades de ese tipo.

## Casos de uso

- Curaduria de corpus multilingues: filtrar lineas de un dataset web para separar sinhala moderno de pali y sanscrito en escritura sinhala antes de entrenar un modelo generativo, evitando contaminacion entre clases.
- Limpieza de datasets de traduccion automatica: clasificar pares de frases y descartar aquellos cuyo idioma de origen no coincide con la etiqueta declarada, usando la probabilidad de salida como umbral de confianza.
- Construccion de benchmarks LID: generar conjuntos de evaluacion etiquetados para medir la calidad de otros identificadores de idioma en el espacio del alfabeto sinhala.
- Indexacion y busqueda documental: etiquetar automaticamente textos budistas en pali o sanscrito transcritos en sinhala para enrutarlos a colecciones especializadas.
- Moderacion y analitica de contenido: clasificar comentarios y publicaciones de una plataforma que opera en Sri Lanka y distinguir registros linguisticos para analisis estadistico.
- Preprocesamiento en pipelines de NLP de bajo coste: ejecutar la clasificacion en CPU dentro de un pipeline de ingestion de datos a gran escala, sin necesidad de GPU ni de infraestructura de inferencia de transformers.
- Investigacion linguistica: cuantificar la proporcion de pali y sanscrito en corpus escritos en alfabeto sinhala para estudios de mezcla linguistica.

## Benchmarks y rendimiento

Resultados reportados en la model card. Conjuntos hibridos: se usan las filas propias de cada benchmark para las etiquetas de replay y se sustituyen las filas en escritura sinhala por el split de test objetivo. Predicciones sin restriccion; intervalos de confianza bootstrap al 95 %.

| Conjunto de evaluacion | n | Accuracy | Macro-F1 (11) | Macro-F1 (objetivo 3) | Macro-F1 (replay 8) |
|---|---|---|---|---|---|
| Target test (sinhala/pali/sanscrito) | 18.982 | 0,9993 [0,9988; 0,9996] | 0,9992 [0,9987; 0,9997] | 0,9992 [0,9987; 0,9997] | n/a |
| FLORES+ hybrid | 27.078 | 0,9992 [0,9988; 0,9995] | 0,9993 [0,9990; 0,9997] | 0,9992 [0,9987; 0,9997] | 0,9994 [0,9989; 0,9998] |
| CommonLID hybrid | 89.874 | 0,9663 [0,9651; 0,9675] | 0,9736 [0,9711; 0,9757] | 0,9992 [0,9987; 0,9997] | 0,9640 [0,9606; 0,9668] |
| WiLI-2018 hybrid | 22.469 | 0,9950 [0,9941; 0,9959] | 0,9814 [0,9777; 0,9849] | 0,9992 [0,9987; 0,9997] | 0,9737 [0,9685; 0,9788] |

La caida mas acusada se observa en CommonLID hybrid (accuracy 0,9663), atribuible a las clases de replay, ya que la metrica sobre las tres clases objetivo se mantiene en 0,9992 en todos los conjuntos.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el modelo se ejecuta en CPU. El repositorio ocupa 1,7 GB en disco.
- GPU recomendadas: no aplica. Cualquier GPU es innecesaria para este modelo.
- Cabe en cualquier maquina consumer: un portatil convencional es suficiente para inferencia y para procesamiento por lotes de millones de lineas.
- Opciones de despliegue: libreria `fasttext` (carga con `fasttext.load_model`), o el loader `lidpipe.models.load` del repositorio de codigo asociado. No es compatible con vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos generativos.
- Latencia y throughput: no se publican cifras concretas; por la naturaleza de fastText se espera un throughput alto en CPU, muy superior al de un transformer del mismo proposito.
- Requisito de preprocesamiento: las entradas deben normalizarse como en el paper (`lidpipe.text.normalise`: NFC, eliminacion de caracteres invisibles salvo ZWJ/ZWNJ, colapso de espacios).

## Comparativa con modelos similares

| Modelo | Tipo | Clases relevantes | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GlotLID v3 Sinhala-script LID (este modelo) | fastText afinado | sin_Sinh, pli_Sinh, san_Sinh + 8 replay | no disponible | other | Hugging Face, 19 descargas |
| `cis-lmu/glotlid` (base) | fastText | etiqueta las tres clases como sinhala | no disponible | other | Hugging Face |
| OpenLID-v2 | fastText | clases de replay del entrenamiento | no disponible | no disponible | no disponible |

No se dispone de datos publicados que permitan comparar directamente el rendimiento de este checkpoint con alternativas de la misma categoria en los mismos conjuntos de evaluacion.

## Limitaciones y advertencias

- Modelo de clasificacion, no generativo: no produce texto, no razona y no admite instrucciones.
- Las etiquetas de salida estan limitadas a las once clases evaluadas; cualquier otro idioma o escritura queda fuera del espacio de etiquetas y puede recibir una clase incorrecta con alta confianza.
- El rendimiento sobre las clases de replay es inferior al de las clases objetivo (Macro-F1 de 0,9640 en CommonLID hybrid), por lo que no debe usarse como LID generalista sin validacion previa.
- Riesgo de sobreajuste al dominio de los datos de entrenamiento: la precision de 0,9993 en el test objetivo no garantiza el mismo comportamiento en textos de otros dominios o registros.
- Licencia `other` heredada del modelo base: es necesario revisar los terminos de `cis-lmu/glotlid` antes de cualquier uso comercial; la model card no detalla condiciones adicionales.
- Autor anonimo y fecha de creacion futura (2026-11-29): la trazabilidad y el mantenimiento del checkpoint no estan garantizados.
- Requiere normalizacion de texto especifica; omitirla puede degradar las predicciones.
- No se han publicado analisis de sesgos ni evaluaciones por subgrupos demograficos o dialectales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/temp-anon/glotlid-v3-sinhala-script-lid-rehearsal
- Modelo base: https://huggingface.co/cis-lmu/glotlid
- Codigo: https://anonymous.4open.science/r/Sinhala-LangID/
- Cita (BibTeX en la model card): "A Benchmark for Sinhala-Script Language Identification: Sinhala, Pali, and Sanskrit", Anonymous, 2026.
